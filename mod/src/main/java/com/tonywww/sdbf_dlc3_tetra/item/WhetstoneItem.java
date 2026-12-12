package com.tonywww.sdbf_dlc3_tetra.item;

import mods.flammpfeil.slashblade.item.ItemSlashBlade;
import net.minecraft.ChatFormatting;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;
import net.minecraftforge.common.ToolActions;
import se.mickelus.tetra.items.modular.IModularItem;

import javax.annotation.Nullable;
import java.util.List;

/**
 * 磨刀石（可换采集工具文档「磨刀、施工和展示」）：主手拿磨刀石、副手拿要打磨的 Tetra 工具或护甲，右键补普通打磨进度。
 * 近战武器（拔刀剑、剑类）不行。三种：
 * <ul>
 *   <li>磨刀石 I：补打磨上限的 25%。</li>
 *   <li>磨刀石 II：补 50%。</li>
 *   <li>储能磨刀石（2.1.2）：补 50%，另给那件物品存 2 份「存量」（最多 2 份）；那件物品之后每完成一次打磨
 *       （进度回到 0），自动消耗 1 份再补 25%。</li>
 *   <li>溢出磨石（2.2.2）：副手拿一件打磨进度已满的物品时右键，把它上限的 50% 存进磨石（同一份已满的进度只转一次）；
 *       之后副手换成另一件物品右键，把存下的进度补给它（不超过它的上限），磨石用掉。</li>
 * </ul>
 */
public class WhetstoneItem extends Item {
    public static final String STOCK = "sdbf_dlc3_whet_stock";
    public static final String OVERFLOWED = "sdbf_dlc3_overflowed";
    public static final String STORED = "Stored";

    public enum Kind { BASIC, FINE, CHARGED, OVERFLOW }

    private final Kind kind;

    public WhetstoneItem(Kind kind, Properties properties) {
        super(properties);
        this.kind = kind;
    }

    /** 能打磨的物品：可以积攒打磨进度的 Tetra 物品，近战武器除外。 */
    public static boolean honable(ItemStack stack) {
        return stack.getItem() instanceof IModularItem item && !(stack.getItem() instanceof ItemSlashBlade)
                && !stack.canPerformAction(ToolActions.SWORD_SWEEP) && item.canGainHoneProgress(stack);
    }

    static boolean addProgress(ItemStack target, double fraction) {
        IModularItem item = (IModularItem) target.getItem();
        int limit = item.getHoningLimit(target);
        int progress = item.getHoningProgress(target);
        if (progress >= limit) return false;
        item.setHoningProgress(target, Math.min(limit, progress + (int) Math.ceil(limit * fraction)));
        return true;
    }

    @Override
    public InteractionResultHolder<ItemStack> use(Level level, Player player, InteractionHand hand) {
        ItemStack stone = player.getItemInHand(hand);
        if (hand != InteractionHand.MAIN_HAND) return InteractionResultHolder.pass(stone);
        ItemStack target = player.getOffhandItem();
        if (!honable(target)) {
            if (!level.isClientSide) player.displayClientMessage(Component.translatable("item.sdbf_dlc3_tetra.whetstone.no_target"), true);
            return InteractionResultHolder.fail(stone);
        }
        if (level.isClientSide) return InteractionResultHolder.success(stone);
        IModularItem item = (IModularItem) target.getItem();
        boolean done = switch (kind) {
            case BASIC -> addProgress(target, 0.25);
            case FINE -> addProgress(target, 0.5);
            case CHARGED -> {
                addProgress(target, 0.5);
                target.getOrCreateTag().putInt(STOCK, 2);
                yield true;
            }
            case OVERFLOW -> {
                CompoundTag stoneTag = stone.getOrCreateTag();
                int limit = item.getHoningLimit(target);
                int progress = item.getHoningProgress(target);
                if (!stoneTag.contains(STORED)) {
                    if (progress < limit || target.getOrCreateTag().getBoolean(OVERFLOWED)) yield false;
                    stoneTag.putInt(STORED, (int) Math.ceil(limit * 0.5));
                    target.getOrCreateTag().putBoolean(OVERFLOWED, true);
                    player.displayClientMessage(Component.translatable("item.sdbf_dlc3_tetra.overflow_stone.loaded"), true);
                    yield false;      // 只存进度，磨石还要用一次
                }
                if (progress >= limit) yield false;
                item.setHoningProgress(target, Math.min(limit, progress + stoneTag.getInt(STORED)));
                yield true;
            }
        };
        if (done) {
            stone.shrink(1);
            player.displayClientMessage(Component.translatable("item.sdbf_dlc3_tetra.whetstone.done"), true);
        }
        return InteractionResultHolder.consume(stone);
    }

    private static final EquipmentSlot[] STOCK_SLOTS = EquipmentSlot.values();

    /** 每秒检查主手、副手与护甲中带储能或溢出标记的 Tetra 物品。 */
    public static void tickStock(ServerPlayer player) {
        for (EquipmentSlot slot : STOCK_SLOTS) {
            ItemStack stack = player.getItemBySlot(slot);
            if (stack.isEmpty() || stack.getTag() == null || !(stack.getItem() instanceof IModularItem item)) continue;
            CompoundTag tag = stack.getTag();
            int stock = tag.getInt(STOCK);
            boolean overflowed = tag.getBoolean(OVERFLOWED);
            if (!overflowed && stock <= 0) continue;
            int progress = item.getHoningProgress(stack);
            if (overflowed && progress < item.getHoningLimit(stack)) tag.remove(OVERFLOWED);
            if (stock > 0 && progress == 0 && item.canGainHoneProgress(stack)) {
                addProgress(stack, 0.25);
                if (stock > 1) tag.putInt(STOCK, stock - 1);
                else tag.remove(STOCK);
            }
        }
    }

    @Override
    public void appendHoverText(ItemStack stone, @Nullable Level level, List<Component> lines, TooltipFlag flag) {
        lines.add(Component.translatable("item.sdbf_dlc3_tetra." + switch (kind) {
            case BASIC -> "whetstone_1";
            case FINE -> "whetstone_2";
            case CHARGED -> "charged_whetstone";
            case OVERFLOW -> "overflow_stone";
        } + ".desc").withStyle(ChatFormatting.GRAY));
        if (kind == Kind.OVERFLOW && stone.getTag() != null && stone.getTag().contains(STORED)) {
            lines.add(Component.translatable("item.sdbf_dlc3_tetra.overflow_stone.stored", stone.getTag().getInt(STORED))
                    .withStyle(ChatFormatting.GOLD));
        }
    }
}

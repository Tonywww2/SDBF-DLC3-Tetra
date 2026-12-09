package com.tonywww.sdbf_dlc3_tetra.item;

import mods.flammpfeil.slashblade.item.ItemSlashBlade;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.nbt.ListTag;
import net.minecraft.nbt.Tag;
import net.minecraft.network.chat.Component;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.SlotAccess;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.inventory.ClickAction;
import net.minecraft.world.inventory.Slot;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.context.UseOnContext;
import net.minecraft.world.item.enchantment.Enchantment;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraftforge.common.ToolAction;
import net.minecraftforge.common.ToolActions;
import se.mickelus.tetra.module.data.ToolData;
import se.mickelus.tetra.properties.IToolProvider;

import javax.annotation.Nullable;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;

/**
 * 可换头采集工具（可换采集工具文档）：装 2–4 个实际的采集工具（头件），同一时间只用一个；采掘速度、适用方块、
 * 耐久、附魔和右键动作都取当前头件，不聚合几个头件。
 * <ul>
 *   <li>装头：在物品栏里拿着工具右键点它；取头：空手右键点它，取出当前头件（按最新状态返回）。</li>
 *   <li>切头：潜行时对空气右键，依次切换。</li>
 *   <li>载位：合成得 2 个；加剪刀、铁木锭、皮革开第 3 个，再加魔力钢锭、震动合金锭开第 4 个。</li>
 *   <li>锤载体：加铁块、感应砖后，当前头件是 Tetra 工作台锤时，工具在工作台里按它的锤等级算。</li>
 * </ul>
 * 拔刀剑与剑类近战武器不能装。
 */
public class SwapToolItem extends Item implements IToolProvider {
    public static final String HEADS = "Heads";
    public static final String ACTIVE = "Active";
    public static final String SLOTS = "Slots";
    public static final String HAMMER = "Hammer";

    public SwapToolItem(Properties properties) {
        super(properties.stacksTo(1));
    }

    // ------------------------------------------------------------------ 头件存取

    public static List<ItemStack> heads(ItemStack tool) {
        List<ItemStack> out = new ArrayList<>();
        CompoundTag tag = tool.getTag();
        if (tag == null) return out;
        ListTag list = tag.getList(HEADS, Tag.TAG_COMPOUND);
        for (int i = 0; i < list.size(); i++) {
            ItemStack s = ItemStack.of(list.getCompound(i));
            if (!s.isEmpty()) out.add(s);
        }
        return out;
    }

    static void setHeads(ItemStack tool, List<ItemStack> heads) {
        ListTag list = new ListTag();
        for (ItemStack s : heads) {
            if (!s.isEmpty()) list.add(s.save(new CompoundTag()));
        }
        tool.getOrCreateTag().put(HEADS, list);
        int active = activeIndex(tool);
        if (active >= list.size()) tool.getOrCreateTag().putInt(ACTIVE, Math.max(0, list.size() - 1));
    }

    static int activeIndex(ItemStack tool) {
        return tool.getTag() == null ? 0 : tool.getTag().getInt(ACTIVE);
    }

    public static int slots(ItemStack tool) {
        return tool.getTag() == null || !tool.getTag().contains(SLOTS) ? 2 : tool.getTag().getInt(SLOTS);
    }

    static boolean hammer(ItemStack tool) {
        return tool.getTag() != null && tool.getTag().getBoolean(HAMMER);
    }

    /** 当前头件（副本；改动后用 saveActive 写回）。 */
    public static ItemStack active(ItemStack tool) {
        List<ItemStack> heads = heads(tool);
        int i = activeIndex(tool);
        return i >= 0 && i < heads.size() ? heads.get(i) : ItemStack.EMPTY;
    }

    static void saveActive(ItemStack tool, ItemStack head) {
        List<ItemStack> heads = heads(tool);
        int i = activeIndex(tool);
        if (i < 0 || i >= heads.size()) return;
        if (head.isEmpty()) heads.remove(i);       // 头件用坏了
        else heads.set(i, head);
        setHeads(tool, heads);
    }

    /** 能装的头件：采集类工具（镐、斧、铲、锄、剪）或 Tetra 工作台工具；拔刀剑、剑类近战武器与另一把可换头工具不行。 */
    public static boolean accepts(ItemStack tool, ItemStack head) {
        if (head.isEmpty() || head.getCount() != 1 || head.getItem() instanceof SwapToolItem
                || head.getItem() instanceof ItemSlashBlade || head.canPerformAction(ToolActions.SWORD_SWEEP)) return false;
        if (head.canPerformAction(ToolActions.PICKAXE_DIG) || head.canPerformAction(ToolActions.AXE_DIG)
                || head.canPerformAction(ToolActions.SHOVEL_DIG) || head.canPerformAction(ToolActions.HOE_DIG)
                || head.canPerformAction(ToolActions.SHEARS_DIG)) return true;
        return hammer(tool) && head.getItem() instanceof IToolProvider provider && provider.canProvideTools(head);
    }

    @Override
    public boolean overrideOtherStackedOnMe(ItemStack tool, ItemStack carried, Slot slot, ClickAction action, Player player,
                                            SlotAccess access) {
        if (action != ClickAction.SECONDARY || !slot.allowModification(player)) return false;
        if (carried.isEmpty()) {
            ItemStack head = active(tool);
            if (head.isEmpty()) return false;
            List<ItemStack> heads = heads(tool);
            heads.remove(activeIndex(tool));
            setHeads(tool, heads);
            access.set(head);
            return true;
        }
        if (!accepts(tool, carried)) return false;
        List<ItemStack> heads = heads(tool);
        if (heads.size() >= slots(tool)) {
            player.displayClientMessage(Component.translatable("item.sdbf_dlc3_tetra.swap_tool.full"), true);
            return true;
        }
        heads.add(carried.copy());
        setHeads(tool, heads);
        tool.getOrCreateTag().putInt(ACTIVE, heads.size() - 1);
        access.set(ItemStack.EMPTY);
        return true;
    }

    @Override
    public InteractionResultHolder<ItemStack> use(Level level, Player player, InteractionHand hand) {
        ItemStack tool = player.getItemInHand(hand);
        if (player.isShiftKeyDown()) {
            List<ItemStack> heads = heads(tool);
            if (heads.size() > 1) {
                int next = (activeIndex(tool) + 1) % heads.size();
                tool.getOrCreateTag().putInt(ACTIVE, next);
                if (!level.isClientSide) {
                    player.displayClientMessage(Component.translatable("item.sdbf_dlc3_tetra.swap_tool.switched",
                            heads.get(next).getHoverName()), true);
                }
                return InteractionResultHolder.sidedSuccess(tool, level.isClientSide);
            }
        }
        return InteractionResultHolder.pass(tool);
    }

    // ------------------------------------------------------------------ 采集：都取当前头件

    @Override
    public float getDestroySpeed(ItemStack tool, BlockState state) {
        ItemStack head = active(tool);
        return head.isEmpty() ? 1.0F : head.getDestroySpeed(state);
    }

    @Override
    public boolean isCorrectToolForDrops(ItemStack tool, BlockState state) {
        ItemStack head = active(tool);
        return !head.isEmpty() && head.isCorrectToolForDrops(state);
    }

    @Override
    public boolean mineBlock(ItemStack tool, Level level, BlockState state, BlockPos pos, LivingEntity entity) {
        ItemStack head = active(tool);
        if (head.isEmpty() || !(entity instanceof Player player)) return false;
        head.mineBlock(level, state, pos, player);
        saveActive(tool, head);
        return true;
    }

    @Override
    public boolean canPerformAction(ItemStack tool, ToolAction action) {
        ItemStack head = active(tool);
        return !head.isEmpty() && head.canPerformAction(action);
    }

    @Override
    public InteractionResult useOn(UseOnContext context) {
        ItemStack tool = context.getItemInHand();
        ItemStack head = active(tool);
        if (head.isEmpty()) return InteractionResult.PASS;
        BlockHitResult hit = new BlockHitResult(context.getClickLocation(), context.getClickedFace(), context.getClickedPos(),
                context.isInside());
        UseOnContext headContext = new UseOnContext(context.getLevel(), context.getPlayer(), context.getHand(), head, hit) {
        };
        InteractionResult result = head.useOn(headContext);
        saveActive(tool, head);
        return result;
    }

    @Override
    public InteractionResult interactLivingEntity(ItemStack tool, Player player, LivingEntity target, InteractionHand hand) {
        ItemStack head = active(tool);
        if (head.isEmpty()) return InteractionResult.PASS;
        InteractionResult result = head.interactLivingEntity(player, target, hand);
        saveActive(tool, head);
        return result;
    }

    @Override
    public int getEnchantmentLevel(ItemStack tool, Enchantment enchantment) {
        ItemStack head = active(tool);
        return head.isEmpty() ? 0 : head.getEnchantmentLevel(enchantment);
    }

    @Override
    public Map<Enchantment, Integer> getAllEnchantments(ItemStack tool) {
        ItemStack head = active(tool);
        return head.isEmpty() ? Map.of() : head.getAllEnchantments();
    }

    @Override
    public boolean isFoil(ItemStack tool) {
        return active(tool).isEnchanted();
    }

    @Override
    public boolean isEnchantable(ItemStack tool) {
        return false;
    }

    @Override
    public boolean isBarVisible(ItemStack tool) {
        ItemStack head = active(tool);
        return !head.isEmpty() && head.isBarVisible();
    }

    @Override
    public int getBarWidth(ItemStack tool) {
        ItemStack head = active(tool);
        return head.isEmpty() ? 0 : head.getBarWidth();
    }

    @Override
    public int getBarColor(ItemStack tool) {
        ItemStack head = active(tool);
        return head.isEmpty() ? 0 : head.getBarColor();
    }

    @Override
    public void appendHoverText(ItemStack tool, @Nullable Level level, List<Component> lines, TooltipFlag flag) {
        List<ItemStack> heads = heads(tool);
        int active = activeIndex(tool);
        lines.add(Component.translatable("item.sdbf_dlc3_tetra.swap_tool.slots", heads.size(), slots(tool)).withStyle(ChatFormatting.GRAY));
        for (int i = 0; i < heads.size(); i++) {
            lines.add(Component.literal(i == active ? "▶ " : "   ").append(heads.get(i).getHoverName())
                    .withStyle(i == active ? ChatFormatting.WHITE : ChatFormatting.DARK_GRAY));
        }
        if (hammer(tool)) lines.add(Component.translatable("item.sdbf_dlc3_tetra.swap_tool.hammer").withStyle(ChatFormatting.GRAY));
        lines.add(Component.translatable("item.sdbf_dlc3_tetra.swap_tool.help").withStyle(ChatFormatting.DARK_GRAY));
    }

    // ------------------------------------------------------------------ 锤载体（Tetra 工作台）

    @Override
    public boolean canProvideTools(ItemStack tool) {
        ItemStack head = active(tool);
        return hammer(tool) && head.getItem() instanceof IToolProvider provider && provider.canProvideTools(head);
    }

    @Override
    public ToolData getToolData(ItemStack tool) {
        ItemStack head = active(tool);
        if (hammer(tool) && head.getItem() instanceof IToolProvider provider) return provider.getToolData(head);
        return new ToolData();
    }

    @Override
    public ItemStack onCraftConsume(ItemStack tool, ItemStack target, Player player, ToolAction action, int level, boolean consume) {
        ItemStack head = active(tool);
        if (!(head.getItem() instanceof IToolProvider provider)) return null;
        ItemStack result = provider.onCraftConsume(head, target, player, action, level, consume);
        if (consume) saveActive(tool, head);
        return result;
    }

    @Override
    public ItemStack onActionConsume(ItemStack tool, ItemStack target, Player player, ToolAction action, int level, boolean consume) {
        ItemStack head = active(tool);
        if (!(head.getItem() instanceof IToolProvider provider)) return null;
        ItemStack result = provider.onActionConsume(head, target, player, action, level, consume);
        if (consume) saveActive(tool, head);
        return result;
    }
}

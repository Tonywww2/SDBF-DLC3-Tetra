package com.tonywww.sdbf_dlc3_tetra.item;

import com.tonywww.sdbf_dlc3_tetra.rift.RiftConfig;
import com.tonywww.sdbf_dlc3_tetra.rift.RiftPearl;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;
import net.minecraftforge.registries.ForgeRegistries;

import javax.annotation.Nullable;
import java.util.List;

/**
 * 能量供应 I–IV（裂隙挑战文档第 2 节）：主手拿能量供应、副手拿裂隙珍珠右键，给当前核心加 1 次（不超过上限），
 * 另从背包扣裂隙残片。能量供应 N 能给 N 阶及以上的核心充能。
 */
public class EnergySupplyItem extends Item {
    private static final ResourceLocation SHARD = new ResourceLocation("sdbf_dlc3_tetra", "rift_shard");
    private final int tier;

    public EnergySupplyItem(int tier, Properties properties) {
        super(properties);
        this.tier = tier;
    }

    @Override
    public InteractionResultHolder<ItemStack> use(Level level, Player player, InteractionHand hand) {
        ItemStack supply = player.getItemInHand(hand);
        if (hand != InteractionHand.MAIN_HAND) return InteractionResultHolder.pass(supply);
        ItemStack pearl = player.getOffhandItem();
        RiftPearl.Info info = RiftPearl.read(pearl);
        if (info == null) return fail(level, player, supply, "no_pearl");
        if (info.tier() < tier) return fail(level, player, supply, "tier_low");
        int charges = RiftPearl.charges(pearl, info.tier(), info.cap());
        if (charges >= info.cap()) return fail(level, player, supply, "full");
        int shards = RiftConfig.get().chargeShards;
        Item shard = ForgeRegistries.ITEMS.getValue(SHARD);
        int have = 0;
        for (ItemStack st : player.getInventory().items) if (st.is(shard)) have += st.getCount();
        if (have < shards) return fail(level, player, supply, "no_shard");
        if (level.isClientSide) return InteractionResultHolder.success(supply);
        RiftPearl.register(pearl, info.tier(), info.cap());
        RiftPearl.setCharges(pearl, info.tier(), Math.min(info.cap(), charges + 1));
        int left = shards;
        for (ItemStack st : player.getInventory().items) {
            if (left <= 0) break;
            if (!st.is(shard)) continue;
            int take = Math.min(left, st.getCount());
            st.shrink(take);
            left -= take;
        }
        supply.shrink(1);
        player.displayClientMessage(Component.translatable("item.sdbf_dlc3_tetra.energy_supply.done", roman(info.tier()),
                Math.min(info.cap(), charges + 1), info.cap()).withStyle(ChatFormatting.AQUA), true);
        return InteractionResultHolder.consume(supply);
    }

    private static InteractionResultHolder<ItemStack> fail(Level level, Player player, ItemStack supply, String key) {
        if (!level.isClientSide) {
            player.displayClientMessage(Component.translatable("item.sdbf_dlc3_tetra.energy_supply." + key).withStyle(ChatFormatting.RED), true);
        }
        return InteractionResultHolder.fail(supply);
    }

    private static String roman(int n) {
        return switch (n) {
            case 1 -> "I";
            case 2 -> "II";
            case 3 -> "III";
            case 4 -> "IV";
            default -> String.valueOf(n);
        };
    }

    @Override
    public void appendHoverText(ItemStack stack, @Nullable Level level, List<Component> lines, TooltipFlag flag) {
        lines.add(Component.translatable("item.sdbf_dlc3_tetra.energy_supply.desc", roman(tier)).withStyle(ChatFormatting.GRAY));
    }
}

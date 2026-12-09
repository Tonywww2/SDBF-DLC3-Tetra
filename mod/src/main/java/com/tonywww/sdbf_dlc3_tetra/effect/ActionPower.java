package com.tonywww.sdbf_dlc3_tetra.effect;

import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.item.ItemStack;
import net.tracen.umapyoi.api.UmapyoiAPI;
import net.tracen.umapyoi.utils.UmaSoulUtils;

/** 行动力（马娘魂，umapyoi）：读写装备中的马娘魂上的行动力，SenDims 的闪避与 SA 消耗同一份。 */
public final class ActionPower {
    /** 返还行动力上限的 percent（0–1），不超过上限；没有马娘魂时不做事。 */
    public static void addPercentOfMax(ServerPlayer player, double percent) {
        ItemStack soul = UmapyoiAPI.getUmaSoul(player);
        if (soul == null || soul.isEmpty() || percent <= 0) return;
        int max = UmaSoulUtils.getMaxActionPoint(soul);
        int now = UmaSoulUtils.getActionPoint(soul);
        int add = (int) Math.round(max * percent);
        if (add > 0) UmaSoulUtils.setActionPoint(soul, Math.min(max, now + add));
    }

    private ActionPower() {
    }
}

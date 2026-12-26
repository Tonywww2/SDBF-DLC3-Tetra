package com.tonywww.sdbf_dlc3_tetra.engine;

import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import com.tonywww.slashblade_sendims.api.ComboHitContext;
import mods.flammpfeil.slashblade.entity.IShootable;
import mods.flammpfeil.slashblade.event.SlashBladeEvent;
import mods.flammpfeil.slashblade.item.ItemSlashBlade;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.Entity;

/**
 * SA 蓄力记录（贯虹蓄力体系）。每次 SA 释放时记下蓄力 c：
 * 原生达到释放门槛（刀状态的 getFullChargeTicks）时 p = 0.5，继续蓄 12 刻线性升到 1；
 * c = min(1, max(p, 稳蓄保底) + 回蓄储量)。回蓄与稳蓄保底由下一次 SA 用掉。
 * 贯虹（kind = sa_followup）：同一次 SA 首次有效命中后，8 刻内的后续命中伤害 + 数值 × c²。
 */
public final class ChargeTracker {
    /** 原生达到释放门槛后，再蓄这么多 tick 为满蓄。 */
    static final int EXTRA_CHARGE_TICKS = 12;
    /** 一次 SA 的命中最晚算到释放后这么多 tick（迟到的投射物）。 */
    static final int SA_WINDOW_TICKS = 100;
    private static final int FOLLOWUP_TICKS = 8;

    public static void onSlashArt(ServerPlayer player, SlashBladeEvent.PerformSlashArtEvent event, Loadout loadout,
                                  PlayerState state) {
        long now = Scheduler.now();
        int full = event.getSlashBladeState().getFullChargeTicks(player);
        double p = 0.5 + 0.5 * Math.max(0, Math.min(1, (event.getElapsed() - full) / (double) EXTRA_CHARGE_TICKS));
        double floor = state.chargeFloorUntil > now ? state.chargeFloor : 0;
        double storage = state.chargeStorageUntil > now ? state.chargeStorage : 0;
        state.chargeFloor = 0;
        state.chargeFloorUntil = 0;
        state.chargeStorage = 0;
        state.chargeStorageUntil = 0;
        state.saCharge = Math.min(1, Math.max(p, floor) + storage);
        state.saId++;
        state.saTick = now;
        state.saCombo = event.getComboState();
        state.saFirstHitTick = PlayerState.NEVER;
        state.saProjectiles.clear();
        // 回蓄：把本次 p 的一部分留给下一次 SA（回蓄加出来的部分不再转存）
        if (loadout.chargeStorage != null) {
            JsonObject cs = loadout.chargeStorage.params().getAsJsonObject("charge_storage");
            double ratio = cs.has("ratio") ? cs.get("ratio").getAsDouble() : 0.16;
            double max = cs.has("max") ? cs.get("max").getAsDouble() : 0.28;
            double seconds = cs.has("duration") ? cs.get("duration").getAsDouble() : 8;
            state.chargeStorage = Math.min(max, p * ratio);
            state.chargeStorageUntil = now + Math.round(seconds * 20);
            if (state.chargeStorage > 0) state.notices.add(loadout.chargeStorage.def.name(), now);
        }
        EffectInstance followup = loadout.firstOfKind("sa_followup");
        state.saFollowupActive = followup != null && state.ready(followup.id(), now);
        if (state.saFollowupActive) state.startCooldown(followup.id(), now, followup.def.cooldownSeconds());
    }

    /** 只记录在本次 SA 招式中生成的拔刀剑投射物。 */
    public static void recordProjectile(Entity entity) {
        if (!(entity instanceof IShootable shot) || !(shot.getShooter() instanceof ServerPlayer player)) return;
        PlayerState state = PlayerState.get(player);
        if (!state.saFollowupActive || Scheduler.now() - state.saTick > SA_WINDOW_TICKS) return;
        if (sameCombo(currentCombo(player), state.saCombo)) state.saProjectiles.add(entity.getUUID());
    }

    /** 首次有效命中开启窗口。同刻发生的后续命中也可以获得加成。 */
    public static double followupBonus(ServerPlayer player, DamageSource source, Loadout loadout, PlayerState state, long now) {
        boolean first = state.saFirstHitTick == PlayerState.NEVER;
        long elapsed = now - (first ? state.saTick : state.saFirstHitTick);
        if (elapsed > (first ? SA_WINDOW_TICKS : FOLLOWUP_TICKS)) return 0;
        if (!state.saFollowupActive || !belongsToSa(player, source, state)) return 0;
        if (first) {
            state.saFirstHitTick = now;
            return 0;
        }
        EffectInstance followup = loadout.firstOfKind("sa_followup");
        if (followup == null) return 0;
        double bonus = followup.value * state.saCharge * state.saCharge;
        if (bonus > 0) state.notices.add(followup.def.name(), now);
        return bonus;
    }

    private static boolean belongsToSa(ServerPlayer player, DamageSource source, PlayerState state) {
        Entity direct = source.getDirectEntity();
        if (direct != null && direct != player) {
            return state.saProjectiles.contains(direct.getUUID());
        }
        ResourceLocation combo = ComboHitContext.current(player);
        return sameCombo(combo != null ? combo : currentCombo(player), state.saCombo);
    }

    private static ResourceLocation currentCombo(ServerPlayer player) {
        var blade = player.getMainHandItem().getCapability(ItemSlashBlade.BLADESTATE).orElse(null);
        return blade == null ? null : blade.getComboSeq();
    }

    private static boolean sameCombo(ResourceLocation combo, ResourceLocation saCombo) {
        if (combo == null || saCombo == null || !combo.getNamespace().equals(saCombo.getNamespace())) return false;
        String a = combo.getPath(), b = saCombo.getPath();
        if (a.equals(b)) return true;
        int length = EntryResolver.baseLength(a);
        return length == EntryResolver.baseLength(b) && a.regionMatches(0, b, 0, length);
    }

    private ChargeTracker() {
    }
}

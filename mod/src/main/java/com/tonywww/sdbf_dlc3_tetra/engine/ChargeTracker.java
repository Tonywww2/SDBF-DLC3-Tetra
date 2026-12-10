package com.tonywww.sdbf_dlc3_tetra.engine;

import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import com.tonywww.slashblade_sendims.api.ComboHitContext;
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
 * 贯虹（kind = sa_followup）：同一次 SA 首个命中之后的命中伤害 + 数值 × c²；SA 的命中按招式认
 * （斩击实体的命中取斩击生成时记下的招式，见 SenDims {@link ComboHitContext}，其余取刀当前的招式），
 * 这次 SA 之后生成的投射物与幻影武器也算。
 */
public final class ChargeTracker {
    /** 原生达到释放门槛后，再蓄这么多 tick 为满蓄。 */
    static final int EXTRA_CHARGE_TICKS = 12;
    /** 一次 SA 的命中最晚算到释放后这么多 tick（迟到的投射物）。 */
    static final int SA_WINDOW_TICKS = 100;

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
        state.saFirstHitDone = false;
        // 回蓄：把本次 p 的一部分留给下一次 SA（回蓄加出来的部分不再转存）
        for (EffectInstance inst : loadout.byId.values()) {
            JsonObject p2 = inst.params();
            if (!p2.has("charge_storage")) continue;
            JsonObject cs = p2.getAsJsonObject("charge_storage");
            double ratio = cs.has("ratio") ? cs.get("ratio").getAsDouble() : 0.16;
            double max = cs.has("max") ? cs.get("max").getAsDouble() : 0.28;
            double seconds = cs.has("duration") ? cs.get("duration").getAsDouble() : 8;
            state.chargeStorage = Math.min(max, p * ratio);
            state.chargeStorageUntil = now + Math.round(seconds * 20);
            break;
        }
        EffectInstance followup = followup(loadout);
        state.saFollowupActive = followup != null && state.ready(followup.id(), now);
        if (state.saFollowupActive) state.startCooldown(followup.id(), now, followup.def.cooldownSeconds());
    }

    /** 这一击（直击或投射物）属于当前这次 SA 时，首个命中之后返回贯虹加成，否则 0。 */
    public static double followupBonus(ServerPlayer player, DamageSource source, Loadout loadout, PlayerState state, long now) {
        if (!state.saFollowupActive || now - state.saTick > SA_WINDOW_TICKS || !belongsToSa(player, source, state, now)) return 0;
        if (!state.saFirstHitDone) {
            state.saFirstHitDone = true;
            return 0;
        }
        EffectInstance followup = followup(loadout);
        return followup == null ? 0 : followup.value * state.saCharge * state.saCharge;
    }

    private static boolean belongsToSa(ServerPlayer player, DamageSource source, PlayerState state, long now) {
        Entity direct = source.getDirectEntity();
        if (direct != null && direct != player) {
            // 投射物与幻影武器：在这次 SA 释放之后生成的
            return direct.tickCount <= now - state.saTick + 1;
        }
        if (state.saCombo == null) return false;
        // SA 收尾的斩击在玩家开始下一招后才命中时，刀当前的招式已是下一招，按斩击记下的招式认
        ResourceLocation combo = ComboHitContext.current(player);
        if (combo == null) {
            var blade = player.getMainHandItem().getCapability(ItemSlashBlade.BLADESTATE).resolve();
            if (blade.isEmpty()) return false;
            combo = blade.get().getComboSeq();
        }
        return combo != null && base(combo).equals(base(state.saCombo));
    }

    private static String base(ResourceLocation combo) {
        return combo.toString().replaceAll("_end\\d*$", "");
    }

    private static EffectInstance followup(Loadout loadout) {
        for (EffectInstance inst : loadout.passives) {
            if ("sa_followup".equals(inst.def.kind())) return inst;
        }
        return null;
    }

    private ChargeTracker() {
    }
}

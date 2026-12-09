package com.tonywww.sdbf_dlc3_tetra.effect;

import com.tonywww.sdbf_dlc3_tetra.engine.Loadout;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.LivingEntity;

/**
 * 一次触发的上下文：玩家、目标（可能为空）、入口、配装、状态与当前 tick；
 * source 是触发它的伤害（E17 受击时为玩家受到的伤害，其余多为空）。
 */
public record EffectContext(ServerPlayer player, LivingEntity target, String entry, Loadout loadout, PlayerState state,
                            long now, DamageSource source) {
    public EffectContext(ServerPlayer player, LivingEntity target, String entry, Loadout loadout, PlayerState state, long now) {
        this(player, target, entry, loadout, state, now, null);
    }

    public EffectContext withTarget(LivingEntity newTarget) {
        return new EffectContext(player, newTarget, entry, loadout, state, now, source);
    }
}

package com.tonywww.sdbf_dlc3_tetra.damage;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import net.minecraft.core.Holder;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.Registries;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.damagesource.DamageType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.phys.Vec3;

import java.util.EnumSet;
import java.util.Optional;
import java.util.Set;

/**
 * 造成 DLC 派生伤害。派生伤害直接调用实体受伤，期间设标记：事件入口据此跳过，
 * 派生伤害不会再触发任何入口（圣属性与 Elder Bosses 共用伤害类型，不能只按类型判断）。
 * 派生伤害不击退：受伤前后保持目标的速度。
 */
public final class DerivedDamage {
    private static int depth;
    private static DamageKind currentKind;
    private static final Set<DamageKind> MISSING = EnumSet.noneOf(DamageKind.class);

    public static boolean active() {
        return depth > 0;
    }

    /** 正在结算的派生伤害类型；不在派生伤害中时为 null。 */
    public static DamageKind currentKind() {
        return currentKind;
    }

    public static boolean deal(ServerPlayer source, LivingEntity target, DamageKind kind, float amount) {
        if (amount <= 0 || !target.isAlive()) return false;
        Registry<DamageType> registry = target.level().registryAccess().registryOrThrow(Registries.DAMAGE_TYPE);
        Optional<Holder.Reference<DamageType>> type = registry.getHolder(kind.key());
        if (type.isEmpty()) {
            if (MISSING.add(kind)) SdbfDlc3Tetra.LOGGER.error("DLC3：伤害类型 {} 未注册", kind.key().location());
            return false;
        }
        DamageSource damage = new DamageSource(type.get(), source, source);
        Vec3 motion = target.getDeltaMovement();
        DamageKind previous = currentKind;
        depth++;
        currentKind = kind;
        try {
            return target.hurt(damage, amount);
        } finally {
            depth--;
            currentKind = previous;
            target.setDeltaMovement(motion);
        }
    }

    private DerivedDamage() {
    }
}

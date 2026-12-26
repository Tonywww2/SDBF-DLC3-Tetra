package com.tonywww.sdbf_dlc3_tetra.effect;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.damage.DamageKind;
import com.tonywww.sdbf_dlc3_tetra.damage.DerivedDamage;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.engine.EffectInstance;
import com.tonywww.sdbf_dlc3_tetra.engine.Scheduler;
import com.tonywww.sdbf_dlc3_tetra.engine.Settlement;
import com.tonywww.sdbf_dlc3_tetra.registry.DlcMobEffects;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import com.tonywww.sdbf_dlc3_tetra.state.TargetStates;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.level.entity.EntityTypeTest;
import net.minecraft.world.entity.LightningBolt;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.ai.attributes.AttributeInstance;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.monster.Enemy;
import net.minecraftforge.registries.ForgeRegistries;

import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

/**
 * 效果原语。效果数据里的 kind 选原语，params 给参数；体系专用逻辑用 {@link #register} 另行登记。
 *
 * <p>通用参数（任何原语生效后都会处理）：apply_mark {id, stacks, max, duration}、
 * gain_resource {id, amount, max, duration, clear: [death, dimension, blade], persistent, display}、ignite_seconds、
 * self_damage {percent, floor}（生效后扣自身最大生命的 percent，不低于 floor，已低于 floor 不扣）。
 * 资源持续时间加上配装的「资源 id.resource_duration」修正（秒），点燃时间加上「效果 id.ignite_seconds」修正。
 *
 * <p>只在别处结算、这里不做事的：attribute（属性词条）、defense（承伤减免）、merge_hit（并入命中）、active（主动技能）、
 * modifier（改参数，解析配装时汇总）、conditional_bonus（带条件的全伤害加成）、sa_followup（贯虹，见 ChargeTracker）。
 */
public final class EffectKinds {
    @FunctionalInterface
    public interface EffectKind {
        /** 返回 true 表示生效，开始冷却。 */
        boolean apply(EffectContext ctx, EffectInstance inst);
    }

    private static final Map<String, EffectKind> KINDS = new HashMap<>();
    private static final Set<String> PASSIVE = Set.of("attribute", "defense", "merge_hit", "active", "modifier",
            "conditional_bonus", "sa_followup", "mark_dot", "gain_on_eat", "periodic_heal", "water_affinity", "periodic_shield",
            "scavenge", "xp_repair", "looting_chance", "periodic_block", "night_vision", "heal_penalty", "piglin_neutral",
            "effect_shorten");
    private static final Set<String> WARNED = new HashSet<>();

    static {
        register("derived_damage", EffectKinds::derivedDamage);
        register("buff_window", EffectKinds::buffWindow);
        register("resource", (ctx, inst) -> true);
        register("mark", (ctx, inst) -> ctx.target() != null);
        register("shield", EffectKinds::shield);
        register("heal", EffectKinds::heal);
        register("self_damage", EffectKinds::selfDamage);
        register("vulnerable", EffectKinds::vulnerable);
        register("armor_shred", EffectKinds::armorShred);
        register("hone_progress", EffectKinds::honeProgress);
        register("next_hit", EffectKinds::nextHit);
        register("cleanse", (ctx, inst) -> cleanse(ctx.player()));
        register("guard", EffectKinds::guard);
        register("attribute_window", EffectKinds::attributeWindow);
        register("retaliate_heal", EffectKinds::retaliateHeal);
    }

    static {
        // 主动技能键：祛魔衬（清除一个有害状态）、石像之心（石化）
        com.tonywww.sdbf_dlc3_tetra.engine.ActiveSkills.register("cleanse", new com.tonywww.sdbf_dlc3_tetra.engine.ActiveSkills.Handler() {
            @Override
            public boolean available(EffectContext ctx, EffectInstance inst) {
                return ctx.player().getActiveEffects().stream()
                        .anyMatch(e -> e.getEffect().getCategory() == net.minecraft.world.effect.MobEffectCategory.HARMFUL);
            }

            @Override
            public void activate(EffectContext ctx, EffectInstance inst) {
                cleanse(ctx.player());
            }
        });
        com.tonywww.sdbf_dlc3_tetra.engine.ActiveSkills.register("petrify", new com.tonywww.sdbf_dlc3_tetra.engine.ActiveSkills.Handler() {
            @Override
            public boolean available(EffectContext ctx, EffectInstance inst) {
                return ctx.state().petrifyUntil <= ctx.now();
            }

            @Override
            public void activate(EffectContext ctx, EffectInstance inst) {
                int ticks = seconds(inst.params(), "window", 4);
                ctx.state().petrifyValue = inst.value;
                ctx.state().petrifyUntil = ctx.now() + ticks;
                // 移速 −25%：用移速降低（每级 1%）
                ctx.player().addEffect(new MobEffectInstance(com.tonywww.sdbf_dlc3_tetra.registry.DlcMobEffects.SLOWDOWN.get(),
                        ticks, integer(inst.params(), "slow_percent", 25) - 1, false, true, true));
            }
        });
    }

    static {
        // 主动技能键的处理器（时之沙）
        com.tonywww.sdbf_dlc3_tetra.engine.ActiveSkills.register("sands_of_time", new com.tonywww.sdbf_dlc3_tetra.engine.ActiveSkills.Handler() {
            @Override
            public boolean available(EffectContext ctx, EffectInstance inst) {
                return ctx.state().recordUntil <= ctx.now();
            }

            @Override
            public void activate(EffectContext ctx, EffectInstance inst) {
                sandsOfTime(ctx, inst);
            }
        });
    }

    /** 确保本类已加载（静态块登记了主动技能处理器）。 */
    public static void ensureLoaded() {
    }

    public static void register(String id, EffectKind kind) {
        KINDS.put(id, kind);
    }

    public static boolean isPassive(String kind) {
        return PASSIVE.contains(kind);
    }

    /** 执行一条效果，含通用参数。 */
    public static boolean run(EffectContext ctx, EffectInstance inst) {
        EffectKind kind = KINDS.get(inst.def.kind());
        if (kind == null) {
            if (WARNED.add(inst.def.kind())) SdbfDlc3Tetra.LOGGER.error("DLC3：未知的效果原语 {}（{}）", inst.def.kind(), inst.id());
            return false;
        }
        if (!kind.apply(ctx, inst)) return false;
        sideEffects(ctx, inst);
        return true;
    }

    // ------------------------------------------------------------------ 原语

    /**
     * 派生伤害。params：damage_type（DamageKind，默认 fire）、settle（elem/magic/phys/true，默认按伤害类型）、
     * aoe_radius、aoe_max、aoe_ratio（副目标各取主目标的比例，合计不超过平衡模型的副目标上限）、
     * ticks 与 interval（分跳，数值平分到各跳）、
     * consume_resource 与 resource_max（消耗玩家资源，按「已有层数 ÷ 上限」缩放；require_resource 默认 true）、
     * consume_mark 与 mark_max（消耗本玩家在目标身上的标记，同样缩放；配装有「标记 id.keep_on_consume」修正时
     * 标记保留到期、只记为已兑现）、aoe_front（副目标只取玩家前方的）、scale_by_charge（乘这次 SA 的 c²）、
     * visual（lightning：在目标处落一道只有视觉的闪电）。
     */
    private static boolean derivedDamage(EffectContext ctx, EffectInstance inst) {
        LivingEntity target = ctx.target();
        if (target == null || !target.isAlive()) return false;
        JsonObject p = effectiveParams(ctx, inst);
        DamageKind kind = DamageKind.byId(str(p, "damage_type", "fire"));
        String settle = str(p, "settle", switch (kind) {
            case MAGIC -> "magic";
            case PHYSICAL -> "phys";
            case TRUE -> "true";
            default -> "elem";
        });
        double multiplier = effectiveValue(ctx, inst);
        if (p.has("consume_resource")) {
            int max = integer(p, "resource_max", 1);
            String resource = p.get("consume_resource").getAsString();
            String shown = displayOf(ctx, resource);
            int used = ctx.state().consumeResource(resource, 0, ctx.now());
            if (used <= 0 && bool(p, "require_resource", true)) return false;
            refreshResourceDisplay(ctx, resource, shown);
            multiplier *= Math.min(1.0, used / (double) max);
        }
        if (p.has("consume_mark")) {
            int max = integer(p, "mark_max", 1);
            String markId = p.get("consume_mark").getAsString();
            boolean keep = ctx.loadout().modifier(markId, "keep_on_consume") > 0;
            TargetStates.Target marks = TargetStates.peek(target);
            int stacks = marks == null ? 0 : marks.consume(markId, ctx.player().getUUID(), ctx.now(), keep);
            if (stacks <= 0 && bool(p, "require_mark", true)) return false;
            multiplier *= Math.min(1.0, stacks / (double) max);
        }
        if (p.has("scale_by_mark")) {
            // 按目标身上本玩家的标记层数缩放，不消耗（狂击）
            JsonObject m = p.getAsJsonObject("scale_by_mark");
            TargetStates.Target t = TargetStates.peek(target);
            int stacks = t == null ? 0 : t.stacks(m.get("id").getAsString(), ctx.player().getUUID(), ctx.now());
            if (stacks <= 0) return false;
            multiplier *= Math.min(1.0, stacks / num(m, "max", 1));
        }
        if (bool(p, "scale_by_charge", false)) {
            multiplier *= ctx.state().saCharge * ctx.state().saCharge;
        }
        int ticks = Math.max(1, integer(p, "ticks", 1));
        int interval = Math.max(1, integer(p, "interval", 20));
        float amount = Settlement.derived(ctx.player(), target, inst, multiplier / ticks, settle);
        if ("lightning".equals(str(p, "visual", ""))) visualLightning(target);
        List<LivingEntity> secondary = List.of();
        double radius = num(p, "aoe_radius", 0);
        double ratio = 0;
        List<LivingEntity> lineTargets = List.of();
        double lineFalloff = 0;
        if (p.has("line")) {
            // 剑气：沿视线的直线，主目标之后再取最近的敌人，后面的按 falloff 计
            JsonObject l = p.getAsJsonObject("line");
            lineTargets = lineEnemies(ctx.player(), target, num(l, "length", 8), integer(l, "max", 2) - 1);
            lineFalloff = num(l, "falloff", 0.5);
            sweepParticles(ctx.player(), num(l, "length", 8));
        }
        // 副刃（多重）与平行刃（裂隙刃）：前方主目标以外的敌人各取 side_ratio，同一敌人只结算一次
        int sideBlades = integer(p, "side_blades", 0) + integer(p, "parallel_blades", 0);
        List<LivingEntity> sideTargets = List.of();
        if (sideBlades > 0) {
            sideTargets = nearbyEnemies(ctx.player(), target, num(p, "side_radius", 5), sideBlades, true, lineTargets);
        }
        if (radius > 0) {
            secondary = nearbyEnemies(ctx.player(), target, radius, integer(p, "aoe_max", 2), bool(p, "aoe_front", false));
            if (!secondary.isEmpty()) {
                double cap = Dlc3Data.get().balance.secondaryCap();
                ratio = Math.min(num(p, "aoe_ratio", 0.3), cap / secondary.size());
            }
        }
        ServerPlayer player = ctx.player();
        List<LivingEntity> others = secondary;
        List<LivingEntity> line = lineTargets;
        List<LivingEntity> sides = sideTargets;
        float secondaryAmount = (float) (amount * ratio);
        float lineAmount = (float) (amount * lineFalloff);
        float sideAmount = (float) (amount * num(p, "side_ratio", 0.3));
        boolean madness = bool(p, "madness", false);
        // split {damage_type, ratio}：一部分换成另一种伤害类型（掠空核心：风、冰各半）
        DamageKind splitKind = p.has("split") ? DamageKind.byId(str(p.getAsJsonObject("split"), "damage_type", "cold")) : null;
        double splitRatio = p.has("split") ? num(p.getAsJsonObject("split"), "ratio", 0.5) : 0;
        String visualFx = str(p, "visual", "");
        double retarget = num(p, "retarget", 0);
        boolean ignoreIframes = bool(p, "ignore_iframes", false);
        Runnable hit = () -> {
            if (!player.isAlive()) return;
            if ("sword".equals(visualFx)) swordVisual(target);
            if ("vex".equals(visualFx)) vexVisual(player, target);
            // 骑士证印：剑气不受受击无敌时间限制（首领除外）
            if (ignoreIframes && !Conditions.isBoss(target)) target.invulnerableTime = 0;
            if (!target.isAlive() && retarget > 0) {
                // 目标在延迟期间死亡：改打附近最近的一个敌人（晶柱）
                List<LivingEntity> near = nearbyEnemies(player, target, retarget, 1);
                if (!near.isEmpty()) DerivedDamage.deal(player, near.get(0), kind, amount);
                return;
            }
            if (splitKind != null && target.isAlive()) {
                DerivedDamage.deal(player, target, kind, (float) (amount * (1 - splitRatio)));
                if (target.isAlive()) DerivedDamage.deal(player, target, splitKind, (float) (amount * splitRatio));
            } else if (target.isAlive() && DerivedDamage.deal(player, target, kind, amount) && madness) {
                // 癫火爆发：给目标叠等于伤害的 SenDims 发狂值
                com.tonywww.slashblade_sendims.se.FrenziedFlame.addMadness(target, player, Math.round(amount));
            }
            for (LivingEntity e : line) {
                if (e.isAlive()) DerivedDamage.deal(player, e, kind, lineAmount);
            }
            for (LivingEntity e : sides) {
                if (e.isAlive()) DerivedDamage.deal(player, e, kind, sideAmount);
            }
            for (LivingEntity e : others) {
                if (e.isAlive()) DerivedDamage.deal(player, e, kind, secondaryAmount);
            }
        };
        // delay：第一跳推迟这么多刻（晶柱 1 秒后碎裂）
        int delay = integer(p, "delay", 0);
        if ("crystal".equals(visualFx)) crystalVisual(target, delay);
        if (delay > 0) Scheduler.schedule(delay, hit);
        else hit.run();
        for (int i = 1; i < ticks; i++) {
            Scheduler.schedule(delay + i * interval, hit);
        }
        return true;
    }

    /**
     * 增益窗口：全伤害 + value，params.duration 秒；同一效果的窗口不叠加。
     * consume_resource：开启时消耗该资源的全部层数（没有时不开启）。
     * drain {percent, interval, floor}：窗口期间每 interval 秒扣最大生命的 percent，生命降到 floor 时窗口结束。
     */
    private static boolean buffWindow(EffectContext ctx, EffectInstance inst) {
        JsonObject p = inst.params();
        if (p.has("consume_resource")) {
            String resource = p.get("consume_resource").getAsString();
            String shown = displayOf(ctx, resource);
            if (ctx.state().consumeResource(resource, 0, ctx.now()) <= 0) return false;
            refreshResourceDisplay(ctx, resource, shown);
        }
        int ticks = seconds(p, "duration", 3);
        // 平衡调整方案：窗口只在效果的连段族里全额生效，族外按 window_out 折算
        if (inst.tuning != null && !inst.tuning.windowFamily().isEmpty()) {
            ctx.state().addWindow(inst.id(), inst.value, ticks, ctx.now(), inst.tuning.windowFamily(),
                    inst.tuning.windowOut(inst.tier), false);
        } else {
            ctx.state().addWindow(inst.id(), inst.value, ticks, ctx.now());
        }
        display(ctx.player(), p, ticks, 0);
        if (p.has("drain")) drain(ctx, inst, p.getAsJsonObject("drain"), ctx.now() + ticks);
        return true;
    }

    private static void drain(EffectContext ctx, EffectInstance inst, JsonObject d, long until) {
        ServerPlayer player = ctx.player();
        PlayerState state = ctx.state();
        int interval = Math.max(1, seconds(d, "interval", 2));
        double percent = num(d, "percent", 0.02);
        double floor = num(d, "floor", 0.35);
        String window = inst.id();
        String displayId = str(inst.params(), "display", null);
        Runnable[] tick = new Runnable[1];
        tick[0] = () -> {
            if (!player.isAlive() || !state.hasWindow(window, until, Scheduler.now())) return;
            float max = player.getMaxHealth();
            float floorHealth = (float) (max * floor);
            if (player.getHealth() > floorHealth) {
                player.setHealth(Math.max(floorHealth, player.getHealth() - (float) (max * percent)));
            }
            if (player.getHealth() <= floorHealth) {
                // 生命降到下限：窗口结束，不再结算剩余扣除
                state.removeWindow(window);
                removeDisplay(player, displayId);
                return;
            }
            Scheduler.schedule(interval, tick[0]);
        };
        Scheduler.schedule(interval, tick[0]);
    }

    /** 护盾：最大生命 × value，params.duration 秒。 */
    private static boolean shield(EffectContext ctx, EffectInstance inst) {
        ServerPlayer player = ctx.player();
        int ticks = seconds(inst.params(), "duration", 5);
        ctx.state().grantShield(player, (float) (player.getMaxHealth() * inst.value), ticks, ctx.now());
        display(player, inst.params(), ticks, 0);
        return true;
    }

    /** 回复：最大生命 × value；params.ticks 与 interval 时分几次给（生存者卷轴：4 秒内）。 */
    private static boolean heal(EffectContext ctx, EffectInstance inst) {
        ServerPlayer player = ctx.player();
        if (player.getHealth() >= player.getMaxHealth()) return false;
        int ticks = integer(inst.params(), "ticks", 1);
        float each = (float) (player.getMaxHealth() * inst.value / ticks);
        player.heal(each);
        int interval = Math.max(1, integer(inst.params(), "interval", 20));
        for (int i = 1; i < ticks; i++) {
            Scheduler.schedule(i * interval, () -> {
                if (player.isAlive()) player.heal(each);
            });
        }
        return true;
    }

    /** 自伤：直接扣最大生命 × value，不走伤害结算；params.floor 为保底线（最大生命比例），低于保底线不扣。 */
    private static boolean selfDamage(EffectContext ctx, EffectInstance inst) {
        ServerPlayer player = ctx.player();
        float max = player.getMaxHealth();
        float floor = (float) (max * num(inst.params(), "floor", 0.3));
        if (player.getHealth() <= floor) return true;
        player.setHealth(Math.max(floor, player.getHealth() - (float) (max * inst.value)));
        return true;
    }

    /** 易伤：目标受到的全部伤害 + value，params.duration 秒。 */
    private static boolean vulnerable(EffectContext ctx, EffectInstance inst) {
        if (ctx.target() == null) return false;
        TargetStates.get(ctx.target()).applyVulnerable(inst.value, seconds(inst.params(), "duration", 4), ctx.now());
        return true;
    }

    private static final UUID SHRED_UUID = UUID.fromString("5d1c0b0e-3a5e-4f1e-9b7a-1d3c0ffee003");

    /** 护甲削减：目标护甲 −value（临时属性修饰），params.duration 秒后移除。 */
    /**
     * 护甲削减：目标护甲 −value（临时属性修饰），params.duration 秒后移除。params.interval：同一目标多少秒才能刷新一次；
     * params.cap：削减上限（默认 0.5），超出部分按 overflow_ratio 折成本玩家对该目标的直击增伤。
     */
    private static boolean armorShred(EffectContext ctx, EffectInstance inst) {
        LivingEntity target = ctx.target();
        if (target == null) return false;
        JsonObject p = inst.params();
        int ticks = seconds(p, "duration", 4);
        TargetStates.Target state = TargetStates.get(target);
        int interval = seconds(p, "interval", 0);
        if (interval > 0 && !state.tryControl("armor_shred:" + ctx.player().getUUID(), interval, ctx.now())) return false;
        double cap = num(p, "cap", 0.5);
        double shred = Math.min(cap, inst.value);
        if (inst.value > cap) {
            state.setShredOverflow(ctx.player().getUUID(), (inst.value - cap) * num(p, "overflow_ratio", 0.2), ticks, ctx.now());
        }
        state.applyArmorShred(shred, ticks, ctx.now());
        AttributeInstance armor = target.getAttribute(Attributes.ARMOR);
        if (armor != null) {
            armor.removeModifier(SHRED_UUID);
            armor.addTransientModifier(new AttributeModifier(SHRED_UUID, "DLC3 armor shred", -state.armorShred(ctx.now()),
                    AttributeModifier.Operation.MULTIPLY_TOTAL));
            long until = state.armorShredUntil;
            Scheduler.schedule(ticks, () -> {
                TargetStates.Target current = TargetStates.peek(target);
                if (current == null || current.armorShredUntil <= until) armor.removeModifier(SHRED_UUID);
            });
        }
        return true;
    }

    /** 晶柱的表现：目标处立起一根粒子柱，delay 刻后碎裂。 */
    static void crystalVisual(LivingEntity target, int delay) {
        if (!(target.level() instanceof net.minecraft.server.level.ServerLevel level)) return;
        double x = target.getX(), y = target.getY(), z = target.getZ();
        for (double dy = 0; dy < 2.5; dy += 0.25) {
            level.sendParticles(net.minecraft.core.particles.ParticleTypes.END_ROD, x, y + dy, z, 1, 0.05, 0, 0.05, 0);
        }
        Scheduler.schedule(Math.max(1, delay), () -> level.sendParticles(net.minecraft.core.particles.ParticleTypes.CRIT,
                x, y + 1.2, z, 24, 0.4, 0.8, 0.4, 0.3));
    }

    /** 恼鬼纹样的表现：从玩家飞向目标的一串灵魂粒子。 */
    static void vexVisual(ServerPlayer player, LivingEntity target) {
        if (!(target.level() instanceof net.minecraft.server.level.ServerLevel level)) return;
        net.minecraft.world.phys.Vec3 a = player.getEyePosition(), b = target.getBoundingBox().getCenter();
        for (int i = 0; i <= 8; i++) {
            net.minecraft.world.phys.Vec3 at = a.lerp(b, i / 8.0);
            level.sendParticles(net.minecraft.core.particles.ParticleTypes.SOUL, at.x, at.y, at.z, 1, 0.05, 0.05, 0.05, 0);
        }
    }

    /** 援击的表现：目标处一阵剑影（横扫与暴击粒子），不生成实体。 */
    static void swordVisual(LivingEntity target) {
        if (!(target.level() instanceof net.minecraft.server.level.ServerLevel level)) return;
        double y = target.getY() + target.getBbHeight() * 0.6;
        level.sendParticles(net.minecraft.core.particles.ParticleTypes.SWEEP_ATTACK, target.getX(), y, target.getZ(), 2, 0.4, 0.2, 0.4, 0);
        level.sendParticles(net.minecraft.core.particles.ParticleTypes.ENCHANTED_HIT, target.getX(), y, target.getZ(), 12, 0.4, 0.4, 0.4, 0.2);
    }

    /**
     * 下一击加成（推进器）：入口生效时记下，params.window 秒内的下一次有效近战直击 ×(1 + value)，付 cost（defer），用后即失；
     * params.lift：玩家在空中时给一次向上速度。
     */
    private static boolean nextHit(EffectContext ctx, EffectInstance inst) {
        JsonObject p = inst.params();
        ctx.state().nextHits.removeIf(n -> n.inst().id().equals(inst.id()));
        ctx.state().nextHits.add(new PlayerState.NextHit(inst, ctx.now() + seconds(p, "window", 1.5)));
        ServerPlayer player = ctx.player();
        if (p.has("lift") && !player.onGround()) {
            var v = player.getDeltaMovement();
            player.setDeltaMovement(v.x, Math.max(v.y, 0) + num(p, "lift", 0.5), v.z);
            player.hurtMarked = true;
        }
        return true;
    }

    /** 一次性减伤：params.window 秒内只减下一次敌对直接伤害 × value（守护核心、护持、护心、砺护，各自独立）。 */
    private static boolean guard(EffectContext ctx, EffectInstance inst) {
        ctx.state().guards.put(inst.id(), new double[]{inst.value, ctx.now() + seconds(inst.params(), "window", 2.5)});
        return true;
    }

    /** 时之沙（主动技能键）：记录 params.window 秒内受到的敌对伤害，结束时回复一半，最多最大生命 × value；期间死亡作废。 */
    static void sandsOfTime(EffectContext ctx, EffectInstance inst) {
        PlayerState s = ctx.state();
        ServerPlayer player = ctx.player();
        int ticks = seconds(inst.params(), "window", 4);
        s.recordSum = 0;
        s.recordUntil = ctx.now() + ticks;
        long until = s.recordUntil;
        Scheduler.schedule(ticks, () -> {
            if (s.recordUntil != until || !player.isAlive()) return;
            s.recordUntil = Long.MIN_VALUE;
            float heal = (float) Math.min(s.recordSum / 2, player.getMaxHealth() * inst.value);
            if (heal > 0) player.heal(heal);
        });
    }

    /** 清除玩家身上一种有害状态：等级最高的，同级取剩余时间最长的（2026-12-02 作者定）。没有可清的不生效。 */
    public static boolean cleanse(ServerPlayer player) {
        MobEffectInstance pick = null;
        for (MobEffectInstance e : player.getActiveEffects()) {
            if (e.getEffect().getCategory() != net.minecraft.world.effect.MobEffectCategory.HARMFUL) continue;
            if (pick == null || e.getAmplifier() > pick.getAmplifier()
                    || (e.getAmplifier() == pick.getAmplifier() && e.getDuration() > pick.getDuration())) {
                pick = e;
            }
        }
        if (pick == null) return false;
        player.removeEffect(pick.getEffect());
        return true;
    }

    private static final Map<String, UUID> WINDOW_UUIDS = new HashMap<>();

    /**
     * 临时属性（活化的最大生命）：params.attribute、operation、duration 秒。结束时移除；最大生命变化时当前生命按比例截断，不致死。
     */
    private static boolean attributeWindow(EffectContext ctx, EffectInstance inst) {
        JsonObject p = inst.params();
        ServerPlayer player = ctx.player();
        var attr = ForgeRegistries.ATTRIBUTES.getValue(Dlc3Data.get().location(p.get("attribute").getAsString()));
        AttributeInstance ai = attr == null ? null : player.getAttribute(attr);
        if (ai == null) return false;
        UUID uuid = WINDOW_UUIDS.computeIfAbsent(inst.id(), k -> UUID.nameUUIDFromBytes(("dlc3_window:" + k).getBytes()));
        AttributeModifier.Operation op = switch (str(p, "operation", "multiply_base")) {
            case "addition" -> AttributeModifier.Operation.ADDITION;
            case "multiply_total" -> AttributeModifier.Operation.MULTIPLY_TOTAL;
            default -> AttributeModifier.Operation.MULTIPLY_BASE;
        };
        ai.removeModifier(uuid);
        ai.addTransientModifier(new AttributeModifier(uuid, "DLC3 " + inst.id(), inst.value, op));
        int ticks = seconds(p, "duration", 12);
        long until = ctx.now() + ticks;
        PlayerState state = ctx.state();
        String effectId = inst.id();
        state.attributeWindows.put(effectId, until);
        Scheduler.schedule(ticks, () -> {
            Long current = state.attributeWindows.get(effectId);
            if (current == null || current != until) return;
            state.attributeWindows.remove(effectId);
            float oldMax = player.getMaxHealth();
            float health = player.getHealth();
            ai.removeModifier(uuid);
            float newMax = player.getMaxHealth();
            if (oldMax > 0 && newMax < oldMax && player.isAlive()) player.setHealth(Math.max(1, health * newMax / oldMax));
        });
        return true;
    }

    /** 蔚蓝回流：3 秒内命中最近一次敌对近战伤害的攻击者时，回复那次伤害 × value；回复后清掉记录。 */
    private static boolean retaliateHeal(EffectContext ctx, EffectInstance inst) {
        PlayerState s = ctx.state();
        if (ctx.target() == null || s.lastMeleeAttacker == null || !s.lastMeleeAttacker.equals(ctx.target().getUUID())) return false;
        if (ctx.now() - s.lastMeleeTick > seconds(inst.params(), "window", 3)) return false;
        ctx.player().heal((float) (s.lastMeleeAmount * inst.value));
        s.lastMeleeAttacker = null;
        return true;
    }

    /** 进食（kind = gain_on_eat）：按这次恢复的饥饿值 × value 加资源（营养），配装有「资源 id.eat_bonus」修正时再乘 (1 + 修正)。 */
    public static void onEat(ServerPlayer player, com.tonywww.sdbf_dlc3_tetra.engine.Loadout loadout, PlayerState state,
                             int nutrition, long now) {
        List<EffectInstance> effects = loadout.ofKind("gain_on_eat");
        if (effects.isEmpty()) return;
        java.util.Set<String> done = new java.util.HashSet<>();
        for (EffectInstance inst : effects) {
            JsonObject r = inst.params().getAsJsonObject("gain_resource");
            String id = r.get("id").getAsString();
            if (!done.add(id)) continue;
            int amount = (int) Math.round(nutrition * inst.value * (1 + loadout.modifier(id, "eat_bonus")));
            int max = integer(r, "max", 1) + (int) Math.round(loadout.modifier(id, "resource_max"));
            int before = state.resource(id, now);
            int after = state.addResource(id, amount, max, seconds(r, "duration", 0), now, clearFlags(r), bool(r, "persistent", false));
            if (after > before) state.notices.add(inst.def.name(), now);
        }
    }

    /**
     * 每秒一次的定时效果（EventRouter 的玩家 tick）：periodic_heal（每 interval 秒，资源不少于 min 时回复最大生命 × value 并付 cost）、
     * water_affinity（玩家在水中时续水下呼吸与夜视，不显示粒子）。
     */
    public static void periodic(ServerPlayer player, com.tonywww.sdbf_dlc3_tetra.engine.Loadout loadout, PlayerState state, long now) {
        for (EffectInstance inst : loadout.periodic) {
            String kind = inst.def.kind();
            if ("periodic_heal".equals(kind)) {
                JsonObject p = inst.params();
                Long next = state.periodicNext.get(inst.id());
                if (next != null && next > now) continue;
                state.periodicNext.put(inst.id(), now + seconds(p, "interval", 5));
                if (player.getHealth() >= player.getMaxHealth()) continue;
                if (p.has("min_resource")) {
                    JsonObject m = p.getAsJsonObject("min_resource");
                    if (state.resource(m.get("id").getAsString(), now) < integer(m, "min", 1)) continue;
                }
                // no_damage_seconds：这么多秒内没受过伤才回复（复苏叶）
                if (p.has("no_damage_seconds") && now - state.lastHurtTick < seconds(p, "no_damage_seconds", 5)) continue;
                if (!Costs.canPay(player, state, loadout, p, now)) continue;
                float previousHealth = player.getHealth();
                player.heal((float) (player.getMaxHealth() * inst.value));
                if (player.getHealth() > previousHealth) state.notices.add(inst.def.name(), now);
                Costs.pay(player, state, loadout, p, now);
            } else if ("periodic_shield".equals(kind)) {
                // 每 interval 秒一次吸收护盾（红石护心），持续到下一次
                JsonObject p = inst.params();
                Long next = state.periodicNext.get(inst.id());
                if (next != null && next > now) continue;
                int interval = seconds(p, "interval", 30);
                state.periodicNext.put(inst.id(), now + interval);
                state.grantShield(player, (float) (player.getMaxHealth() * inst.value), interval, now);
                if (inst.value > 0) state.notices.add(inst.def.name(), now);
            } else if ("night_vision".equals(kind)) {
                // 夜视（鬼婆证印；幽静纹样 2 件只在光照低于 light_below 时）
                JsonObject p = inst.params();
                if (p.has("light_below") && player.level().getMaxLocalRawBrightness(player.blockPosition()) >= integer(p, "light_below", 8)) continue;
                boolean fresh = !player.hasEffect(MobEffects.NIGHT_VISION);
                if (player.addEffect(new MobEffectInstance(MobEffects.NIGHT_VISION, 300, 0, true, false, true)) && fresh)
                    state.notices.add(inst.def.name(), now);
            } else if ("water_affinity".equals(kind) && player.isInWater()) {
                boolean fresh = !player.hasEffect(MobEffects.WATER_BREATHING);
                if (player.addEffect(new MobEffectInstance(MobEffects.WATER_BREATHING, 60, 0, true, false, true)) && fresh)
                    state.notices.add(inst.def.name(), now);
                player.addEffect(new MobEffectInstance(MobEffects.NIGHT_VISION, 300, 0, true, false, true));
            }
        }
    }

    /** 打磨进度：主手 Tetra 物品的打磨进度 + 上限 × value，不超过上限（直觉）。 */
    private static boolean honeProgress(EffectContext ctx, EffectInstance inst) {
        net.minecraft.world.item.ItemStack stack = ctx.player().getMainHandItem();
        if (!(stack.getItem() instanceof se.mickelus.tetra.items.modular.IModularItem item) || !item.canGainHoneProgress(stack)) return false;
        int limit = item.getHoningLimit(stack);
        int progress = item.getHoningProgress(stack);
        if (progress >= limit) return false;
        item.setHoningProgress(stack, Math.min(limit, progress + (int) Math.ceil(limit * inst.value)));
        return true;
    }

    /** 带标记时持续掉血（kind = mark_dot）：标记施加时开始，每 interval 一跳，标记消失就停；第一跳施加 first_effects。 */
    static void startMarkDots(EffectContext ctx, LivingEntity target, String markId) {
        for (EffectInstance inst : ctx.loadout().ofKind("mark_dot")) {
            if (!markId.equals(str(inst.params(), "mark", ""))) continue;
            TargetStates.Target state = TargetStates.get(target);
            var key = new TargetStates.Target.DotKey(inst.id(), ctx.player().getUUID());
            if (!state.dots.add(key)) continue;
            JsonObject p = inst.params();
            int interval = Math.max(1, seconds(p, "interval", 1));
            ServerPlayer player = ctx.player();
            java.util.UUID owner = player.getUUID();
            DamageKind kind = DamageKind.byId(str(p, "damage_type", "poison"));
            boolean[] first = {true};
            Runnable[] tick = new Runnable[1];
            tick[0] = () -> {
                long now = Scheduler.now();
                if (!player.isAlive() || !target.isAlive() || state.stacks(markId, owner, now) <= 0) {
                    state.dots.remove(key);
                    return;
                }
                DerivedDamage.deal(player, target, kind, Settlement.derived(player, target, inst, inst.value, str(p, "settle", "elem")));
                if (first[0]) PlayerState.get(player).notices.add(inst.def.name(), now);
                if (first[0] && p.has("first_effects")) {
                    applyEffects(target, p.getAsJsonArray("first_effects"), now);
                }
                first[0] = false;
                Scheduler.schedule(interval, tick[0]);
            };
            Scheduler.schedule(interval, tick[0]);
        }
    }

    /** 施加原版或模组的状态效果：[{effect, amplifier, seconds, interval}]，interval 为同一目标的施加间隔（秒）。首领照常按其免疫规则。 */
    static void applyEffects(LivingEntity target, com.google.gson.JsonArray list, long now) {
        for (JsonElement e : list) {
            JsonObject o = e.getAsJsonObject();
            MobEffect effect = ForgeRegistries.MOB_EFFECTS.getValue(Dlc3Data.get().location(o.get("effect").getAsString()));
            if (effect == null) continue;
            int interval = seconds(o, "interval", 0);
            if (interval > 0 && !TargetStates.get(target).tryControl("effect:" + o.get("effect").getAsString(), interval, now)) continue;
            target.addEffect(new MobEffectInstance(effect, seconds(o, "seconds", 3), integer(o, "amplifier", 0)));
        }
    }

    /** 目标身上有几种列出的状态效果。 */
    public static int countEffects(LivingEntity entity, com.google.gson.JsonArray effects) {
        int n = 0;
        for (JsonElement e : effects) {
            MobEffect effect = ForgeRegistries.MOB_EFFECTS.getValue(Dlc3Data.get().location(e.getAsString()));
            if (effect != null && entity.hasEffect(effect)) n++;
        }
        return n;
    }

    // ------------------------------------------------------------------ 通用参数

    private static void sideEffects(EffectContext ctx, EffectInstance inst) {
        JsonObject p = inst.params();
        if (p.has("apply_mark") && ctx.target() != null) {
            applyMark(ctx, ctx.target(), p.getAsJsonObject("apply_mark"));
        }
        if (p.has("gain_resource")) {
            JsonObject r = p.getAsJsonObject("gain_resource");
            int flags = clearFlags(r);
            String id = r.get("id").getAsString();
            int duration = seconds(r, "duration", 0);
            if (duration > 0) duration += (int) Math.round(ctx.loadout().modifier(id, "resource_duration") * 20);
            int max = integer(r, "max", 1) + (int) Math.round(ctx.loadout().modifier(id, "resource_max"));
            // interval（tick）：两次加层至少相隔这么久；间隔内的命中只刷新持续时间（动力：每 12 刻至多 1 格，命中即续 5 秒）
            int interval = integer(r, "interval", 0);
            Long last = ctx.state().lastResourceGain.get(id);
            int gain = integer(r, "amount", 1);
            if (interval > 0 && last != null && ctx.now() - last < interval) gain = 0;
            else ctx.state().lastResourceGain.put(id, ctx.now());
            int before = ctx.state().resource(id, ctx.now());
            int amount = ctx.state().addResource(id, gain, max, duration, ctx.now(), flags, bool(r, "persistent", false));
            if (amount > before && "resource".equals(inst.def.kind())) ctx.state().notices.add(inst.def.name(), ctx.now());
            PlayerState.Resource entry = ctx.state().resourceEntry(id);
            if (entry != null) entry.display = str(r, "display", null);
            display(ctx.player(), r, duration > 0 ? duration : 20 * 60, amount - 1);
        }
        if (p.has("ignite_seconds") && ctx.target() != null) {
            double ignite = p.get("ignite_seconds").getAsDouble() + ctx.loadout().modifier(inst.id(), "ignite_seconds");
            ctx.target().setSecondsOnFire((int) Math.round(ignite));
        }
        if (p.has("gain_action_power")) {
            JsonObject a = p.getAsJsonObject("gain_action_power");
            int every = seconds(a, "interval", 0);
            String key = "action_power:" + inst.id();
            if (every <= 0 || ctx.state().ready(key, ctx.now())) {
                ActionPower.addPercentOfMax(ctx.player(), num(a, "percent_max", 0));
                ctx.state().startCooldown(key, ctx.now(), every / 20.0);
            }
        }
        if (p.has("levitate") && ctx.target() != null) {
            JsonObject l = p.getAsJsonObject("levitate");
            levitate(ctx.target(), integer(l, "ticks", 12), seconds(l, "interval", 6), ctx.now());
        }
        if (p.has("knockback")) {
            // 推开玩家周围最近的若干个敌人
            JsonObject k = p.getAsJsonObject("knockback");
            for (LivingEntity e : nearbyEnemies(ctx.player(), ctx.player(), num(k, "radius", 3), integer(k, "max", 3), false)) {
                knockback(ctx.player(), e, num(k, "strength", 1.0), seconds(k, "interval", 0), ctx.now());
            }
        }
        if (p.has("knockback_target") && ctx.target() != null) {
            // 只击退主目标（放逐），首领不受控制
            knockback(ctx.player(), ctx.target(), num(p.getAsJsonObject("knockback_target"), "strength", 1.0), 0, ctx.now());
        }
        if (p.has("apply_effects") && ctx.target() != null) {
            applyEffects(ctx.target(), p.getAsJsonArray("apply_effects"), ctx.now());
        }
        if (p.has("slow") && ctx.target() != null) {
            // 移速降低（DLC 状态效果，每级 1%）：{percent, seconds}，首领不吃
            JsonObject sl = p.getAsJsonObject("slow");
            if (!Conditions.isBoss(ctx.target())) {
                ctx.target().addEffect(new MobEffectInstance(com.tonywww.sdbf_dlc3_tetra.registry.DlcMobEffects.SLOWDOWN.get(),
                        seconds(sl, "seconds", 1), Math.max(0, integer(sl, "percent", 10) - 1), false, true, true));
            }
        }
        if (p.has("spread_mark") && ctx.target() != null) {
            // 把标记传给目标周围的敌人（传染、蔓延）；传出的标记照常带持续掉血等，但不触发爆发
            JsonObject m = p.getAsJsonObject("spread_mark");
            for (LivingEntity e : nearbyEnemies(ctx.player(), ctx.target(), num(m, "radius", 4), integer(m, "count", 2))) {
                applyMark(ctx, e, m);
            }
        }
        if (p.has("spray_effects") && ctx.target() != null) {
            // 撒毒：主目标和周围 radius 格内的敌人共 count 个，施加状态效果
            JsonObject s = p.getAsJsonObject("spray_effects");
            com.google.gson.JsonArray list = s.getAsJsonArray("effects");
            applyEffects(ctx.target(), list, ctx.now());
            for (LivingEntity e : nearbyEnemies(ctx.player(), ctx.target(), num(s, "radius", 3), integer(s, "count", 3) - 1)) {
                applyEffects(e, list, ctx.now());
            }
        }
        if (p.has("charge_floor")) {
            JsonObject f = p.getAsJsonObject("charge_floor");
            ctx.state().chargeFloor = num(f, "value", 0.8);
            ctx.state().chargeFloorUntil = ctx.now() + seconds(f, "duration", 8);
        }
        if (p.has("self_damage")) {
            JsonObject d = p.getAsJsonObject("self_damage");
            ServerPlayer player = ctx.player();
            float max = player.getMaxHealth();
            float floor = Math.max(1, (float) (max * num(d, "floor", 0.3)));     // 不会扣到 1 点以下
            // of = current：按当前生命的比例扣（燃心、嗜血胸针），默认按最大生命
            float base = "current".equals(str(d, "of", "max")) ? player.getHealth() : max;
            if (player.getHealth() > floor) {
                player.setHealth(Math.max(floor, player.getHealth() - (float) (base * num(d, "percent", 0.05))));
            }
        }
    }

    private static String displayOf(EffectContext ctx, String id) {
        PlayerState.Resource r = ctx.state().resourceEntry(id);
        return r != null ? r.display : null;
    }

    /**
     * 施加标记。参数：id、stacks、max、duration（秒）、interval（tick，同一目标的加层间隔）、
     * exclusive（同一玩家这种标记最多挂在几个目标上）、clear（death、dimension、blade：这些时机清掉本玩家的标记）、
     * display_on_target、on_full（叠满时转成另一种标记：convert、duration、root_ticks、root_interval）。
     */
    public static void applyMark(EffectContext ctx, LivingEntity target, JsonObject m) {
        String id = m.get("id").getAsString();
        TargetStates.Target state = TargetStates.get(target);
        int max = integer(m, "max", 1);
        int duration = seconds(m, "duration", 5) + (int) Math.round(ctx.loadout().modifier(id, "duration") * 20);
        int stacks = state.add(id, ctx.player().getUUID(), integer(m, "stacks", 1), max, duration, integer(m, "interval", 0), ctx.now());
        if (stacks < 0) return;
        TargetStates.registerClear(id, clearFlags(m));
        if (m.has("exclusive")) TargetStates.claimExclusive(id, ctx.player().getUUID(), target, integer(m, "exclusive", 1));
        if (m.has("display_on_target")) applyDisplay(target, m.get("display_on_target").getAsString(), duration, stacks - 1);
        if (m.has("apply_effects")) applyEffects(target, m.getAsJsonArray("apply_effects"), ctx.now());
        startMarkDots(ctx, target, id);
        if (stacks >= max && m.has("on_full")) {
            JsonObject full = m.getAsJsonObject("on_full");
            String convert = full.get("convert").getAsString();
            state.remove(id, ctx.player().getUUID());
            int fullDuration = seconds(full, "duration", 3) + (int) Math.round(ctx.loadout().modifier(convert, "duration") * 20);
            state.add(convert, ctx.player().getUUID(), 1, 1, fullDuration, ctx.now());
            TargetStates.registerClear(convert, clearFlags(m));
            if (full.has("display_on_target")) applyDisplay(target, full.get("display_on_target").getAsString(), fullDuration, 0);
            int rootTicks = integer(full, "root_ticks", 0);
            if (rootTicks > 0 && !Conditions.isBoss(target)
                    && state.tryControl("root", seconds(full, "root_interval", 6), ctx.now())) {
                target.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, rootTicks, 9, false, false, false));
            }
        }
    }

    private static int clearFlags(JsonObject o) {
        int flags = 0;
        if (o.has("clear")) {
            for (JsonElement c : o.getAsJsonArray("clear")) {
                flags |= switch (c.getAsString()) {
                    case "death" -> PlayerState.CLEAR_ON_DEATH;
                    case "dimension" -> PlayerState.CLEAR_ON_DIMENSION;
                    case "blade" -> PlayerState.CLEAR_ON_BLADE_CHANGE;
                    default -> 0;
                };
            }
        }
        return flags;
    }

    /** 浮空：普通怪向上弹起 ticks 刻（漂浮效果），同一目标每 interval 一次；首领不受控制。 */
    private static void levitate(LivingEntity target, int ticks, int intervalTicks, long now) {
        if (Conditions.isBoss(target) || !TargetStates.get(target).tryControl("levitate", intervalTicks, now)) return;
        target.addEffect(new MobEffectInstance(MobEffects.LEVITATION, ticks, 1, false, false, false));
    }

    /** 击退：从玩家处推开；首领不受控制；interval &gt; 0 时同一目标每 interval 一次。 */
    private static void knockback(ServerPlayer player, LivingEntity target, double strength, int intervalTicks, long now) {
        if (Conditions.isBoss(target)) return;
        if (intervalTicks > 0 && !TargetStates.get(target).tryControl("knockback", intervalTicks, now)) return;
        target.knockback(strength, player.getX() - target.getX(), player.getZ() - target.getZ());
        target.hurtMarked = true;
    }

    /** 只有视觉的闪电：不点火、不造成伤害。 */
    private static void visualLightning(LivingEntity target) {
        LightningBolt bolt = EntityType.LIGHTNING_BOLT.create(target.level());
        if (bolt == null) return;
        bolt.moveTo(target.getX(), target.getY(), target.getZ());
        bolt.setVisualOnly(true);
        target.level().addFreshEntity(bolt);
    }

    /** 资源被消耗后更新它的显示图标：还有层数时按剩余时间重挂，没有时去掉。 */
    /** 付费后刷新资源图标（Costs 用）。 */
    static void refreshResourceDisplay(ServerPlayer player, PlayerState state, String id) {
        PlayerState.Resource r = state.resourceEntry(id);
        if (r == null || r.display == null) return;
        refreshResourceDisplay(new EffectContext(player, null, null, null, state, Scheduler.now()), id, r.display);
    }

    private static void refreshResourceDisplay(EffectContext ctx, String id, String displayId) {
        if (displayId == null) return;
        removeDisplay(ctx.player(), displayId);
        int left = ctx.state().resource(id, ctx.now());
        PlayerState.Resource r = ctx.state().resourceEntry(id);
        if (left > 0 && r != null) {
            applyDisplay(ctx.player(), displayId, r.until > 0 ? (int) (r.until - ctx.now()) : 20 * 60, left - 1);
        }
    }

    private static void removeDisplay(LivingEntity entity, String id) {
        if (id == null) return;
        MobEffect effect = ForgeRegistries.MOB_EFFECTS.getValue(Dlc3Data.get().location(id));
        if (effect != null) entity.removeEffect(effect);
    }

    /** params.display：显示用状态效果的 id（sdbf_dlc3_tetra:xxx），等级 = amplifier + 1。 */
    private static void display(LivingEntity entity, JsonObject p, int ticks, int amplifier) {
        if (p.has("display")) applyDisplay(entity, p.get("display").getAsString(), ticks, amplifier);
    }

    private static void applyDisplay(LivingEntity entity, String id, int ticks, int amplifier) {
        MobEffect effect = ForgeRegistries.MOB_EFFECTS.getValue(Dlc3Data.get().location(id));
        if (effect != null) {
            DlcMobEffects.show(entity, effect, ticks, Math.max(0, amplifier));
        }
    }

    /**
     * 生效时用的数值：并入项里带条件（conditions）的，条件不满足时扣掉它的数值（例如多重只在评分 SS 时并入）。
     */
    public static double effectiveValue(EffectContext ctx, EffectInstance inst) {
        double v = inst.value;
        if (inst.merged.isEmpty()) return v;
        for (EffectInstance m : inst.merged) {
            if (!m.def.conditions().isEmpty() && !Conditions.all(m.def.conditions(), ctx)) v -= m.value;
        }
        return v;
    }

    /** 生效时用的参数：带条件的并入项，条件满足时才合入它的 merge_params。 */
    public static JsonObject effectiveParams(EffectContext ctx, EffectInstance inst) {
        JsonObject p = inst.params();
        if (inst.merged.isEmpty()) return p;
        for (EffectInstance m : inst.merged) {
            if (m.def.conditions().isEmpty() || !m.def.params().has("merge_params")) continue;
            if (!Conditions.all(m.def.conditions(), ctx)) continue;
            // 原语只读参数。命中首个条件合并时复制顶层，后续覆盖仍按原顺序。
            if (p == inst.params()) {
                JsonObject copy = new JsonObject();
                for (var e : p.entrySet()) copy.add(e.getKey(), e.getValue());
                p = copy;
            }
            for (var e : m.def.params().getAsJsonObject("merge_params").entrySet()) p.add(e.getKey(), e.getValue());
        }
        return p;
    }

    /** 沿玩家视线的直线（半径约 1.5 格）上、主目标以外最近的若干个敌人。 */
    static List<LivingEntity> lineEnemies(ServerPlayer player, LivingEntity first, double length, int max) {
        if (max <= 0) return List.of();
        net.minecraft.world.phys.Vec3 start = player.getEyePosition();
        net.minecraft.world.phys.Vec3 dir = player.getLookAngle().normalize();
        net.minecraft.world.phys.AABB box = player.getBoundingBox().expandTowards(dir.scale(length)).inflate(1.5);
        List<LivingEntity> candidates = player.level().getEntitiesOfClass(LivingEntity.class, box, e -> {
            if (!isEnemy(player, first, e)) return false;
            var to = e.getBoundingBox().getCenter().subtract(start);
            double along = to.dot(dir);
            return along > 0 && along <= length && to.subtract(dir.scale(along)).length() <= 1.5 + e.getBbWidth() / 2;
        });
        return TargetSelection.nearest(candidates, max, e -> e.distanceToSqr(player));
    }

    /** 剑气的表现：沿视线画一串横扫粒子。 */
    static void sweepParticles(ServerPlayer player, double length) {
        if (!(player.level() instanceof net.minecraft.server.level.ServerLevel level)) return;
        net.minecraft.world.phys.Vec3 start = player.getEyePosition().subtract(0, 0.3, 0);
        net.minecraft.world.phys.Vec3 dir = player.getLookAngle().normalize();
        for (double d = 1; d <= length; d += 1.5) {
            net.minecraft.world.phys.Vec3 at = start.add(dir.scale(d));
            level.sendParticles(net.minecraft.core.particles.ParticleTypes.SWEEP_ATTACK, at.x, at.y, at.z, 1, 0, 0, 0, 0);
        }
    }

    /** 范围效果的副目标：敌对生物或正以本玩家为目标的生物，按距离取最近的若干个。 */
    public static List<LivingEntity> nearbyEnemies(ServerPlayer player, LivingEntity center, double radius, int max) {
        return nearbyEnemies(player, center, radius, max, false);
    }

    /** front：只取玩家视线前方（水平夹角 90° 以内）的。 */
    public static List<LivingEntity> nearbyEnemies(ServerPlayer player, LivingEntity center, double radius, int max, boolean front) {
        return nearbyEnemies(player, center, radius, max, front, List.of());
    }

    private static List<LivingEntity> nearbyEnemies(ServerPlayer player, LivingEntity center, double radius, int max,
                                                     boolean front, List<LivingEntity> exclude) {
        if (max <= 0) return List.of();
        var look = front ? player.getLookAngle() : null;
        var candidates = center.level().getEntitiesOfClass(LivingEntity.class, center.getBoundingBox().inflate(radius),
                e -> isEnemy(player, center, e) && (exclude.isEmpty() || !exclude.contains(e))
                        && (!front || (e.getX() - player.getX()) * look.x + (e.getZ() - player.getZ()) * look.z > 0));
        return TargetSelection.nearest(candidates, max, e -> e.distanceToSqr(center));
    }

    private static boolean isEnemy(ServerPlayer player, LivingEntity center, LivingEntity e) {
        return e != center && e != player && e.isAlive()
                && (e instanceof Enemy || (e instanceof Mob mob && mob.getTarget() == player));
    }

    private static final EntityTypeTest<Entity, LivingEntity> LIVING = EntityTypeTest.forClass(LivingEntity.class);

    /** 仅用于数量条件。到达阈值后 Level 可提前终止区段遍历，无须计算距离及排序。 */
    static int countEnemies(ServerPlayer player, LivingEntity center, double radius, int limit) {
        if (limit <= 0) return 0;
        List<LivingEntity> hits = new java.util.ArrayList<>(Math.min(limit, 16));
        center.level().getEntities(LIVING, center.getBoundingBox().inflate(radius),
                e -> isEnemy(player, center, e), hits, limit);
        return hits.size();
    }

    static String str(JsonObject o, String key, String fallback) {
        return o.has(key) ? o.get(key).getAsString() : fallback;
    }

    static int integer(JsonObject o, String key, int fallback) {
        return o.has(key) ? o.get(key).getAsInt() : fallback;
    }

    static double num(JsonObject o, String key, double fallback) {
        return o.has(key) ? o.get(key).getAsDouble() : fallback;
    }

    static boolean bool(JsonObject o, String key, boolean fallback) {
        return o.has(key) ? o.get(key).getAsBoolean() : fallback;
    }

    static int seconds(JsonObject o, String key, double fallback) {
        return (int) Math.round(num(o, key, fallback) * 20);
    }

    private EffectKinds() {
    }
}

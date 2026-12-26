package com.tonywww.sdbf_dlc3_tetra.engine;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.effect.Conditions;
import com.tonywww.sdbf_dlc3_tetra.effect.Costs;
import com.tonywww.sdbf_dlc3_tetra.effect.EffectContext;
import com.tonywww.sdbf_dlc3_tetra.effect.EffectKinds;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import com.tonywww.sdbf_dlc3_tetra.state.TargetStates;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.damagesource.DamageTypes;
import net.minecraft.tags.DamageTypeTags;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;

import java.util.List;
import java.util.Locale;

/**
 * 在一个入口上执行配装里的效果：判冷却、「首个有效直击」、条件，然后交给原语。
 * params.arm_seconds &gt; 0 的效果在入口事件时只「上膛」，下一次有效直击时对那个目标生效。
 */
public final class EffectRuntime {

    public static void fire(ServerPlayer player, LivingEntity target, String entry, Loadout loadout, PlayerState state) {
        fire(player, target, entry, loadout, state, null);
    }

    /** source：触发入口的伤害（E17 受击时为玩家受到的伤害）。 */
    public static void fire(ServerPlayer player, LivingEntity target, String entry, Loadout loadout, PlayerState state,
                            DamageSource source) {
        List<EffectInstance> list = loadout.triggersAt(entry);
        if (list.isEmpty()) {
            // 仅有 merge_hit 时仍按原时机刷新连段属性。
            if (!loadout.tuned.isEmpty() && !loadout.at(entry).isEmpty()) Families.refresh(player, loadout, state, Scheduler.now());
            return;
        }
        long now = Scheduler.now();
        Families.refresh(player, loadout, state, now);
        EffectContext ctx = new EffectContext(player, target, entry, loadout, state, now, source);
        for (int i = 0; i < list.size(); i++) {
            EffectInstance inst = list.get(i);
            double arm = inst.armSeconds;
            // 入口事件没有目标时才上膛；有目标的入口（例如一轮幻影剑的首中）直接生效
            if (arm > 0 && target == null) {
                if (state.ready(inst.id(), now)) {
                    state.armed.removeIf(a -> a.inst().id().equals(inst.id()));
                    state.armed.add(new PlayerState.Armed(inst, entry, now + Math.round(arm * 20)));
                    if (state.trace) trace(player, state, "上膛 " + inst.def.name() + "（" + entry + "）");
                }
                continue;
            }
            tryFire(ctx, inst);
        }
    }

    /**
     * 玩家的一次有效直击（非派生伤害）：执行上膛的效果。条件不满足（例如目标没有着火）时留着，
     * 等上膛时限内满足条件的下一击；生效或过期后移除。
     */
    public static void onDirectHit(ServerPlayer player, LivingEntity target, Loadout loadout, PlayerState state) {
        if (state.armed.isEmpty()) return;
        long now = Scheduler.now();
        for (PlayerState.Armed armed : List.copyOf(state.armed)) {
            if (armed.until() < now || tryFire(new EffectContext(player, target, armed.entry(), loadout, state, now), armed.inst())) {
                state.armed.remove(armed);
            }
        }
    }

    private static boolean tryFire(EffectContext ctx, EffectInstance inst) {
        PlayerState state = ctx.state();
        if (!state.ready(inst.id(), ctx.now())) return false;
        if (!Conditions.all(inst.def.conditions(), ctx)) return false;
        // once_per_sa：每次 SA 只结算一次（例如忆念）
        if (inst.oncePerSa) {
            Integer last = state.firedForSa.get(inst.id());
            if (last != null && last == state.saId) return false;
        }
        // 付费（cost、food_cost）：付不起就不生效；推迟付费的（推进器）等下一击再付
        boolean payNow = inst.hasCost && !inst.deferredCost;
        if (payNow && !Costs.canPay(ctx, inst)) return false;
        if (inst.def.firstHitOnly() && isHitEntry(ctx.entry()) && !state.firedThisAction.add(inst.id())) return false;
        if (!EffectKinds.run(ctx, inst)) return false;
        if (payNow) Costs.pay(ctx, inst);
        if (inst.oncePerSa) state.firedForSa.put(inst.id(), state.saId);
        state.startCooldown(inst.id(), ctx.now(), inst.def.cooldownSeconds());
        state.effectFired.put(inst.id(), ctx.now());
        // 下一击须真正兑现，资源须实际增加。仅上膛、续时或付费失败不提示。
        if (!"next_hit".equals(inst.def.kind()) && !"resource".equals(inst.def.kind())) {
            state.notices.add(inst.def.name(), ctx.now());
        }
        if (state.trace) trace(ctx.player(), state, String.format(Locale.ROOT, "%s %s 档 %d 值 %.3f", ctx.entry(), inst.def.name(), inst.tier, inst.value));
        // 接着触发 params.after 指向本效果的效果（例如熔火兑现后的余烬）
        var after = ctx.loadout().after(inst.id());
        for (int i = 0; i < after.size(); i++) {
            tryFire(ctx, after.get(i));
        }
        return true;
    }

    /**
     * 带条件的全伤害加成（kind = conditional_bonus，例如持有熔火时的熔岩吸收、冻态目标受到的伤害），条件满足的相加。
     * derived：这次是不是派生伤害；params.direct_only 的加成只算玩家的直击（例如磁吸只加近战直击）。
     */
    public static double conditionalBonus(ServerPlayer player, LivingEntity target, Loadout loadout, PlayerState state, long now,
                                          boolean derived) {
        double sum = 0;
        EffectContext ctx = null;
        int curses = -1, normalEnchants = -1;
        List<EffectInstance> effects = loadout.ofKind("conditional_bonus");
        for (int i = 0; i < effects.size(); i++) {
            EffectInstance inst = effects.get(i);
            if (derived && inst.directOnly) continue;
            if (!inst.def.conditions().isEmpty()) {
                if (ctx == null) ctx = new EffectContext(player, target, null, loadout, state, now);
                if (!Conditions.all(inst.def.conditions(), ctx)) continue;
            }
            double before = sum;
            if (inst.flatBonus) {
                sum += inst.value;
            } else if (inst.params().has("per_effect")) {
                if (target == null) continue;
                JsonObject pe = inst.params().getAsJsonObject("per_effect");
                int n = EffectKinds.countEffects(target, pe.getAsJsonArray("effects"));
                sum += inst.value * Math.min(n, pe.has("max") ? pe.get("max").getAsInt() : n);
            } else if (inst.params().has("scale_by_enchant")) {
                // 按主手刀上某附魔的等级折算（贪婪卷轴：抢夺 III 满值）
                JsonObject se = inst.params().getAsJsonObject("scale_by_enchant");
                var ench = net.minecraftforge.registries.ForgeRegistries.ENCHANTMENTS.getValue(
                        Dlc3Data.get().location(se.get("id").getAsString()));
                int lv = ench == null ? 0 : player.getMainHandItem().getEnchantmentLevel(ench);
                sum += inst.value * Math.min(1.0, lv / se.get("max").getAsDouble());
            } else {
                if (curses < 0) {
                    curses = normalEnchants = 0;
                    for (var e : player.getMainHandItem().getAllEnchantments().keySet()) {
                        if (e.isCurse()) curses++;
                        else normalEnchants++;
                    }
                }
                boolean curse = inst.params().has("scale_by_curse_count");
                double max = inst.params().get(curse ? "scale_by_curse_count" : "scale_by_enchant_count").getAsDouble();
                sum += inst.value * Math.min(1.0, (curse ? curses : normalEnchants) / max);
            }
            if (sum != before && (!inst.def.conditions().isEmpty() || !inst.flatBonus)) {
                state.notices.add(inst.def.name(), now);
            }
        }
        return sum;
    }

    /** 连段入口（E01–E12）按动作判「首个有效直击」；其余入口本身就是一次性事件。 */
    static boolean isHitEntry(String entry) {
        if (entry == null || entry.length() < 3) return false;
        int n = Integer.parseInt(entry, 1, entry.length(), 10);
        return n >= 1 && n <= 12;
    }

    /**
     * 并入命中：当前招式入口上 kind = merge_hit 的效果，返回这一击的伤害倍率。
     * params.capped：这部分增伤超过单次上限（× B）时截到上限，超出部分转为 3 秒全伤害窗口（赌徒）。
     */
    public static double mergeMultiplier(ServerPlayer player, LivingEntity target, String entry, Loadout loadout, PlayerState state,
                                         float amount) {
        if (entry == null) return 1;
        List<EffectInstance> merges = loadout.mergesAt(entry);
        if (merges.isEmpty()) return 1;
        long now = Scheduler.now();
        EffectContext ctx = null;
        double bonus = 0;
        for (int i = 0; i < merges.size(); i++) {
            EffectInstance inst = merges.get(i);
            if (!state.ready(inst.id(), now)) continue;
            // 先记「本动作已判」再判条件：带概率的条件（赌徒）每个动作只判一次
            if (inst.def.firstHitOnly() && !state.firedThisAction.add(inst.id())) continue;
            if (!inst.def.conditions().isEmpty() || inst.hasCost) {
                if (ctx == null) ctx = new EffectContext(player, target, entry, loadout, state, now);
                if (!Conditions.all(inst.def.conditions(), ctx)) continue;
            }
            if (inst.hasCost) {
                if (!Costs.canPay(ctx, inst)) continue;
                Costs.pay(ctx, inst);
            }
            if (inst.params().has("consume_mark") && target != null) {
                // 兑现标记（尖塔纹样、白垩胸针）
                TargetStates.Target marks = TargetStates.peek(target);
                if (marks != null) marks.consume(inst.params().get("consume_mark").getAsString(), player.getUUID(), now);
            }
            double add = inst.value;
            if (inst.params().has("random_range")) {
                // 混沌：增伤乘区间内的随机数
                JsonArray r = inst.params().getAsJsonArray("random_range");
                double lo = r.get(0).getAsDouble(), hi = r.get(1).getAsDouble();
                add *= lo + player.getRandom().nextDouble() * (hi - lo);
            }
            if (inst.params().has("self_vulnerable")) {
                // 狂暴：之后几秒自己受到的敌对直接伤害提高，不叠加
                JsonObject sv = inst.params().getAsJsonObject("self_vulnerable");
                state.selfVulnerable = sv.get("value").getAsDouble();
                state.selfVulnerableUntil = now + Math.round(sv.get("seconds").getAsDouble() * 20);
            }
            if (inst.params().has("capped") && inst.params().get("capped").getAsBoolean() && amount > 0) {
                double b = Settlement.bladeAttack(player);
                double cap = Dlc3Data.get().balance.group(inst.tier).cap() * b;
                double extra = amount * add;
                if (extra > cap && b > 0) {
                    Settlement.grantOverflowWindow(player, inst, (extra - cap) / b);
                    add = cap / amount;
                }
            }
            bonus += add;
            state.startCooldown(inst.id(), now, inst.def.cooldownSeconds());
            state.effectFired.put(inst.id(), now);
            state.notices.add(inst.def.name(), now);
            if (state.trace) trace(player, state, String.format(Locale.ROOT, "%s 并入 %s +%.1f%%", entry, inst.def.name(), inst.value * 100));
        }
        return 1 + bonus;
    }

    /**
     * 下一击加成（推进器）：窗口内的这一次有效近战直击付 cost 后 ×(1 + value)，用后即失；付不起就作废。
     * params.capped：加成部分超出单次上限时截到上限，超出部分转为全伤害窗口。
     */
    public static double nextHitMultiplier(ServerPlayer player, LivingEntity target, Loadout loadout, PlayerState state, float amount) {
        if (state.nextHits.isEmpty()) return 1;
        long now = Scheduler.now();
        double bonus = 0;
        for (PlayerState.NextHit n : List.copyOf(state.nextHits)) {
            state.nextHits.remove(n);
            if (n.until() < now) continue;
            JsonObject p = n.inst().params();
            if (n.inst().hasCost) {
                if (!Costs.canPay(player, state, loadout, p, now)) continue;
                Costs.pay(player, state, loadout, p, now);
            }
            double add = n.inst().value;
            if (p.has("capped") && p.get("capped").getAsBoolean() && amount > 0) {
                double b = Settlement.bladeAttack(player);
                double cap = Dlc3Data.get().balance.group(n.inst().tier).cap() * b;
                if (amount * add > cap && b > 0) {
                    Settlement.grantOverflowWindow(player, n.inst(), (amount * add - cap) / b);
                    add = cap / amount;
                }
            }
            bonus += add;
            if (add != 0) state.notices.add(n.inst().def.name(), now);
            if (state.trace) trace(player, state, String.format(Locale.ROOT, "下一击 %s +%.1f%%", n.inst().def.name(), add * 100));
        }
        return 1 + bonus;
    }

    /**
     * 承伤减免（护甲后）：kind = defense 的常驻效果，params.categories 为
     * fire、cold、lightning、magic、holy、projectile、melee、dot、hostile（攻击者是玩家以外的生物）、all 之一或多个。合计不超过 80%。
     */
    public static double defenseReduction(DamageSource source, Loadout loadout, PlayerState state, long now, LivingEntity victim) {
        double total = 0;
        EffectContext ctx = null;
        List<EffectInstance> effects = loadout.ofKind("defense");
        for (int i = 0; i < effects.size(); i++) {
            EffectInstance inst = effects.get(i);
            JsonArray cats = inst.params().getAsJsonArray("categories");
            // 带条件的减伤（有动力时、生命低于、本玩家 B 系中段命中后）与付费的减伤（以太防护每次付营养）
            if (!inst.def.conditions().isEmpty() || inst.params().has("cost")) {
                if (!(victim instanceof ServerPlayer player)) continue;
                if (ctx == null) {
                    ctx = new EffectContext(player, source.getEntity() instanceof LivingEntity a ? a : null, "E17", loadout, state,
                            now, source);
                }
                if (!Conditions.all(inst.def.conditions(), ctx)) continue;
                if (cats != null && !matches(cats, source, victim)) continue;
                cats = null; // 付费前已经验证，不再查一次伤害标签。
                if (inst.params().has("cost")) {
                    if (!Costs.canPay(ctx, inst)) continue;
                    Costs.pay(ctx, inst);
                }
            }
            // after_hit_seconds：只在上一次受到敌对伤害后这么多秒内生效（阻尼、凝风反推）
            if (inst.params().has("after_hit_seconds")
                    && now - state.lastHostileHit > Math.round(inst.params().get("after_hit_seconds").getAsDouble() * 20)) continue;
            if (cats != null && !matches(cats, source, victim)) continue;
            double before = total;
            if (inst.params().has("per_resource")) {
                // 按玩家资源层数计（宙斯盾：每格剩余动力），最多 max 层
                JsonObject pr = inst.params().getAsJsonObject("per_resource");
                int n = state.resource(pr.get("id").getAsString(), now);
                total += inst.value * Math.min(n, pr.has("max") ? pr.get("max").getAsInt() : n);
            } else if (inst.params().has("per_attacker_effect")) {
                // 按攻击者身上列出的状态种数计（瘟疫纹样 2 件），最多 max 种
                JsonObject pe = inst.params().getAsJsonObject("per_attacker_effect");
                if (!(source.getEntity() instanceof LivingEntity attacker)) continue;
                int n = EffectKinds.countEffects(attacker, pe.getAsJsonArray("effects"));
                total += inst.value * Math.min(n, pe.has("max") ? pe.get("max").getAsInt() : n);
            } else {
                total += inst.value;
            }
            if (before < 0.8 && total > before) state.notices.add(inst.def.name(), now);
        }
        return Math.min(0.8, total);
    }

    private static boolean matches(JsonArray cats, DamageSource source, LivingEntity victim) {
        for (JsonElement c : cats) {
            boolean hit = switch (c.getAsString()) {
                case "all" -> true;
                case "fire" -> source.is(DamageTypeTags.IS_FIRE)
                        || source.is(com.tonywww.sdbf_dlc3_tetra.damage.DamageKind.FIRE.key());
                case "cold" -> source.is(DamageTypeTags.IS_FREEZING)
                        || source.is(com.tonywww.sdbf_dlc3_tetra.damage.DamageKind.COLD.key());
                case "magic" -> source.is(DamageTypeTags.WITCH_RESISTANT_TO);
                case "holy" -> source.is(com.tonywww.sdbf_dlc3_tetra.damage.DamageKind.HOLY.key());
                case "projectile" -> source.is(DamageTypeTags.IS_PROJECTILE);
                case "fall" -> source.is(DamageTypeTags.IS_FALL);
                case "physical" -> source.is(DamageTypeTags.IS_PROJECTILE) || source.is(DamageTypeTags.IS_EXPLOSION)
                        || (source.getDirectEntity() != null && source.getDirectEntity() == source.getEntity()
                        && !source.is(DamageTypeTags.WITCH_RESISTANT_TO) && !source.is(DamageTypeTags.IS_FIRE)
                        && !source.is(DamageTypeTags.IS_FREEZING));
                case "melee" -> source.getDirectEntity() != null && source.getDirectEntity() == source.getEntity()
                        && !source.is(DamageTypeTags.IS_PROJECTILE);
                case "hostile" -> source.getEntity() instanceof LivingEntity attacker && !(attacker instanceof Player);
                case "poison" -> source.is(com.tonywww.sdbf_dlc3_tetra.damage.DamageKind.POISON.key())
                        || source.is(DamageTypes.WITHER)
                        || (source.is(DamageTypes.MAGIC) && source.getEntity() == null && victim != null
                        && victim.hasEffect(net.minecraft.world.effect.MobEffects.POISON));
                case "lightning" -> source.is(DamageTypes.LIGHTNING_BOLT)
                        || source.is(com.tonywww.sdbf_dlc3_tetra.damage.DamageKind.LIGHTNING.key());
                case "dot" -> source.getEntity() == null && (source.is(DamageTypes.ON_FIRE) || source.is(DamageTypes.WITHER)
                        || source.is(DamageTypes.MAGIC));
                default -> false;
            };
            if (hit) return true;
        }
        return false;
    }

    static void trace(ServerPlayer player, PlayerState state, String text) {
        if (state.trace) {
            player.sendSystemMessage(Component.literal("[DLC3] " + text).withStyle(ChatFormatting.GRAY));
        }
    }

    private EffectRuntime() {
    }
}

package com.tonywww.sdbf_dlc3_tetra.engine;

import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.registry.DlcMobEffects;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.entity.ai.attributes.Attributes;

/**
 * 平衡模型第 5 节的结算：把「× B」的数值换成伤害，执行单次上限，超出部分转为 3 秒全伤害窗口。
 * 平衡调整方案（2026-12-09）：效果带 overflow_base 时，溢出按定值手法的主包基线折算，只加成直击，
 * 每次单独计时、可以叠加，只在效果的连段族里生效（族外为 0）。
 */
public final class Settlement {
    /**
     * B：出招时本体拔刀剑的攻击面板，取持刀时玩家的攻击属性（2026-12-02 作者定）。
     */
    public static double bladeAttack(ServerPlayer player) {
        return player.getAttributeValue(Attributes.ATTACK_DAMAGE);
    }

    /**
     * 派生伤害的单次数值（已乘 B 与当前窗口）。settle：elem、magic、phys、true。
     * 单次上限按「对均衡怪的有效伤害」判断：魔法扣魔抗，独立物理段扣护甲比 r。
     */
    public static float derived(ServerPlayer player, EffectInstance inst, double multiplierB, String settle) {
        return derived(player, null, inst, multiplierB, settle);
    }

    /** target：受到这次派生伤害的目标，用于带目标条件的全伤害加成（例如凝滞：冻态目标受到本玩家的伤害提高）。 */
    public static float derived(ServerPlayer player, net.minecraft.world.entity.LivingEntity target, EffectInstance inst,
                                double multiplierB, String settle) {
        Dlc3Data.Balance balance = Dlc3Data.get().balance;
        Dlc3Data.Group g = balance.group(inst.tier);
        double effective = switch (settle) {
            case "magic" -> multiplierB * (1 - g.magicResistance() / 100);
            case "phys" -> multiplierB - g.armorRatio();
            default -> multiplierB;
        };
        double raw = multiplierB;
        if (effective > g.cap()) {
            double overflow = effective - g.cap();
            raw = switch (settle) {
                case "magic" -> g.cap() / (1 - g.magicResistance() / 100);
                case "phys" -> g.cap() + g.armorRatio();
                default -> g.cap();
            };
            grantOverflowWindow(player, inst, overflow);
        }
        long now = Scheduler.now();
        PlayerState state = PlayerState.get(player);
        double bonus = state.damageBonus(now, false) + EffectRuntime.conditionalBonus(player, target, ProfileCache.peek(player), state, now, true);
        return (float) (raw * bladeAttack(player) * (1 + bonus));
    }

    /** 超出上限的 overflow（× B）摊到 3 秒：全伤害 + overflow ÷ (基线输出 × 3)。 */
    static void grantOverflowWindow(ServerPlayer player, EffectInstance inst, double overflow) {
        Dlc3Data.Balance balance = Dlc3Data.get().balance;
        Dlc3Data.Group g = balance.group(inst.tier);
        double seconds = balance.windowSeconds();
        int ticks = (int) Math.round(seconds * 20);
        PlayerState state = PlayerState.get(player);
        double base = inst.tuning == null ? Double.NaN : inst.tuning.overflowBase(inst.tier);
        if (!Double.isNaN(base) && base > 0) {
            double bonus = overflow / (g.baselineOutput() * base * seconds);
            state.addWindow("overflow:" + inst.id() + "#" + (++state.overflowSeq), bonus, ticks, Scheduler.now(),
                    inst.tuning.windowFamily(), 0, true);
        } else {
            double bonus = overflow / (g.baselineOutput() * seconds);
            state.addWindow("overflow:" + inst.id(), bonus, ticks, Scheduler.now());
        }
        player.addEffect(new MobEffectInstance(DlcMobEffects.OVERFLOW_WINDOW.get(), ticks, 0, true, false, true));
    }

    private Settlement() {
    }
}

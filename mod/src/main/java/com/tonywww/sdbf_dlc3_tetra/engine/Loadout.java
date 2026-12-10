package com.tonywww.sdbf_dlc3_tetra.engine;

import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Map;

/**
 * 一名玩家的配装档案：在换刀、换装、饰品变化等时机解析一次，命中时只读它。
 */
public final class Loadout {
    public static final Loadout EMPTY = new Loadout(List.of(), List.of(), Map.of(), Map.of(), List.of(), Map.of(), Map.of(), 0L);

    /** 材料词条：每个部件位上的一条词条。 */
    public final List<PartTrait> traits;
    /** 刀、护甲、饰品上的全部改造。 */
    public final List<ImprovementRef> improvements;
    /** 入口 → 这个入口上的效果；常驻效果在 {@link #passives}。 */
    public final Map<String, List<EffectInstance>> byEntry;
    public final Map<String, EffectInstance> byId;
    public final List<EffectInstance> passives;
    public final List<EffectInstance> actives;
    /** 效果 id → 它成功生效后接着触发的效果（params.after，例如熔火兑现后的余烬）。 */
    public final Map<String, List<EffectInstance>> after;
    /** 「目标.参数」→ 增量（kind = modifier，例如熔火持续 +5 秒、炙烤点燃 +2 秒）。 */
    public final Map<String, Double> modifiers;
    /** 分连段内外的效果（平衡调整方案），由 {@link Families#refresh} 切换数值。 */
    public final List<EffectInstance> tuned;
    public final long fingerprint;

    Loadout(List<PartTrait> traits, List<ImprovementRef> improvements, Map<String, List<EffectInstance>> byEntry,
            Map<String, EffectInstance> byId, List<EffectInstance> passivesAndActives,
            Map<String, List<EffectInstance>> after, Map<String, Double> modifiers, long fingerprint) {
        this.traits = traits;
        this.improvements = improvements;
        this.byEntry = byEntry;
        this.byId = byId;
        List<EffectInstance> passives = new ArrayList<>();
        List<EffectInstance> actives = new ArrayList<>();
        for (EffectInstance inst : passivesAndActives) {
            (inst.def.active() ? actives : passives).add(inst);
        }
        this.passives = Collections.unmodifiableList(passives);
        this.actives = Collections.unmodifiableList(actives);
        this.after = after;
        this.modifiers = modifiers;
        java.util.LinkedHashSet<EffectInstance> tuned = new java.util.LinkedHashSet<>();
        for (List<EffectInstance> list : byEntry.values()) {
            for (EffectInstance inst : list) if (inst.hasFamily()) tuned.add(inst);
        }
        for (EffectInstance inst : passivesAndActives) if (inst.hasFamily()) tuned.add(inst);
        this.tuned = List.copyOf(tuned);
        this.fingerprint = fingerprint;
    }

    public boolean isEmpty() {
        return traits.isEmpty() && byId.isEmpty();
    }

    /** 常驻效果里第一条这种原语的（拾遗、经验修复、掠夺这类只认有无的功能效果）；没有时为 null。 */
    public EffectInstance firstOfKind(String kind) {
        for (EffectInstance inst : passives) {
            if (kind.equals(inst.def.kind())) return inst;
        }
        return null;
    }

    public boolean hasKind(String kind) {
        return firstOfKind(kind) != null;
    }

    public List<EffectInstance> at(String entry) {
        return byEntry.getOrDefault(entry, List.of());
    }

    public List<EffectInstance> after(String effectId) {
        return after.getOrDefault(effectId, List.of());
    }

    /** target：效果 id 或资源 id；param：ignite_seconds、resource_duration 等。没有时为 0。 */
    public double modifier(String target, String param) {
        return modifiers.getOrDefault(target + "." + param, 0.0);
    }

    /** 部件位：blade、brittle_blade、handle、scabbard、tsuba、wrap、socket；balanceSlot 是平衡模型的配装位 id。 */
    public record PartTrait(String part, String balanceSlot, String materialKey, Dlc3Data.TraitRef trait, int tier,
                            int shares) {
    }

    /**
     * location：blade/&lt;模块槽&gt;、armor/&lt;部位&gt;/&lt;模块槽&gt;、curio/&lt;饰品位&gt;/&lt;模块槽&gt;。
     * piece：护甲部位（head、chest、legs、feet），其余为 null；weight：靴子每只 0.5，其余 1。
     */
    public record ImprovementRef(String location, String key, int level, String group, String piece, double weight) {
    }
}

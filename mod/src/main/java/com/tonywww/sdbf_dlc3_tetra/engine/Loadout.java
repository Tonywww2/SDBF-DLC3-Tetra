package com.tonywww.sdbf_dlc3_tetra.engine;

import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.effect.EffectKinds;

import java.util.ArrayList;
import java.util.HashMap;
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
    // 只在配装解析完成后分组。保留原顺序及实例引用，连段切档后各入口读到同一个值。
    private final Map<String, List<EffectInstance>> passiveKinds = new HashMap<>();
    private final Map<String, List<EffectInstance>> triggers = new HashMap<>();
    private final Map<String, List<EffectInstance>> merges = new HashMap<>();
    public final List<EffectInstance> periodic;
    final EffectInstance chargeStorage;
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
        List<EffectInstance> periodic = new ArrayList<>();
        for (EffectInstance inst : passivesAndActives) {
            if (inst.def.active()) {
                actives.add(inst);
                continue;
            }
            passives.add(inst);
            String kind = inst.def.kind();
            passiveKinds.computeIfAbsent(kind, k -> new ArrayList<>(1)).add(inst);
            switch (kind) {
                case "periodic_heal", "periodic_shield", "night_vision", "water_affinity" -> periodic.add(inst);
            }
        }
        passiveKinds.replaceAll((k, list) -> List.copyOf(list));
        this.passives = List.copyOf(passives);
        this.actives = List.copyOf(actives);
        this.periodic = List.copyOf(periodic);
        EffectInstance storage = null;
        for (EffectInstance inst : byId.values()) {
            if (inst.params().has("charge_storage")) {
                storage = inst;
                break;
            }
        }
        this.chargeStorage = storage;
        this.after = after;
        this.modifiers = modifiers;
        java.util.LinkedHashSet<EffectInstance> tuned = new java.util.LinkedHashSet<>();
        byEntry.forEach((entry, list) -> {
            for (EffectInstance inst : list) {
                if (inst.hasFamily()) tuned.add(inst);
                String kind = inst.def.kind();
                if ("merge_hit".equals(kind)) {
                    merges.computeIfAbsent(entry, k -> new ArrayList<>(1)).add(inst);
                } else if (!EffectKinds.isPassive(kind)) {
                    triggers.computeIfAbsent(entry, k -> new ArrayList<>(1)).add(inst);
                }
            }
        });
        for (EffectInstance inst : passivesAndActives) if (inst.hasFamily()) tuned.add(inst);
        this.tuned = List.copyOf(tuned);
        this.fingerprint = fingerprint;
    }

    public boolean isEmpty() {
        return traits.isEmpty() && byId.isEmpty();
    }

    /** 常驻效果里第一条这种原语的（拾遗、经验修复、掠夺这类只认有无的功能效果）；没有时为 null。 */
    public EffectInstance firstOfKind(String kind) {
        List<EffectInstance> list = passiveKinds.get(kind);
        return list == null ? null : list.get(0);
    }

    public List<EffectInstance> ofKind(String kind) {
        return passiveKinds.getOrDefault(kind, List.of());
    }

    List<EffectInstance> triggersAt(String entry) {
        return triggers.getOrDefault(entry, List.of());
    }

    List<EffectInstance> mergesAt(String entry) {
        return merges.getOrDefault(entry, List.of());
    }

    boolean hasMerges() {
        return !merges.isEmpty();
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
        if (modifiers.isEmpty()) return 0;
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

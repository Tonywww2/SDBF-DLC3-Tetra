package com.tonywww.sdbf_dlc3_tetra.data;

import com.google.gson.JsonObject;

import java.util.Collections;
import java.util.List;
import java.util.Map;

/**
 * 从 data/&lt;命名空间&gt;/dlc3/ 读出的全部数值，由 tools/design_model/export.py 导出。
 * 数据重载时整体替换，读取方只拿 {@link #get()} 的快照。
 */
public final class Dlc3Data {
    private static volatile Dlc3Data current = empty();

    public static Dlc3Data get() {
        return current;
    }

    static void set(Dlc3Data data) {
        current = data;
    }

    public final Balance balance;
    public final Map<String, EntryDef> entries;
    public final Map<String, String> comboToEntry;
    /** 部件位 → 材料 key → 词条。部件位：blade、brittle_blade、handle、scabbard、tsuba、wrap、socket。 */
    public final Map<String, Map<String, List<TraitRef>>> traitsBySlot;
    public final Map<String, String> traitNames;
    public final Map<String, MaterialInfo> materials;
    public final Map<String, EffectDef> effectsById;
    public final Map<String, List<EffectDef>> effectsByTrait;
    public final Map<String, List<EffectDef>> effectsByImprovement;
    public final Map<String, List<EffectDef>> effectsByItem;
    public final Map<String, List<EffectDef>> effectsBySet;
    /** 发给客户端的物品提示用数据（材料词条表与词条名，gzip 后的 JSON），见 network.Dlc3Network。 */
    public final byte[] clientPayload;
    /** 渡劫原理图（数据原理图路径）→ 成功率。 */
    public final Map<String, Double> tribulation;

    Dlc3Data(Balance balance, Map<String, EntryDef> entries, Map<String, String> comboToEntry,
             Map<String, Map<String, List<TraitRef>>> traitsBySlot, Map<String, String> traitNames,
             Map<String, MaterialInfo> materials, Map<String, EffectDef> effectsById,
             Map<String, List<EffectDef>> effectsByTrait, Map<String, List<EffectDef>> effectsByImprovement,
             Map<String, List<EffectDef>> effectsByItem, Map<String, List<EffectDef>> effectsBySet,
             byte[] clientPayload, Map<String, Double> tribulation) {
        this.balance = balance;
        this.entries = entries;
        this.comboToEntry = comboToEntry;
        this.traitsBySlot = traitsBySlot;
        this.traitNames = traitNames;
        this.materials = materials;
        this.effectsById = effectsById;
        this.effectsByTrait = effectsByTrait;
        this.effectsByImprovement = effectsByImprovement;
        this.effectsByItem = effectsByItem;
        this.effectsBySet = effectsBySet;
        this.clientPayload = clientPayload;
        this.tribulation = tribulation;
    }

    static Dlc3Data empty() {
        return new Dlc3Data(Balance.EMPTY, Map.of(), Map.of(), Map.of(), Map.of(), Map.of(), Map.of(),
                Map.of(), Map.of(), Map.of(), Map.of(), new byte[0], Map.of());
    }

    public List<TraitRef> traits(String slot, String materialKey) {
        return traitsBySlot.getOrDefault(slot, Collections.emptyMap()).getOrDefault(materialKey, List.of());
    }

    public String traitName(String trait) {
        return traitNames.getOrDefault(trait, trait);
    }

    // ------------------------------------------------------------------ 记录类型

    /** 平衡模型的常数。组 1–4 对应 1.x–4.x，也就是强度档 1–4。 */
    public record Balance(Map<Integer, Group> groups, Map<String, SlotShare> slots, double windowSeconds,
                          double secondaryCap, Map<String, Double> rankBonus) {
        static final Balance EMPTY = new Balance(Map.of(), Map.of(), 3, 0.6, Map.of());

        public Group group(int tier) {
            Group g = groups.get(Math.max(1, Math.min(4, tier)));
            return g != null ? g : Group.EMPTY;
        }

        public SlotShare slot(String id) {
            return slots.getOrDefault(id, SlotShare.NONE);
        }
    }

    public record Group(double unit, double defenseUnit, double cap, double baselineOutput, double armorRatio,
                        double magicResistance, double referenceAttack) {
        static final Group EMPTY = new Group(0, 0, Double.MAX_VALUE, 1, 0, 0, 1);
    }

    public record SlotShare(int offense, int defense) {
        static final SlotShare NONE = new SlotShare(0, 0);
    }

    public record EntryDef(String id, String name, double frequency, double k) {
    }

    /** 材料在某个部件位上带的词条。share：offense、defense 或 function。 */
    public record TraitRef(String slot, String trait, int tier, String share, List<String> tags, String system) {
    }

    public record MaterialInfo(String key, String category, String name, String origin, int group) {
    }

    /**
     * 一条效果。来源四选一：材料词条（trait）、改造（improvement，按 key 前缀匹配）、饰品物品（item）、纹饰套装（set，
     * key「*」表示任何纹样）。同一效果可以有几个来源 key（sourceKeys，例如魂焰的刀刃版与刀鞘版）。
     * values[1..4] 是文档里该行份额（share）下各档的数值，没有的档为 NaN；材料词条按部件实际份额线性换算。
     * mergeInto 可写几个效果 id（逗号分隔），并入配装里实际有的那一个。
     */
    public record EffectDef(String id, String name, String system, String sourceType, String sourceKey,
                            List<String> sourceKeys, int setPieces,
                            List<String> slots, double share, boolean defensive, String entry, double cooldownSeconds,
                            boolean firstHitOnly, String kind, JsonObject params, double[] values, String mergeInto,
                            List<Condition> conditions, boolean active) {
        public double value(int tier) {
            if (tier < 1 || tier > 4) return Double.NaN;
            return values[tier];
        }

        public List<String> mergeTargets() {
            return mergeInto == null ? List.of() : List.of(mergeInto.split(","));
        }

        public boolean flag(String param) {
            return params.has(param) && params.get(param).getAsBoolean();
        }
    }

    public record Condition(String type, JsonObject params) {
    }
}

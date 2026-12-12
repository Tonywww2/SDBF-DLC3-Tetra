package com.tonywww.sdbf_dlc3_tetra.data;

import com.google.gson.JsonObject;
import net.minecraft.resources.ResourceLocation;

import java.util.Collections;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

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
    /** 招式 → 连段族（A、B、C、AIR、RUSH），平衡调整方案的「连段内」判定用。 */
    public final Map<String, String> comboToFamily;
    /** 部件位 → 材料 key → 词条。部件位：blade、brittle_blade、handle、scabbard、tsuba、wrap、socket。 */
    public final Map<String, Map<String, List<TraitRef>>> traitsBySlot;
    public final Map<String, String> traitNames;
    public final Map<String, MaterialInfo> materials;
    public final Map<String, EffectDef> effectsById;
    public final Map<String, List<EffectDef>> effectsByTrait;
    public final Map<String, List<EffectDef>> effectsByImprovement;
    // 一个数据版本一份，重载自然失效。上限只限制缓存大小，不限制可识别的改造。
    private final Map<String, List<EffectDef>> improvementMatches = new ConcurrentHashMap<>();

    private final Map<String, ResourceLocation> locations = new ConcurrentHashMap<>();
    private final Map<String, String> comboBases = new ConcurrentHashMap<>();
    public final Map<String, List<EffectDef>> effectsByItem;
    public final Map<String, List<EffectDef>> effectsBySet;
    /** 发给客户端的物品提示用数据（材料词条表与词条名，gzip 后的 JSON），见 network.Dlc3Network。 */
    public final byte[] clientPayload;
    /** 渡劫原理图（数据原理图路径）→ 成功率。 */
    public final Map<String, Double> tribulation;

    Dlc3Data(Balance balance, Map<String, EntryDef> entries, Map<String, String> comboToEntry,
             Map<String, String> comboToFamily, Map<String, Map<String, List<TraitRef>>> traitsBySlot, Map<String, String> traitNames,
             Map<String, MaterialInfo> materials, Map<String, EffectDef> effectsById,
             Map<String, List<EffectDef>> effectsByTrait, Map<String, List<EffectDef>> effectsByImprovement,
             Map<String, List<EffectDef>> effectsByItem, Map<String, List<EffectDef>> effectsBySet,
             byte[] clientPayload, Map<String, Double> tribulation) {
        this.balance = balance;
        this.entries = entries;
        this.comboToEntry = comboToEntry;
        this.comboToFamily = comboToFamily;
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
        return new Dlc3Data(Balance.EMPTY, Map.of(), Map.of(), Map.of(), Map.of(), Map.of(), Map.of(), Map.of(),
                Map.of(), Map.of(), Map.of(), Map.of(), new byte[0], Map.of());
    }

    /** 收招名的同一前缀会用于入口和连段族两次查询。 */
    public String comboBase(String path, int end) {
        String cached = comboBases.get(path);
        if (cached != null) return cached;
        String base = path.substring(0, end);
        if (comboBases.size() < 512) comboBases.put(path, base);
        return base;
    }

    /** 仅复用数据中的资源名，具体效果、附魔、属性仍向当前注册表查询。 */
    public ResourceLocation location(String id) {
        ResourceLocation cached = locations.get(id);
        if (cached != null) return cached;
        ResourceLocation parsed = ResourceLocation.parse(id);
        if (locations.size() < 1024) locations.put(id, parsed);
        return parsed;
    }

    public List<EffectDef> improvementEffects(String key) {
        List<EffectDef> cached = improvementMatches.get(key);
        if (cached != null) return cached;
        List<EffectDef> matches = new java.util.ArrayList<>();
        // 原规则是任意前缀，允许多条匹配，顺序关系到全身唯一镶嵌的选择。
        for (var entry : effectsByImprovement.entrySet()) {
            if (key.startsWith(entry.getKey())) matches.addAll(entry.getValue());
        }
        List<EffectDef> result = List.copyOf(matches);
        if (improvementMatches.size() < 2048) improvementMatches.put(key, result);
        return result;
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
     * mergeTargets 来自 merge_into 的多个效果 id（逗号分隔），并入配装里实际有的那一个。
     * tuning：平衡调整方案（2026-12-09）的连段外数值、连段族与溢出折算，values 与 tuning.values() 相同；
     * variants：按关键部件分的变体，配装装着变体的部件时用变体的 tuning。
     */
    public record EffectDef(String id, String name, String system, String sourceType, String sourceKey,
                            List<String> sourceKeys, int setPieces,
                            List<String> slots, double share, boolean defensive, String entry, double cooldownSeconds,
                            boolean firstHitOnly, String kind, JsonObject params, double[] values, List<String> mergeTargets,
                            List<Condition> conditions, boolean active, Tuning tuning, List<Variant> variants) {
        public double value(int tier) {
            if (tier < 1 || tier > 4) return Double.NaN;
            return values[tier];
        }

        public boolean flag(String param) {
            return params.has(param) && params.get(param).getAsBoolean();
        }
    }

    /** 连段和窗口每次结算都要读，秒数换算、族列表和 any 子条件只在加载数据时解析。 */
    public record Condition(String type, JsonObject params, long ticks, List<String> families, List<Condition> alternatives) {
        public Condition(String type, JsonObject params) {
            this(type, params, params.has("seconds") ? Math.round(params.get("seconds").getAsDouble() * 20) : -1,
                    "combo_family".equals(type) ? Dlc3DataLoader.strings(params, "families") : List.of(),
                    "any".equals(type) ? Dlc3DataLoader.conditions(params, "conditions") : List.of());
        }
    }

    /**
     * 平衡调整方案（2026-12-09）给一条效果（或它的一个变体）的数值与连段族。数组下标 1–4 为档，没有的档为 NaN。
     * values：连段内（不分内外的效果就是数值本身）；valuesOut：连段外，null 表示不分内外；
     * family：连段内的判定（combo_family、recent_entry、recent_dodge，全部成立为连段内）；
     * windowFamily、windowOut：这条效果给的增益窗口与溢出窗口只在该族里全额生效，族外 × windowOut（溢出窗口族外为 0）；
     * overflowBase：溢出按定值手法的主包基线折算（× 平衡模型的基线输出），null 时按原规则。
     */
    public record Tuning(double[] values, double[] valuesOut, List<Condition> family, List<Condition> windowFamily,
                         double[] windowOut, double[] overflowBase) {
        public boolean hasFamily() {
            return valuesOut != null && !family.isEmpty();
        }

        public double value(int tier) {
            return tier < 1 || tier > 4 ? Double.NaN : values[tier];
        }

        /** 连段外的数值；不分内外或该档没有时同连段内。 */
        public double valueOut(int tier) {
            if (valuesOut == null || tier < 1 || tier > 4 || Double.isNaN(valuesOut[tier])) return value(tier);
            return valuesOut[tier];
        }

        /** 增益窗口在族外的比例；没有给出时为 0。 */
        public double windowOut(int tier) {
            if (windowOut == null) return 0;
            double x = windowOut[Math.max(1, Math.min(4, tier))];
            return Double.isNaN(x) ? 0 : x;
        }

        /** 溢出折算的基线倍数；没有给出时为 NaN（按原规则）。 */
        public double overflowBase(int tier) {
            return overflowBase == null ? Double.NaN : overflowBase[Math.max(1, Math.min(4, tier))];
        }
    }

    /** 按关键部件分的变体：form（刀式）、traits（刀条词条，全部在配装里）、improvements（装着其中之一）任一给出的条件成立时用 tuning。 */
    public record Variant(String form, List<String> traits, List<String> improvements, Tuning tuning) {
    }
}

package com.tonywww.sdbf_dlc3_tetra.engine;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

/**
 * 配装里实际生效的一条效果：档、份额与合计数值都在解析配装时算好。
 * 同名效果按份额相加；「并入」类效果的数值加到目标效果上，自身不再单独触发；
 * 并入项的 merge_params 合进目标效果的参数（例如扩散给唤雷加范围）。
 * 平衡调整方案（2026-12-09）：valueIn、valueOut 是连段内、连段外的合计，value 是当前用的那一个，
 * 由 {@link Families#refresh} 按玩家的当前连段族切换；tuning 是配装选定的变体（连段族、窗口、溢出折算）。
 */
public final class EffectInstance {
    public final Dlc3Data.EffectDef def;
    public int tier;
    public double shares;
    public double value;
    /** 连段内、连段外的合计（不分内外的效果两者相同）。 */
    public double valueIn;
    public double valueOut;
    /** 配装选定的变体；连段族、增益窗口与溢出窗口按它。 */
    public final Dlc3Data.Tuning tuning;
    /** 来源说明，供 /dlc3 profile 显示。 */
    public final List<String> sources = new ArrayList<>(1);
    public final List<EffectInstance> merged = new ArrayList<>(0);
    private JsonObject params;
    // 参数会被无条件合并改写，派生标志也要一同刷新。
    boolean hasCost;
    boolean deferredCost;
    boolean oncePerSa;
    boolean directOnly;
    boolean flatBonus;
    double armSeconds;

    private void setParams(JsonObject params) {
        this.params = params;
        hasCost = params.has("cost") || params.has("food_cost") || params.has("xp_cost") || params.has("item_cost");
        deferredCost = com.tonywww.sdbf_dlc3_tetra.effect.Costs.deferred(params);
        oncePerSa = params.has("once_per_sa") && params.get("once_per_sa").getAsBoolean();
        if ("conditional_bonus".equals(def.kind())) {
            directOnly = params.has("direct_only") && params.get("direct_only").getAsBoolean();
            flatBonus = !params.has("per_effect") && !params.has("scale_by_enchant")
                    && !params.has("scale_by_curse_count") && !params.has("scale_by_enchant_count");
        }
        armSeconds = params.has("arm_seconds") ? params.get("arm_seconds").getAsDouble() : 0;
    }

    EffectInstance(Dlc3Data.EffectDef def, Dlc3Data.Tuning tuning) {
        this.def = def;
        setParams(def.params());
        this.tuning = tuning;
    }

    void add(int tier, double shares, double value, double valueOut, String source) {
        this.tier = Math.max(this.tier, tier);
        this.shares += shares;
        this.valueIn += value;
        this.valueOut += valueOut;
        this.value = this.valueIn;
        this.sources.add(source);
    }

    /** 并入：把另一条效果的连段内外数值加进来。 */
    void absorb(EffectInstance other) {
        valueIn += other.valueIn;
        valueOut += other.valueOut;
        value = valueIn;
    }

    /** 数值按比例缩放（诅咒层、同组上限）。 */
    void scale(double factor) {
        valueIn *= factor;
        valueOut *= factor;
        value *= factor;
    }

    /** 数值上限（cap_value）。 */
    void cap(double max) {
        valueIn = Math.min(valueIn, max);
        valueOut = Math.min(valueOut, max);
        value = Math.min(value, max);
    }

    /** 分连段内外的效果。 */
    public boolean hasFamily() {
        return tuning != null && tuning.hasFamily();
    }

    /** 合入额外参数（不改效果定义本身）。 */
    void mergeParams(JsonObject extra) {
        if (extra == null || extra.size() == 0) return;
        JsonObject copy = params.deepCopy();
        for (Map.Entry<String, JsonElement> e : extra.entrySet()) {
            copy.add(e.getKey(), e.getValue().deepCopy());
        }
        setParams(copy);
    }

    /** 生效时用的参数：效果定义的参数，加上并入项合进来的参数。 */
    public JsonObject params() {
        return params;
    }

    public String id() {
        return def.id();
    }
}

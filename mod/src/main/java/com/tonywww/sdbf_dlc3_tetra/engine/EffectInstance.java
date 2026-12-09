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
 */
public final class EffectInstance {
    public final Dlc3Data.EffectDef def;
    public int tier;
    public double shares;
    public double value;
    /** 来源说明，供 /dlc3 profile 显示。 */
    public final List<String> sources = new ArrayList<>();
    public final List<EffectInstance> merged = new ArrayList<>();
    private JsonObject params;

    EffectInstance(Dlc3Data.EffectDef def) {
        this.def = def;
        this.params = def.params();
    }

    void add(int tier, double shares, double value, String source) {
        this.tier = Math.max(this.tier, tier);
        this.shares += shares;
        this.value += value;
        this.sources.add(source);
    }

    /** 合入额外参数（不改效果定义本身）。 */
    void mergeParams(JsonObject extra) {
        if (extra == null || extra.size() == 0) return;
        JsonObject copy = params.deepCopy();
        for (Map.Entry<String, JsonElement> e : extra.entrySet()) {
            copy.add(e.getKey(), e.getValue().deepCopy());
        }
        params = copy;
    }

    /** 生效时用的参数：效果定义的参数，加上并入项合进来的参数。 */
    public JsonObject params() {
        return params;
    }

    public String id() {
        return def.id();
    }
}

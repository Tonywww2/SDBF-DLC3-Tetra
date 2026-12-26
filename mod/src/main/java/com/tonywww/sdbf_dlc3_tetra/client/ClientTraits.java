package com.tonywww.sdbf_dlc3_tetra.client;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;

import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.zip.GZIPInputStream;

/**
 * 客户端的材料词条表（物品提示、JEI 材料页与 JEI 部件改造页），由服务端在登录和数据重载时发来。
 * 单人游戏里与服务端同一进程，所以单独存放，不碰 {@link Dlc3Data}。
 */
public final class ClientTraits {
    public record ModEffect(String id, String kind, int setPieces, String trigger, double cooldown,
                            boolean defensive, boolean perLevel, boolean singlePerBody, boolean capped,
                            double[] values, double[] valuesOut, String attribute, String operation,
                            double duration, double interval, List<String> categories, String cost,
                            int foodCost, List<String> requiresTraits, List<String> requiresItems,
                            List<String> requiresImprovements, List<String> conditions) {
        /** 按改造等级取数值；打磨线（perLevel）按 min(level, 4) 取档并乘以等级。 */
        public double valueForLevel(int level) {
            if (values == null) return Double.NaN;
            int tier = perLevel ? Math.max(1, Math.min(level, 4)) : level;
            if (tier < 1 || tier > 4) return Double.NaN;
            double v = values[tier];
            return Double.isFinite(v) ? (perLevel ? v * level : v) : Double.NaN;
        }

        public double valueOutForLevel(int level) {
            if (valuesOut == null) return valueForLevel(level);
            int tier = perLevel ? Math.max(1, Math.min(level, 4)) : level;
            if (tier < 1 || tier > 4) return Double.NaN;
            double v = valuesOut[tier];
            return Double.isFinite(v) ? (perLevel ? v * level : v) : valueForLevel(level);
        }
    }

    public record ModMeta(String system, List<ModEffect> effects) {}

    private static final AtomicInteger REVISION = new AtomicInteger();
    private static final List<Runnable> LISTENERS = new CopyOnWriteArrayList<>();

    private static volatile Map<String, Map<String, List<Dlc3Data.TraitRef>>> traits = Map.of();
    private static volatile Map<String, String> names = Map.of();
    /** 词条按「t|词条|配装位」查找，改造按原始 key 查找，值为触发和冷却秒数。 */
    private static volatile Map<String, String[]> info = Map.of();
    private static volatile Map<String, String[]> improvements = Map.of();
    private static volatile Map<String, Double> tribulation = Map.of();
    private static volatile Map<String, ModMeta> modEffects = Map.of();
    /** 部件位 → 材料 key → 词条与子效果数值，交给 {@link MaterialIndex} 对上原料；不在世界里时为 null。 */
    private static volatile JsonObject materialSlots;

    public static int revision() {
        return REVISION.get();
    }

    public static void addReloadListener(Runnable listener) {
        LISTENERS.add(listener);
    }

    /** 词条在某配装位上的触发与冷却，没有时为 null。 */
    public static String[] traitInfo(String trait, String slot) {
        return info.get("t|" + trait + "|" + slot);
    }

    /** 改造（按 key 前缀匹配）的触发与冷却，没有时为 null。 */
    public static String[] improvementInfo(String key) {
        var index = improvements;
        String[] best = index.get(key);
        if (best != null) return best;
        int bestLength = -1;
        for (Map.Entry<String, String[]> e : index.entrySet()) {
            String prefix = e.getKey();
            if (prefix.length() > bestLength && key.startsWith(prefix)) {
                best = e.getValue();
                bestLength = prefix.length();
            }
        }
        return best;
    }

    /** 改造的完整效果元数据（精确或最长前缀匹配），没有时为 null。 */
    public static ModMeta modMeta(String key) {
        var index = modEffects;
        ModMeta best = index.get(key);
        if (best != null) return best;
        int bestLength = -1;
        for (Map.Entry<String, ModMeta> e : index.entrySet()) {
            String prefix = e.getKey();
            if (prefix.endsWith("/*")) continue;
            if (prefix.length() > bestLength && key.startsWith(prefix)) {
                best = e.getValue();
                bestLength = prefix.length();
            }
        }
        return best;
    }

    /** 通用护甲纹饰套装回退（2 件/4 件减伤）。 */
    public static ModMeta generalTrimMeta() {
        return modEffects.get("armor/dlc3_trim/*");
    }

    /** 渡劫成功率（0–1），没有时为 -1。 */
    public static double tribulationRate(String schematicPath) {
        Double v = tribulation.get(schematicPath);
        return v == null ? -1 : v;
    }

    public static List<Dlc3Data.TraitRef> traits(String slot, String materialKey) {
        return traits.getOrDefault(slot, Map.of()).getOrDefault(materialKey, List.of());
    }

    public static String name(String trait) {
        return names.getOrDefault(trait, trait);
    }

    public static JsonObject materialSlots() {
        return materialSlots;
    }

    public static void clear() {
        names = Map.of();
        traits = Map.of();
        info = Map.of();
        improvements = Map.of();
        tribulation = Map.of();
        modEffects = Map.of();
        materialSlots = null;
        updateMaterialPages(null);
        bump();
    }

    public static void load(byte[] payload) {
        if (payload.length == 0) return;
        try (InputStreamReader reader = new InputStreamReader(new GZIPInputStream(new ByteArrayInputStream(payload)),
                StandardCharsets.UTF_8)) {
            JsonObject root = JsonParser.parseReader(reader).getAsJsonObject();
            Map<String, String> n = new HashMap<>();
            root.getAsJsonObject("names").entrySet().forEach(e -> n.put(e.getKey(), e.getValue().getAsString()));
            Map<String, Map<String, List<Dlc3Data.TraitRef>>> t = new HashMap<>();
            for (Map.Entry<String, JsonElement> slot : root.getAsJsonObject("slots").entrySet()) {
                Map<String, List<Dlc3Data.TraitRef>> byMaterial = new HashMap<>();
                for (Map.Entry<String, JsonElement> m : slot.getValue().getAsJsonObject().entrySet()) {
                    List<Dlc3Data.TraitRef> refs = new ArrayList<>();
                    for (JsonElement el : m.getValue().getAsJsonArray()) {
                        var arr = el.getAsJsonArray();
                        refs.add(new Dlc3Data.TraitRef(slot.getKey(), arr.get(0).getAsString(), arr.get(1).getAsInt(),
                                "offense", List.of(), ""));
                    }
                    byMaterial.put(m.getKey(), List.copyOf(refs));
                }
                t.put(slot.getKey(), byMaterial);
            }
            Map<String, String[]> i = new HashMap<>();
            Map<String, String[]> byImprovement = new HashMap<>();
            if (root.has("info")) {
                for (Map.Entry<String, JsonElement> e : root.getAsJsonObject("info").entrySet()) {
                    var arr = e.getValue().getAsJsonArray();
                    String[] value = {arr.get(0).getAsString(), Double.toString(arr.get(1).getAsDouble())};
                    if (e.getKey().startsWith("i|")) byImprovement.put(e.getKey().substring(2), value);
                    else i.put(e.getKey(), value);
                }
            }
            Map<String, Double> trib = new HashMap<>();
            if (root.has("tribulation")) {
                for (Map.Entry<String, JsonElement> e : root.getAsJsonObject("tribulation").entrySet()) {
                    trib.put(e.getKey(), e.getValue().getAsDouble());
                }
            }
            Map<String, ModMeta> mods = new HashMap<>();
            if (root.has("modEffects")) {
                for (Map.Entry<String, JsonElement> e : root.getAsJsonObject("modEffects").entrySet()) {
                    JsonObject meta = e.getValue().getAsJsonObject();
                    String sys = meta.has("sys") ? meta.get("sys").getAsString() : "";
                    List<ModEffect> list = new ArrayList<>();
                    if (meta.has("effects")) {
                        for (JsonElement el : meta.getAsJsonArray("effects")) {
                            list.add(parseModEffect(el.getAsJsonObject()));
                        }
                    }
                    mods.put(e.getKey(), new ModMeta(sys, List.copyOf(list)));
                }
            }
            names = n;
            traits = t;
            info = i;
            improvements = byImprovement;
            tribulation = trib;
            modEffects = mods;
            materialSlots = root.getAsJsonObject("slots");
            updateMaterialPages(materialSlots);
            bump();
        } catch (IOException | RuntimeException e) {
            SdbfDlc3Tetra.LOGGER.error("DLC3：物品提示数据读取失败", e);
        }
    }

    private static ModEffect parseModEffect(JsonObject o) {
        return new ModEffect(
                str(o, "id", ""),
                str(o, "kind", ""),
                o.has("pieces") ? o.get("pieces").getAsInt() : 0,
                str(o, "trigger", "passive"),
                o.has("cd") ? o.get("cd").getAsDouble() : 0,
                bool(o, "def"),
                bool(o, "perLvl"),
                bool(o, "single"),
                bool(o, "capped"),
                tierArray(o, "v"),
                tierArray(o, "vOut"),
                str(o, "attr", null),
                str(o, "op", null),
                o.has("dur") ? o.get("dur").getAsDouble() : 0,
                o.has("interval") ? o.get("interval").getAsDouble() : 0,
                stringList(o, "cats"),
                str(o, "cost", null),
                o.has("food") ? o.get("food").getAsInt() : 0,
                stringList(o, "reqT"),
                stringList(o, "reqI"),
                stringList(o, "reqImp"),
                stringList(o, "conds")
        );
    }

    private static double[] tierArray(JsonObject o, String key) {
        if (!o.has(key) || !o.get(key).isJsonArray()) return null;
        JsonArray arr = o.getAsJsonArray(key);
        double[] out = new double[5];
        Arrays.fill(out, Double.NaN);
        for (int i = 0; i < Math.min(4, arr.size()); i++) {
            JsonElement el = arr.get(i);
            if (!el.isJsonNull()) out[i + 1] = el.getAsDouble();
        }
        return out;
    }

    private static List<String> stringList(JsonObject o, String key) {
        if (!o.has(key) || !o.get(key).isJsonArray()) return List.of();
        List<String> out = new ArrayList<>();
        for (JsonElement el : o.getAsJsonArray(key)) out.add(el.getAsString());
        return List.copyOf(out);
    }

    private static String str(JsonObject o, String key, String fallback) {
        return o.has(key) && !o.get(key).isJsonNull() ? o.get(key).getAsString() : fallback;
    }

    private static boolean bool(JsonObject o, String key) {
        return o.has(key) && o.get(key).getAsBoolean();
    }

    private static void bump() {
        REVISION.incrementAndGet();
        for (Runnable listener : LISTENERS) {
            try {
                listener.run();
            } catch (RuntimeException ex) {
                SdbfDlc3Tetra.LOGGER.warn("DLC3：客户端数据更新监听回调异常", ex);
            }
        }
    }

    // 旧版主包不提供 JEI 扩展接口。保留原物品提示，不让可选客户端页面阻塞登录。
    static void updateMaterialPages(JsonObject slots) {
        try {
            com.tonywww.slashblade_sendims.api.MaterialTraitPages.register(
                    slots == null ? List::of : () -> MaterialGuide.collect(slots));
        } catch (NoClassDefFoundError missing) {
            if (!"com/tonywww/slashblade_sendims/api/MaterialTraitPages".equals(missing.getMessage())) throw missing;
            if (slots != null) SdbfDlc3Tetra.LOGGER.warn("DLC3：当前主包尚无材料词条页接口，请更新 slashblade_sendims");
        }
    }

    private ClientTraits() {
    }
}

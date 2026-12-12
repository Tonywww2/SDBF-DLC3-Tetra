package com.tonywww.sdbf_dlc3_tetra.client;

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
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.zip.GZIPInputStream;

/**
 * 客户端的材料词条表（只用于物品提示），由服务端在登录和数据重载时发来。
 * 单人游戏里与服务端同一进程，所以单独存放，不碰 {@link Dlc3Data}。
 */
public final class ClientTraits {
    private static volatile Map<String, Map<String, List<Dlc3Data.TraitRef>>> traits = Map.of();
    private static volatile Map<String, String> names = Map.of();
    /** 词条按「t|词条|配装位」查找，改造按原始 key 查找，值为触发和冷却秒数。 */
    private static volatile Map<String, String[]> info = Map.of();
    private static volatile Map<String, String[]> improvements = Map.of();

    /** 词条在某配装位上的触发与冷却，没有时为 null。 */
    public static String[] traitInfo(String trait, String slot) {
        return info.get("t|" + trait + "|" + slot);
    }

    /** 改造（按 key 前缀匹配）的触发与冷却，没有时为 null。 */
    public static String[] improvementInfo(String key) {
        var index = improvements;
        String[] best = index.get(key);
        if (best != null) return best;
        // 通配改造沿用最长前缀规则，去除 i| 前缀的工作已在数据同步时完成。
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

    public static List<Dlc3Data.TraitRef> traits(String slot, String materialKey) {
        return traits.getOrDefault(slot, Map.of()).getOrDefault(materialKey, List.of());
    }

    public static String name(String trait) {
        return names.getOrDefault(trait, trait);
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
            names = n;
            traits = t;
            info = i;
            improvements = byImprovement;
        } catch (IOException | RuntimeException e) {
            SdbfDlc3Tetra.LOGGER.error("DLC3：物品提示数据读取失败", e);
        }
    }

    private ClientTraits() {
    }
}

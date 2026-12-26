package com.tonywww.sdbf_dlc3_tetra.data;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonPrimitive;
import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.engine.LoadoutParser;
import com.tonywww.sdbf_dlc3_tetra.engine.ProfileCache;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.packs.resources.ResourceManager;
import net.minecraft.server.packs.resources.SimpleJsonResourceReloadListener;
import net.minecraft.util.profiling.ProfilerFiller;
import net.minecraftforge.event.AddReloadListenerEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * 读取 data/&lt;命名空间&gt;/dlc3/ 下的 balance、entries、material_traits 与 effects/*。
 * 字段或引用有错时写日志并跳过那一条，其余照常生效。
 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID)
public final class Dlc3DataLoader extends SimpleJsonResourceReloadListener {
    private static final Gson GSON = new GsonBuilder().create();

    public Dlc3DataLoader() {
        super(GSON, "dlc3");
    }

    @SubscribeEvent
    public static void onAddReloadListener(AddReloadListenerEvent event) {
        event.addListener(new Dlc3DataLoader());
    }

    @Override
    protected void apply(Map<ResourceLocation, JsonElement> files, ResourceManager manager, ProfilerFiller profiler) {
        List<String> errors = new ArrayList<>();
        Dlc3Data.Balance balance = Dlc3Data.Balance.EMPTY;
        Map<String, Dlc3Data.EntryDef> entries = new LinkedHashMap<>();
        Map<String, String> comboToEntry = new HashMap<>();
        Map<String, String> comboToFamily = new HashMap<>();
        Map<String, Map<String, List<Dlc3Data.TraitRef>>> traits = new HashMap<>();
        Map<String, String> traitNames = new HashMap<>();
        Map<String, Dlc3Data.MaterialInfo> materials = new HashMap<>();
        List<Dlc3Data.EffectDef> effects = new ArrayList<>();
        Map<String, Double> tribulation = new HashMap<>();

        for (Map.Entry<ResourceLocation, JsonElement> file : files.entrySet()) {
            String path = file.getKey().getPath();
            try {
                JsonObject json = file.getValue().getAsJsonObject();
                if (path.equals("balance")) {
                    balance = parseBalance(json);
                } else if (path.equals("entries")) {
                    parseEntries(json, entries, comboToEntry, comboToFamily);
                } else if (path.equals("material_traits")) {
                    parseTraits(json, traits, traitNames, materials);
                } else if (path.equals("tribulation")) {
                    json.entrySet().forEach(e -> tribulation.put(e.getKey(), e.getValue().getAsDouble()));
                } else if (path.startsWith("effects/")) {
                    parseEffects(file.getKey(), json, effects, errors);
                } else if (path.equals("rift")) {
                    com.tonywww.sdbf_dlc3_tetra.rift.RiftConfig.set(com.tonywww.sdbf_dlc3_tetra.rift.RiftConfig.parse(json));
                }
            } catch (RuntimeException e) {
                errors.add(file.getKey() + ": " + e.getMessage());
            }
        }

        Map<String, Dlc3Data.EffectDef> byId = new LinkedHashMap<>();
        Map<String, List<Dlc3Data.EffectDef>> byTrait = new HashMap<>();
        Map<String, List<Dlc3Data.EffectDef>> byImprovement = new HashMap<>();
        Map<String, List<Dlc3Data.EffectDef>> byItem = new HashMap<>();
        Map<String, List<Dlc3Data.EffectDef>> bySet = new HashMap<>();
        for (Dlc3Data.EffectDef def : effects) {
            if (byId.put(def.id(), def) != null) {
                errors.add("效果 id 重复：" + def.id());
            }
            if (def.entry() != null && !entries.containsKey(def.entry())) {
                errors.add(def.id() + "：未知入口 " + def.entry());
            }
            Map<String, List<Dlc3Data.EffectDef>> index = switch (def.sourceType()) {
                case "trait" -> byTrait;
                case "improvement" -> byImprovement;
                case "item" -> byItem;
                case "set" -> bySet;
                default -> null;
            };
            if (index == null) {
                errors.add(def.id() + "：未知来源类型 " + def.sourceType());
                continue;
            }
            if (def.sourceType().equals("trait") && !traitNames.containsKey(def.sourceKey())) {
                errors.add(def.id() + "：材料词条表里没有词条 " + def.sourceKey());
            }
            for (String key : def.sourceKeys()) {
                index.computeIfAbsent(key, k -> new ArrayList<>()).add(def);
            }
        }
        for (Dlc3Data.EffectDef def : effects) {
            for (String target : def.mergeTargets()) {
                if (!byId.containsKey(target)) errors.add(def.id() + "：并入目标不存在 " + target);
            }
            if (def.params().has("after")) {
                def.params().getAsJsonArray("after").forEach(x -> {
                    if (!byId.containsKey(x.getAsString())) errors.add(def.id() + "：after 指向的效果不存在 " + x.getAsString());
                });
            }
            if (def.params().has("also_entries")) {
                def.params().getAsJsonArray("also_entries").forEach(x -> {
                    if (!entries.containsKey(x.getAsString())) errors.add(def.id() + "：also_entries 有未知入口 " + x.getAsString());
                });
            }
            if (def.kind().equals("modifier") && !(def.params().has("target") && def.params().has("param") && def.params().has("add"))) {
                errors.add(def.id() + "：modifier 缺 target、param 或 add");
            }
        }

        Dlc3Data.set(new Dlc3Data(balance, entries, comboToEntry, Map.copyOf(comboToFamily), traits, traitNames, materials, byId,
                byTrait, byImprovement, byItem, bySet,
                clientPayload(traits, traitNames, byId, byTrait, byImprovement, bySet, entries, balance, tribulation),
                Map.copyOf(tribulation)));
        ProfileCache.invalidateAll();
        SdbfDlc3Tetra.LOGGER.info("DLC3 数据：入口 {}，材料 {}，效果 {}", entries.size(), materials.size(), byId.size());
        errors.forEach(e -> SdbfDlc3Tetra.LOGGER.error("DLC3 数据错误：{}", e));
    }

    private static final String[] TOOLTIP_SLOTS = {"blade_material", "handle_material", "scabbard_material", "tsuba_material",
            "wrap", "socket"};

    /** 物品提示里代表一个词条（在某配装位上）或一项改造的效果：份额最大的那条，没有份额时取第一条。 */
    private static Dlc3Data.EffectDef primary(List<Dlc3Data.EffectDef> defs, String slot) {
        Dlc3Data.EffectDef best = null;
        for (Dlc3Data.EffectDef def : defs) {
            if (slot != null && !def.slots().isEmpty() && !def.slots().contains(slot)) continue;
            if (best == null || def.share() > best.share()) best = def;
        }
        return best;
    }

    private static com.google.gson.JsonArray describe(Dlc3Data.EffectDef def, Map<String, Dlc3Data.EffectDef> byId,
                                                      Map<String, Dlc3Data.EntryDef> entries) {
        com.google.gson.JsonArray arr = new com.google.gson.JsonArray();
        String trigger = "passive";
        if (!def.mergeTargets().isEmpty()) {
            Dlc3Data.EffectDef target = byId.get(def.mergeTargets().get(0));
            trigger = "merge:" + (target == null ? def.mergeTargets().get(0) : target.name());
        } else if (def.entry() != null) {
            Dlc3Data.EntryDef entry = entries.get(def.entry());
            trigger = entry == null ? def.entry() : entry.id();
        } else if (def.active()) {
            trigger = "active";
        }
        arr.add(trigger);
        arr.add(def.cooldownSeconds());
        return arr;
    }

    // 每项存储 [部位折算值, 连段外值, 冷却]。保留所有子效果，材料页不能只取代表项。
    private static JsonObject materialEffects(Dlc3Data.TraitRef ref, Dlc3Data.Balance balance,
            Map<String, List<Dlc3Data.EffectDef>> byTrait, Map<String, Dlc3Data.EffectDef> byId) {
        JsonObject result = new JsonObject();
        String slot = LoadoutParser.balanceSlot(ref.slot());
        int shares = LoadoutParser.materialShares(balance, ref);
        for (var def : byTrait.getOrDefault(ref.trait(), List.of())) {
            if (!def.slots().isEmpty() && !def.slots().contains(slot)) continue;
            if (!Double.isFinite(def.value(ref.tier()))) continue;
            double factor = def.share() > 0 ? shares / def.share() : 1;
            double cooldown = def.cooldownSeconds();
            if (def.flag("host_if_absent") && !def.mergeTargets().isEmpty()) {
                var host = byId.get(def.mergeTargets().get(0));
                if (host != null) cooldown = host.cooldownSeconds();
            }
            JsonArray stats = new JsonArray();
            stats.add(def.value(ref.tier()) * factor);
            stats.add(def.tuning().valueOut(ref.tier()) * factor);
            stats.add(cooldown);
            result.add(def.id(), stats);
        }
        return result;
    }

    private static boolean hasDisplayableValue(String kind) {
        return switch (kind) {
            case "defense", "guard", "attribute", "attribute_window", "buff_window", "conditional_bonus",
                    "merge_hit", "next_hit", "sa_followup", "shield", "periodic_shield", "heal",
                    "periodic_heal", "retaliate_heal", "vulnerable", "armor_shred", "periodic_block",
                    "heal_penalty", "active" -> true;
            default -> false;
        };
    }

    private static JsonObject modEffectJson(Dlc3Data.EffectDef def, Map<String, Dlc3Data.EffectDef> byId,
                                            Map<String, Dlc3Data.EntryDef> entries) {
        JsonObject o = new JsonObject();
        o.addProperty("id", def.id());
        o.addProperty("kind", def.kind());
        if (def.setPieces() > 0) o.addProperty("pieces", def.setPieces());
        String trigger = describe(def, byId, entries).get(0).getAsString();
        if ("passive".equals(trigger) && def.params().has("after")) {
            JsonArray after = def.params().getAsJsonArray("after");
            if (after.size() > 0) {
                Dlc3Data.EffectDef host = byId.get(after.get(0).getAsString());
                trigger = "after:" + (host == null ? after.get(0).getAsString() : host.name());
            }
        }
        o.addProperty("trigger", trigger);
        if (def.cooldownSeconds() > 0) o.addProperty("cd", def.cooldownSeconds());
        if (def.defensive()) o.addProperty("def", true);
        if (def.flag("per_level")) o.addProperty("perLvl", true);
        if (def.flag("single_per_body")) o.addProperty("single", true);
        if (def.flag("capped")) o.addProperty("capped", true);
        if (hasDisplayableValue(def.kind())) {
            JsonArray vals = new JsonArray();
            JsonArray valsOut = new JsonArray();
            boolean anyDiff = false;
            boolean anyVal = false;
            for (int tier = 1; tier <= 4; tier++) {
                double v = def.value(tier);
                double vo = def.tuning().valueOut(tier);
                if (Double.isFinite(v)) {
                    vals.add(v);
                    anyVal = true;
                } else {
                    vals.add((Number) null);
                }
                if (Double.isFinite(vo)) {
                    valsOut.add(vo);
                    if (Double.isFinite(v) && Math.abs(v - vo) > 1e-9) anyDiff = true;
                } else {
                    valsOut.add((Number) null);
                }
            }
            if (anyVal) {
                o.add("v", vals);
                if (anyDiff) o.add("vOut", valsOut);
            }
        }
        JsonObject p = def.params();
        if (p.has("attribute")) o.addProperty("attr", p.get("attribute").getAsString());
        if (p.has("operation")) o.addProperty("op", p.get("operation").getAsString());
        if (p.has("duration") && p.get("duration").isJsonPrimitive()) o.addProperty("dur", p.get("duration").getAsDouble());
        else if (p.has("window") && p.get("window").isJsonPrimitive()) o.addProperty("dur", p.get("window").getAsDouble());
        if (p.has("interval") && p.get("interval").isJsonPrimitive()) o.addProperty("interval", p.get("interval").getAsDouble());
        if (p.has("categories") && p.get("categories").isJsonArray()) o.add("cats", p.get("categories").deepCopy());
        if (p.has("cost") && p.get("cost").isJsonObject()) {
            JsonObject c = p.getAsJsonObject("cost");
            if (c.has("id") && c.has("amount")) {
                o.addProperty("cost", c.get("id").getAsString() + ":" + c.get("amount").getAsInt());
            }
        }
        if (p.has("food_cost") && p.get("food_cost").isJsonPrimitive()) o.addProperty("food", p.get("food_cost").getAsInt());
        if (p.has("requires_traits") && p.get("requires_traits").isJsonArray()) o.add("reqT", p.get("requires_traits").deepCopy());
        if (p.has("requires_items") && p.get("requires_items").isJsonArray()) o.add("reqI", p.get("requires_items").deepCopy());
        if (p.has("requires_improvements") && p.get("requires_improvements").isJsonArray()) {
            o.add("reqImp", p.get("requires_improvements").deepCopy());
        }
        if (!def.conditions().isEmpty()) {
            JsonArray conds = new JsonArray();
            for (Dlc3Data.Condition c : def.conditions()) conds.add(c.type());
            o.add("conds", conds);
        }
        return o;
    }

    /**
     * 物品提示与 JEI 用：部件位 → 材料 key → [[词条, 档, JEI 子效果]]、词条名、触发与冷却、渡劫成功率与改造元数据。
     * gzip 压缩后随登录与重载发给客户端。
     */
    private static byte[] clientPayload(Map<String, Map<String, List<Dlc3Data.TraitRef>>> traits, Map<String, String> names,
                                        Map<String, Dlc3Data.EffectDef> byId, Map<String, List<Dlc3Data.EffectDef>> byTrait,
                                        Map<String, List<Dlc3Data.EffectDef>> byImprovement, Map<String, List<Dlc3Data.EffectDef>> bySet,
                                        Map<String, Dlc3Data.EntryDef> entries, Dlc3Data.Balance balance,
                                        Map<String, Double> tribulation) {
        JsonObject root = new JsonObject();
        JsonObject info = new JsonObject();
        for (Map.Entry<String, List<Dlc3Data.EffectDef>> e : byTrait.entrySet()) {
            for (String slot : TOOLTIP_SLOTS) {
                Dlc3Data.EffectDef def = primary(e.getValue(), slot);
                if (def != null) info.add("t|" + e.getKey() + "|" + slot, describe(def, byId, entries));
            }
        }
        for (Map.Entry<String, List<Dlc3Data.EffectDef>> e : byImprovement.entrySet()) {
            Dlc3Data.EffectDef def = primary(e.getValue(), null);
            if (def != null) info.add("i|" + e.getKey(), describe(def, byId, entries));
        }
        root.add("info", info);
        JsonObject n = new JsonObject();
        names.forEach(n::addProperty);
        root.add("names", n);
        JsonObject slots = new JsonObject();
        traits.forEach((slot, byMaterial) -> {
            JsonObject m = new JsonObject();
            byMaterial.forEach((material, refs) -> {
                com.google.gson.JsonArray arr = new com.google.gson.JsonArray();
                for (Dlc3Data.TraitRef ref : refs) {
                    com.google.gson.JsonArray t = new com.google.gson.JsonArray();
                    t.add(ref.trait());
                    t.add(ref.tier());
                    t.add(materialEffects(ref, balance, byTrait, byId));
                    arr.add(t);
                }
                m.add(material, arr);
            });
            slots.add(slot, m);
        });
        root.add("slots", slots);
        JsonObject trib = new JsonObject();
        tribulation.forEach(trib::addProperty);
        root.add("tribulation", trib);
        JsonObject modEffects = new JsonObject();
        Map<String, List<Dlc3Data.EffectDef>> allModDefs = new LinkedHashMap<>();
        byImprovement.forEach((k, list) -> allModDefs.computeIfAbsent(k, ignored -> new ArrayList<>()).addAll(list));
        bySet.forEach((k, list) -> allModDefs.computeIfAbsent("armor/dlc3_trim/" + k, ignored -> new ArrayList<>()).addAll(list));
        for (Map.Entry<String, List<Dlc3Data.EffectDef>> e : allModDefs.entrySet()) {
            List<Dlc3Data.EffectDef> defs = e.getValue();
            if (defs.isEmpty()) continue;
            JsonObject meta = new JsonObject();
            meta.addProperty("sys", defs.get(0).system());
            JsonArray arr = new JsonArray();
            for (Dlc3Data.EffectDef def : defs) arr.add(modEffectJson(def, byId, entries));
            meta.add("effects", arr);
            modEffects.add(e.getKey(), meta);
        }
        root.add("modEffects", modEffects);
        try (java.io.ByteArrayOutputStream bytes = new java.io.ByteArrayOutputStream();
             java.util.zip.GZIPOutputStream gzip = new java.util.zip.GZIPOutputStream(bytes)) {
            gzip.write(GSON.toJson(root).getBytes(java.nio.charset.StandardCharsets.UTF_8));
            gzip.finish();
            return bytes.toByteArray();
        } catch (java.io.IOException e) {
            return new byte[0];
        }
    }

    private static Dlc3Data.Balance parseBalance(JsonObject json) {
        Map<Integer, Dlc3Data.Group> groups = new HashMap<>();
        for (Map.Entry<String, JsonElement> e : json.getAsJsonObject("groups").entrySet()) {
            JsonObject g = e.getValue().getAsJsonObject();
            groups.put(Integer.parseInt(e.getKey()), new Dlc3Data.Group(
                    g.get("unit").getAsDouble(), g.get("defense_unit").getAsDouble(), g.get("cap").getAsDouble(),
                    g.get("baseline_output").getAsDouble(), g.get("armor_ratio").getAsDouble(),
                    g.get("magic_resistance").getAsDouble(), g.get("reference_attack").getAsDouble()));
        }
        Map<String, Dlc3Data.SlotShare> slots = new HashMap<>();
        for (Map.Entry<String, JsonElement> e : json.getAsJsonObject("slots").entrySet()) {
            JsonObject s = e.getValue().getAsJsonObject();
            slots.put(e.getKey(), new Dlc3Data.SlotShare(s.get("offense").getAsInt(), s.get("defense").getAsInt()));
        }
        Map<String, Double> rank = new HashMap<>();
        if (json.has("rank_bonus")) {
            json.getAsJsonObject("rank_bonus").entrySet().forEach(e -> rank.put(e.getKey(), e.getValue().getAsDouble()));
        }
        return new Dlc3Data.Balance(groups, slots, json.get("overflow_window_seconds").getAsDouble(),
                json.get("secondary_target_cap").getAsDouble(), rank);
    }

    private static void parseEntries(JsonObject json, Map<String, Dlc3Data.EntryDef> entries, Map<String, String> comboToEntry,
                                     Map<String, String> comboToFamily) {
        for (JsonElement el : json.getAsJsonArray("entries")) {
            JsonObject e = el.getAsJsonObject();
            String id = e.get("id").getAsString();
            double freq = e.get("frequency").isJsonNull() ? 0 : e.get("frequency").getAsDouble();
            entries.put(id, new Dlc3Data.EntryDef(id, e.get("name").getAsString(), freq, e.get("k").getAsDouble()));
            for (JsonElement c : e.getAsJsonArray("combos")) {
                comboToEntry.put(c.getAsString(), id);
            }
        }
        if (json.has("families")) {
            for (Map.Entry<String, JsonElement> f : json.getAsJsonObject("families").entrySet()) {
                for (JsonElement c : f.getValue().getAsJsonArray()) comboToFamily.put(c.getAsString(), f.getKey());
            }
        }
    }

    private static void parseTraits(JsonObject json, Map<String, Map<String, List<Dlc3Data.TraitRef>>> traits,
                                    Map<String, String> names, Map<String, Dlc3Data.MaterialInfo> materials) {
        json.getAsJsonObject("traits").entrySet()
                .forEach(e -> names.put(e.getKey(), e.getValue().getAsJsonObject().get("name").getAsString()));
        for (JsonElement el : json.getAsJsonArray("materials")) {
            JsonObject m = el.getAsJsonObject();
            String key = m.get("key").getAsString();
            materials.putIfAbsent(key, new Dlc3Data.MaterialInfo(key, m.get("category").getAsString(),
                    m.get("name").getAsString(), m.get("origin").getAsString(), m.get("group").getAsInt()));
            for (JsonElement t : m.getAsJsonArray("traits")) {
                JsonObject tr = t.getAsJsonObject();
                List<String> tags = new ArrayList<>();
                tr.getAsJsonArray("tags").forEach(x -> tags.add(x.getAsString()));
                Dlc3Data.TraitRef ref = new Dlc3Data.TraitRef(tr.get("slot").getAsString(), tr.get("trait").getAsString(),
                        tr.get("tier").getAsInt(), tr.get("share").getAsString(), List.copyOf(tags),
                        tr.get("system").getAsString());
                traits.computeIfAbsent(ref.slot(), k -> new HashMap<>()).computeIfAbsent(key, k -> new ArrayList<>()).add(ref);
            }
        }
    }

    /** 只转换可原样写回的普通数值，非标准表示和超出范围的整数仍交给 Gson。 */
    private static JsonElement prepareNumbers(JsonElement value) {
        if (value.isJsonObject()) {
            for (var entry : value.getAsJsonObject().entrySet()) {
                entry.setValue(prepareNumbers(entry.getValue()));
            }
        } else if (value.isJsonArray()) {
            var array = value.getAsJsonArray();
            for (int i = 0; i < array.size(); i++) array.set(i, prepareNumbers(array.get(i)));
        } else if (value.isJsonPrimitive() && value.getAsJsonPrimitive().isNumber()) {
            String raw = value.getAsString();
            double d = value.getAsDouble();
            if (d >= Integer.MIN_VALUE && d <= Integer.MAX_VALUE) {
                if (Integer.toString((int) d).equals(raw)) return new JsonPrimitive((int) d);
                if (Double.toString(d).equals(raw)) return new JsonPrimitive(d);
            }
        }
        return value;
    }

    private static void parseEffects(ResourceLocation file, JsonObject json, List<Dlc3Data.EffectDef> out, List<String> errors) {
        String system = json.get("system").getAsString();
        for (JsonElement el : json.getAsJsonArray("effects")) {
            JsonObject e = el.getAsJsonObject();
            try {
                // Gson 默认保留数字原文，getAsDouble 会在每次命中时重新解析。
                if (e.has("params")) prepareNumbers(e.get("params"));
                String merge = str(e, "merge_into", null);
                JsonObject source = e.getAsJsonObject("source");
                String sourceType = source.get("type").getAsString();
                String sourceKey = source.get("key").getAsString();
                List<String> sourceKeys = new ArrayList<>();
                if (source.has("keys")) source.getAsJsonArray("keys").forEach(x -> sourceKeys.add(x.getAsString()));
                else sourceKeys.add(sourceKey);
                int pieces = source.has("pieces") ? source.get("pieces").getAsInt() : 0;
                List<String> slots = new ArrayList<>();
                if (e.has("slots")) e.getAsJsonArray("slots").forEach(x -> slots.add(x.getAsString()));
                List<Dlc3Data.Condition> conditions = conditions(e, "conditions");
                Dlc3Data.Tuning tuning = tuning(e);
                double[] values = tuning.values();
                List<Dlc3Data.Variant> variants = new ArrayList<>();
                if (e.has("variants")) {
                    for (JsonElement ve : e.getAsJsonArray("variants")) {
                        JsonObject v = ve.getAsJsonObject();
                        variants.add(new Dlc3Data.Variant(str(v, "form", null), strings(v, "requires_traits"),
                                strings(v, "requires_improvements"), tuning(v)));
                    }
                }
                out.add(new Dlc3Data.EffectDef(
                        e.get("id").getAsString(), str(e, "name", e.get("id").getAsString()), system, sourceType,
                        sourceKey, List.copyOf(sourceKeys), pieces, List.copyOf(slots), num(e, "share", 0), bool(e, "defensive", false),
                        str(e, "entry", null), num(e, "cooldown", 0), bool(e, "first_hit_only", true),
                        e.get("kind").getAsString(), e.has("params") ? e.getAsJsonObject("params") : new JsonObject(),
                        values, merge == null ? List.of() : List.of(merge.split(",")), conditions, bool(e, "active", false), tuning,
                        List.copyOf(variants)));
            } catch (RuntimeException ex) {
                errors.add(file + " / " + e.get("id") + ": " + ex.getMessage());
            }
        }
    }

    /** 档 → 数值（"1"–"4"），没有的档为 NaN；整个字段没有时为 null。 */
    static double[] tiers(JsonObject o, String key) {
        if (!o.has(key)) return null;
        double[] out = new double[5];
        Arrays.fill(out, Double.NaN);
        for (Map.Entry<String, JsonElement> v : o.getAsJsonObject(key).entrySet()) {
            out[Integer.parseInt(v.getKey())] = v.getValue().getAsDouble();
        }
        return out;
    }

    static List<Dlc3Data.Condition> conditions(JsonObject o, String key) {
        List<Dlc3Data.Condition> out = new ArrayList<>();
        if (o.has(key)) {
            for (JsonElement c : o.getAsJsonArray(key)) {
                JsonObject co = c.getAsJsonObject();
                out.add(new Dlc3Data.Condition(co.get("type").getAsString(), co));
            }
        }
        return List.copyOf(out);
    }

    static List<String> strings(JsonObject o, String key) {
        List<String> out = new ArrayList<>();
        if (o.has(key)) o.getAsJsonArray(key).forEach(x -> out.add(x.getAsString()));
        return List.copyOf(out);
    }

    /** 平衡调整方案的字段：values、values_out、family、window_family、window_out、overflow_base。 */
    static Dlc3Data.Tuning tuning(JsonObject o) {
        double[] values = tiers(o, "values");
        if (values == null) {
            values = new double[5];
            Arrays.fill(values, Double.NaN);
        }
        return new Dlc3Data.Tuning(values, tiers(o, "values_out"), conditions(o, "family"), conditions(o, "window_family"),
                tiers(o, "window_out"), tiers(o, "overflow_base"));
    }

    static String str(JsonObject o, String key, String fallback) {
        return o.has(key) && !o.get(key).isJsonNull() ? o.get(key).getAsString() : fallback;
    }

    static double num(JsonObject o, String key, double fallback) {
        return o.has(key) && !o.get(key).isJsonNull() ? o.get(key).getAsDouble() : fallback;
    }

    static boolean bool(JsonObject o, String key, boolean fallback) {
        return o.has(key) && !o.get(key).isJsonNull() ? o.get(key).getAsBoolean() : fallback;
    }
}

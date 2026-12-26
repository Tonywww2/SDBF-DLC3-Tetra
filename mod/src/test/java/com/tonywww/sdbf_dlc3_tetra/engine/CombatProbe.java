package com.tonywww.sdbf_dlc3_tetra.engine;

import com.tonywww.sdbf_dlc3_tetra.client.ClientTraits;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.data.ProbeData;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import net.minecraft.resources.ResourceLocation;

import java.lang.management.ManagementFactory;
import java.lang.reflect.Method;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Random;
import java.util.Set;
import java.util.TreeSet;
import java.util.function.IntToLongFunction;

/** 使用实际数据加载和战斗结算代码。无客户端、实体或世界，不测 TPS。 */
public final class CombatProbe {
    private static Method build;
    private static Dlc3Data data;
    private static volatile long sink;

    public static void main(String[] args) throws Exception {
        data = ProbeData.load(Path.of(args[0]));
        build = LoadoutParser.class.getDeclaredMethod("build", Dlc3Data.class, List.class, List.class,
                List.class, Map.class, long.class);
        build.setAccessible(true);
        check(!data.effectsById.isEmpty() && !data.comboToEntry.isEmpty(), "empty data");
        List<String> keys = data.effectsByImprovement.keySet().stream().sorted().toList();
        List<Loadout.ImprovementRef> inputs = new ArrayList<>();
        for (int i = 0; i < 20; i++) inputs.add(imp(keys.get(i * keys.size() / 20), 4));
        System.out.printf("effects=%d improvements=%d loadoutChecksum=%016x%n",
                data.effectsById.size(), keys.size(), verifyLoadouts(keys));
        verifySources(keys);
        // 独立 JVM 没有玩家和注册表。只在本次测试数据里去掉显示图标，保留资源、间隔和上限。
        data.effectsById.get("mech_power_hit").params().getAsJsonObject("gain_resource").remove("display");
        Loadout combat = fixture();
        verifyCombat(combat);
        System.out.printf("PASS combat, combo, loadouts, passives=%d%n", combat.passives.size());
        if (args.length > 1 && "--bench".equals(args[1])) benchmark(inputs, combat);
    }

    private static Loadout.ImprovementRef imp(String key, int level) {
        String piece = key.startsWith("armor/") ? "head" : null;
        return new Loadout.ImprovementRef(piece == null ? "blade" : "armor/head", key, level, null, piece, 1);
    }

    private static Loadout parse(List<Loadout.ImprovementRef> improvements, List<String> items) {
        try {
            return (Loadout) build.invoke(null, data, List.of(), improvements, items, Map.of(), 0L);
        } catch (ReflectiveOperationException ex) {
            throw new AssertionError(ex);
        }
    }

    private static long verifyLoadouts(List<String> keys) {
        // 单键、前缀扩展、组合、重复件、无匹配，覆盖每个数据键和四档。
        long hash = 0;
        Random rng = new Random(311);
        for (String key : keys) {
            for (int tier = 1; tier <= 4; tier++) {
                Loadout one = parse(List.of(imp(key, tier)), List.of());
                Loadout longer = parse(List.of(imp(key + "/probe", tier)), List.of());
                check(one.byId.keySet().equals(longer.byId.keySet()), "prefix " + key);
                hash = digest(hash, one);
                hash = digest(hash, longer);
            }
        }
        List<String> items = data.effectsByItem.keySet().stream().sorted().toList();
        for (int i = 0; i < 256; i++) {
            List<Loadout.ImprovementRef> parts = new ArrayList<>();
            List<String> curios = new ArrayList<>();
            for (int j = 0; j < 20; j++) parts.add(imp(keys.get(rng.nextInt(keys.size())), 1 + rng.nextInt(4)));
            parts.add(imp("unknown", 1));
            for (int j = 0; j < 4; j++) curios.add(items.get(rng.nextInt(items.size())));
            hash = digest(hash, parse(parts, curios));
        }
        return hash;
    }

    /** 合成压力输入有意超过正常装备槽位，只核对解析、四档数值、合并及来源，不能用于推断实际伤害。 */
    private static void verifySources(List<String> keys) throws Exception {
        Method withShares = LoadoutParser.class.getDeclaredMethod("withShares", Dlc3Data.class, LoadoutParser.RawTrait.class);
        withShares.setAccessible(true);
        Set<String> missing = new TreeSet<>(data.effectsById.keySet());
        Set<String> items = new TreeSet<>(data.effectsByItem.keySet());
        Set<String> forms = new TreeSet<>();
        for (var d : data.effectsById.values()) {
            if (d.params().has("form")) forms.add(d.params().get("form").getAsString());
            if (d.params().has("requires_items")) {
                for (var key : d.params().getAsJsonArray("requires_items")) {
                    if (!key.getAsString().endsWith("*")) items.add(key.getAsString());
                }
            }
        }
        forms.add("");
        long hash = 0;
        for (int tier = 1; tier <= 4; tier++) {
            var traits = new ArrayList<Loadout.PartTrait>();
            for (String slot : new TreeSet<>(data.traitsBySlot.keySet())) {
                for (String material : new TreeSet<>(data.traitsBySlot.get(slot).keySet())) {
                    for (var ref : data.traits(slot, material)) {
                        var raw = new LoadoutParser.RawTrait(slot, material, ref, Math.max(tier, ref.tier()));
                        traits.add((Loadout.PartTrait) withShares.invoke(null, data, raw));
                    }
                }
            }
            Map<String, Integer> itemTiers = new LinkedHashMap<>();
            for (String item : items) itemTiers.put(item, tier);
            List<Loadout.ImprovementRef> base = new ArrayList<>();
            for (String key : keys) if (!key.startsWith(LoadoutParser.FORM_PREFIX)) base.add(imp(key, tier));
            for (String trim : new TreeSet<>(data.effectsBySet.keySet())) {
                if (trim.equals("*")) continue;
                for (String piece : List.of("head", "chest", "legs", "feet", "feet")) {
                    base.add(new Loadout.ImprovementRef("armor/" + piece, "armor/dlc3_trim/" + trim, tier,
                            "dlc3_trim", piece, piece.equals("feet") ? 0.5 : 1));
                }
            }
            for (String form : forms) {
                var parts = new ArrayList<>(base);
                if (!form.isEmpty()) parts.add(imp(LoadoutParser.FORM_PREFIX + form, tier));
                var result = (Loadout) build.invoke(null, data, traits, parts, List.copyOf(items), itemTiers, 0L);
                missing.removeAll(result.byId.keySet());
                hash = digest(hash, result);
            }
        }
        System.out.printf("sourceCoverage=%d/%d sourceChecksum=%016x missing=%s%n",
                data.effectsById.size() - missing.size(), data.effectsById.size(), hash, missing);
        check(missing.isEmpty(), "effect sources " + missing);
    }

    private static long digest(long hash, Loadout loadout) {
        for (EffectInstance inst : loadout.byId.values()) {
            hash = 31 * hash + inst.id().hashCode();
            hash = 31 * hash + inst.tier;
            hash = 31 * hash + Double.doubleToLongBits(inst.valueIn);
            hash = 31 * hash + Double.doubleToLongBits(inst.valueOut);
            hash = 31 * hash + inst.params().toString().hashCode();
            hash = 31 * hash + inst.sources.hashCode();
        }
        return hash;
    }

    private static EffectInstance instance(String id) {
        var def = data.effectsById.get(id);
        EffectInstance inst = new EffectInstance(def, def.tuning());
        inst.add(4, def.share(), def.value(4), def.tuning().valueOut(4), id);
        return inst;
    }

    private static Loadout fixture() {
        List<EffectInstance> passives = new ArrayList<>();
        data.effectsById.values().stream()
                .filter(d -> d.kind().equals("attribute") && !d.tuning().hasFamily() && !Double.isNaN(d.value(4)))
                .sorted(Comparator.comparing(Dlc3Data.EffectDef::id)).limit(20)
                .forEach(d -> passives.add(instance(d.id())));
        passives.add(instance("metal_sunk_edge"));
        passives.add(instance("fire_hone_lava"));
        passives.add(instance("alch_strength"));
        EffectInstance power = instance("mech_power_hit");
        EffectInstance lunge = instance("phys_lunge");
        Map<String, EffectInstance> byId = new LinkedHashMap<>();
        for (EffectInstance inst : passives) byId.put(inst.id(), inst);
        byId.put(power.id(), power);
        byId.put(lunge.id(), lunge);
        return new Loadout(List.of(), List.of(), Map.of("E01", List.of(power), "E11", List.of(lunge)),
                byId, passives, Map.of(), Map.of(), 0L);
    }

    private static void verifyCombat(Loadout loadout) {
        PlayerState state = new PlayerState();
        EffectInstance silence = instance("trim_silence_4");
        Loadout dark = new Loadout(List.of(), List.of(), Map.of("E13", List.of(silence)),
                Map.of(silence.id(), silence), List.of(), Map.of(), Map.of(), 0L);
        EffectRuntime.fire(null, null, "E13", dark, state);
        check(state.armed.size() == 1 && state.armed.get(0).until() == Scheduler.now() + 40, "silence SA window");
        check(state.notices.drain().isEmpty() && state.ready(silence.id(), Scheduler.now()), "arming is not a hit");
        state.armed.clear();
        check("E02".equals(EntryResolver.entry(ResourceLocation.fromNamespaceAndPath("test", "combo_a1_end23"))), "combo end");
        check(EntryResolver.entry(ResourceLocation.fromNamespaceAndPath("test", "combo_a1_end23x")) == null, "not a suffix");
        for (var c : data.comboToEntry.entrySet()) {
            check(c.getValue().equals(EntryResolver.entry(ResourceLocation.fromNamespaceAndPath("test", c.getKey()))), c.getKey());
        }
        EffectRuntime.fire(null, null, "E01", loadout, state);
        check(state.notices.drain().equals(List.of(loadout.byId.get("mech_power_hit").def.name())), "log actual gain");
        EffectRuntime.fire(null, null, "E01", loadout, state);
        check(state.notices.drain().isEmpty(), "no log for refresh only");
        check(state.resource("mech_power", 0) == 1 && state.resource("mech_power", 100) == 0, "resource interval/expiry");
        state.comboFamily = "A";
        state.lastEntryHit.put("E06", 0L);
        state.lastEntryHit.put("E11", 0L);
        Families.refresh(null, loadout, state, 0);
        var lunge = loadout.byId.get("phys_lunge");
        check(lunge.value == lunge.valueIn, "family in");
        check(EffectRuntime.mergeMultiplier(null, null, "E11", loadout, state, 10) == 1 + lunge.value, "first hit");
        check(state.notices.drain().equals(List.of(lunge.def.name())), "log merge hit");
        check(EffectRuntime.mergeMultiplier(null, null, "E11", loadout, state, 10) == 1, "duplicate hit");
        check(EffectRuntime.mergeMultiplier(null, null, "E01", loadout, state, 10) == 1, "wrong entry");
        check(state.notices.drain().isEmpty(), "no log for rejected hit");
        Families.refresh(null, loadout, state, 201);
        check(lunge.value == lunge.valueOut, "family out");
        check(EffectRuntime.conditionalBonus(null, null, loadout, state, 0, true) == 0, "direct only");
        state.addWindow("x", 1, 40, 0);
        state.addWindow("x", 2, 10, 0);
        state.addWindow("y", 3, 20, 0, List.of(), 0, true);
        check(state.damageBonus(0, true) == 5 && state.damageBonus(0, false) == 2, "replace and stack");
        check(state.damageBonus(10, true) == 3 && state.damageBonus(20, true) == 0, "expiry");
    }

    private static void benchmark(List<Loadout.ImprovementRef> inputs, Loadout loadout) {
        PlayerState state = new PlayerState();
        state.comboFamily = "A";
        state.lastEntryHit.put("E06", 0L);
        state.lastEntryHit.put("E11", 0L);
        state.addResource("molten", 1, 1, 0, 0, 0, false);
        ResourceLocation[] paths = {
                ResourceLocation.fromNamespaceAndPath("test", "combo_a1"), ResourceLocation.fromNamespaceAndPath("test", "combo_a1_end3"),
                ResourceLocation.fromNamespaceAndPath("test", "unknown_sa"), ResourceLocation.fromNamespaceAndPath("test", "unknown_sa_end")
        };
        measure("combo", 150_000, i -> {
            var path = paths[i & 3];
            Families.observe(state, path, i);
            String entry = EntryResolver.entry(path);
            return entry == null ? 0 : entry.hashCode();
        });
        measure("passives", 150_000, i -> {
            double bonus = EffectRuntime.conditionalBonus(null, null, loadout, state, i, (i & 1) == 1);
            return Double.doubleToLongBits(bonus) + (loadout.hasKind("periodic_block") ? 1 : 0);
        });
        measure("E01", 30_000, i -> {
            EffectRuntime.fire(null, null, "E01", loadout, state);
            return state.resource("mech_power", 0) + state.effectFired.size();
        });
        measure("E11", 40_000, i -> {
            state.firedThisAction.clear();
            return Double.doubleToLongBits(EffectRuntime.mergeMultiplier(null, null, "E11", loadout, state, 10));
        });
        ClientTraits.load(data.clientPayload);
        List<String> tooltipKeys = data.effectsByImprovement.keySet().stream().sorted().toList();
        measure("tooltipLookup", 10_000, i -> {
            String[] info = ClientTraits.improvementInfo(tooltipKeys.get(i % tooltipKeys.size()));
            return info == null ? 0 : info[0].hashCode();
        });
        measure("loadout20", 6_000, i -> parse(inputs, List.of()).byId.size());
    }

    public static void measure(String name, int size, IntToLongFunction task) {
        var bean = (com.sun.management.ThreadMXBean) ManagementFactory.getThreadMXBean();
        check(bean.isThreadAllocatedMemorySupported(), "JVM allocation counter");
        if (!bean.isThreadAllocatedMemoryEnabled()) bean.setThreadAllocatedMemoryEnabled(true);
        long thread = Thread.currentThread().getId();
        long[] ns = new long[7], bytes = new long[7];
        for (int sample = -5; sample < ns.length; sample++) {
            long allocated = bean.getThreadAllocatedBytes(thread), start = System.nanoTime(), value = 0;
            for (int i = 0; i < size; i++) value += task.applyAsLong(i);
            long elapsed = System.nanoTime() - start;
            sink = value;
            if (sample >= 0) {
                ns[sample] = elapsed;
                bytes[sample] = bean.getThreadAllocatedBytes(thread) - allocated;
            }
        }
        Arrays.sort(ns);
        Arrays.sort(bytes);
        System.out.printf(Locale.ROOT, "%-16s %.1f ns/op %.1f B/op checksum=%016x%n",
                name, ns[3] / (double) size, bytes[3] / (double) size, sink);
    }

    public static void check(boolean test, String message) {
        if (!test) throw new AssertionError(message);
    }
}

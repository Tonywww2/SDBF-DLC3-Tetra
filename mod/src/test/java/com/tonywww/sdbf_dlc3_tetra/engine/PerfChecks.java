package com.tonywww.sdbf_dlc3_tetra.engine;

import com.google.gson.JsonParser;
import com.tonywww.sdbf_dlc3_tetra.client.ClientTraits;
import com.tonywww.sdbf_dlc3_tetra.client.trail.TrailProbe;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.effect.EffectKinds;
import com.tonywww.sdbf_dlc3_tetra.effect.TargetSelectionProbe;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import com.tonywww.sdbf_dlc3_tetra.state.StateProbe;
import com.tonywww.sdbf_dlc3_tetra.tetra.WorkbenchProbe;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.ai.attributes.Attribute;
import net.minecraft.world.entity.ai.attributes.AttributeInstance;
import net.minecraft.world.entity.ai.attributes.RangedAttribute;

import java.io.ByteArrayInputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.zip.GZIPInputStream;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;
import java.util.Map;
import java.util.UUID;

import static com.tonywww.sdbf_dlc3_tetra.engine.CombatProbe.check;

public final class PerfChecks {
    public static void main(String[] args) throws Exception {
        CombatProbe.main(args);
        WorkbenchProbe.verify();
        com.tonywww.sdbf_dlc3_tetra.client.EffectFeedProbe.verify();
        com.tonywww.sdbf_dlc3_tetra.network.EffectLogProbe.verify();
        TrailProbe.verify(java.nio.file.Path.of(args[0]));
        verifyTags();
        verifyWindows();
        verifyScheduler();
        verifyAttributes();
        verifyCombos();
        verifyIndexes();
        verifyTooltip();
        StateProbe.verify();
        TargetSelectionProbe.verify(args.length > 1 && "--bench".equals(args[1]));
        System.out.println("PASS equipment NBT, windows, scheduling, combo suffixes, indexes, marks and nearest targets");
    }

    private static void verifyTags() {
        CompoundTag a = new CompoundTag();
        a.putString("blade", "old");
        a.putInt("blade:improvement", 1);
        a.putBoolean("soul", true);
        a.putInt("Damage", 5);
        CompoundTag b = a.copy();
        b.putInt("Damage", 123);
        check(LoadoutParser.sameModuleTags(a, b) && LoadoutParser.moduleTagHash(a) == LoadoutParser.moduleTagHash(b), "durability");
        b.remove("Damage");
        check(LoadoutParser.sameModuleTags(a, b), "absent durability");
        b.putInt("honing_progress", 12);
        b.putBoolean("honing_available", true);
        b.putInt("blade/settle_progress", 5);
        check(LoadoutParser.sameModuleTags(a, b) && LoadoutParser.sameModuleTags(b, a)
                && LoadoutParser.moduleTagHash(a) == LoadoutParser.moduleTagHash(b), "Tetra progression");
        for (String key : List.of("blade", "blade:improvement", "soul", "unknown", "blade:settled", "blade:custom/settle_progress")) {
            CompoundTag c = a.copy();
            c.putString(key, "new");
            check(!LoadoutParser.sameModuleTags(a, c) && !LoadoutParser.sameModuleTags(c, a)
                    && LoadoutParser.moduleTagHash(a) != LoadoutParser.moduleTagHash(c), key);
        }
        CompoundTag onlyDamage = new CompoundTag();
        onlyDamage.putInt("Damage", 1);
        check(LoadoutParser.sameModuleTags(null, onlyDamage) && !LoadoutParser.sameModuleTags(null, a), "empty tag");
        b.put("extra", onlyDamage.copy());
        a.put("extra", new CompoundTag());
        check(!LoadoutParser.sameModuleTags(a, b), "nested damage");
    }

    private static void verifyWindows() {
        PlayerState state = new PlayerState();
        Random random = new Random(311);
        List<PlayerState.Window> old = new ArrayList<>();
        int sequence = 0;
        for (int i = 0; i < 10_000; i++) {
            long now = i / 6;
            double bonus = random.nextDouble();
            int duration = random.nextInt(80) + 1;
            boolean directOnly = random.nextBoolean();
            String id = "test" + random.nextInt(12);
            String key;
            if (directOnly) {
                state.addOverflow(id, bonus, duration, now, List.of());
                key = "overflow:" + id + "#" + (++sequence);
            } else {
                state.addWindow(id, bonus, duration, now);
                key = id;
            }
            old.removeIf(w -> w.source().equals(key) || w.until() <= now);
            old.add(new PlayerState.Window(key, bonus, now + duration, List.of(), directOnly ? 0 : 1, directOnly));
            double direct = 0, derived = 0;
            for (var w : old) {
                direct += w.bonus();
                if (!w.directOnly()) derived += w.bonus();
            }
            check(state.damageBonus(now, true) == direct && state.damageBonus(now, false) == derived, "window " + i);
        }
        check(state.damageBonus(2000, true) == 0 && state.windows().isEmpty(), "bulk expiry");
        var condition = new Dlc3Data.Condition("recent_entry",
                JsonParser.parseString("{\"entry\":\"E11\",\"seconds\":0.5}").getAsJsonObject());
        state.addOverflow("x", 0.5, 40, 2000, List.of(condition));
        check(state.damageBonus(2000, true) == 0, "before same-tick entry");
        state.lastEntryHit.put("E11", 2000L);
        check(state.damageBonus(2000, true) == 0.5 && state.damageBonus(2010, true) == 0.5
                && state.damageBonus(2011, true) == 0, "family boundary");
    }

    private static void verifyAttributes() {
        UUID owner = new UUID(0, 42);
        var def = Dlc3Data.get().effectsById.values().stream()
                .filter(d -> d.kind().equals("attribute") && d.conditions().isEmpty()).findFirst().orElseThrow();
        var inst = new EffectInstance(def, def.tuning());
        inst.mergeParams(JsonParser.parseString("{\"operation\":\"addition\"}").getAsJsonObject());
        inst.value = 2;
        var equipped = new Loadout(List.of(), List.of(), Map.of(), Map.of(inst.id(), inst),
                List.of(inst), Map.of(), Map.of(), 1L);
        var first = new RangedAttribute("test.first", 1, 0, 100);
        var second = new RangedAttribute("test.second", 1, 0, 100);
        int[] changes = {0};
        Map<Attribute, AttributeInstance> attrs = new java.util.HashMap<>();
        attrs.put(first, new AttributeInstance(first, ignored -> changes[0]++));
        attrs.put(second, new AttributeInstance(second, ignored -> changes[0]++));
        for (int i = 0; i < 1000; i++) AttributeApplier.reconcile(owner, equipped, attrs::get, k -> first);
        check(attrs.get(first).getValue() == 3 && changes[0] == 1, "no redundant attributes");
        inst.value = 4;
        AttributeApplier.reconcile(owner, equipped, attrs::get, k -> first);
        check(attrs.get(first).getValue() == 5 && changes[0] == 3, "changed value");
        AttributeApplier.reconcile(owner, equipped, attrs::get, k -> second);
        check(attrs.get(first).getValue() == 1 && attrs.get(second).getValue() == 5, "retarget attribute");
        attrs.put(second, new AttributeInstance(second, ignored -> changes[0]++));
        AttributeApplier.reconcile(owner, equipped, attrs::get, k -> second);
        check(attrs.get(second).getValue() == 5, "new player instance");
        AttributeApplier.reconcile(owner, Loadout.EMPTY, attrs::get, k -> second);
        check(attrs.get(second).getValue() == 1, "unequip");
        System.out.println("PASS attributes, 1000 equal profiles, value, registry change, respawn, removal");
    }

    private static void verifyScheduler() throws Exception {
        var clock = Scheduler.class.getDeclaredField("now");
        clock.setAccessible(true);
        clock.setLong(null, 1000);
        List<Integer> seen = new ArrayList<>();
        Scheduler.schedule(0, () -> {
            seen.add(1);
            Scheduler.schedule(1, () -> seen.add(3));
        });
        Scheduler.schedule(1, () -> seen.add(2));
        Scheduler.runDue();
        check(seen.isEmpty(), "not early");
        clock.setLong(null, 1001);
        Scheduler.runDue();
        check(seen.equals(List.of(1, 2)), "bucket order");
        clock.setLong(null, 1002);
        Scheduler.runDue();
        check(seen.equals(List.of(1, 2, 3)), "nested delay");
        Scheduler.schedule(1, () -> seen.add(4));
        Scheduler.onServerStopped(null);
        clock.setLong(null, 1003);
        Scheduler.runDue();
        check(seen.size() == 3, "server cleanup");
        clock.setLong(null, 0);
    }

    private static void verifyCombos() throws Exception {
        var match = ChargeTracker.class.getDeclaredMethod("sameCombo", ResourceLocation.class, ResourceLocation.class);
        match.setAccessible(true);
        String[] names = {"test:base", "test:base_end", "test:base_end01", "test:base_ending", "other:base", "test:base1"};
        for (String a : names) {
            for (String b : names) {
                boolean expected = a.replaceAll("_end[0-9]*$", "").equals(b.replaceAll("_end[0-9]*$", ""));
                boolean actual = (boolean) match.invoke(null, ResourceLocation.parse(a), ResourceLocation.parse(b));
                check(actual == expected, "SA " + a + " " + b);
            }
        }
        for (String path : List.of("", "_end", "123", "a_end", "a_end001", "a_end_end11", "a_endb", "a_end2z",
                "a_end1_end2", "a_end_2", "a_end9223372036854775808112")) {
            check(path.substring(0, EntryResolver.baseLength(path)).equals(path.replaceAll("_end\\d*$", "")), path);
        }
    }

    private static void verifyTooltip() throws Exception {
        byte[] payload = Dlc3Data.get().clientPayload;
        ClientTraits.load(payload);
        try (var reader = new InputStreamReader(new GZIPInputStream(new ByteArrayInputStream(payload)), StandardCharsets.UTF_8)) {
            var info = JsonParser.parseReader(reader).getAsJsonObject().getAsJsonObject("info");
            check(info.size() > 0, "empty payload");
            for (var entry : info.entrySet()) {
                String[] parts = entry.getKey().split("[|]", 3);
                boolean improvement = parts[0].equals("i");
                String[] value = improvement ? ClientTraits.improvementInfo(parts[1]) : ClientTraits.traitInfo(parts[1], parts[2]);
                var arr = entry.getValue().getAsJsonArray();
                check(value != null && value[0].equals(arr.get(0).getAsString())
                        && Double.parseDouble(value[1]) == arr.get(1).getAsDouble(), "tooltip " + entry.getKey());
                if (improvement) check(ClientTraits.improvementInfo(parts[1] + "/test") == value, "prefix " + parts[1]);
            }
            System.out.println("PASS tooltip rows=" + info.size() + " payloadBytes=" + payload.length);
            check(payload.length < 128_000, "payload too large: " + payload.length);
            for (String impKey : Dlc3Data.get().effectsByImprovement.keySet()) {
                var meta = ClientTraits.modMeta(impKey);
                check(meta != null && !meta.effects().isEmpty(), "missing modMeta " + impKey);
            }
            for (String setKey : Dlc3Data.get().effectsBySet.keySet()) {
                var meta = "*".equals(setKey) ? ClientTraits.generalTrimMeta() : ClientTraits.modMeta("armor/dlc3_trim/" + setKey);
                check(meta != null && !meta.effects().isEmpty(), "missing trim modMeta " + setKey);
            }
            for (var trib : Dlc3Data.get().tribulation.entrySet()) {
                check(Math.abs(ClientTraits.tribulationRate(trib.getKey()) - trib.getValue()) < 1e-9,
                        "tribulation mismatch " + trib.getKey());
            }
            var critHone = ClientTraits.modMeta("slashblade/dlc3_hone/crit");
            check(critHone != null && !critHone.effects().isEmpty(), "crit hone meta");
            var critEff = critHone.effects().get(0);
            check(critEff.perLevel() && Math.abs(critEff.valueForLevel(5) - 0.55) < 1e-6, "per_level scaling");
        }
    }

    private static void verifyIndexes() {
        Dlc3Data data = Dlc3Data.get();
        for (String prefix : data.effectsByImprovement.keySet()) {
            for (String key : List.of(prefix, prefix + "/other")) {
                List<Dlc3Data.EffectDef> expected = new ArrayList<>();
                data.effectsByImprovement.forEach((p, defs) -> {
                    if (key.startsWith(p)) expected.addAll(defs);
                });
                check(data.improvementEffects(key).equals(expected), key);
            }
        }
        List<EffectInstance> all = data.effectsById.values().stream().map(d -> new EffectInstance(d, d.tuning())).toList();
        var loadout = new Loadout(List.of(), List.of(), java.util.Map.of("E01", all), java.util.Map.of(), all,
                java.util.Map.of(), java.util.Map.of(), 0L);
        for (var inst : all) {
            var kind = inst.def.kind();
            check(loadout.ofKind(kind).equals(all.stream()
                    .filter(e -> !e.def.active() && e.def.kind().equals(kind)).toList()), kind);
        }
        check(loadout.triggersAt("E01").equals(all.stream().filter(e -> !EffectKinds.isPassive(e.def.kind())).toList()), "triggers");
        check(loadout.mergesAt("E01").equals(all.stream().filter(e -> e.def.kind().equals("merge_hit")).toList()), "merge order");
    }
}

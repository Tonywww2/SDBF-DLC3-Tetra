package com.tonywww.sdbf_dlc3_tetra.client.trail;

import com.google.gson.JsonParser;
import com.tonywww.slashblade_sendims.bladevfx.BladeVfxTable;
import net.minecraft.nbt.CompoundTag;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashSet;
import java.util.Set;

/** Exercises the production CPU rasterizer, without creating a window or a GL context. */
public final class TrailProbe {
    private static final BladeVfxTable.Entry BASE = new BladeVfxTable.Entry("slashblade:wakizashi", "steel", -1, -1, 1);

    public static void verify(Path generated) throws Exception {
        Patterns data = Patterns.read(TrailProbe.class.getClassLoader().getResourceAsStream(Patterns.PATH));
        Set<Long> images = new HashSet<>();
        Set<String> groups = new HashSet<>();
        int levels = 0, upgrades = 0;
        var blank = new BladeLook.Builder().build(BASE);
        distinct(images, render(data, blank), "plain");
        Path root = generated.getParent().getParent().resolve("tetra/improvements/slashblade");
        try (var files = Files.walk(root)) {
            for (var file : files.filter(p -> p.toString().endsWith(".json")).toList()) {
                String part = file.getParent().getFileName().toString();
                for (var entry : JsonParser.parseString(Files.readString(file)).getAsJsonArray()) {
                    var obj = entry.getAsJsonObject();
                    String key = obj.get("key").getAsString();
                    if (!key.startsWith(BladeLook.PREFIX) || key.endsWith("/")) continue;
                    int level = obj.get("level").getAsInt();
                    var b = new BladeLook.Builder();
                    if (key.startsWith(BladeLook.PREFIX + "ascend")) {
                        String[] tokens = key.split("/");
                        String target = switch (tokens[1]) {
                            case "dlc3_ascend_brittle" -> "brittle_blade";
                            case "dlc3_ascend_wrap" -> "wrap";
                            case "dlc3_ascend_socket" -> "socket";
                            default -> part;
                        };
                        b.improvement(target.equals("brittle_blade") ? target : part, key, level);
                        if (target.equals("wrap")) b.improvement(part, "handle/wrap/" + tokens[3], 0);
                        else if (target.equals("socket")) b.improvement(part, "slashblade/dlc3_socket/" + tokens[3], 0);
                        else b.material(target, tokens[3]);
                        require(data.stamps.containsKey(tokens[2]), key);
                        require(data.materials.containsKey(target + "/" + tokens[3]), key);
                        upgrades++;
                    } else {
                        require(data.patterns.containsKey(key), key);
                        b.improvement(part, key, level);
                        groups.add(key);
                        levels++;
                    }
                    BladeLook look = b.build(BASE);
                    require(look.marks().size() == 1 && look.marks().get(0).level() == Math.max(level, 1), key);
                    distinct(images, render(data, look), part + "/" + key + "/" + level);
                }
            }
        }
        for (String k : data.materials.keySet()) {
            String[] parts = k.split("/");
            var b = new BladeLook.Builder();
            b.material(parts[0], parts[1]);
            distinct(images, render(data, b.build(BASE)), k);
        }
        for (String key : data.patterns.keySet()) if (!groups.contains(key)) {
            var b = new BladeLook.Builder();
            b.improvement("blade", key, 1);
            distinct(images, render(data, b.build(BASE)), key);
        }
        require(groups.size() == 146 && levels == 549 && upgrades == 1697, "incomplete DLC3 coverage");
        require(data.materials.size() == 737 && data.preserve.size() == 7, "incomplete material/special blade table");
        var changed = new BladeLook.Builder();
        changed.improvement("blade", "slashblade/dlc3_ascend/3_2_3/titanium", 3);
        changed.improvement("blade", "slashblade/dlc3_ascend_brittle/4_1_4/platinum", 4);
        changed.material("blade", "platinum");
        changed.material("handle", "unnamed");
        changed.improvement("tsuba", "slashblade/socket/unmelting_ice", 0);
        changed.improvement("tsuba", "slashblade/dlc3_ascend_socket/3_2_3/other", 3);
        var result = changed.build(BASE);
        require(result.marks().size() == 2 && result.marks().stream().allMatch(m -> m.level() == 0), "stale upgrade");
        var mix = new BladeLook.Builder();
        mix.improvement("blade", "slashblade/dlc3_edge/shatter", 4);
        mix.improvement("blade", "slashblade/dlc3_hone/shatter", 5);
        mix.improvement("blade", "slashblade/dlc3_fuller/tide", 4);
        mix.improvement("scabbard", "slashblade/dlc3_core/ice_spike", 4);
        var decorated = mix.build(BASE);
        for (String id : data.preserve) {
            var special = new BladeLook(new BladeVfxTable.Entry(id, "void", -1, -1, 1), decorated.marks());
            require(render(data, special) != render(data, decorated), "fuller must avoid " + id);
        }
        CompoundTag tag = new CompoundTag();
        tag.putString("slashblade/blade_material", "blade/titanium");
        CompoundTag saved = TrailHooks.snapshot(tag);
        tag.putInt("Damage", 51);
        tag.putInt("slashblade/blade/settle_progress", 13);
        tag.putInt("honing_progress", 10);
        require(TrailHooks.matches(saved, tag), "progress invalidated look");
        tag.putInt("slashblade/blade:slashblade/dlc3_form/strike", 0);
        require(!TrailHooks.matches(saved, tag), "form change ignored");
        saved = TrailHooks.snapshot(tag);
        tag.remove("slashblade/blade_material");
        require(!TrailHooks.matches(saved, tag), "material removal ignored");
        System.out.printf("PASS blade trails: %d improvements, %d levels, %d upgrades, %d materials, %d distinct tiles%n",
                groups.size(), levels, upgrades, data.materials.size(), images.size());
    }

    private static long render(Patterns data, BladeLook input) {
        TrailInk ink = new TrailInk(data, input.blade().bladeId(), 0xe4e4e4, 0x665290, 0xfefeff, false, false);
        int[] image = ink.paint(input);
        long hash = 1;
        for (int i = 0; i < image.length; i++) {
            int rgb = ink.rgba(i, 196);
            require((rgb >>> 24) >= 115, "texture hole");
            hash = (hash ^ rgb) * 0x100000001b3L;
        }
        return hash;
    }

    private static void distinct(Set<Long> hashes, long hash, String name) {
        require(hashes.add(hash), "duplicate or blank trail " + name);
    }

    private static void require(boolean ok, String reason) {
        if (!ok) throw new AssertionError(reason);
    }
}

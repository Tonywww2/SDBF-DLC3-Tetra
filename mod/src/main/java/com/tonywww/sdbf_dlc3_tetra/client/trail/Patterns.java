package com.tonywww.sdbf_dlc3_tetra.client.trail;

import com.google.gson.JsonParser;
import se.mickelus.tetra.data.DataManager;

import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;

/** Shape digits are a height profile for edges, or xy pairs on a 0..9 grid for line motifs.
 * A dot lifts the pen. Material serials are stable within each slot, even when new keys are added. */
final class Patterns {
    static final String PATH = "assets/sdbf_dlc3_tetra/blade_trails/patterns.json";
    record Pattern(int[] colors, int count, String shape) {}
    record Material(int rgb, int serial) {}
    final Set<String> preserve = new HashSet<>();
    final Map<String, Pattern> patterns = new HashMap<>();
    final Map<String, String> stamps = new HashMap<>();
    final Map<String, Material> materials = new HashMap<>();

    /** On the client thread, after Tetra has resolved named colors and pack overrides. */
    void useTetraTints() {
        if (DataManager.instance == null) return;
        Map<String, Integer> colors = new HashMap<>();
        DataManager.instance.materialData.getData().values().forEach(m -> {
            if (m != null && m.key != null && m.tints != null && m.tints.texture != -1)
                colors.put(m.key, m.tints.texture & 0xffffff);
        });
        materials.replaceAll((key, material) -> {
            Integer tint = colors.get(key.substring(key.indexOf('/') + 1));
            return tint == null ? material : new Material(tint, material.serial());
        });
    }

    static Patterns read(InputStream input) throws IOException {
        if (input == null) throw new IOException("Missing " + PATH);
        var result = new Patterns();
        try (var reader = new InputStreamReader(input, StandardCharsets.UTF_8)) {
            var root = JsonParser.parseReader(reader).getAsJsonObject();
            root.getAsJsonArray("preserve").forEach(v -> result.preserve.add(v.getAsString()));
            root.getAsJsonObject("patterns").entrySet().forEach(e -> {
                var obj = e.getValue().getAsJsonObject();
                var palette = obj.getAsJsonArray("colors");
                int[] colors = new int[palette.size()];
                for (int i = 0; i < colors.length; i++) colors[i] = Integer.parseInt(palette.get(i).getAsString(), 16);
                result.patterns.put(e.getKey(), new Pattern(colors, obj.get("count").getAsInt(), obj.get("shape").getAsString()));
            });
            root.getAsJsonObject("stamps").entrySet().forEach(e -> result.stamps.put(e.getKey(), e.getValue().getAsString()));
            root.getAsJsonObject("materials").entrySet().forEach(e -> {
                var pair = e.getValue().getAsJsonArray();
                result.materials.put(e.getKey(), new Material(Integer.parseInt(pair.get(0).getAsString(), 16), pair.get(1).getAsInt()));
            });
        }
        return result;
    }
}

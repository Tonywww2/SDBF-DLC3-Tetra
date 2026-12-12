package com.tonywww.sdbf_dlc3_tetra.data;

import com.google.gson.JsonElement;
import com.google.gson.JsonParser;
import net.minecraft.resources.ResourceLocation;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Map;
import java.util.TreeMap;

public final class ProbeData {
    public static Dlc3Data load(Path dir) throws Exception {
        Map<ResourceLocation, JsonElement> files = new TreeMap<>();
        try (var walk = Files.walk(dir)) {
            for (Path f : walk.filter(p -> p.toString().endsWith(".json")).toList()) {
                String name = dir.relativize(f).toString().replace('\\','/');
                files.put(ResourceLocation.fromNamespaceAndPath("sdbf_dlc3_tetra", name.substring(0, name.length()-5)), JsonParser.parseString(Files.readString(f)));
            }
        }
        String original = files.toString();
        new Dlc3DataLoader().apply(files, null, null);
        if (!original.equals(files.toString())) throw new AssertionError("JSON changed during data load");
        System.out.println("PASS JSON round-trip, files=" + files.size());
        return Dlc3Data.get();
    }
}

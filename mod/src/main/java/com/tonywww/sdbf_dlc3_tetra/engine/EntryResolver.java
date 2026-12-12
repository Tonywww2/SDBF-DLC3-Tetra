package com.tonywww.sdbf_dlc3_tetra.engine;

import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import net.minecraft.resources.ResourceLocation;

/**
 * 招式状态 → 入口（触发入口分配表第 1 节）。表由 entries.json 给出；
 * 收招的 _end、_end2 等子状态归到所属招式。
 */
public final class EntryResolver {
    public static String entry(ResourceLocation combo) {
        if (combo == null) return null;
        Dlc3Data data = Dlc3Data.get();
        return resolve(data, data.comboToEntry, combo.getPath());
    }

    static String resolve(Dlc3Data data, java.util.Map<String, String> map, String path) {
        String match = map.get(path);
        if (match != null) return match;
        int end = baseLength(path);
        return end == path.length() ? null : map.get(data.comboBase(path, end));
    }

    // 与原 _end[0-9]*$ 规则一致，未知连段不会在每次命中时编译正则。
    static int baseLength(String path) {
        int end = path.length();
        while (end > 0 && path.charAt(end - 1) >= '0' && path.charAt(end - 1) <= '9') end--;
        return path.startsWith("_end", end - 4) ? end - 4 : path.length();
    }

    private EntryResolver() {
    }
}

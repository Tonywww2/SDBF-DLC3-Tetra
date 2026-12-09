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
        var map = Dlc3Data.get().comboToEntry;
        String path = combo.getPath();
        String entry = map.get(path);
        if (entry != null) return entry;
        String base = path.replaceAll("_end\\d*$", "");
        return base.equals(path) ? null : map.get(base);
    }

    private EntryResolver() {
    }
}

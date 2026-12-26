package com.tonywww.sdbf_dlc3_tetra.client.trail;

import com.tonywww.sdbf_dlc3_tetra.engine.LoadoutParser;
import com.tonywww.slashblade_sendims.bladevfx.BladeVfxTable;
import net.minecraft.world.item.ItemStack;
import se.mickelus.tetra.items.modular.IModularItem;
import se.mickelus.tetra.module.ItemModuleMajor;
import se.mickelus.tetra.module.data.ImprovementData;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

/** Immutable render input. Never hand a live stack, module or entity to the texture worker. */
public record BladeLook(BladeVfxTable.Entry blade, List<Mark> marks) {
    static final String PREFIX = "slashblade/dlc3_";

    record Mark(String slot, String kind, String key, int level, String stamp) {}

    static BladeLook read(BladeVfxTable.Entry blade, ItemStack stack, IModularItem item) {
        var builder = new Builder();
        for (var module : item.getAllModules(stack)) {
            String slot = module.getSlot();
            if (slot == null || !slot.startsWith("slashblade/")) continue;
            var variant = module.getVariantData(stack);
            String part = variant == null ? null : LoadoutParser.partOf(variant.key);
            if (part == null) continue;
            builder.material(part, LoadoutParser.lastSegment(variant.key));
            if (module instanceof ItemModuleMajor major) {
                for (ImprovementData i : major.getImprovements(stack)) {
                    if (i != null && i.key != null) builder.improvement(part, i.key, i.level);
                }
            }
        }
        return builder.build(blade);
    }

    /** Resolve attachments before their ascensions, independent of Tetra's iteration order. */
    static final class Builder {
        private final Map<String, String> materials = new TreeMap<>();
        private final List<Mark> marks = new ArrayList<>();
        private final List<Mark> ascensions = new ArrayList<>();

        void material(String part, String material) {
            if (!material.isBlank() && !material.equals("unnamed")) materials.put(part, material);
        }

        void improvement(String part, String key, int level) {
            if (key.isBlank() || level < 0) return;
            String leaf = LoadoutParser.lastSegment(key);
            if (key.startsWith("slashblade/socket/") || key.startsWith(PREFIX + "socket/")) {
                material("socket", leaf);
            } else if (key.startsWith("handle/wrap/")) {
                material("wrap", leaf);
            } else if (key.startsWith(PREFIX + "ascend")) {
                String[] path = key.split("/");
                if (path.length != 4 || (level != 3 && level != 4)) return;
                String target = switch (path[1]) {
                    case "dlc3_ascend_socket" -> "socket";
                    case "dlc3_ascend_wrap" -> "wrap";
                    case "dlc3_ascend_brittle" -> "brittle_blade";
                    case "dlc3_ascend" -> part.equals("brittle_blade") ? null : part;
                    default -> null;
                };
                if (target != null) ascensions.add(new Mark(target, "material", leaf, level, path[2]));
            } else {
                String kind = "shared";
                if (key.startsWith(PREFIX)) {
                    int end = key.indexOf('/', PREFIX.length());
                    if (end > 0) kind = key.substring(PREFIX.length(), end);
                }
                // Tetra stores ungraded improvements, including all four forms, at level zero.
                marks.add(new Mark(part, kind, key, Math.max(1, Math.min(12, level)), ""));
            }
        }

        BladeLook build(BladeVfxTable.Entry blade) {
            materials.forEach((slot, name) -> {
                Mark selected = new Mark(slot, "material", name, 0, "");
                for (var upgrade : ascensions) {
                    if (upgrade.slot.equals(slot) && upgrade.key.equals(name)
                            && (upgrade.level > selected.level || (upgrade.level == selected.level
                            && upgrade.stamp.compareTo(selected.stamp) < 0))) selected = upgrade;
                }
                marks.add(selected);
            });
            marks.sort(Comparator.comparing(Mark::slot).thenComparing(Mark::key));
            return new BladeLook(blade, List.copyOf(marks));
        }
    }
}

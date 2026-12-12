package com.tonywww.sdbf_dlc3_tetra.tetra;

import net.minecraft.resources.ResourceLocation;
import se.mickelus.tetra.module.data.ModuleData;
import se.mickelus.tetra.module.data.VariantData;

/** 仅调整拔刀剑模块展开后的变体，不触碰共用材料或刀魂灌注等改造。 */
public final class WorkbenchRules {
    private static final ResourceLocation BLADE_TYPE = ResourceLocation.fromNamespaceAndPath("slashbladetetra", "blade");

    private WorkbenchRules() {}

    public static void applyIntegrity(ModuleData data) {
        if (!BLADE_TYPE.equals(data.type) || data.slots.length != 1) return;
        switch (data.slots[0]) {
            case "slashblade/blade", "slashblade/handle", "slashblade/scabbard", "slashblade/tsuba" -> {
                for (VariantData variant : data.variants) {
                    if (variant.key == null || variant.key.isEmpty()) continue;
                    variant.integrity = variant.key.endsWith("/unnamed") ? 0 : 1;
                }
            }
        }
    }

    // SchematicStore 将资源路径（不含命名空间）用作 ConfigSchematic 的 key。
    public static boolean isDlcImprovement(String key) {
        return key != null && (key.startsWith("slashblade/dlc3_") || key.startsWith("armor/dlc3_")
                || key.startsWith("rift_pearl/overclock_"));
    }

    static boolean canAdvanceTribulation(int installed, int next) {
        return next == 1 ? installed == -1 : installed == next - 1;
    }
}

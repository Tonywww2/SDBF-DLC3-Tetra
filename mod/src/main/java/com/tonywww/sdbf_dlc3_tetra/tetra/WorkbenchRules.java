package com.tonywww.sdbf_dlc3_tetra.tetra;

import net.minecraft.resources.ResourceLocation;
import se.mickelus.tetra.module.data.ModuleData;
import se.mickelus.tetra.module.data.VariantData;
import se.mickelus.tetra.module.schematic.MaterialOutcomeDefinition;
import se.mickelus.tetra.module.schematic.OutcomeDefinition;
import se.mickelus.tetra.module.schematic.SchematicDefinition;

import java.util.Arrays;

/** 两端共用的拔刀剑工作台规则。 */
public final class WorkbenchRules {
    private static final ResourceLocation BLADE_TYPE = ResourceLocation.fromNamespaceAndPath("slashbladetetra", "blade");
    private static final ResourceLocation SOCKET = ResourceLocation.fromNamespaceAndPath("tetra", "slashblade/tsuba/socket");
    private static final String DLC_SOCKET = "slashblade/dlc3_socket/";

    private WorkbenchRules() {}

    /** 主包以 replace 覆盖原理图。等资源合并完，在 Tetra 生成预览和展开材料前追加一条独立结果。 */
    public static void mergeSocket(ResourceLocation id, SchematicDefinition data) {
        if (!SOCKET.equals(id)) return;
        for (OutcomeDefinition outcome : data.outcomes) {
            // 重载时既可能是未展开的前缀，也可能是已经带材料名的改造。
            if (outcome.improvements.keySet().stream().anyMatch(key -> key.startsWith(DLC_SOCKET))) return;
        }
        MaterialOutcomeDefinition dlc = new MaterialOutcomeDefinition();
        dlc.materials = new ResourceLocation[]{ResourceLocation.fromNamespaceAndPath("tetra", "dlc3_socket/")};
        dlc.experienceFactor = 1;
        dlc.countFactor = 1; // 普通材料保留原配方的 2 倍消耗
        dlc.improvements.put(DLC_SOCKET, 0);
        int n = data.outcomes.length;
        data.outcomes = Arrays.copyOf(data.outcomes, n + 1);
        data.outcomes[n] = dlc;
    }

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

package com.tonywww.sdbf_dlc3_tetra.client;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.mixin.client.ConfigSchematicAccess;
import com.tonywww.sdbf_dlc3_tetra.tetra.TribulationSchematic;
import se.mickelus.tetra.module.schematic.SchematicType;
import se.mickelus.tetra.module.schematic.UpgradeSchematic;

import java.util.Arrays;
import java.util.Comparator;

/** 仅改变工作台的显示顺序和颜色，保留 Tetra 的解锁条件、稀有度与施工键。 */
public final class WorkbenchStyle {
    public static final int DLC = 0x52DCCB;
    public static final int HOVER = 0xA1FFEB;

    private WorkbenchStyle() {}

    public static boolean isDlc(UpgradeSchematic recipe) {
        if (recipe instanceof TribulationSchematic) return true;
        // 饰品和护甲的文件路径各异，导出的原理图统一使用 DLC 的语言键。
        if (!(recipe instanceof ConfigSchematicAccess access)) return false;
        String key = access.dlc3$definition().localizationKey;
        return key != null && key.startsWith(SdbfDlc3Tetra.MOD_ID + "/");
    }

    public static UpgradeSchematic[] pinParts(UpgradeSchematic[] recipes) {
        if (recipes.length < 2) return recipes;
        UpgradeSchematic[] ordered = recipes.clone();
        // 对象数组稳定排序，同组内沿用 Tetra 原有的次序。
        Arrays.sort(ordered, Comparator.comparingInt(WorkbenchStyle::priority));
        return ordered;
    }

    private static int priority(UpgradeSchematic recipe) {
        return switch (recipe.getKey()) {
            case "slashblade/blade/blade", "slashblade/handle/handle",
                    "slashblade/scabbard/scabbard", "slashblade/tsuba/tsuba" -> 0;
            case "slashblade/blade/brittle_blade" -> 1;
            case "slashblade/handle/wrap", "slashblade/tsuba/socket" -> 3;
            default -> {
                SchematicType type = recipe.getType();
                yield type == SchematicType.major || type == SchematicType.minor ? 2 : 4;
            }
        };
    }
}

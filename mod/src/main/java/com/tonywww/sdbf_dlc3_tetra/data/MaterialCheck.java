package com.tonywww.sdbf_dlc3_tetra.data;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import net.minecraft.resources.ResourceLocation;
import net.minecraftforge.event.server.ServerStartedEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import se.mickelus.tetra.data.DataManager;
import se.mickelus.tetra.module.data.ImprovementData;
import se.mickelus.tetra.module.data.MaterialData;
import net.minecraftforge.registries.ForgeRegistries;

import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

/**
 * P2-03：材料词条表里的每个材料 key 都应在 Tetra 的材料数据里，DLC 改造文件都应已加载，
 * 效果数据里来源为改造的 key 都有对应的 Tetra 改造，来源为饰品的物品都已注册。
 * 服务端启动时检查一次并写日志，也可以用 /dlc3 check 随时查看。
 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID)
public final class MaterialCheck {

    /** 导出脚本生成的改造文件（DLC 镶嵌、升格、施工改造与打磨）。 */
    private static final String[] IMPROVEMENT_FILES = {
            "slashblade/tsuba/dlc3_socket",
            "slashblade/blade/dlc3_ascend",
            "slashblade/handle/dlc3_ascend",
            "slashblade/scabbard/dlc3_ascend",
            "slashblade/tsuba/dlc3_ascend",
            "slashblade/blade/dlc3_edge",
            "slashblade/blade/dlc3_hone",
            "slashblade/scabbard/dlc3_core",
            "armor/shared/dlc3_trim",
            "armor/shared/dlc3_plate",
            "armor/shared/dlc3_armor_socket",
    };

    @SubscribeEvent
    public static void onServerStarted(ServerStartedEvent event) {
        List<String> problems = run();
        if (problems.isEmpty()) {
            SdbfDlc3Tetra.LOGGER.info("DLC3：材料词条表的 {} 个材料都在 Tetra 材料数据里", Dlc3Data.get().materials.size());
        } else {
            problems.forEach(p -> SdbfDlc3Tetra.LOGGER.warn("DLC3 材料检查：{}", p));
        }
    }

    /** 返回问题列表；空表示全部通过。 */
    public static List<String> run() {
        List<String> problems = new ArrayList<>();
        Set<String> loaded = new HashSet<>();
        Set<String> loadedWithCategory = new HashSet<>();
        if (DataManager.instance == null) {
            problems.add("Tetra 数据还没有加载");
            return problems;
        }
        for (MaterialData m : DataManager.instance.materialData.getData().values()) {
            if (m == null || m.key == null) continue;
            loaded.add(m.key);
            loadedWithCategory.add(m.category + "/" + m.key);
        }
        for (Dlc3Data.MaterialInfo info : Dlc3Data.get().materials.values()) {
            boolean dlc = info.origin().equals("dlc") || info.origin().equals("registered");
            if (dlc ? !loadedWithCategory.contains(info.category() + "/" + info.key()) : !loaded.contains(info.key())) {
                problems.add((dlc ? "DLC 材料" : "主包或 Tetra 材料") + " " + info.category() + "/" + info.key()
                        + "（" + info.name() + "）不在 Tetra 材料数据里");
            }
        }
        for (String path : IMPROVEMENT_FILES) {
            if (DataManager.instance.improvementData.getData(new ResourceLocation("tetra", path)) == null) {
                problems.add("DLC 改造 " + path + " 没有加载");
            }
        }
        Set<String> improvementKeys = new HashSet<>();
        for (ImprovementData[] list : DataManager.instance.improvementData.getData().values()) {
            if (list == null) continue;
            for (ImprovementData imp : list) {
                if (imp != null && imp.key != null) improvementKeys.add(imp.key);
            }
        }
        for (Dlc3Data.EffectDef def : Dlc3Data.get().effectsById.values()) {
            if (def.sourceType().equals("improvement")) {
                for (String key : def.sourceKeys()) {
                    if (!improvementKeys.contains(key)) problems.add("效果 " + def.id() + " 的改造 " + key + " 不在 Tetra 改造数据里");
                }
            } else if (def.sourceType().equals("item")
                    && !ForgeRegistries.ITEMS.containsKey(new ResourceLocation(def.sourceKey().split("#")[0]))) {
                problems.add("效果 " + def.id() + " 的饰品 " + def.sourceKey() + " 没有注册（Tetra JS 启动脚本）");
            }
        }
        return problems;
    }

    private MaterialCheck() {
    }
}

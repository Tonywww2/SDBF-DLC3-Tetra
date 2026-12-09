package com.tonywww.sdbf_dlc3_tetra.client;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.engine.LoadoutParser;
import net.minecraft.ChatFormatting;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.client.resources.language.I18n;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.event.entity.player.ItemTooltipEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import se.mickelus.tetra.items.modular.IModularItem;
import se.mickelus.tetra.module.ItemModule;
import se.mickelus.tetra.module.ItemModuleMajor;
import se.mickelus.tetra.module.data.ImprovementData;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

/**
 * 物品提示里的 DLC 词条：平时一行「DLC 词条：按住 Shift 查看」，按住 Shift 时按列表列出
 * 各部件的材料词条与档、DLC 改造与等级，以及各自的触发时机与冷却。升格已计入档，不单列。
 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID, value = Dist.CLIENT)
public final class ItemTooltips {
    private static final String[] ROMAN = {"", "I", "II", "III", "IV", "V", "VI", "VII"};

    @SubscribeEvent
    public static void onTooltip(ItemTooltipEvent event) {
        ItemStack stack = event.getItemStack();
        if (!(stack.getItem() instanceof IModularItem item)) return;
        List<Component> lines = describe(stack, item);
        if (lines.isEmpty()) return;
        if (Screen.hasShiftDown()) {
            event.getToolTip().add(Component.translatable("tooltip.sdbf_dlc3_tetra.traits").withStyle(ChatFormatting.GOLD));
            event.getToolTip().addAll(lines);
        } else {
            event.getToolTip().add(Component.translatable("tooltip.sdbf_dlc3_tetra.hint").withStyle(ChatFormatting.DARK_GRAY));
        }
    }

    /**
     * 列表：先一行列标「词条｜部件｜触发｜冷却」，再每个词条或改造一行（2026-12-03 作者定：列表风格，不写阶段号）。
     * 同名同档、触发相同的部件合成一行。
     */
    private static List<Component> describe(ItemStack stack, IModularItem item) {
        List<Component> rows = new ArrayList<>();
        if (LoadoutParser.isSlashBlade(stack)) {
            List<LoadoutParser.RawTrait> raw = new ArrayList<>();
            LoadoutParser.readBlade(stack, item, ClientTraits::traits, raw, null);
            // 词条、档与触发 → 部件
            Map<String, Set<String>> grouped = new LinkedHashMap<>();
            Map<String, String[]> infos = new HashMap<>();
            for (LoadoutParser.RawTrait r : raw) {
                String[] info = ClientTraits.traitInfo(r.ref().trait(), balanceSlot(r.part()));
                String key = r.ref().trait() + "|" + r.tier() + "|" + (info == null ? "" : info[0] + "|" + info[1]);
                grouped.computeIfAbsent(key, k -> new LinkedHashSet<>()).add(r.part());
                infos.put(key, info);
            }
            for (Map.Entry<String, Set<String>> row : grouped.entrySet()) {
                String[] key = row.getKey().split("\\|");
                List<String> parts = row.getValue().stream()
                        .map(p -> I18n.get("tooltip.sdbf_dlc3_tetra.part." + p)).distinct().toList();
                rows.add(row(ClientTraits.name(key[0]) + " " + roman(Integer.parseInt(key[1])), String.join("、", parts),
                        infos.get(row.getKey())));
            }
        }
        List<String> seen = new ArrayList<>();
        for (ItemModule module : item.getAllModules(stack)) {
            if (!(module instanceof ItemModuleMajor major)) continue;
            for (ImprovementData imp : major.getImprovements(stack)) {
                if (imp == null || imp.key == null || imp.group == null) continue;
                if (!imp.group.startsWith("dlc3_") || imp.group.startsWith("dlc3_ascend")) continue;
                String name = I18n.get("tetra.improvement." + imp.key + ".name");
                String text = imp.level > 0 ? name + " " + roman(imp.level) : name;
                if (seen.contains(text)) continue;
                seen.add(text);
                rows.add(row(text, I18n.get("tooltip.sdbf_dlc3_tetra.group." + imp.group), ClientTraits.improvementInfo(imp.key)));
            }
        }
        if (rows.isEmpty()) return rows;
        List<Component> out = new ArrayList<>();
        out.add(Component.translatable("tooltip.sdbf_dlc3_tetra.columns").withStyle(ChatFormatting.DARK_GRAY));
        out.addAll(rows);
        return out;
    }

    /** 一行：「· 名称｜部件｜触发｜冷却」。 */
    private static Component row(String name, String parts, String[] info) {
        String trigger = "—";
        String cooldown = "—";
        if (info != null) {
            String t = info[0];
            if (t.startsWith("merge:")) trigger = I18n.get("tooltip.sdbf_dlc3_tetra.merge", t.substring(6));
            else if (t.equals("passive")) trigger = I18n.get("tooltip.sdbf_dlc3_tetra.passive");
            else if (t.equals("active")) trigger = I18n.get("tooltip.sdbf_dlc3_tetra.active");
            else trigger = I18n.get("tooltip.sdbf_dlc3_tetra.entry." + t);
            double seconds = Double.parseDouble(info[1]);
            if (seconds > 0 && !t.startsWith("merge:")) {
                cooldown = I18n.get("tooltip.sdbf_dlc3_tetra.seconds",
                        seconds == Math.rint(seconds) ? Integer.toString((int) seconds) : Double.toString(seconds));
            }
        }
        return Component.literal("· " + name + "｜" + parts + "｜" + trigger + "｜" + cooldown).withStyle(ChatFormatting.GRAY);
    }

    private static String balanceSlot(String part) {
        return switch (part) {
            case "blade", "brittle_blade" -> "blade_material";
            case "handle" -> "handle_material";
            case "scabbard" -> "scabbard_material";
            case "tsuba" -> "tsuba_material";
            default -> part;              // socket、wrap
        };
    }

    private static String roman(int n) {
        return n >= 0 && n < ROMAN.length ? ROMAN[n] : Integer.toString(n);
    }

    private ItemTooltips() {
    }
}

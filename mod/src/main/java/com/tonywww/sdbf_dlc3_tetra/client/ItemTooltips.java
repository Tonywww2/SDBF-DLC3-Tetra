package com.tonywww.sdbf_dlc3_tetra.client;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.engine.Loadout;
import com.tonywww.sdbf_dlc3_tetra.engine.LoadoutParser;
import net.minecraft.ChatFormatting;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.client.resources.language.I18n;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;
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
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

/**
 * 物品提示里的 DLC 词条：平时一行「DLC 词条：按住 Shift 查看」，按住 Shift 时按列表列出
 * 各部件的材料词条与档、DLC 改造与等级，以及各自的触发时机与冷却。升格已计入档，不单列。
 * 拔刀剑原料直接列词条名与档，按住 Shift 时另写部位与效果。词条名平时就在提示里，JEI 按提示搜索时能找到原料。
 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID, value = Dist.CLIENT)
public final class ItemTooltips {
    private static final String[] ROMAN = {"", "I", "II", "III", "IV", "V", "VI", "VII"};

    @SubscribeEvent
    public static void onTooltip(ItemTooltipEvent event) {
        ItemStack stack = event.getItemStack();
        if (!(stack.getItem() instanceof IModularItem item)) {
            describeMaterial(stack, event.getToolTip());
            return;
        }
        boolean expanded = Screen.hasShiftDown();
        List<LoadoutParser.RawTrait> raw = new ArrayList<>();
        List<Loadout.ImprovementRef> improvements = new ArrayList<>();
        if (LoadoutParser.isSlashBlade(stack)) {
            // 同一次 Tetra 模块解析拿到词条和改造，避免为展开列表再次遍历所有改造。
            LoadoutParser.readBlade(stack, item, ClientTraits::traits, raw, improvements);
            improvements.removeIf(i -> !visible(i.group()));
        } else {
            for (ItemModule module : item.getAllModules(stack)) {
                if (!(module instanceof ItemModuleMajor major)) continue;
                for (ImprovementData imp : major.getImprovements(stack)) {
                    if (imp == null || imp.key == null || !visible(imp.group)) continue;
                    if (!expanded) {
                        hint(event);
                        return;
                    }
                    improvements.add(new Loadout.ImprovementRef(module.getSlot(), imp.key, imp.level, imp.group, null, 1));
                }
            }
        }
        if (raw.isEmpty() && improvements.isEmpty()) return;
        if (!expanded) {
            hint(event);
            return;
        }
        List<Component> lines = event.getToolTip();
        lines.add(Component.translatable("tooltip.sdbf_dlc3_tetra.traits").withStyle(ChatFormatting.GOLD));
        lines.add(Component.translatable("tooltip.sdbf_dlc3_tetra.columns").withStyle(ChatFormatting.DARK_GRAY));
        describe(raw, improvements, lines);
    }

    private static void describeMaterial(ItemStack stack, List<Component> lines) {
        Map<MaterialIndex.Trait, Set<String>> traits = MaterialIndex.find(stack);
        if (traits.isEmpty()) return;
        if (Screen.hasShiftDown()) {
            traits.forEach((trait, parts) -> {
                lines.add(trait.name().withStyle(ChatFormatting.AQUA)
                        .append(Component.literal("｜").append(MaterialIndex.parts(MaterialIndex.ordered(parts)))
                                .withStyle(ChatFormatting.DARK_GRAY)));
                lines.add(Component.literal("  ").append(trait.summary()).withStyle(ChatFormatting.GRAY));
            });
            return;
        }
        // 同名同档、作用不同的部位平时合成一行，展开后分开写
        Set<String> seen = new HashSet<>();
        MutableComponent last = null;
        for (var trait : traits.keySet()) {
            if (!seen.add(trait.id() + trait.tier())) continue;
            last = trait.name().withStyle(ChatFormatting.AQUA);
            lines.add(last);
        }
        last.append(Component.literal(" [Shift]").withStyle(ChatFormatting.DARK_GRAY));
    }

    private static boolean visible(String group) {
        return group != null && group.startsWith("dlc3_") && !group.startsWith("dlc3_ascend");
    }

    private static void hint(ItemTooltipEvent event) {
        event.getToolTip().add(Component.translatable("tooltip.sdbf_dlc3_tetra.hint").withStyle(ChatFormatting.DARK_GRAY));
    }

    private record TraitRow(String trait, int tier, String trigger, String cooldown) {}

    /** 同名同档、触发相同的部件合成一行。只在展开时分组和翻译。 */
    private static void describe(List<LoadoutParser.RawTrait> raw, List<Loadout.ImprovementRef> improvements,
                                 List<Component> rows) {
        Map<TraitRow, Set<String>> grouped = new LinkedHashMap<>();
        for (var r : raw) {
            String trait = r.ref().trait();
            String[] info = ClientTraits.traitInfo(trait, balanceSlot(r.part()));
            var key = new TraitRow(trait, r.tier(), info == null ? null : info[0], info == null ? null : info[1]);
            grouped.computeIfAbsent(key, k -> new LinkedHashSet<>())
                    .add(I18n.get("tooltip.sdbf_dlc3_tetra.part." + r.part()));
        }
        grouped.forEach((key, parts) -> rows.add(row(ClientTraits.name(key.trait()) + " " + roman(key.tier()),
                String.join("、", parts), key.trigger(), key.cooldown())));
        Set<String> seen = new HashSet<>();
        for (var imp : improvements) {
            String name = I18n.get("tetra.improvement." + imp.key() + ".name");
            String text = imp.level() > 0 ? name + " " + roman(imp.level()) : name;
            if (!seen.add(text)) continue;
            String[] info = ClientTraits.improvementInfo(imp.key());
            rows.add(row(text, I18n.get("tooltip.sdbf_dlc3_tetra.group." + imp.group()),
                    info == null ? null : info[0], info == null ? null : info[1]));
        }
    }

    /** 一行：「· 名称｜部件｜触发｜冷却」。 */
    private static Component row(String name, String parts, String t, String duration) {
        String trigger = "—";
        String cooldown = "—";
        if (t != null) {
            if (t.startsWith("merge:")) trigger = I18n.get("tooltip.sdbf_dlc3_tetra.merge", t.substring(6));
            else if (t.equals("passive")) trigger = I18n.get("tooltip.sdbf_dlc3_tetra.passive");
            else if (t.equals("active")) trigger = I18n.get("tooltip.sdbf_dlc3_tetra.active");
            else trigger = I18n.get("tooltip.sdbf_dlc3_tetra.entry." + t);
            double seconds = Double.parseDouble(duration);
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

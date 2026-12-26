package com.tonywww.sdbf_dlc3_tetra.client;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.tonywww.slashblade_sendims.api.MaterialTraitPages.Material;
import com.tonywww.slashblade_sendims.api.MaterialTraitPages.Row;
import net.minecraft.ChatFormatting;
import net.minecraft.client.resources.language.I18n;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;

import java.math.BigDecimal;
import java.math.MathContext;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** JEI 材料词条页的内容，原料与词条取自 {@link MaterialIndex}。 */
public final class MaterialGuide {
    private static final String PREFIX = MaterialIndex.PREFIX;
    private static final Component ACTIVE = Component.keybind("key.sdbf_dlc3_tetra.active_skill");
    private static final int INPUT_LABEL_COLOR = 0x6EC6FF;
    private static final int INPUT_TEXT_COLOR = 0xCBEAFF;

    static List<Material> collect(JsonObject slots) {
        List<Material> result = new ArrayList<>();
        for (MaterialIndex.Entry entry : MaterialIndex.entries(slots)) {
            result.add(new Material(entry.input(),
                    entry.traits().entrySet().stream().map(e -> describe(e.getKey(), e.getValue())).toList()));
        }
        return result;
    }

    private static MutableComponent tr(String key, Object... args) {
        return Component.translatable(PREFIX + key, args);
    }

    private static Row describe(MaterialIndex.Trait trait, Map<String, JsonObject> byPart) {
        String key = "trait." + trait.text();
        Component name = trait.name();
        List<String> ordered = MaterialIndex.ordered(byPart.keySet());
        Component slots = MaterialIndex.parts(ordered);
        Component headerSlots = MaterialIndex.parts(ordered, " / ");

        List<Component> details = new ArrayList<>();
        // 标题行：词条名与档位 · 适用部位
        details.add(name.copy().withStyle(ChatFormatting.AQUA, ChatFormatting.BOLD)
                .append(Component.literal(" · ").withStyle(ChatFormatting.DARK_GRAY))
                .append(headerSlots.copy().withStyle(ChatFormatting.GRAY)));
        // 前置条件（若有）置于最前，避免被机制描述淹没
        if (I18n.exists(PREFIX + key + ".require")) {
            details.add(tr("label.require").withStyle(ChatFormatting.YELLOW)
                    .append(tr(key + ".require").withStyle(ChatFormatting.WHITE)));
        }
        // 核心机制说明
        details.add(tr(key + ".detail").withStyle(ChatFormatting.WHITE));

        // 量纲明确的单件数值（按相同数值合并部位）
        Map<String, List<String>> figures = new LinkedHashMap<>();
        Map<String, Double> timers = new LinkedHashMap<>();
        for (String part : ordered) {
            for (var effect : byPart.get(part).entrySet()) {
                String id = effect.getKey();
                JsonArray stats = effect.getValue().getAsJsonArray();
                String value = numberLine(id, stats.get(0).getAsDouble(), stats.get(1).getAsDouble());
                if (value != null) figures.computeIfAbsent(value, ignored -> new ArrayList<>()).add(part);
                double seconds = stats.get(2).getAsDouble();
                if (seconds > 0) timers.put(id, seconds);
            }
        }
        figures.forEach((value, where) -> {
            MutableComponent line = Component.literal("▪ ").withStyle(ChatFormatting.GREEN);
            if (where.size() != ordered.size()) {
                line.append(MaterialIndex.parts(where, "·").withStyle(ChatFormatting.GRAY))
                        .append(tr("colon").withStyle(ChatFormatting.GRAY));
            }
            details.add(line.append(Component.literal(value).withStyle(ChatFormatting.GREEN)));
        });

        // 连段强化条件
        if (I18n.exists(PREFIX + key + ".condition")) {
            details.add(tr("label.condition").withStyle(ChatFormatting.LIGHT_PURPLE)
                    .append(tr(key + ".condition").withStyle(ChatFormatting.GRAY)));
        }
        // 冷却
        timers.forEach((id, seconds) -> {
            String timer = I18n.exists(PREFIX + "cooldown." + id) ? "cooldown." + id : "cooldown";
            details.add(tr("label.cooldown").withStyle(ChatFormatting.GOLD)
                    .append(tr(timer, number(seconds)).withStyle(ChatFormatting.YELLOW)));
        });
        // 实战操作（支持 \n 拆分为清晰多行；单行保留动态按键绑定组件）
        if (I18n.exists(PREFIX + key + ".input")) {
            String pattern = I18n.get(PREFIX + key + ".input");
            if (!pattern.contains("\n")) {
                details.add(tr("label.input").withStyle(s -> s.withColor(INPUT_LABEL_COLOR))
                        .append(tr(key + ".input", ACTIVE).withStyle(s -> s.withColor(INPUT_TEXT_COLOR))));
            } else {
                String raw = tr(key + ".input", ACTIVE).getString();
                for (String partLine : raw.split("\n")) {
                    String trimmed = partLine.trim();
                    if (trimmed.isEmpty()) continue;
                    int colon = trimmed.indexOf('：');
                    int asciiColon = trimmed.indexOf(": ");
                    if (trimmed.startsWith("▸ ") && (colon > 0 || asciiColon > 0)) {
                        int split = colon > 0 && (asciiColon < 0 || colon < asciiColon) ? colon + 1 : asciiColon + 2;
                        details.add(Component.literal(trimmed.substring(0, split)).withStyle(s -> s.withColor(INPUT_LABEL_COLOR))
                                .append(Component.literal(trimmed.substring(split)).withStyle(s -> s.withColor(INPUT_TEXT_COLOR))));
                    } else {
                        details.add(tr("label.input").withStyle(s -> s.withColor(INPUT_LABEL_COLOR))
                                .append(Component.literal(trimmed).withStyle(s -> s.withColor(INPUT_TEXT_COLOR))));
                    }
                }
            }
        }
        return new Row(name, slots, trait.summary(), details);
    }

    static String number(double value) {
        return BigDecimal.valueOf(value).round(new MathContext(4)).stripTrailingZeros().toPlainString();
    }

    private static String pct(double value) {
        return number(100 * value) + "%";
    }

    /** 只显示量纲明确的单件数值，派生伤害要经过实战结算，不能把系数当成伤害。 */
    public static String numberLine(String id, double in, double out) {
        return switch (id) {
            case "charge_pierce" -> tr("value.full", number(100 * in), number(100 * out)).getString();
            case "charge_recharge" -> tr("value.recharge", number(100 * in), number(100 * out)).getString();
            case "socket_crystal_state", "socket_edge_rim" -> tr("value.capped", number(100 * in)).getString();
            case "socket_chaos" -> tr("value.chaos", number(100 * in)).getString();
            case "hex_rage", "metal_ranger" -> pairCapped(pct(in), pct(out));
            case "plague_lost" -> pairPerStack(pct(in), pct(out));
            case "armor_bulwark", "armor_bulwark_socket", "wood_padding", "metal_ward" ->
                    tr("value.defense", number(100 * in)).getString();
            case "socket_sands" -> tr("value.sands", number(100 * in)).getString();
            case "socket_nourish" -> tr("value.heal", number(100 * in)).getString();
            case "stone_far_edge", "wood_close_in" -> tr("value.reach", number(in)).getString();
            case "crit_damage", "crit_precision", "crit_lucky", "charge_momentum", "wood_light_edge", "wind_gale",
                    "phys_lunge", "metal_hard_edge", "ocean_child", "wind_float", "magnet_attract",
                    "frost_arrogance", "head_battle_will", "summon_command", "wind_return",
                    "charge_steady", "bio_primal_core" ->
                    pair(pct(in), pct(out));
            case "fire_blaze", "frost_edge", "hex_carve", "phys_keen", "phys_heavy_blow" ->
                    pair(number(in), number(out));
            default -> null;
        };
    }

    private static String pair(String in, String out) {
        return in.equals(out) ? tr("value.fixed", in).getString() : tr("value.combo", out, in).getString();
    }

    private static String pairCapped(String in, String out) {
        return in.equals(out)
                ? tr("value.capped", in.endsWith("%") ? in.substring(0, in.length() - 1) : in).getString()
                : tr("value.combo_capped", out, in).getString();
    }

    private static String pairPerStack(String in, String out) {
        return in.equals(out) ? tr("value.per_stack_fixed", in).getString() : tr("value.per_stack_combo", out, in).getString();
    }

    private MaterialGuide() {}
}

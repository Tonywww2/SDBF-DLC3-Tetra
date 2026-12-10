package com.tonywww.sdbf_dlc3_tetra.command;

import com.mojang.brigadier.CommandDispatcher;
import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.data.MaterialCheck;
import com.tonywww.sdbf_dlc3_tetra.effect.Conditions;
import com.tonywww.sdbf_dlc3_tetra.engine.EffectInstance;
import com.tonywww.sdbf_dlc3_tetra.engine.EntryResolver;
import com.tonywww.sdbf_dlc3_tetra.engine.Loadout;
import com.tonywww.sdbf_dlc3_tetra.engine.LoadoutParser;
import com.tonywww.sdbf_dlc3_tetra.engine.ProfileCache;
import com.tonywww.sdbf_dlc3_tetra.engine.Scheduler;
import com.tonywww.sdbf_dlc3_tetra.engine.Settlement;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import mods.flammpfeil.slashblade.capability.concentrationrank.CapabilityConcentrationRank;
import mods.flammpfeil.slashblade.item.ItemSlashBlade;
import net.minecraft.ChatFormatting;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.arguments.EntityArgument;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.event.RegisterCommandsEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.registries.ForgeRegistries;
import net.tracen.umapyoi.api.UmapyoiAPI;
import net.tracen.umapyoi.utils.UmaSoulUtils;
import se.mickelus.tetra.effect.ItemEffect;
import se.mickelus.tetra.items.modular.IModularItem;
import se.mickelus.tetra.module.ItemModule;
import se.mickelus.tetra.module.ItemModuleMajor;
import se.mickelus.tetra.module.data.ImprovementData;
import se.mickelus.tetra.module.data.VariantData;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/**
 * 管理员调试命令，随模组发布：
 * /dlc3 inspect（手持物品的 Tetra 模块、改造、效果与拔刀剑状态）、/dlc3 trace（逐击记录入口）、
 * /dlc3 profile [玩家]（配装档案）、/dlc3 meter start|stop（按来源统计伤害）、/dlc3 check（材料 key 核对）。
 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID)
public final class Dlc3Command {

    @SubscribeEvent
    public static void onRegister(RegisterCommandsEvent event) {
        register(event.getDispatcher());
    }

    private static void register(CommandDispatcher<CommandSourceStack> dispatcher) {
        dispatcher.register(Commands.literal("dlc3").requires(s -> s.hasPermission(2))
                .then(Commands.literal("inspect")
                        .executes(c -> inspect(c.getSource(), c.getSource().getPlayerOrException())))
                .then(Commands.literal("trace")
                        .executes(c -> trace(c.getSource(), c.getSource().getPlayerOrException(), null))
                        .then(Commands.literal("on").executes(c -> trace(c.getSource(), c.getSource().getPlayerOrException(), true)))
                        .then(Commands.literal("off").executes(c -> trace(c.getSource(), c.getSource().getPlayerOrException(), false))))
                .then(Commands.literal("profile")
                        .executes(c -> profile(c.getSource(), c.getSource().getPlayerOrException()))
                        .then(Commands.argument("player", EntityArgument.player())
                                .executes(c -> profile(c.getSource(), EntityArgument.getPlayer(c, "player")))))
                .then(Commands.literal("check").executes(c -> check(c.getSource())))
                .then(Commands.literal("meter")
                        .then(Commands.literal("start").executes(c -> meter(c.getSource(), c.getSource().getPlayerOrException(), true)))
                        .then(Commands.literal("stop").executes(c -> meter(c.getSource(), c.getSource().getPlayerOrException(), false)))));
    }

    // ------------------------------------------------------------------ inspect

    private static int inspect(CommandSourceStack source, ServerPlayer player) {
        List<String> lines = new ArrayList<>();
        ItemStack stack = player.getMainHandItem();
        lines.add("物品 " + ForgeRegistries.ITEMS.getKey(stack.getItem()) + (LoadoutParser.isSlashBlade(stack) ? "（拔刀剑）" : ""));
        stack.getCapability(ItemSlashBlade.BLADESTATE).ifPresent(s -> {
            lines.add(String.format(Locale.ROOT, "招式 %s｜当前 %s｜根 %s｜入口 %s", s.getComboSeq(),
                    s.resolvCurrentComboState(player), s.getComboRoot(), EntryResolver.entry(s.getComboSeq())));
            lines.add(String.format(Locale.ROOT, "上次出招 %d｜精炼 %d｜击杀 %d｜耀魂 %d｜刀状态基础攻击 %.2f｜攻击倍率 %.2f",
                    s.getLastActionTime(), s.getRefine(), s.getKillCount(), s.getProudSoulCount(),
                    s.getBaseAttackModifier(), s.getAttackAmplifier()));
        });
        lines.add(String.format(Locale.ROOT, "攻击属性 %.2f（B 的候选值）", player.getAttributeValue(Attributes.ATTACK_DAMAGE)));
        player.getCapability(CapabilityConcentrationRank.RANK_POINT).ifPresent(r ->
                lines.add("评分 " + r.getRank(player.level().getGameTime()) + "（level " + Conditions.rankLevel(player) + "）"));
        ItemStack soul = UmapyoiAPI.getUmaSoul(player);
        if (!soul.isEmpty()) {
            lines.add("行动力 " + UmaSoulUtils.getActionPoint(soul) + " / " + UmaSoulUtils.getMaxActionPoint(soul));
        }
        if (stack.getItem() instanceof IModularItem item) {
            Dlc3Data data = Dlc3Data.get();
            for (ItemModule module : item.getAllModules(stack)) {
                VariantData v = module.getVariantData(stack);
                String variant = v == null ? "?" : v.key;
                lines.add("模块 " + module.getSlot() + "｜" + module.getKey() + "｜变体 " + variant
                        + (v != null && v.category != null ? "｜类别 " + v.category : ""));
                if (module instanceof ItemModuleMajor major) {
                    for (ImprovementData imp : major.getImprovements(stack)) {
                        lines.add("  改造 " + imp.key + " 等级 " + imp.level + (imp.group != null ? "（组 " + imp.group + "）" : ""));
                    }
                }
                if (variant.contains("/")) {
                    String material = variant.substring(variant.indexOf('/') + 1);
                    Dlc3Data.MaterialInfo info = data.materials.get(material);
                    if (info != null) lines.add("  材料 " + material + "：" + info.name() + "（" + info.origin() + "，" + info.group() + ".x）");
                }
            }
            StringBuilder effects = new StringBuilder("Tetra 效果");
            for (ItemEffect e : item.getEffects(stack)) {
                effects.append(' ').append(e.getKey()).append('=').append(item.getEffectLevel(stack, e));
            }
            lines.add(effects.toString());
        }
        send(source, lines);
        return 1;
    }

    // ------------------------------------------------------------------ trace

    private static int trace(CommandSourceStack source, ServerPlayer player, Boolean on) {
        PlayerState state = PlayerState.get(player);
        state.trace = on == null ? !state.trace : on;
        source.sendSuccess(() -> Component.literal("[DLC3] 逐击记录" + (state.trace ? "已开启" : "已关闭")), false);
        return 1;
    }

    // ------------------------------------------------------------------ profile

    private static int profile(CommandSourceStack source, ServerPlayer player) {
        Loadout loadout = ProfileCache.get(player);
        Dlc3Data data = Dlc3Data.get();
        PlayerState state = PlayerState.get(player);
        long now = Scheduler.now();
        List<String> lines = new ArrayList<>();
        lines.add(player.getGameProfile().getName() + " 的配装（B = " + String.format(Locale.ROOT, "%.2f", Settlement.bladeAttack(player)) + "）");
        if (loadout.traits.isEmpty()) lines.add("没有 DLC 材料词条");
        for (Loadout.PartTrait pt : loadout.traits) {
            lines.add(String.format(Locale.ROOT, "词条 %s｜%s %s｜%d 档｜%s %d 份", data.traitName(pt.trait().trait()),
                    pt.part(), pt.materialKey(), pt.tier(), shareName(pt.trait().share()), pt.shares()));
        }
        for (Loadout.ImprovementRef imp : loadout.improvements) {
            if (imp.key().contains("dlc3")) lines.add("改造 " + imp.key() + " 等级 " + imp.level() + "（" + imp.location() + "）");
        }
        for (Map.Entry<String, EffectInstance> e : loadout.byId.entrySet()) {
            EffectInstance inst = e.getValue();
            lines.add(String.format(Locale.ROOT, "效果 %s｜%s｜%s｜%d 档｜%.1f 份｜值 %.4f｜冷却剩 %.1f 秒｜来源 %s",
                    inst.def.name(), inst.id(), inst.def.entry() == null ? "常驻" : inst.def.entry(), inst.tier,
                    inst.shares, inst.value, state.cooldownLeft(inst.id(), now) / 20.0, String.join("、", inst.sources)));
        }
        if (loadout.byId.isEmpty()) lines.add("没有生效的效果（效果数据随各体系实装）");
        loadout.modifiers.forEach((k, v) -> lines.add(String.format(Locale.ROOT, "修正 %s %+.2f", k, v)));
        state.resources().forEach((id, r) -> lines.add("资源 " + id + " = " + state.resource(id, now) + " / " + r.max));
        double bonus = state.damageBonus(now, true);
        if (bonus > 0) lines.add(String.format(Locale.ROOT, "增益窗口合计 +%.1f%%", bonus * 100));
        if (state.shieldGranted > 0 && state.shieldUntil > now) lines.add(String.format(Locale.ROOT, "护盾 %.1f", state.shieldGranted));
        send(source, lines);
        return 1;
    }

    private static String shareName(String share) {
        return switch (share) {
            case "offense" -> "输出";
            case "defense" -> "防御";
            default -> "功能";
        };
    }

    // ------------------------------------------------------------------ meter

    private static int meter(CommandSourceStack source, ServerPlayer player, boolean start) {
        PlayerState state = PlayerState.get(player);
        long now = Scheduler.now();
        if (start) {
            state.meter = new PlayerState.Meter(now);
            source.sendSuccess(() -> Component.literal("[DLC3] 开始统计伤害"), false);
            return 1;
        }
        PlayerState.Meter meter = state.meter;
        state.meter = null;
        if (meter == null) {
            source.sendFailure(Component.literal("[DLC3] 还没有开始统计"));
            return 0;
        }
        double seconds = Math.max(0.05, (now - meter.start) / 20.0);
        List<String> lines = new ArrayList<>();
        double total = meter.bySource.values().stream().mapToDouble(Double::doubleValue).sum();
        lines.add(String.format(Locale.ROOT, "%.1f 秒，合计 %.1f，每秒 %.2f", seconds, total, total / seconds));
        meter.bySource.forEach((k, v) -> lines.add(String.format(Locale.ROOT, "  %s %.1f（每秒 %.2f）", k, v, v / seconds)));
        send(source, lines);
        return 1;
    }

    private static int check(CommandSourceStack source) {
        List<String> problems = MaterialCheck.run();
        if (problems.isEmpty()) {
            source.sendSuccess(() -> Component.literal("[DLC3] 材料词条表的 " + Dlc3Data.get().materials.size()
                    + " 个材料都在 Tetra 材料数据里，DLC 镶嵌与升格改造已加载"), false);
        } else {
            source.sendFailure(Component.literal("[DLC3] 材料检查发现 " + problems.size() + " 个问题："));
            send(source, problems);
        }
        return problems.isEmpty() ? 1 : 0;
    }

    private static void send(CommandSourceStack source, List<String> lines) {
        for (String line : lines) {
            source.sendSuccess(() -> Component.literal(line).withStyle(ChatFormatting.GRAY), false);
        }
    }

    private Dlc3Command() {
    }
}

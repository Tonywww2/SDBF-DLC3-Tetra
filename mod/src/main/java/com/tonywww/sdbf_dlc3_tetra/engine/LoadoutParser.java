package com.tonywww.sdbf_dlc3_tetra.engine;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import mods.flammpfeil.slashblade.item.ItemSlashBlade;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.registries.ForgeRegistries;
import se.mickelus.tetra.effect.ItemEffect;
import se.mickelus.tetra.items.modular.IModularItem;
import se.mickelus.tetra.module.ItemModule;
import se.mickelus.tetra.module.ItemModuleMajor;
import se.mickelus.tetra.module.data.ImprovementData;
import se.mickelus.tetra.module.data.VariantData;
import top.theillusivec4.curios.api.CuriosApi;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.function.BiFunction;

/**
 * 从玩家身上读配装：主手的模块化拔刀剑、四件护甲、锻核与咒戒饰品位。
 * 只在配装变化时调用，命中时不读物品。
 */
public final class LoadoutParser {
    public static final String SLOT_FORGE_HEART = "forge_heart";
    public static final String SLOT_HEX_RING = "hex_ring";
    /** 读取的饰品位：DLC 的锻核、咒戒，以及独立饰品所在的主包饰品位（主包饰品位只认本模组的物品）。 */
    public static final String[] CURIO_SLOTS = {SLOT_FORGE_HEART, SLOT_HEX_RING, "necklace", "hands", "feet", "head", "charm"};
    public static final String NAMESPACE = "sdbf_dlc3_tetra";
    private static final EquipmentSlot[] ARMOR = {EquipmentSlot.HEAD, EquipmentSlot.CHEST, EquipmentSlot.LEGS, EquipmentSlot.FEET};

    public static Loadout parse(ServerPlayer player, Dlc3Data data) {
        List<Loadout.PartTrait> traits = new ArrayList<>();
        List<Loadout.ImprovementRef> improvements = new ArrayList<>();
        List<String> curioItems = new ArrayList<>();
        Map<String, Integer> curioTiers = new HashMap<>();

        ItemStack blade = player.getMainHandItem();
        if (isSlashBlade(blade) && blade.getItem() instanceof IModularItem item) {
            List<RawTrait> raw = new ArrayList<>();
            readBlade(blade, item, data::traits, raw, improvements);
            for (RawTrait r : raw) traits.add(withShares(data, r));
        }
        for (EquipmentSlot slot : ARMOR) {
            ItemStack stack = player.getItemBySlot(slot);
            if (stack.getItem() instanceof IModularItem item) {
                readArmor(stack, item, slot.getName(), improvements);
            }
        }
        for (String slotId : CURIO_SLOTS) {
            boolean dlcSlot = SLOT_FORGE_HEART.equals(slotId) || SLOT_HEX_RING.equals(slotId);
            for (ItemStack stack : curios(player, slotId)) {
                String itemId = Objects.toString(ForgeRegistries.ITEMS.getKey(stack.getItem()));
                if (!dlcSlot && !itemId.startsWith(NAMESPACE + ":")) continue;
                curioItems.add(itemId);
                int tier = 1;
                if (stack.getItem() instanceof IModularItem item) {
                    // 饰品的档：模块变体上的 Tetra 效果 dlc3_tier（例如熔火之心的火芯）；几个模块都带档时取最高
                    int variantMax = 0;
                    for (ItemModule module : item.getAllModules(stack)) {
                        variantMax = Math.max(variantMax, variantTier(module.getVariantData(stack)));
                    }
                    tier = Math.max(1, variantMax > 0 ? variantMax : item.getEffectLevel(stack, TIER_EFFECT));
                    readImprovements(stack, item, "curio/" + slotId, improvements);
                }
                curioTiers.merge(itemId, tier, Math::max);
                if (stack.getItem() instanceof IModularItem item) {
                    // 模块变体也作为来源：「物品#变体 key」（例如动力核心的电机、活体核心的血清）；
                    // 变体自带档时按自己的档（灾变之心的插件、炼金戒指的试剂各自定档），否则同饰品
                    for (ItemModule module : item.getAllModules(stack)) {
                        VariantData v = module.getVariantData(stack);
                        if (v == null || v.key == null) continue;
                        String key = itemId + "#" + v.key;
                        int own = variantTier(v);
                        curioItems.add(key);
                        curioTiers.merge(key, own > 0 ? own : tier, Math::max);
                    }
                }
            }
        }
        return build(data, traits, improvements, curioItems, curioTiers, fingerprint(player));
    }

    /** 刀式改造的 key 前缀。 */
    public static final String FORM_PREFIX = "slashblade/dlc3_form/";

    /** 饰品档的 Tetra 效果。 */
    public static final ItemEffect TIER_EFFECT = ItemEffect.get("dlc3_tier");

    /** 模块变体自带的档（Tetra 效果 dlc3_tier），没有时为 0。 */
    static int variantTier(VariantData v) {
        return v == null || v.effects == null ? 0 : v.effects.getLevel(TIER_EFFECT);
    }

    /** 部件上的一条材料词条，档已计入升格（份额另算）。 */
    public record RawTrait(String part, String materialKey, Dlc3Data.TraitRef ref, int tier) {
    }

    /**
     * 读拔刀剑五个模块的材料、镶嵌、缠带与升格，得到各部件的词条；改造另记到 improvements（可为 null）。
     * lookup：部件位、材料 key → 词条。服务端用 Dlc3Data，客户端的物品提示用同步来的表。
     */
    public static void readBlade(ItemStack stack, IModularItem item, BiFunction<String, String, List<Dlc3Data.TraitRef>> lookup,
                                 List<RawTrait> out, List<Loadout.ImprovementRef> improvements) {
        for (ItemModule module : item.getAllModules(stack)) {
            VariantData variant = module.getVariantData(stack);
            String part = variant == null ? null : partOf(variant.key);
            String material = variant == null ? null : variant.key.substring(variant.key.indexOf('/') + 1);
            String socket = null;
            String wrap = null;
            int ascend = 0;
            int socketAscend = 0;
            int wrapAscend = 0;
            String socketAscendMaterial = null;
            String wrapAscendMaterial = null;
            if (module instanceof ItemModuleMajor major) {
                for (ImprovementData imp : major.getImprovements(stack)) {
                    if (imp == null || imp.key == null) continue;
                    if (improvements != null) {
                        improvements.add(new Loadout.ImprovementRef("blade/" + module.getSlot(), imp.key, imp.level,
                                imp.group, null, 1));
                    }
                    if (imp.key.startsWith("slashblade/socket/") || imp.key.startsWith("slashblade/dlc3_socket/")) {
                        socket = lastSegment(imp.key);
                    } else if (imp.key.startsWith("handle/wrap/")) {
                        wrap = lastSegment(imp.key);
                    } else if (imp.key.startsWith("slashblade/dlc3_ascend_socket/")) {
                        // 镶嵌升格：key 末段是升格时的镶嵌材料，换了镶嵌就不再生效
                        socketAscend = imp.level;
                        socketAscendMaterial = lastSegment(imp.key);
                    } else if (imp.key.startsWith("slashblade/dlc3_ascend_wrap/")) {
                        wrapAscend = imp.level;
                        wrapAscendMaterial = lastSegment(imp.key);
                    } else if (imp.key.startsWith("slashblade/dlc3_ascend") && lastSegment(imp.key).equals(material)) {
                        ascend = Math.max(ascend, imp.level);
                    }
                }
            }
            if (socket != null) {
                addRaw(lookup, out, "socket", socket, socket.equals(socketAscendMaterial) ? socketAscend : 0);
            }
            if (wrap != null) {
                addRaw(lookup, out, "wrap", wrap, wrap.equals(wrapAscendMaterial) ? wrapAscend : 0);
            }
            if (part != null) {
                addRaw(lookup, out, part, material, ascend);
            }
        }
    }

    /**
     * 护甲：DLC 改造装在基础模块（head/base、chest/base、legs/belt）与左右靴（feet/left、feet/right）上。
     * 靴子两只合算一件：每只的数值、份额与套装件数按一半计。
     */
    private static void readArmor(ItemStack stack, IModularItem item, String piece, List<Loadout.ImprovementRef> out) {
        for (ItemModule module : item.getAllModules(stack)) {
            if (!(module instanceof ItemModuleMajor major)) continue;
            double weight = module.getSlot().startsWith("feet/") ? 0.5 : 1;
            for (ImprovementData imp : major.getImprovements(stack)) {
                if (imp != null && imp.key != null) {
                    out.add(new Loadout.ImprovementRef("armor/" + piece + "/" + module.getSlot(), imp.key, imp.level,
                            imp.group, piece, weight));
                }
            }
        }
    }

    private static void readImprovements(ItemStack stack, IModularItem item, String location, List<Loadout.ImprovementRef> out) {
        for (ItemModule module : item.getAllModules(stack)) {
            if (module instanceof ItemModuleMajor major) {
                for (ImprovementData imp : major.getImprovements(stack)) {
                    if (imp != null && imp.key != null) {
                        out.add(new Loadout.ImprovementRef(location + "/" + module.getSlot(), imp.key, imp.level, imp.group,
                                null, 1));
                    }
                }
            }
        }
    }

    private static void addRaw(BiFunction<String, String, List<Dlc3Data.TraitRef>> lookup, List<RawTrait> out, String part,
                               String materialKey, int ascendTier) {
        for (Dlc3Data.TraitRef ref : lookup.apply(part, materialKey)) {
            out.add(new RawTrait(part, materialKey, ref, Math.max(ref.tier(), ascendTier)));
        }
    }

    private static Loadout.PartTrait withShares(Dlc3Data data, RawTrait r) {
        String balanceSlot = balanceSlot(r.part());
        Dlc3Data.SlotShare slot = data.balance.slot(balanceSlot);
        int shares = switch (r.ref().share()) {
            case "offense" -> slot.offense();
            case "defense" -> slot.defense();
            default -> 0;
        };
        return new Loadout.PartTrait(r.part(), balanceSlot, r.materialKey(), r.ref(), r.tier(), shares);
    }

    private static Loadout build(Dlc3Data data, List<Loadout.PartTrait> traits, List<Loadout.ImprovementRef> improvements,
                                 List<String> curioItems, Map<String, Integer> curioTiers, long fingerprint) {
        Map<String, EffectInstance> byId = new LinkedHashMap<>();
        // 配装条件 requires_traits：这些词条都在配装里时效果才生效（例如磁流核要求北极、南极部件都有）
        java.util.Set<String> traitIds = new java.util.HashSet<>();
        traits.forEach(pt -> traitIds.add(pt.trait().trait()));
        // requires_items：饰品位上戴着这些物品（或「物品#变体」，末尾 * 为前缀）之一时才生效
        // （例如咒魂纹样 4 件要求咒戒位是诅咒戒指，项链的第二枚章片要求吊坠是十字吊坠）
        java.util.function.Predicate<Dlc3Data.EffectDef> allowedBase = def -> {
            if (def.params().has("requires_items")) {
                boolean any = false;
                for (JsonElement t : def.params().getAsJsonArray("requires_items")) {
                    String want = t.getAsString();
                    if (want.endsWith("*")) {
                        String prefix = want.substring(0, want.length() - 1);
                        if (curioItems.stream().anyMatch(c -> c.startsWith(prefix))) any = true;
                    } else if (curioItems.contains(want)) {
                        any = true;
                    }
                }
                if (!any) return false;
            }
            // requires_improvements：装着这些改造（按 key 前缀）之一时才生效（2026-12-09 作者批准）
            if (def.params().has("requires_improvements")) {
                boolean any = false;
                for (JsonElement t : def.params().getAsJsonArray("requires_improvements")) {
                    if (hasImprovement(improvements, t.getAsString())) any = true;
                }
                if (!any) return false;
            }
            if (!def.params().has("requires_traits")) return true;
            for (JsonElement t : def.params().getAsJsonArray("requires_traits")) {
                if (!traitIds.contains(t.getAsString())) return false;
            }
            return true;
        };
        // 刀式（猎首的凶器）：改造组 dlc3_form 选定的刀式；没选时 default_form 的效果生效（强斩）
        String chosenForm = improvements.stream().filter(i -> i.key().startsWith(FORM_PREFIX))
                .map(i -> lastSegment(i.key())).findFirst().orElse(null);
        java.util.function.Predicate<Dlc3Data.EffectDef> allowed = def -> {
            if (!allowedBase.test(def)) return false;
            if (!def.params().has("form")) return true;
            String form = def.params().get("form").getAsString();
            return chosenForm == null ? def.flag("default_form") : form.equals(chosenForm);
        };
        // 平衡调整方案的变体：按刀式、刀条词条或改造选定，都不符合时用效果本身的数值（体系第一套配装）
        Map<String, Dlc3Data.Tuning> tunings = new HashMap<>();
        java.util.function.Function<Dlc3Data.EffectDef, Dlc3Data.Tuning> tuningOf = def -> tunings.computeIfAbsent(def.id(), k -> {
            for (Dlc3Data.Variant v : def.variants()) {
                boolean ok = v.form() != null ? v.form().equals(chosenForm)
                        : !v.traits().isEmpty() ? traitIds.containsAll(v.traits())
                        : v.improvements().stream().anyMatch(key -> hasImprovement(improvements, key));
                if (ok) return v.tuning();
            }
            return def.tuning();
        });
        java.util.function.Function<Dlc3Data.EffectDef, EffectInstance> create = def -> new EffectInstance(def, tuningOf.apply(def));
        // 材料词条：同名效果按各部件份额相加，部件档不同时分别换算
        for (Loadout.PartTrait pt : traits) {
            for (Dlc3Data.EffectDef def : data.effectsByTrait.getOrDefault(pt.trait().trait(), List.of())) {
                if (!def.slots().isEmpty() && !def.slots().contains(pt.balanceSlot())) continue;
                if (!allowed.test(def)) continue;
                Dlc3Data.Tuning t = tuningOf.apply(def);
                double v = t.value(pt.tier());
                if (Double.isNaN(v)) continue;
                double k = def.share() > 0 ? pt.shares() / def.share() : 1;
                byId.computeIfAbsent(def.id(), x -> create.apply(def))
                        .add(pt.tier(), pt.shares(), v * k, t.valueOut(pt.tier()) * k, pt.part() + ":" + pt.materialKey());
            }
        }
        // 改造：按 key 前缀匹配，档 = 改造等级。打磨线（per_level）每级一份：档取 min(等级, 4)，数值 × 等级。
        // 只认一枚的效果（single_per_body）取头盔、胸甲、护腿、靴子顺序的第一件（两只靴子合算一件）。
        Map<String, String> singlePiece = new HashMap<>();
        for (Loadout.ImprovementRef imp : improvements) {
            for (Map.Entry<String, List<Dlc3Data.EffectDef>> e : data.effectsByImprovement.entrySet()) {
                if (!imp.key().startsWith(e.getKey())) continue;
                for (Dlc3Data.EffectDef def : e.getValue()) {
                    if (!allowed.test(def)) continue;
                    boolean perLevel = def.flag("per_level");
                    int tier = perLevel ? Math.min(imp.level(), 4) : imp.level();
                    Dlc3Data.Tuning t = tuningOf.apply(def);
                    double v = t.value(tier);
                    if (Double.isNaN(v)) continue;
                    double vo = t.valueOut(tier);
                    if (perLevel) {
                        v *= imp.level();
                        vo *= imp.level();
                    }
                    if (def.flag("single_per_body") && imp.piece() != null) {
                        // 护甲镶嵌的输出项全身只有一枚生效：各种输出项共用一个位置，取头盔、胸甲、护腿、靴子顺序的第一件；
                        // 防御项只是同一种不叠加，不同镶嵌的防御照常生效
                        String chosen = singlePiece.putIfAbsent(def.defensive() ? def.id() : "*", imp.piece());
                        if (chosen != null && !chosen.equals(imp.piece())) continue;
                    }
                    byId.computeIfAbsent(def.id(), k -> create.apply(def))
                            .add(tier, def.share() * imp.weight(), v * imp.weight(), vo * imp.weight(), imp.location() + ":" + imp.key());
                }
            }
        }
        // 饰品物品
        for (String itemId : curioItems) {
            int tier = curioTiers.getOrDefault(itemId, 1);
            for (Dlc3Data.EffectDef def : data.effectsByItem.getOrDefault(itemId, List.of())) {
                if (!allowed.test(def)) continue;
                Dlc3Data.Tuning t = tuningOf.apply(def);
                double v = t.value(tier);
                if (Double.isNaN(v)) continue;
                byId.computeIfAbsent(def.id(), k -> create.apply(def)).add(tier, def.share(), v, t.valueOut(tier), itemId);
            }
        }
        // 纹饰套装：改造组 dlc3_trim，key 的最后一段是纹样，等级是着色档；件数按护甲计（靴子每只半件），
        // 套装档取最低一件。set 的 key「*」对任何纹样都生效（通用防御）。
        Map<String, double[]> sets = new LinkedHashMap<>();     // 纹样 → {件数, 最低档}
        for (Loadout.ImprovementRef imp : improvements) {
            if ("dlc3_trim".equals(imp.group())) {
                double[] s = sets.computeIfAbsent(lastSegment(imp.key()), k -> new double[]{0, Integer.MAX_VALUE});
                s[0] += imp.weight();
                s[1] = Math.min(s[1], imp.level());
            }
        }
        for (Map.Entry<String, double[]> set : sets.entrySet()) {
            double pieces = set.getValue()[0];
            int tier = (int) set.getValue()[1];
            List<Dlc3Data.EffectDef> defs = new ArrayList<>(data.effectsBySet.getOrDefault(set.getKey(), List.of()));
            defs.addAll(data.effectsBySet.getOrDefault("*", List.of()));
            for (Dlc3Data.EffectDef def : defs) {
                if (pieces + 1e-9 < def.setPieces() || !allowed.test(def)) continue;
                Dlc3Data.Tuning t = tuningOf.apply(def);
                double v = t.value(tier);
                if (Double.isNaN(v)) continue;
                byId.computeIfAbsent(def.id(), k -> create.apply(def))
                        .add(tier, def.share(), v, t.valueOut(tier), "set:" + set.getKey() + "×" + pieces);
            }
        }
        // 诅咒层（诅咒戒指）：带 curse_layer 的效果每个来源算一层；带 curse_scale 的效果（咒魂）
        // 数值与份额 ×（base ＋ per × 层数）÷ base（2026-12-03 作者定：一层 ×17/7，两层 ×27/7）
        int curseLayers = 0;
        for (EffectInstance inst : byId.values()) {
            if (inst.def.flag("curse_layer")) curseLayers += inst.sources.size();
        }
        if (curseLayers > 0) {
            for (EffectInstance inst : byId.values()) {
                if (!inst.def.params().has("curse_scale")) continue;
                JsonObject cs = inst.def.params().getAsJsonObject("curse_scale");
                double base = cs.has("base") ? cs.get("base").getAsDouble() : 7;
                double per = cs.has("per") ? cs.get("per").getAsDouble() : 10;
                double factor = (base + per * curseLayers) / base;
                inst.scale(factor);
                inst.shares *= factor;
            }
        }
        // 并入：数值加到配装里有的第一个目标效果，自身不再单独触发。
        // 目标都不在时，host_if_absent 的并入项顺位成目标效果（例如只装雷鸣部件也能唤雷）。
        List<EffectInstance> pending = new ArrayList<>();
        for (EffectInstance inst : byId.values()) {
            if (!inst.def.mergeTargets().isEmpty()) pending.add(inst);
        }
        for (EffectInstance inst : pending) {
            List<String> targets = inst.def.mergeTargets();
            if (targets.stream().noneMatch(byId::containsKey) && inst.def.flag("host_if_absent")) {
                Dlc3Data.EffectDef hostDef = data.effectsById.get(targets.get(0));
                if (hostDef != null) byId.put(hostDef.id(), create.apply(hostDef));
            }
        }
        List<EffectInstance> mergedAway = new ArrayList<>();
        for (EffectInstance inst : pending) {
            for (String target : inst.def.mergeTargets()) {
                EffectInstance into = byId.get(target);
                if (into != null && into != inst) {
                    into.absorb(inst);
                    into.tier = Math.max(into.tier, inst.tier);
                    into.merged.add(inst);
                    // 带条件的并入项在生效时才判条件（EffectKinds.effectiveValue / effectiveParams）
                    if (inst.def.params().has("merge_params") && inst.def.conditions().isEmpty()) {
                        into.mergeParams(inst.def.params().getAsJsonObject("merge_params"));
                    }
                    break;
                }
            }
            mergedAway.add(inst);
        }
        // cap_value：并入后的数值上限（例如渊海纹样 2 件与水息的游速不叠加）
        for (EffectInstance inst : byId.values()) {
            if (inst.params().has("cap_value")) inst.cap(inst.params().get("cap_value").getAsDouble());
        }
        // cap_group 与 group_cap：功能类的全身上限（触及、短时移速、特殊行动冷却），同组合计超出时按比例压回（2026-12-03 作者定）
        Map<String, double[]> groups = new HashMap<>();
        for (EffectInstance inst : byId.values()) {
            if (mergedAway.contains(inst) || !inst.params().has("cap_group")) continue;
            double[] g = groups.computeIfAbsent(inst.params().get("cap_group").getAsString(), k -> new double[]{0, Double.MAX_VALUE});
            g[0] += inst.value;
            if (inst.params().has("group_cap")) g[1] = Math.min(g[1], inst.params().get("group_cap").getAsDouble());
        }
        for (EffectInstance inst : byId.values()) {
            if (mergedAway.contains(inst) || !inst.params().has("cap_group")) continue;
            double[] g = groups.get(inst.params().get("cap_group").getAsString());
            if (g[0] > g[1] && g[0] > 0) inst.scale(g[1] / g[0]);
        }
        Map<String, List<EffectInstance>> byEntry = new HashMap<>();
        Map<String, List<EffectInstance>> after = new HashMap<>();
        Map<String, Double> modifiers = new HashMap<>();
        List<EffectInstance> passivesAndActives = new ArrayList<>();
        for (EffectInstance inst : byId.values()) {
            if (mergedAway.contains(inst)) continue;
            JsonObject p = inst.params();
            if ("modifier".equals(inst.def.kind())) {
                // 改别的效果或资源的参数：target.param += add × 数值（打磨线的数值已乘等级）
                String key = p.get("target").getAsString() + "." + p.get("param").getAsString();
                modifiers.merge(key, p.get("add").getAsDouble() * inst.value, Double::sum);
            }
            if (p.has("after")) {
                for (JsonElement id : p.getAsJsonArray("after")) {
                    after.computeIfAbsent(id.getAsString(), k -> new ArrayList<>()).add(inst);
                }
            }
            String entry = inst.def.entry();
            if (inst.def.active() || entry == null || entry.equals("E20")) {
                passivesAndActives.add(inst);
            } else {
                byEntry.computeIfAbsent(entry, k -> new ArrayList<>()).add(inst);
                if (p.has("also_entries")) {
                    for (JsonElement also : p.getAsJsonArray("also_entries")) {
                        byEntry.computeIfAbsent(also.getAsString(), k -> new ArrayList<>()).add(inst);
                    }
                }
            }
        }
        return new Loadout(List.copyOf(traits), List.copyOf(improvements), byEntry, byId, passivesAndActives, after,
                modifiers, fingerprint);
    }

    // ------------------------------------------------------------------ 工具

    /** 配装里有 key 前缀匹配的改造。 */
    static boolean hasImprovement(List<Loadout.ImprovementRef> improvements, String key) {
        for (Loadout.ImprovementRef i : improvements) {
            if (i.key().startsWith(key)) return true;
        }
        return false;
    }

    public static boolean isSlashBlade(ItemStack stack) {
        return !stack.isEmpty() && stack.getCapability(ItemSlashBlade.BLADESTATE).isPresent();
    }

    /** 模块变体 key 的前缀 → 部件位。 */
    public static String partOf(String variantKey) {
        if (variantKey == null || !variantKey.contains("/")) return null;
        return switch (variantKey.substring(0, variantKey.indexOf('/'))) {
            case "blade", "soul_blade" -> "blade";
            case "brittle_blade" -> "brittle_blade";
            case "handle" -> "handle";
            case "scabbard" -> "scabbard";
            case "tsuba" -> "tsuba";
            default -> null;
        };
    }

    static String balanceSlot(String part) {
        return switch (part) {
            case "blade", "brittle_blade" -> "blade_material";
            case "handle" -> "handle_material";
            case "scabbard" -> "scabbard_material";
            case "tsuba" -> "tsuba_material";
            default -> part;   // wrap、socket
        };
    }

    public static String lastSegment(String key) {
        return key.substring(key.lastIndexOf('/') + 1);
    }

    public static List<ItemStack> curios(ServerPlayer player, String slotId) {
        List<ItemStack> out = new ArrayList<>();
        CuriosApi.getCuriosInventory(player).ifPresent(inv -> inv.getStacksHandler(slotId).ifPresent(handler -> {
            for (int i = 0; i < handler.getSlots(); i++) {
                ItemStack stack = handler.getStacks().getStackInSlot(i);
                if (!stack.isEmpty()) out.add(stack);
            }
        }));
        return out;
    }

    /** 主手、四件护甲、两个饰品位的物品与 NBT 摘要，用来抽查漏掉的变化。 */
    public static long fingerprint(ServerPlayer player) {
        long h = stackHash(player.getMainHandItem());
        for (EquipmentSlot slot : ARMOR) {
            h = h * 31 + stackHash(player.getItemBySlot(slot));
        }
        for (String slotId : CURIO_SLOTS) {
            for (ItemStack stack : curios(player, slotId)) {
                h = h * 31 + stackHash(stack);
            }
        }
        return h;
    }

    private static long stackHash(ItemStack stack) {
        if (stack.isEmpty()) return 0;
        long h = System.identityHashCode(stack.getItem());
        return h * 31 + (stack.getTag() == null ? 0 : stack.getTag().hashCode());
    }

    private LoadoutParser() {
    }
}

package com.tonywww.sdbf_dlc3_tetra.engine;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import mods.flammpfeil.slashblade.item.ItemSlashBlade;
import net.minecraft.nbt.CompoundTag;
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
    static final java.util.Set<String> TRACKED_CURIOS = java.util.Set.of(CURIO_SLOTS);
    public static final String NAMESPACE = "sdbf_dlc3_tetra";
    private static final EquipmentSlot[] ARMOR = {EquipmentSlot.HEAD, EquipmentSlot.CHEST, EquipmentSlot.LEGS, EquipmentSlot.FEET};

    public static Loadout parse(ServerPlayer player, Dlc3Data data) {
        List<Loadout.PartTrait> traits = new ArrayList<>();
        List<Loadout.ImprovementRef> improvements = new ArrayList<>();
        List<String> curioItems = new ArrayList<>();
        Map<String, Integer> curioTiers = new HashMap<>();

        ItemStack blade = player.getMainHandItem();
        if (blade.getItem() instanceof IModularItem item && isSlashBlade(blade)) {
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
        long fingerprint = scanCurios(player, equipmentHash(player), (slotId, stack) ->
                readCurio(stack, slotId, improvements, curioItems, curioTiers));
        return build(data, traits, improvements, curioItems, curioTiers, fingerprint);
    }

    private static void readCurio(ItemStack stack, String slotId, List<Loadout.ImprovementRef> improvements,
                                  List<String> curioItems, Map<String, Integer> curioTiers) {
        var key = ForgeRegistries.ITEMS.getKey(stack.getItem());
        if (!SLOT_FORGE_HEART.equals(slotId) && !SLOT_HEX_RING.equals(slotId)
                && (key == null || !NAMESPACE.equals(key.getNamespace()))) return;
        String itemId = Objects.toString(key);
        curioItems.add(itemId);
        if (!(stack.getItem() instanceof IModularItem item)) {
            curioTiers.merge(itemId, 1, Math::max);
            return;
        }

        // Tetra 的 getAllModules 会遍历 NBT 并创建集合。一次读取同时收集档位、变体和改造。
        var modules = item.getAllModules(stack);
        List<VariantData> variants = new ArrayList<>(modules.size());
        int max = 0;
        for (ItemModule module : modules) {
            VariantData v = module.getVariantData(stack);
            max = Math.max(max, variantTier(v));
            if (v != null && v.key != null) variants.add(v);
            if (module instanceof ItemModuleMajor major) {
                for (ImprovementData imp : major.getImprovements(stack)) {
                    if (imp != null && imp.key != null) {
                        improvements.add(new Loadout.ImprovementRef("curio/" + slotId + "/" + module.getSlot(),
                                imp.key, imp.level, imp.group, null, 1));
                    }
                }
            }
        }
        int tier = Math.max(1, max > 0 ? max : item.getEffectLevel(stack, TIER_EFFECT));
        curioTiers.merge(itemId, tier, Math::max);
        // 模块变体也是独立来源，优先取自己的档（如插件、试剂），否则跟随饰品。
        for (VariantData v : variants) {
            String variantKey = itemId + "#" + v.key;
            int own = variantTier(v);
            curioItems.add(variantKey);
            curioTiers.merge(variantKey, own > 0 ? own : tier, Math::max);
        }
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
            String material = variant == null || variant.key == null ? null : variant.key.substring(variant.key.indexOf('/') + 1);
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

    private static void addRaw(BiFunction<String, String, List<Dlc3Data.TraitRef>> lookup, List<RawTrait> out, String part,
                               String materialKey, int ascendTier) {
        for (Dlc3Data.TraitRef ref : lookup.apply(part, materialKey)) {
            out.add(new RawTrait(part, materialKey, ref, Math.max(ref.tier(), ascendTier)));
        }
    }

    private static Loadout.PartTrait withShares(Dlc3Data data, RawTrait r) {
        String balanceSlot = balanceSlot(r.part());
        int shares = materialShares(data.balance, r.ref());
        return new Loadout.PartTrait(r.part(), balanceSlot, r.materialKey(), r.ref(), r.tier(), shares);
    }

    /** JEI 单件基础值和实际配装共用部位份额。 */
    public static int materialShares(Dlc3Data.Balance balance, Dlc3Data.TraitRef ref) {
        Dlc3Data.SlotShare slot = balance.slot(balanceSlot(ref.slot()));
        return switch (ref.share()) {
            case "offense" -> slot.offense();
            case "defense" -> slot.defense();
            default -> 0;
        };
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
        String chosenForm = chosenForm(improvements);
        java.util.function.Predicate<Dlc3Data.EffectDef> allowed = def -> {
            if (!allowedBase.test(def)) return false;
            if (!def.params().has("form")) return true;
            String form = def.params().get("form").getAsString();
            return chosenForm == null ? def.flag("default_form") : form.equals(chosenForm);
        };
        // 平衡调整方案的变体：按刀式、刀条词条或改造选定，都不符合时用效果本身的数值（体系第一套配装）
        Map<String, Dlc3Data.Tuning> tunings = new HashMap<>();
        java.util.function.Function<Dlc3Data.EffectDef, Dlc3Data.Tuning> tuningOf = def -> {
            if (def.variants().isEmpty()) return def.tuning();
            Dlc3Data.Tuning cached = tunings.get(def.id());
            if (cached != null) return cached;
            for (Dlc3Data.Variant v : def.variants()) {
                boolean ok = v.form() != null ? v.form().equals(chosenForm)
                        : !v.traits().isEmpty() ? traitIds.containsAll(v.traits())
                        : v.improvements().stream().anyMatch(key -> hasImprovement(improvements, key));
                if (ok) {
                    tunings.put(def.id(), v.tuning());
                    return v.tuning();
                }
            }
            tunings.put(def.id(), def.tuning());
            return def.tuning();
        };
        java.util.function.Function<Dlc3Data.EffectDef, EffectInstance> create = def -> new EffectInstance(def, tuningOf.apply(def));
        java.util.function.Function<Dlc3Data.EffectDef, EffectInstance> instance = def -> {
            EffectInstance existing = byId.get(def.id());
            if (existing != null) return existing;
            EffectInstance built = create.apply(def);
            byId.put(def.id(), built);
            return built;
        };
        // 材料词条：同名效果按各部件份额相加，部件档不同时分别换算
        for (Loadout.PartTrait pt : traits) {
            for (Dlc3Data.EffectDef def : data.effectsByTrait.getOrDefault(pt.trait().trait(), List.of())) {
                if (!def.slots().isEmpty() && !def.slots().contains(pt.balanceSlot())) continue;
                if (!allowed.test(def)) continue;
                Dlc3Data.Tuning t = tuningOf.apply(def);
                double v = t.value(pt.tier());
                if (Double.isNaN(v)) continue;
                double k = def.share() > 0 ? pt.shares() / def.share() : 1;
                instance.apply(def)
                        .add(pt.tier(), pt.shares(), v * k, t.valueOut(pt.tier()) * k, pt.part() + ":" + pt.materialKey());
            }
        }
        // 改造：按 key 前缀匹配，档 = 改造等级。打磨线（per_level）每级一份：档取 min(等级, 4)，数值 × 等级。
        // 只认一枚的效果（single_per_body）取头盔、胸甲、护腿、靴子顺序的第一件（两只靴子合算一件）。
        Map<String, String> singlePiece = new HashMap<>();
        for (Loadout.ImprovementRef imp : improvements) {
            for (Dlc3Data.EffectDef def : data.improvementEffects(imp.key())) {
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
                instance.apply(def)
                        .add(tier, def.share() * imp.weight(), v * imp.weight(), vo * imp.weight(), imp.location() + ":" + imp.key());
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
                instance.apply(def).add(tier, def.share(), v, t.valueOut(tier), itemId);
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
                instance.apply(def)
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
            if (inst.def.flag("host_if_absent") && java.util.Collections.disjoint(targets, byId.keySet())) {
                Dlc3Data.EffectDef hostDef = data.effectsById.get(targets.get(0));
                if (hostDef != null) byId.put(hostDef.id(), create.apply(hostDef));
            }
        }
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
        }
        // cap_value：并入后的数值上限（例如渊海纹样 2 件与水息的游速不叠加）
        for (EffectInstance inst : byId.values()) {
            if (inst.params().has("cap_value")) inst.cap(inst.params().get("cap_value").getAsDouble());
        }
        // cap_group 与 group_cap：功能类的全身上限（触及、短时移速、特殊行动冷却），同组合计超出时按比例压回（2026-12-03 作者定）
        Map<String, double[]> groups = new HashMap<>();
        for (EffectInstance inst : byId.values()) {
            if (pending.contains(inst) || !inst.params().has("cap_group")) continue;
            double[] g = groups.computeIfAbsent(inst.params().get("cap_group").getAsString(), k -> new double[]{0, Double.MAX_VALUE});
            g[0] += inst.value;
            if (inst.params().has("group_cap")) g[1] = Math.min(g[1], inst.params().get("group_cap").getAsDouble());
        }
        for (EffectInstance inst : byId.values()) {
            if (pending.contains(inst) || !inst.params().has("cap_group")) continue;
            double[] g = groups.get(inst.params().get("cap_group").getAsString());
            if (g[0] > g[1] && g[0] > 0) inst.scale(g[1] / g[0]);
        }
        Map<String, List<EffectInstance>> byEntry = new HashMap<>();
        Map<String, List<EffectInstance>> after = new HashMap<>();
        Map<String, Double> modifiers = new HashMap<>();
        List<EffectInstance> passivesAndActives = new ArrayList<>();
        for (EffectInstance inst : byId.values()) {
            if (pending.contains(inst)) continue;
            JsonObject p = inst.params();
            if ("modifier".equals(inst.def.kind())) {
                // 改别的效果或资源的参数：target.param += add × 数值（打磨线的数值已乘等级）
                String key = p.get("target").getAsString() + "." + p.get("param").getAsString();
                modifiers.merge(key, p.get("add").getAsDouble() * inst.value, Double::sum);
            }
            if (p.has("after")) {
                for (JsonElement id : p.getAsJsonArray("after")) {
                    after.computeIfAbsent(id.getAsString(), k -> new ArrayList<>(1)).add(inst);
                }
            }
            String entry = inst.def.entry();
            if (inst.def.active() || entry == null || entry.equals("E20")) {
                passivesAndActives.add(inst);
            } else {
                byEntry.computeIfAbsent(entry, k -> new ArrayList<>(1)).add(inst);
                if (p.has("also_entries")) {
                    for (JsonElement also : p.getAsJsonArray("also_entries")) {
                        byEntry.computeIfAbsent(also.getAsString(), k -> new ArrayList<>(1)).add(inst);
                    }
                }
            }
        }
        return new Loadout(List.copyOf(traits), List.copyOf(improvements), byEntry, byId, passivesAndActives, after,
                modifiers, fingerprint);
    }

    // ------------------------------------------------------------------ 工具

    private static String chosenForm(List<Loadout.ImprovementRef> improvements) {
        for (var imp : improvements) {
            if (imp.key().startsWith(FORM_PREFIX)) return lastSegment(imp.key());
        }
        return null;
    }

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

    public static String balanceSlot(String part) {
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

    /** 主手和护甲只用于解析 Tetra，饰品还要识别普通物品及其完整档位数据。 */
    public static long fingerprint(ServerPlayer player) {
        return scanCurios(player, equipmentHash(player), null);
    }

    private static long scanCurios(ServerPlayer player, long hash, java.util.function.BiConsumer<String, ItemStack> visitor) {
        var inv = CuriosApi.getCuriosInventory(player).resolve().orElse(null);
        if (inv == null) return hash;
        for (String slotId : CURIO_SLOTS) {
            hash = hash * 31 + slotId.hashCode();
            var handler = inv.getStacksHandler(slotId).orElse(null);
            if (handler == null) continue;
            var stacks = handler.getStacks();
            for (int i = 0; i < handler.getSlots(); i++) {
                ItemStack stack = stacks.getStackInSlot(i);
                if (stack.isEmpty()) continue;
                if (visitor != null) visitor.accept(slotId, stack);
                hash = hash * 31 + System.identityHashCode(stack.getItem());
                hash = hash * 31 + Objects.hashCode(stack.getTag());
            }
        }
        return hash;
    }

    private static long equipmentHash(ServerPlayer player) {
        long h = modularHash(player.getMainHandItem(), true);
        for (EquipmentSlot slot : ARMOR) h = h * 31 + modularHash(player.getItemBySlot(slot), false);
        return h;
    }

    private static long modularHash(ItemStack stack, boolean mainHand) {
        if (!(stack.getItem() instanceof IModularItem) || (mainHand && !isSlashBlade(stack))) return 0;
        long h = System.identityHashCode(stack.getItem());
        return h * 31 + moduleTagHash(stack.getTag());
    }

    // Tetra 6.9.0 的 tickHoningProgression 及 ItemModuleMajor.tickProgression 每次使用都会改进度。
    // 最终得到的改造是「槽:改造键」，仍要重新解析。饰品、嵌套标签不走这条过滤。
    private static boolean progressKey(String key) {
        return "Damage".equals(key) || "honing_progress".equals(key) || "honing_available".equals(key)
                || (key.endsWith("/settle_progress") && key.indexOf(':') < 0);
    }

    static int moduleTagHash(CompoundTag tag) {
        if (tag == null) return 0;
        int hash = 0;
        for (String key : tag.getAllKeys()) {
            if (!progressKey(key)) hash += key.hashCode() ^ Objects.hashCode(tag.get(key));
        }
        return hash;
    }

    static boolean sameModuleTags(CompoundTag a, CompoundTag b) {
        if (a == b) return true;
        int compared = 0;
        if (a != null) {
            for (String key : a.getAllKeys()) {
                if (progressKey(key)) continue;
                if (b == null || !Objects.equals(a.get(key), b.get(key))) return false;
                compared++;
            }
        }
        if (b == null || b.size() == compared) return true;
        int relevant = 0;
        for (String key : b.getAllKeys()) {
            if (!progressKey(key)) relevant++;
        }
        return relevant == compared;
    }

    static boolean sameEquipmentInput(EquipmentSlot slot, ItemStack from, ItemStack to) {
        if (!(from.getItem() instanceof IModularItem) && !(to.getItem() instanceof IModularItem)) return true;
        return from.getItem() == to.getItem()
                && (slot != EquipmentSlot.MAINHAND || isSlashBlade(from) == isSlashBlade(to))
                && sameModuleTags(from.getTag(), to.getTag());
    }

    private LoadoutParser() {
    }
}

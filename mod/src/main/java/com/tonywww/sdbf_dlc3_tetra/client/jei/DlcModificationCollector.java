package com.tonywww.sdbf_dlc3_tetra.client.jei;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.client.ClientTraits;
import com.tonywww.sdbf_dlc3_tetra.mixin.client.AndRequirementAccess;
import com.tonywww.sdbf_dlc3_tetra.mixin.client.ConfigSchematicAccess;
import com.tonywww.sdbf_dlc3_tetra.mixin.client.HasImprovementRequirementAccess;
import com.tonywww.sdbf_dlc3_tetra.mixin.client.IntegerPredicateAccess;
import com.tonywww.sdbf_dlc3_tetra.mixin.client.ModuleRequirementAccess;
import com.tonywww.sdbf_dlc3_tetra.mixin.client.OrRequirementAccess;
import net.minecraft.ChatFormatting;
import net.minecraft.client.resources.language.I18n;
import net.minecraft.locale.Language;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.registries.ForgeRegistries;
import se.mickelus.tetra.TetraToolActions;
import se.mickelus.tetra.data.DataManager;
import se.mickelus.tetra.module.SchematicRegistry;
import se.mickelus.tetra.module.data.GlyphData;
import se.mickelus.tetra.module.data.ImprovementData;
import se.mickelus.tetra.module.schematic.OutcomeDefinition;
import se.mickelus.tetra.module.schematic.SchematicDefinition;
import se.mickelus.tetra.module.schematic.SchematicType;
import se.mickelus.tetra.module.schematic.UpgradeSchematic;
import se.mickelus.tetra.module.schematic.requirement.CraftingRequirement;
import se.mickelus.tetra.module.schematic.requirement.NeverRequirement;
import se.mickelus.tetra.module.schematic.requirement.NotRequirement;

import java.math.BigDecimal;
import java.math.MathContext;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.concurrent.atomic.AtomicInteger;

/**
 * 收集 DLC 新增的全部部件改造原理图（不含材料升格），整合 Tetra 原料消耗、锻锤等级、完整度、前置条件，
 * 以及服务端同步的触发、冷却、数值与套装效果，按语言和重载版本缓存。
 */
public final class DlcModificationCollector {
    private static final String PREFIX = "jei.sdbf_dlc3_tetra.mod.";
    private static final String TOOLTIP_PREFIX = "tooltip.sdbf_dlc3_tetra.";
    private static final String MATERIAL_PREFIX = "jei.sdbf_dlc3_tetra.material.";
    private static final List<String> GROUP_ORDER = List.of(
            "dlc3_edge", "dlc3_fuller", "dlc3_core", "dlc3_charm", "dlc3_form", "dlc3_hone",
            "dlc3_armor_socket", "dlc3_plate", "dlc3_seal", "dlc3_trim", "rift_overclock"
    );
    private static final double[] DEFAULT_TRIBULATION_RATES = {1.0, 0.95, 0.90, 0.85, 0.85};

    private static final AtomicInteger SCHEMATIC_REV = new AtomicInteger();
    private static final AtomicBoolean HOOKED = new AtomicBoolean();
    private static volatile Snapshot cached;

    public record Snapshot(
            Language language,
            int clientRev,
            int schematicRev,
            List<DlcModification> ingredients,
            List<DlcModificationRecipe> recipes,
            Map<String, List<DlcModificationRecipe>> byModId,
            Map<Item, List<DlcModificationRecipe>> byItem
    ) {
        public static final Snapshot EMPTY = new Snapshot(null, -1, -1, List.of(), List.of(), Map.of(), Map.of());
    }

    private record RawEntry(
            String schematicKey,
            SchematicDefinition def,
            String impKey,
            int level,
            String group,
            String slotScope,
            int integrity,
            float durabilityMultiplier,
            GlyphData glyph
    ) {}

    private record StackKey(Item item, CompoundTag tag, int count) {}

    public static void ensureReloadHook(Runnable onSchematicReload) {
        if (DataManager.instance == null || DataManager.instance.schematicData == null) return;
        if (HOOKED.compareAndSet(false, true)) {
            DataManager.instance.schematicData.onReload(() -> {
                SCHEMATIC_REV.incrementAndGet();
                cached = null;
                if (onSchematicReload != null) onSchematicReload.run();
            });
        }
    }

    public static void invalidate() {
        cached = null;
    }

    public static Snapshot snapshot() {
        Language lang = Language.getInstance();
        int cRev = ClientTraits.revision();
        int sRev = SCHEMATIC_REV.get();
        Snapshot current = cached;
        if (current != null && current.language == lang && current.clientRev == cRev && current.schematicRev == sRev) {
            return current;
        }
        Snapshot built = build(lang, cRev, sRev);
        cached = built;
        return built;
    }

    private static Snapshot build(Language lang, int cRev, int sRev) {
        if (SchematicRegistry.instance == null) {
            return new Snapshot(lang, cRev, sRev, List.of(), List.of(), Map.of(), Map.of());
        }
        Map<String, ImprovementData> impLookup = loadImprovementData();
        List<RawEntry> entries = new ArrayList<>();
        for (UpgradeSchematic schematic : SchematicRegistry.getAllSchematics()) {
            if (!(schematic instanceof ConfigSchematicAccess access)) continue;
            SchematicDefinition def = access.dlc3$definition();
            if (def == null || def.displayType != SchematicType.improvement) continue;
            if (def.localizationKey == null || !def.localizationKey.startsWith(SdbfDlc3Tetra.MOD_ID + "/")) continue;
            String key = schematic.getKey();
            if (key == null || key.contains("dlc3_ascend")) continue;
            if (def.outcomes == null || def.outcomes.length == 0) continue;

            String impKey = null;
            int level = 0;
            for (OutcomeDefinition out : def.outcomes) {
                if (out != null && out.improvements != null && !out.improvements.isEmpty()) {
                    var first = out.improvements.entrySet().iterator().next();
                    impKey = first.getKey();
                    level = first.getValue() == null ? 0 : first.getValue();
                    break;
                }
            }
            if (impKey == null) continue;

            ImprovementData impData = impLookup.get(impKey + "#" + level);
            if (impData == null) impData = impLookup.get(impKey + "#0");
            String group = impData != null && impData.group != null && !impData.group.isEmpty()
                    ? impData.group
                    : inferGroup(impKey);
            if (!GROUP_ORDER.contains(group)) continue;

            int integrity = impData != null ? impData.integrity : 0;
            float durMult = impData != null && impData.durabilityMultiplier != 0 ? impData.durabilityMultiplier : 1.0f;
            GlyphData glyph = def.glyph != null ? def.glyph : (impData != null && impData.glyph != null ? impData.glyph : new GlyphData(95, 32));
            String slotScope = inferSlotScope(def.slots);
            entries.add(new RawEntry(key, def, impKey, level, group, slotScope, integrity, durMult, glyph));
        }

        if (entries.isEmpty()) {
            return new Snapshot(lang, cRev, sRev, List.of(), List.of(), Map.of(), Map.of());
        }

        // 先按改造线聚合，计算最小/最大档位，构建 DlcModification 原料对象
        Map<String, List<RawEntry>> grouped = new LinkedHashMap<>();
        entries.sort(Comparator
                .comparingInt((RawEntry e) -> groupRank(e.group))
                .thenComparing(e -> e.impKey)
                .thenComparingInt(e -> e.level));
        for (RawEntry e : entries) {
            grouped.computeIfAbsent(e.impKey, ignored -> new ArrayList<>()).add(e);
        }

        List<DlcModification> ingredients = new ArrayList<>(grouped.size());
        List<DlcModificationRecipe> allRecipes = new ArrayList<>(entries.size());
        Map<String, List<DlcModificationRecipe>> byModId = new LinkedHashMap<>();
        Map<Item, List<DlcModificationRecipe>> byItem = new HashMap<>();

        for (var groupEntry : grouped.entrySet()) {
            String impKey = groupEntry.getKey();
            List<RawEntry> tiers = groupEntry.getValue();
            RawEntry first = tiers.get(0);
            int minLevel = tiers.stream().mapToInt(e -> e.level).min().orElse(0);
            int maxLevel = tiers.stream().mapToInt(e -> e.level).max().orElse(0);
            ClientTraits.ModMeta meta = ClientTraits.modMeta(impKey);
            String system = meta != null ? meta.system() : ("rift_overclock".equals(first.group) ? "rift" : "");
            DlcModification mod = new DlcModification(
                    impKey,
                    first.group,
                    first.slotScope,
                    minLevel,
                    maxLevel,
                    first.glyph.textureX,
                    first.glyph.textureY,
                    groupColor(first.group),
                    system,
                    impKey
            );
            ingredients.add(mod);

            List<DlcModificationRecipe> tierRecipes = new ArrayList<>(tiers.size());
            for (RawEntry raw : tiers) {
                DlcModificationRecipe recipe = buildRecipe(mod, raw, meta);
                tierRecipes.add(recipe);
                allRecipes.add(recipe);
                Set<Item> seenItems = new LinkedHashSet<>();
                for (DlcModificationRecipe.MaterialSlot slot : recipe.inputs()) {
                    for (ItemStack stack : slot.stacks()) {
                        if (!stack.isEmpty() && seenItems.add(stack.getItem())) {
                            byItem.computeIfAbsent(stack.getItem(), ignored -> new ArrayList<>()).add(recipe);
                        }
                    }
                }
            }
            byModId.put(impKey, List.copyOf(tierRecipes));
        }

        Map<Item, List<DlcModificationRecipe>> frozenByItem = new HashMap<>(byItem.size());
        byItem.forEach((k, v) -> frozenByItem.put(k, List.copyOf(v)));
        SdbfDlc3Tetra.LOGGER.info("DLC3 JEI：已索引 {} 项 DLC 部件改造，{} 个档位配方", ingredients.size(), allRecipes.size());
        return new Snapshot(lang, cRev, sRev, List.copyOf(ingredients), List.copyOf(allRecipes),
                Map.copyOf(byModId), Map.copyOf(frozenByItem));
    }

    private static DlcModificationRecipe buildRecipe(DlcModification mod, RawEntry raw, ClientTraits.ModMeta meta) {
        SchematicDefinition def = raw.def;
        String locBase = "tetra/schematic/" + def.localizationKey;
        Component title = I18n.exists(locBase + ".name")
                ? Component.translatable(locBase + ".name")
                : (raw.level > 0
                ? mod.displayName().copy().append(" " + DlcModificationIngredient.roman(raw.level))
                : mod.displayName());
        Component groupAndSlot = tr("group." + raw.group)
                .append(Component.literal(" · "))
                .append(tr("slot." + raw.slotScope));

        // 1. 提取原料槽位与锻锤等级
        List<DlcModificationRecipe.MaterialSlot> inputs = extractMaterials(def, locBase);
        int hammerLevel = extractHammerLevel(def);

        // 2. 判定渡劫施工
        boolean tribulation = raw.schematicKey.startsWith("slashblade/dlc3_edge/tribulation_");
        double tribulationRate = -1;
        if (tribulation) {
            double synced = ClientTraits.tribulationRate(raw.schematicKey);
            if (synced > 0) tribulationRate = synced;
            else if (raw.level >= 1 && raw.level < DEFAULT_TRIBULATION_RATES.length) {
                tribulationRate = DEFAULT_TRIBULATION_RATES[raw.level];
            }
        }

        // 3. 工艺副标签（材料区右侧第 2 行）
        Component craftTag;
        int craftTagColor;
        if (tribulation && tribulationRate > 0) {
            craftTag = tr("tag.tribulation", number(tribulationRate * 100));
            craftTagColor = 0xA83232;
        } else if (def.hone) {
            craftTag = tr("tag.hone");
            craftTagColor = 0x8A5200;
        } else if ("head".equals(raw.slotScope)) {
            craftTag = tr("tag.head_only");
            craftTagColor = 0x6A3D8A;
        } else if ("chest".equals(raw.slotScope)) {
            craftTag = tr("tag.chest_only");
            craftTagColor = 0x6A3D8A;
        } else if (Math.abs(raw.durabilityMultiplier - 1.0f) > 0.001f) {
            craftTag = tr("tag.durability", number(raw.durabilityMultiplier));
            craftTagColor = 0x1B6E3A;
        } else {
            craftTag = tr("tag.workbench");
            craftTagColor = 0x5A6368;
        }

        // 4. 提取全部前置条件
        List<Component> prerequisites = extractPrerequisites(raw, def, meta, tribulation, tribulationRate);

        // 5. 机制主说明
        Component mechanism = I18n.exists(locBase + ".description")
                ? Component.translatable(locBase + ".description")
                : mod.description();

        // 6. 具体效果明细（触发、冷却、消耗、本档量化数值 / 纹饰 2件4件 / 超频分档）
        List<Component> detailLines = extractDetails(raw, meta);

        // 7. 完整悬浮卡片（防裁剪，含彩色分级排版）
        List<Component> fullTooltip = buildFullTooltip(title, groupAndSlot, hammerLevel, raw.integrity,
                raw.durabilityMultiplier, prerequisites, mechanism, detailLines);

        return new DlcModificationRecipe(
                mod, raw.schematicKey, raw.level, title, groupAndSlot, inputs,
                hammerLevel, raw.integrity, raw.durabilityMultiplier, def.hone, tribulationRate,
                craftTag, craftTagColor, prerequisites, mechanism, detailLines, fullTooltip
        );
    }

    private static List<DlcModificationRecipe.MaterialSlot> extractMaterials(SchematicDefinition def, String locBase) {
        int slotCount = Math.max(0, def.materialSlotCount);
        if (slotCount == 0 || def.outcomes == null) return List.of();
        Map<Integer, Map<StackKey, ItemStack>> bySlot = new LinkedHashMap<>();
        for (int s = 0; s < slotCount; s++) bySlot.put(s, new LinkedHashMap<>());

        for (OutcomeDefinition out : def.outcomes) {
            if (out == null || out.material == null) continue;
            Map<StackKey, ItemStack> bucket = bySlot.get(out.materialSlot);
            if (bucket == null) continue;
            ItemStack[] applicable;
            try {
                applicable = out.material.getApplicableItemStacks();
            } catch (RuntimeException ex) {
                SdbfDlc3Tetra.LOGGER.warn("DLC3 JEI：无法展开改造原料 {}", def.localizationKey, ex);
                continue;
            }
            int count = Math.max(1, out.material.count);
            for (ItemStack st : applicable) {
                if (st == null || st.isEmpty()) continue;
                ItemStack copy = st.copyWithCount(count);
                StackKey sk = new StackKey(copy.getItem(), copy.getTag(), count);
                bucket.putIfAbsent(sk, copy);
            }
        }

        List<DlcModificationRecipe.MaterialSlot> result = new ArrayList<>();
        for (int s = 0; s < slotCount; s++) {
            List<ItemStack> stacks = List.copyOf(bySlot.get(s).values());
            if (stacks.isEmpty()) continue;
            String slotKey = locBase + ".slot" + (s + 1);
            Component label = I18n.exists(slotKey) ? Component.translatable(slotKey) : tr("slot_default." + (s + 1));
            result.add(new DlcModificationRecipe.MaterialSlot(s, label, stacks));
        }
        return List.copyOf(result);
    }

    private static int extractHammerLevel(SchematicDefinition def) {
        int max = 0;
        if (def.outcomes == null) return 0;
        for (OutcomeDefinition out : def.outcomes) {
            if (out == null || out.requiredTools == null) continue;
            int level = out.requiredTools.getLevel(TetraToolActions.hammer);
            if (level > max) max = level;
            // 兜底：遍历 levelMap 防止自定义工具动作实例不同
            if (level == 0 && out.requiredTools.levelMap != null) {
                for (var entry : out.requiredTools.levelMap.entrySet()) {
                    if (entry.getKey() != null && "hammer_dig".equals(entry.getKey().name()) && entry.getValue() != null) {
                        max = Math.max(max, entry.getValue().intValue());
                    }
                }
            }
        }
        return max;
    }

    private static List<Component> extractPrerequisites(RawEntry raw, SchematicDefinition def, ClientTraits.ModMeta meta,
                                                        boolean tribulation, double tribulationRate) {
        List<Component> out = new ArrayList<>();
        if ("head".equals(raw.slotScope)) out.add(tr("req.head_only"));
        else if ("chest".equals(raw.slotScope)) out.add(tr("req.chest_only"));

        if (tribulation) {
            if (raw.level > 1) {
                Component prev = improvementName(raw.impKey, raw.level - 1);
                out.add(tr("req.prev_improvement", prev));
            }
            if (tribulationRate > 0) {
                out.add(tr("req.tribulation", number(tribulationRate * 100)));
            }
        } else if (def.requirement != null) {
            collectRequirement(def.requirement, out);
        }

        if (def.hone) {
            out.add(tr("req.hone"));
        }

        if (meta != null) {
            boolean single = false;
            Set<String> reqTraits = new LinkedHashSet<>();
            Set<String> reqItems = new LinkedHashSet<>();
            Set<String> reqImps = new LinkedHashSet<>();
            for (ClientTraits.ModEffect eff : meta.effects()) {
                if (eff.singlePerBody()) single = true;
                reqTraits.addAll(eff.requiresTraits());
                reqItems.addAll(eff.requiresItems());
                reqImps.addAll(eff.requiresImprovements());
            }
            if (single) out.add(tr("req.single_per_body"));
            if (!reqTraits.isEmpty()) {
                MutableComponent list = Component.empty();
                for (String t : reqTraits) {
                    if (!list.getSiblings().isEmpty()) list.append(" / ");
                    list.append(Component.translatableWithFallback(MATERIAL_PREFIX + "name." + t, ClientTraits.name(t)));
                }
                out.add(tr("req.traits", list));
            }
            if (!reqItems.isEmpty()) {
                MutableComponent list = Component.empty();
                for (String id : reqItems) {
                    if (!list.getSiblings().isEmpty()) list.append(" / ");
                    Item item = ForgeRegistries.ITEMS.getValue(ResourceLocation.tryParse(id));
                    list.append(item != null ? item.getDescription() : Component.literal(id));
                }
                out.add(tr("req.items", list));
            }
            if (!reqImps.isEmpty()) {
                MutableComponent list = Component.empty();
                for (String imp : reqImps) {
                    if (!list.getSiblings().isEmpty()) list.append(" / ");
                    list.append(improvementName(imp, 0));
                }
                out.add(tr("req.improvements", list));
            }
        }

        // 去重（按文本）
        Map<String, Component> dedup = new LinkedHashMap<>();
        for (Component c : out) dedup.putIfAbsent(c.getString(), c);
        return List.copyOf(dedup.values());
    }

    private static void collectRequirement(CraftingRequirement req, List<Component> out) {
        if (req == null || req instanceof NotRequirement || req instanceof NeverRequirement) return;
        if (req instanceof AndRequirementAccess and) {
            CraftingRequirement[] children = and.dlc3$requirements();
            if (children != null) {
                for (CraftingRequirement child : children) collectRequirement(child, out);
            }
            return;
        }
        if (req instanceof HasImprovementRequirementAccess hasImp) {
            String imp = hasImp.dlc3$improvement();
            if (imp == null) return;
            Integer level = null;
            if (hasImp.dlc3$level() instanceof IntegerPredicateAccess pred) {
                Integer min = pred.dlc3$min();
                Integer max = pred.dlc3$max();
                if (min != null && Objects.equals(min, max)) level = min;
                else if (min != null) level = min;
            }
            Component name = improvementName(imp, level == null ? 0 : level);
            out.add(level != null ? tr("req.prev_improvement", name) : tr("req.need_improvement", name));
            return;
        }
        if (req instanceof OrRequirementAccess or) {
            CraftingRequirement[] children = or.dlc3$requirements();
            if (children != null && children.length > 0 && children[0] instanceof ModuleRequirementAccess) {
                boolean allBladeVariants = true;
                for (CraftingRequirement child : children) {
                    if (!(child instanceof ModuleRequirementAccess m) || m.dlc3$moduleVariant() == null
                            || (!m.dlc3$moduleVariant().startsWith("blade/") && !m.dlc3$moduleVariant().startsWith("brittle_blade/"))) {
                        allBladeVariants = false;
                        break;
                    }
                }
                if (allBladeVariants) {
                    out.add(tr("req.weapon_form_blade"));
                    return;
                }
            }
        }
        List<Component> fallback = req.getDescription();
        if (fallback != null) out.addAll(fallback);
    }

    private static List<Component> extractDetails(RawEntry raw, ClientTraits.ModMeta meta) {
        List<Component> lines = new ArrayList<>();
        // 特殊内置工艺：裂隙珍珠超频 I–V
        if ("rift_pearl/overclock".equals(raw.impKey)) {
            String ocKey = PREFIX + "overclock." + raw.level;
            if (I18n.exists(ocKey)) lines.add(Component.translatable(ocKey));
            lines.add(tr("overclock.reward", raw.level));
            return List.copyOf(lines);
        }

        // 耐久/完整度类纯属性改造（如空白书页、厚卷轴）
        if (Math.abs(raw.durabilityMultiplier - 1.0f) > 0.001f) {
            lines.add(tr("detail.durability", number(raw.durabilityMultiplier)));
        }
        if (raw.integrity > 0) {
            lines.add(tr("detail.integrity_gain", raw.integrity));
        }

        boolean isTrim = "dlc3_trim".equals(raw.group);
        if (isTrim) {
            appendTrimDetails(raw, meta, lines);
            return dedup(lines);
        }

        if (meta == null || meta.effects().isEmpty()) return dedup(lines);

        // 触发与冷却行（去重汇总）
        Set<String> triggers = new LinkedHashSet<>();
        Set<String> costs = new LinkedHashSet<>();
        for (ClientTraits.ModEffect eff : meta.effects()) {
            String trig = formatTrigger(eff.trigger());
            if (trig != null) {
                if (eff.cooldown() > 0 && !eff.trigger().startsWith("merge:")) {
                    triggers.add(tr("detail.trigger_cd", trig, number(eff.cooldown())).getString());
                } else {
                    triggers.add(trig);
                }
            }
            if (eff.cost() != null) costs.add(formatCost(eff.cost()));
            if (eff.foodCost() > 0) costs.add(tr("cost.food", eff.foodCost()).getString());
        }
        if (!triggers.isEmpty()) {
            lines.add(tr("detail.trigger_line", String.join(" / ", triggers)));
        }
        if (!costs.isEmpty()) {
            String sep = I18n.exists(PREFIX + "list_sep") ? I18n.get(PREFIX + "list_sep") : "、";
            lines.add(tr("detail.cost_line", String.join(sep, costs)));
        }

        // 本档量化数值行
        int level = Math.max(1, raw.level);
        for (ClientTraits.ModEffect eff : meta.effects()) {
            Component valLine = formatEffectValue(eff, level);
            if (valLine != null) lines.add(valLine);
        }
        return dedup(lines);
    }

    private static void appendTrimDetails(RawEntry raw, ClientTraits.ModMeta meta, List<Component> lines) {
        int tier = Math.max(1, Math.min(4, raw.level));
        List<ClientTraits.ModEffect> twoPc = new ArrayList<>();
        List<ClientTraits.ModEffect> fourPc = new ArrayList<>();
        if (meta != null) {
            for (ClientTraits.ModEffect eff : meta.effects()) {
                if (eff.setPieces() == 2) twoPc.add(eff);
                else if (eff.setPieces() == 4) fourPc.add(eff);
            }
        }
        // 没有专属 2 件套效果的纹饰沿用通用 2 件减伤
        ClientTraits.ModMeta general = ClientTraits.generalTrimMeta();
        if (twoPc.isEmpty() && general != null) {
            for (ClientTraits.ModEffect eff : general.effects()) {
                if (eff.setPieces() == 2) twoPc.add(eff);
            }
        }
        for (ClientTraits.ModEffect eff : twoPc) {
            Component val = formatEffectValue(eff, tier);
            if (val != null) {
                lines.add(tr("detail.set_piece", 2, val));
            } else {
                String trig = formatTrigger(eff.trigger());
                if (trig != null && !eff.trigger().equals("passive")) {
                    lines.add(tr("detail.set_piece", 2, Component.literal(trig)));
                }
            }
        }
        for (ClientTraits.ModEffect eff : fourPc) {
            Component val = formatEffectValue(eff, tier);
            if (val != null) {
                lines.add(tr("detail.set_piece", 4, val));
            } else {
                String trig = formatTrigger(eff.trigger());
                if (trig != null) {
                    Component body = eff.cooldown() > 0 && !eff.trigger().startsWith("merge:")
                            ? tr("detail.trigger_cd", trig, number(eff.cooldown()))
                            : Component.literal(trig);
                    lines.add(tr("detail.set_piece", 4, body));
                }
            }
        }
    }

    private static Component formatEffectValue(ClientTraits.ModEffect eff, int level) {
        double v = eff.valueForLevel(level);
        double vo = eff.valueOutForLevel(level);
        if (!Double.isFinite(v)) return null;
        return switch (eff.kind()) {
            case "defense" -> tr("val.defense", categoryName(eff.categories()), number(100 * v));
            case "guard" -> eff.duration() > 0
                    ? tr("val.guard_dur", number(100 * v), number(eff.duration()))
                    : tr("val.guard", number(100 * v));
            case "attribute" -> formatAttribute(eff.attribute(), eff.operation(), v, 0);
            case "attribute_window" -> formatAttribute(eff.attribute(), eff.operation(), v, eff.duration());
            case "buff_window" -> {
                String pct = pairPct(v, vo);
                yield eff.duration() > 0 ? tr("val.buff_dur", pct, number(eff.duration())) : tr("val.buff", pct);
            }
            case "conditional_bonus" -> tr("val.cond_bonus", pairPct(v, vo));
            case "merge_hit", "next_hit" -> {
                String pct = pairPct(v, vo);
                yield eff.capped() ? tr("val.hit_capped", pct) : tr("val.hit", pct);
            }
            case "sa_followup" -> tr("val.sa_followup", pairPct(v, vo));
            case "shield" -> eff.duration() > 0
                    ? tr("val.shield_dur", number(100 * v), number(eff.duration()))
                    : tr("val.shield", number(100 * v));
            case "periodic_shield" -> tr("val.periodic_shield", number(eff.interval()), number(100 * v));
            case "heal", "retaliate_heal" -> tr("val.heal", number(100 * v));
            case "periodic_heal" -> tr("val.periodic_heal", number(eff.interval()), number(100 * v));
            case "vulnerable" -> eff.duration() > 0
                    ? tr("val.vulnerable_dur", number(100 * v), number(eff.duration()))
                    : tr("val.vulnerable", number(100 * v));
            case "armor_shred" -> tr("val.armor_shred", number(v), number(eff.duration()));
            case "periodic_block" -> tr("val.periodic_block", number(v));
            case "heal_penalty" -> tr("val.heal_penalty", number(100 * v));
            case "active" -> "stone_golem_heart".equals(eff.id())
                    ? tr("val.golem_heart", number(eff.duration()), number(100 * v))
                    : null;
            default -> null;
        };
    }

    private static Component formatAttribute(String attr, String op, double v, double duration) {
        if (attr == null) return null;
        if ("slashblade_sendims:sprint_cd".equals(attr)) {
            return tr("val.sprint_cd", number(Math.abs(100 * v)));
        }
        boolean percent = "multiply_base".equals(op) || "multiply_total".equals(op)
                || "attributeslib:crit_chance".equals(attr) || "attributeslib:crit_damage".equals(attr)
                || "attributeslib:armor_shred".equals(attr)
                || "slashblade:slashblade_damage".equals(attr)
                || "slashblade_sendims:ap_gain_percentage".equals(attr)
                || "forge:swim_speed".equals(attr);
        String sign = v < 0 ? "-" : "+";
        String amount = percent ? sign + number(Math.abs(100 * v)) + "%" : sign + number(Math.abs(v));
        String attrName = attributeName(attr);
        if ("forge:entity_reach".equals(attr)) {
            return tr("val.reach", amount);
        }
        return duration > 0
                ? tr("val.attr_dur", attrName, amount, number(duration))
                : tr("val.attr", attrName, amount);
    }

    private static String attributeName(String attr) {
        String key = PREFIX + "attr." + attr.replace(':', '.');
        if (I18n.exists(key)) return I18n.get(key);
        String fallback = "attribute.name." + attr.substring(attr.indexOf(':') + 1);
        return I18n.exists(fallback) ? I18n.get(fallback) : attr;
    }

    private static String categoryName(List<String> cats) {
        if (cats == null || cats.isEmpty()) return I18n.get(PREFIX + "cat.hostile");
        StringBuilder sb = new StringBuilder();
        for (String c : cats) {
            if (!sb.isEmpty()) sb.append("/");
            String k = PREFIX + "cat." + c;
            sb.append(I18n.exists(k) ? I18n.get(k) : c);
        }
        return sb.toString();
    }

    private static String formatCost(String cost) {
        int sep = cost.indexOf(':');
        if (sep < 0) return cost;
        String id = cost.substring(0, sep);
        String amount = cost.substring(sep + 1);
        String key = PREFIX + "cost." + id;
        return I18n.exists(key) ? I18n.get(key, amount) : (amount + " " + id);
    }

    private static String formatTrigger(String trigger) {
        if (trigger == null || trigger.isEmpty()) return null;
        if (trigger.startsWith("merge:")) return I18n.get(TOOLTIP_PREFIX + "merge", trigger.substring(6));
        if (trigger.startsWith("after:")) return I18n.get(PREFIX + "after", trigger.substring(6));
        if ("passive".equals(trigger)) return I18n.get(TOOLTIP_PREFIX + "passive");
        if ("active".equals(trigger)) return I18n.get(TOOLTIP_PREFIX + "active");
        String entryKey = TOOLTIP_PREFIX + "entry." + trigger;
        return I18n.exists(entryKey) ? I18n.get(entryKey) : trigger;
    }

    private static String pairPct(double in, double out) {
        String sIn = (in < 0 ? "-" : "+") + number(Math.abs(100 * in)) + "%";
        String sOut = (out < 0 ? "-" : "+") + number(Math.abs(100 * out)) + "%";
        if (sIn.equals(sOut)) return sIn;
        return I18n.get(PREFIX + "pair", sOut, sIn);
    }

    private static List<Component> buildFullTooltip(Component title, Component groupAndSlot, int hammerLevel,
                                                    int integrity, float durMult, List<Component> prerequisites,
                                                    Component mechanism, List<Component> detailLines) {
        List<Component> lines = new ArrayList<>();
        lines.add(title.copy().withStyle(ChatFormatting.AQUA, ChatFormatting.BOLD)
                .append(Component.literal(" · ").withStyle(ChatFormatting.DARK_GRAY))
                .append(groupAndSlot.copy().withStyle(ChatFormatting.GRAY)));

        // 施工规格摘要
        MutableComponent spec = Component.empty();
        if (hammerLevel > 0) spec.append(tr("hammer", hammerLevel).withStyle(ChatFormatting.GRAY));
        if (integrity != 0) {
            if (!spec.getSiblings().isEmpty()) spec.append(Component.literal(" ｜ ").withStyle(ChatFormatting.DARK_GRAY));
            String intStr = (integrity > 0 ? "+" : "") + integrity;
            spec.append(tr("integrity", intStr).withStyle(integrity > 0 ? ChatFormatting.GREEN : ChatFormatting.RED));
        }
        if (Math.abs(durMult - 1.0f) > 0.001f) {
            if (!spec.getSiblings().isEmpty()) spec.append(Component.literal(" ｜ ").withStyle(ChatFormatting.DARK_GRAY));
            spec.append(tr("tag.durability", number(durMult)).withStyle(ChatFormatting.GREEN));
        }
        if (!spec.getSiblings().isEmpty()) lines.add(spec);

        // 前置条件
        if (!prerequisites.isEmpty()) {
            lines.add(tr("section.prereq").withStyle(ChatFormatting.YELLOW));
            for (Component p : prerequisites) {
                lines.add(Component.literal("  · ").withStyle(ChatFormatting.GOLD).append(p.copy().withStyle(ChatFormatting.WHITE)));
            }
        }

        // 具体效果
        lines.add(tr("section.effect").withStyle(ChatFormatting.AQUA));
        if (!mechanism.getString().isEmpty()) {
            lines.add(mechanism.copy().withStyle(ChatFormatting.WHITE));
        }
        for (Component d : detailLines) {
            lines.add(Component.literal("▪ ").withStyle(ChatFormatting.GREEN).append(d.copy().withStyle(ChatFormatting.GREEN)));
        }
        return List.copyOf(lines);
    }

    private static Component improvementName(String impKey, int level) {
        String key = "tetra.improvement." + impKey + ".name";
        MutableComponent base = I18n.exists(key) ? Component.translatable(key) : Component.literal(impKey);
        return level > 0 ? base.append(" " + DlcModificationIngredient.roman(level)) : base;
    }

    private static Map<String, ImprovementData> loadImprovementData() {
        Map<String, ImprovementData> map = new HashMap<>();
        if (DataManager.instance == null || DataManager.instance.improvementData == null) return map;
        for (ImprovementData[] arr : DataManager.instance.improvementData.getData().values()) {
            if (arr == null) continue;
            for (ImprovementData imp : arr) {
                if (imp != null && imp.key != null) {
                    map.put(imp.key + "#" + imp.level, imp);
                }
            }
        }
        return map;
    }

    private static List<Component> dedup(List<Component> lines) {
        Map<String, Component> map = new LinkedHashMap<>();
        for (Component c : lines) map.putIfAbsent(c.getString(), c);
        return List.copyOf(map.values());
    }

    private static MutableComponent tr(String key, Object... args) {
        return Component.translatable(PREFIX + key, args);
    }

    private static String number(double value) {
        return BigDecimal.valueOf(value).round(new MathContext(4)).stripTrailingZeros().toPlainString();
    }

    private static int groupRank(String group) {
        int idx = GROUP_ORDER.indexOf(group);
        return idx >= 0 ? idx : GROUP_ORDER.size();
    }

    private static String inferGroup(String impKey) {
        if ("rift_pearl/overclock".equals(impKey)) return "rift_overclock";
        String[] parts = impKey.split("/");
        return parts.length >= 2 ? parts[1] : "";
    }

    private static String inferSlotScope(String[] slots) {
        if (slots == null || slots.length == 0) return "other";
        if (slots.length == 1) {
            return switch (slots[0]) {
                case "slashblade/blade" -> "blade";
                case "slashblade/scabbard" -> "scabbard";
                case "head/base" -> "head";
                case "chest/base" -> "chest";
                case "rift_pearl/core" -> "rift_core";
                default -> "other";
            };
        }
        return "armor";
    }

    static int groupColor(String group) {
        return switch (group) {
            case "dlc3_edge" -> 0x52DCCB;
            case "dlc3_fuller" -> 0x4FC3F7;
            case "dlc3_core" -> 0x8C9EFF;
            case "dlc3_charm" -> 0xFFD54F;
            case "dlc3_form" -> 0xFF8A65;
            case "dlc3_hone" -> 0xE0B45A;
            case "dlc3_armor_socket" -> 0x66BB6A;
            case "dlc3_plate" -> 0x90A4AE;
            case "dlc3_seal" -> 0xCE93D8;
            case "dlc3_trim" -> 0x4DD0E1;
            case "rift_overclock" -> 0xB388FF;
            default -> 0x52DCCB;
        };
    }

    private DlcModificationCollector() {}
}

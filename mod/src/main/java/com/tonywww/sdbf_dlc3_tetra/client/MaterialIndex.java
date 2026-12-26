package com.tonywww.sdbf_dlc3_tetra.client;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.engine.LoadoutParser;
import com.tonywww.sdbf_dlc3_tetra.mixin.client.ConfigSchematicAccess;
import net.minecraft.advancements.critereon.ItemPredicate;
import net.minecraft.client.resources.language.I18n;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.event.TagsUpdatedEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import se.mickelus.tetra.data.DataManager;
import se.mickelus.tetra.module.SchematicRegistry;
import se.mickelus.tetra.module.schematic.OutcomeDefinition;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.atomic.AtomicInteger;

/**
 * 拔刀剑原料与词条的索引：把实际能装入拔刀剑的 Tetra 原料和服务端下发的各部位词条取交集。
 * JEI 材料词条页、材料的物品提示与 JEI 搜索共用一份，词条数据、Tetra 原理图或标签更新后重建。
 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID, value = Dist.CLIENT)
public final class MaterialIndex {
    static final String PREFIX = "jei.sdbf_dlc3_tetra.material.";
    static final List<String> PARTS = List.of("blade", "brittle_blade", "handle", "scabbard", "tsuba", "wrap", "socket");
    private static final List<String> LEVELS = List.of("", "I", "II", "III", "IV");
    private static final Snapshot EMPTY = new Snapshot(null, -1, List.of(), Map.of());

    private static final AtomicInteger REVISION = new AtomicInteger();
    private static volatile Snapshot cached = EMPTY;

    private record Input(Item item, CompoundTag tag) {}

    /** text 是说明文案的键，辅助部件（强化刀条的反震、碎岩等）与词条本身不同。 */
    public record Trait(String id, int tier, String text) {
        MutableComponent name() {
            String level = tier < LEVELS.size() ? LEVELS.get(tier) : Integer.toString(tier);
            return Component.translatableWithFallback(PREFIX + "name." + id, ClientTraits.name(id)).append(" " + level);
        }

        MutableComponent summary() {
            return Component.translatable(PREFIX + "trait." + text + ".short");
        }
    }

    /** 一种原料。matches 是用到它的配方各自的判定，traits 是词条 → 部位 → 子效果数值，按部位顺序排好。 */
    record Entry(ItemStack input, Set<ItemPredicate> matches, Map<Trait, Map<String, JsonObject>> traits) {}

    private record Snapshot(JsonObject slots, int revision, List<Entry> entries, Map<Item, List<Entry>> byItem) {}

    /** Tetra 每次收到或重载原理图后重建。原理图注册表的监听先于这里登记，此时已更新完。 */
    static void watchSchematics() {
        if (DataManager.instance != null) DataManager.instance.schematicData.onReload(REVISION::incrementAndGet);
    }

    @SubscribeEvent
    public static void onTagsUpdated(TagsUpdatedEvent event) {
        REVISION.incrementAndGet();
    }

    static List<Entry> entries(JsonObject slots) {
        return snapshot(slots).entries;
    }

    /** 这件物品作拔刀剑原料时带来的词条与部位，没有时为空。 */
    static Map<Trait, Set<String>> find(ItemStack stack) {
        List<Entry> candidates = snapshot(ClientTraits.materialSlots()).byItem.get(stack.getItem());
        if (candidates == null) return Map.of();
        Map<Trait, Set<String>> found = new LinkedHashMap<>();
        for (Entry entry : candidates) {
            if (entry.matches.stream().noneMatch(p -> p.matches(stack))) continue;
            entry.traits.forEach((trait, parts) ->
                    found.computeIfAbsent(trait, ignored -> new HashSet<>()).addAll(parts.keySet()));
        }
        return found;
    }

    /** 物品 → 词条，用来比较哪些物品的词条有变化。 */
    public static Map<Item, Set<Trait>> traitsByItem() {
        Map<Item, Set<Trait>> result = new HashMap<>();
        snapshot(ClientTraits.materialSlots()).byItem.forEach((item, entries) -> {
            Set<Trait> traits = new HashSet<>();
            for (Entry entry : entries) traits.addAll(entry.traits.keySet());
            result.put(item, traits);
        });
        return result;
    }

    static List<String> ordered(Set<String> parts) {
        return PARTS.stream().filter(parts::contains).toList();
    }

    static MutableComponent parts(List<String> ids, String sep) {
        MutableComponent result = Component.empty();
        for (String slot : ids) {
            if (!result.getSiblings().isEmpty()) result.append(sep);
            result.append(Component.translatable(PREFIX + "part." + slot));
        }
        return result;
    }

    /** 部位的紧凑写法，例如「刀柄·刀鞘」。 */
    static MutableComponent parts(List<String> ids) {
        return parts(ids, I18n.exists(PREFIX + "part_sep") ? I18n.get(PREFIX + "part_sep") : "·");
    }

    private static Snapshot snapshot(JsonObject slots) {
        if (slots == null) return EMPTY;
        Snapshot current = cached;
        if (current.slots == slots && current.revision == REVISION.get()) return current;
        // 物品提示在渲染线程读，JEI 可能在自己的启动线程读
        synchronized (MaterialIndex.class) {
            int revision = REVISION.get();
            current = cached;
            if (current.slots == slots && current.revision == revision) return current;
            current = build(slots, revision);
            cached = current;
            return current;
        }
    }

    private static Snapshot build(JsonObject slots, int revision) {
        Map<Input, Entry> index = new LinkedHashMap<>();
        if (SchematicRegistry.instance != null) {
            for (var recipe : SchematicRegistry.getAllSchematics()) {
                if (!(recipe instanceof ConfigSchematicAccess access) || !recipe.getKey().startsWith("slashblade/")) continue;
                var definition = access.dlc3$definition();
                if (definition.outcomes == null) continue;
                for (var outcome : definition.outcomes) {
                    if (outcome != null && outcome.material != null) scan(index, slots, outcome);
                }
            }
        }
        List<Entry> entries = new ArrayList<>();
        Map<Item, List<Entry>> byItem = new HashMap<>();
        for (Entry entry : index.values()) {
            Map<Trait, Map<String, JsonObject>> sorted = new LinkedHashMap<>();
            entry.traits.entrySet().stream()
                    .sorted(Comparator.comparingInt(e -> PARTS.indexOf(ordered(e.getValue().keySet()).get(0))))
                    .forEach(e -> sorted.put(e.getKey(), e.getValue()));
            Entry done = new Entry(entry.input, entry.matches, sorted);
            entries.add(done);
            byItem.computeIfAbsent(done.input.getItem(), ignored -> new ArrayList<>()).add(done);
        }
        SdbfDlc3Tetra.LOGGER.info("DLC3 JEI：已索引 {} 种拔刀剑原料，{} 条材料说明", entries.size(),
                entries.stream().mapToInt(e -> e.traits.size()).sum());
        return new Snapshot(slots, revision, entries, byItem);
    }

    private static void scan(Map<Input, Entry> index, JsonObject slots, OutcomeDefinition outcome) {
        String variant = outcome.moduleVariant;
        String part = LoadoutParser.partOf(variant);
        if (part != null) append(index, slots, outcome, part, variant.substring(variant.indexOf('/') + 1));
        if (outcome.improvements == null) return;
        for (String imp : outcome.improvements.keySet()) {
            if (imp.startsWith("slashblade/socket/") || imp.startsWith("slashblade/dlc3_socket/")) {
                append(index, slots, outcome, "socket", LoadoutParser.lastSegment(imp));
            } else if (imp.startsWith("handle/wrap/")) {
                append(index, slots, outcome, "wrap", LoadoutParser.lastSegment(imp));
            }
        }
    }

    private static void append(Map<Input, Entry> index, JsonObject slots, OutcomeDefinition outcome, String part, String key) {
        JsonObject materials = slots.getAsJsonObject(part);
        if (materials == null || !materials.has(key)) return;
        ItemPredicate predicate = outcome.material.getPredicate();
        ItemStack[] inputs;
        try {
            inputs = outcome.material.getApplicableItemStacks();
        } catch (RuntimeException ex) {
            SdbfDlc3Tetra.LOGGER.warn("DLC3 JEI：无法展开原料 {} / {}", part, key, ex);
            return;
        }
        for (var el : materials.getAsJsonArray(key)) {
            JsonArray data = el.getAsJsonArray();
            if (data.size() < 3) continue;
            JsonObject effects = data.get(2).getAsJsonObject();
            if (effects.size() == 0) continue; // 词条表虽有记录，效果没有这个部位
            String id = data.get(0).getAsString();
            boolean support = effects.has("armor_recoil_part") || effects.has("armor_recoil_tsuba")
                    || effects.has("stone_shatter_part") || effects.has("magnet_discharge_part");
            Trait trait = new Trait(id, data.get(1).getAsInt(), support ? id + ".support" : id);
            for (var stack : inputs) {
                if (stack == null || stack.isEmpty()) continue;
                Entry entry = index.computeIfAbsent(new Input(stack.getItem(), stack.getTag()),
                        ignored -> new Entry(stack.copyWithCount(1), new HashSet<>(), new LinkedHashMap<>()));
                entry.matches.add(predicate);
                entry.traits.computeIfAbsent(trait, ignored -> new LinkedHashMap<>()).putIfAbsent(part, effects);
            }
        }
    }

    private MaterialIndex() {
    }
}

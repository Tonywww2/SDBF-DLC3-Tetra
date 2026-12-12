package com.tonywww.sdbf_dlc3_tetra.engine;

import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.ai.attributes.Attribute;
import net.minecraft.world.entity.ai.attributes.AttributeInstance;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraftforge.registries.ForgeRegistries;

import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.function.Function;

/**
 * 属性类词条（E20 常驻）：重建时只更新发生变化的修饰，卸装时移除。
 * 效果数据：kind = "attribute"，params.attribute 为属性 id，params.operation 为 addition / multiply_base / multiply_total。
 * 分连段内外的属性（平衡调整方案）按当前连段族取值，连段族变了由 {@link #update} 改写（命中时取值）。
 */
public final class AttributeApplier {
    private static final Map<UUID, Map<String, Applied>> APPLIED = new ConcurrentHashMap<>();

    private record Applied(Attribute attribute, UUID uuid, String name, AttributeModifier.Operation operation) {
        void remove(Function<Attribute, AttributeInstance> lookup) {
            AttributeInstance target = lookup.apply(attribute);
            if (target != null) target.removeModifier(uuid);
        }

        void write(AttributeInstance target, double value) {
            AttributeModifier existing = target.getModifier(uuid);
            if (existing != null) {
                if (existing.getAmount() == value && existing.getOperation() == operation && name.equals(existing.getName())) return;
                target.removeModifier(uuid);
            }
            target.addTransientModifier(new AttributeModifier(uuid, name, value, operation));
        }
    }

    public static void apply(ServerPlayer player, Loadout loadout) {
        reconcile(player.getUUID(), loadout, player::getAttribute,
                id -> ForgeRegistries.ATTRIBUTES.getValue(Dlc3Data.get().location(id)));
    }

    static void reconcile(UUID owner, Loadout loadout, Function<Attribute, AttributeInstance> lookup,
                          Function<String, Attribute> registry) {
        Map<String, Applied> old = APPLIED.remove(owner);
        var effects = loadout.ofKind("attribute");
        if (old == null && effects.isEmpty()) return;
        Map<String, Applied> next = new HashMap<>();
        for (EffectInstance inst : effects) {
            if (!inst.def.conditions().isEmpty()) continue;
            JsonObject p = inst.params();
            Attribute attribute = registry.apply(p.get("attribute").getAsString());
            AttributeInstance target = attribute == null ? null : lookup.apply(attribute);
            if (target == null) {
                SdbfDlc3Tetra.LOGGER.warn("DLC3：{} 的属性 {} 不存在", inst.id(), p.get("attribute"));
                continue;
            }
            Applied previous = old == null ? null : old.remove(inst.id());
            if (previous != null && previous.attribute() != attribute) previous.remove(lookup);
            UUID uuid = previous == null ? uuid(inst) : previous.uuid();
            Applied applied = new Applied(attribute, uuid, "DLC3 " + inst.def.name(), operation(p));
            applied.write(target, inst.value);
            next.put(inst.id(), applied);
        }
        if (old != null) {
            for (Applied removed : old.values()) removed.remove(lookup);
        }
        if (!next.isEmpty()) APPLIED.put(owner, next);
    }

    /** 切换连段时复用已解析的属性、UUID 和运算方式。 */
    static void update(ServerPlayer player, EffectInstance inst) {
        if (!inst.def.conditions().isEmpty()) return;
        var current = APPLIED.get(player.getUUID());
        Applied applied = current == null ? null : current.get(inst.id());
        if (applied == null) return;
        AttributeInstance target = player.getAttribute(applied.attribute());
        if (target != null && target.getModifier(applied.uuid()) != null) applied.write(target, inst.value);
    }

    private static UUID uuid(EffectInstance inst) {
        return UUID.nameUUIDFromBytes(("sdbf_dlc3_tetra:" + inst.id()).getBytes(StandardCharsets.UTF_8));
    }

    private static AttributeModifier.Operation operation(JsonObject p) {
        return switch (p.has("operation") ? p.get("operation").getAsString() : "addition") {
            case "multiply_base" -> AttributeModifier.Operation.MULTIPLY_BASE;
            case "multiply_total" -> AttributeModifier.Operation.MULTIPLY_TOTAL;
            default -> AttributeModifier.Operation.ADDITION;
        };
    }

    static void clear() {
        APPLIED.clear();
    }

    static void forget(ServerPlayer player) {
        APPLIED.remove(player.getUUID());
    }

    private AttributeApplier() {
    }
}

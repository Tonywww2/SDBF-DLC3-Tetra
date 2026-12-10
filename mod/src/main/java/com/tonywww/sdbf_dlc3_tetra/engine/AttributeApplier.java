package com.tonywww.sdbf_dlc3_tetra.engine;

import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.ai.attributes.Attribute;
import net.minecraft.world.entity.ai.attributes.AttributeInstance;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraftforge.registries.ForgeRegistries;

import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * 属性类词条（E20 常驻）：配装重建时以固定 UUID 写成临时属性修饰，旧的先全部移除。
 * 效果数据：kind = "attribute"，params.attribute 为属性 id，params.operation 为 addition / multiply_base / multiply_total。
 * 分连段内外的属性（平衡调整方案）按当前连段族取值，连段族变了由 {@link #update} 改写（命中时取值）。
 */
public final class AttributeApplier {
    private static final Map<UUID, List<Applied>> APPLIED = new ConcurrentHashMap<>();

    private record Applied(Attribute attribute, UUID uuid) {
    }

    public static void apply(ServerPlayer player, Loadout loadout) {
        forgetAndRemove(player);
        List<Applied> now = new ArrayList<>();
        for (EffectInstance inst : loadout.passives) {
            if (!"attribute".equals(inst.def.kind()) || !inst.def.conditions().isEmpty()) continue;
            JsonObject p = inst.params();
            Attribute attribute = ForgeRegistries.ATTRIBUTES.getValue(new ResourceLocation(p.get("attribute").getAsString()));
            AttributeInstance target = attribute == null ? null : player.getAttribute(attribute);
            if (target == null) {
                SdbfDlc3Tetra.LOGGER.warn("DLC3：{} 的属性 {} 不存在", inst.id(), p.get("attribute"));
                continue;
            }
            UUID uuid = uuid(inst);
            target.removeModifier(uuid);
            target.addTransientModifier(new AttributeModifier(uuid, "DLC3 " + inst.def.name(), inst.value, operation(p)));
            now.add(new Applied(attribute, uuid));
        }
        APPLIED.put(player.getUUID(), now);
    }

    /** 分连段内外的属性换了数值：改写这一条属性修饰。 */
    static void update(ServerPlayer player, EffectInstance inst) {
        if (!inst.def.conditions().isEmpty()) return;
        Attribute attribute = ForgeRegistries.ATTRIBUTES.getValue(new ResourceLocation(inst.params().get("attribute").getAsString()));
        AttributeInstance target = attribute == null ? null : player.getAttribute(attribute);
        if (target == null) return;
        UUID uuid = uuid(inst);
        if (target.getModifier(uuid) == null) return;
        target.removeModifier(uuid);
        target.addTransientModifier(new AttributeModifier(uuid, "DLC3 " + inst.def.name(), inst.value, operation(inst.params())));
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

    static void forget(ServerPlayer player) {
        APPLIED.remove(player.getUUID());
    }

    private static void forgetAndRemove(ServerPlayer player) {
        List<Applied> old = APPLIED.remove(player.getUUID());
        if (old == null) return;
        for (Applied a : old) {
            AttributeInstance inst = player.getAttribute(a.attribute());
            if (inst != null) inst.removeModifier(a.uuid());
        }
    }

    private AttributeApplier() {
    }
}

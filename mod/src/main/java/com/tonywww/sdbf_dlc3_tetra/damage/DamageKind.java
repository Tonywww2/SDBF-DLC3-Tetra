package com.tonywww.sdbf_dlc3_tetra.damage;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.damagesource.DamageType;

import java.util.Locale;

/**
 * 派生伤害的类型。元素、魔法、物理段是 DLC 注册的伤害类型（data/sdbf_dlc3_tetra/damage_type），
 * 真实伤害用 SenDims 的类型，圣属性用 Elder Bosses 的类型。
 */
public enum DamageKind {
    FIRE(SdbfDlc3Tetra.id("fire")),
    COLD(SdbfDlc3Tetra.id("cold")),
    LIGHTNING(SdbfDlc3Tetra.id("lightning")),
    WIND(SdbfDlc3Tetra.id("wind")),
    WATER(SdbfDlc3Tetra.id("water")),
    POISON(SdbfDlc3Tetra.id("poison")),
    FRENZY(SdbfDlc3Tetra.id("frenzy")),
    /** 晶伤（石骨的晶柱），元素结算。 */
    CRYSTAL(SdbfDlc3Tetra.id("crystal")),
    MAGIC(SdbfDlc3Tetra.id("magic")),
    PHYSICAL(SdbfDlc3Tetra.id("physical")),
    TRUE(new ResourceLocation("slashblade_sendims", "true_damage")),
    HOLY(new ResourceLocation("elder_bosses", "curio_holy"));

    private final ResourceKey<DamageType> key;

    DamageKind(ResourceLocation id) {
        this.key = ResourceKey.create(Registries.DAMAGE_TYPE, id);
    }

    public ResourceKey<DamageType> key() {
        return key;
    }

    public String id() {
        return name().toLowerCase(Locale.ROOT);
    }

    public static DamageKind byId(String id) {
        return valueOf(id.toUpperCase(Locale.ROOT));
    }
}

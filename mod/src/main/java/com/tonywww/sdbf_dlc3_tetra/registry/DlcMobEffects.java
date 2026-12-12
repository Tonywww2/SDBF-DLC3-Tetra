package com.tonywww.sdbf_dlc3_tetra.registry;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.effect.MobEffectCategory;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;

/**
 * 只用来显示的状态效果：玩家资源层数、增益窗口等由引擎计算，这里只给图标和层数。
 * 各体系实装时在这里登记（例如火焰的熔火、魂焰），数据里用 {@code display} 参数引用。
 */
public final class DlcMobEffects {
    public static final DeferredRegister<MobEffect> EFFECTS = DeferredRegister.create(ForgeRegistries.MOB_EFFECTS, SdbfDlc3Tetra.MOD_ID);

    /** 单次派生伤害超过上限时转出的余焰窗口，所有体系共用。 */
    public static final RegistryObject<MobEffect> OVERFLOW_WINDOW = display("overflow_window", MobEffectCategory.BENEFICIAL, 0xFFB347);
    /** 火焰：熔火层数（等级 = 层数）。 */
    public static final RegistryObject<MobEffect> MOLTEN = display("molten", MobEffectCategory.BENEFICIAL, 0xE25822);
    /** 火焰：魂焰窗口。 */
    public static final RegistryObject<MobEffect> SOUL_FLAME = display("soul_flame", MobEffectCategory.BENEFICIAL, 0x4FC3F7);
    /** 机械：动力格数。 */
    public static final RegistryObject<MobEffect> POWER = display("power", MobEffectCategory.BENEFICIAL, 0xC8963C);
    /** 活体：营养（等级 = 营养值）。 */
    public static final RegistryObject<MobEffect> NUTRIENT = display("nutrient", MobEffectCategory.BENEFICIAL, 0xAA3C46);
    /** 活体：活化窗口。 */
    public static final RegistryObject<MobEffect> VITALIZE = display("vitalize", MobEffectCategory.BENEFICIAL, 0xDC5078);
    /** 召唤：援击储备。 */
    public static final RegistryObject<MobEffect> ASSIST_RESERVE = display("assist_reserve", MobEffectCategory.BENEFICIAL, 0x786EC8);
    /** 召唤：招魂凭证枚数。 */
    public static final RegistryObject<MobEffect> SOUL_TOKEN = display("soul_token", MobEffectCategory.BENEFICIAL, 0x5AC8BE);

    /** 移速降低：每级移速 −1%（牵步、放逐、羊皮纸，2026-12-03 作者定）。 */
    public static final RegistryObject<MobEffect> SLOWDOWN = EFFECTS.register("slowdown", () -> new DisplayEffect(
            MobEffectCategory.HARMFUL, 0x5A6C81).addAttributeModifier(net.minecraft.world.entity.ai.attributes.Attributes.MOVEMENT_SPEED,
            "6f0b2c5e-1a3d-4d7e-9c41-5d1c3a10d0e1", -0.01,
            net.minecraft.world.entity.ai.attributes.AttributeModifier.Operation.MULTIPLY_TOTAL));

    public static RegistryObject<MobEffect> display(String name, MobEffectCategory category, int color) {
        return EFFECTS.register(name, () -> new DisplayEffect(category, color));
    }

    /** 同一刻多次命中仍逐次结算资源和增伤，只跳过完全相同的 DLC 显示图标。 */
    public static void show(LivingEntity entity, MobEffect effect, int ticks, int amplifier) {
        if (effect instanceof DisplayEffect && effect.getCategory() == MobEffectCategory.BENEFICIAL) {
            MobEffectInstance current = entity.getEffect(effect);
            if (current != null && current.getDuration() == ticks && current.getAmplifier() == amplifier
                    && current.isAmbient() && !current.isVisible() && current.showIcon()) return;
        }
        entity.addEffect(new MobEffectInstance(effect, ticks, amplifier, true, false, true));
    }

    public static final class DisplayEffect extends MobEffect {
        public DisplayEffect(MobEffectCategory category, int color) {
            super(category, color);
        }
    }

    private DlcMobEffects() {
    }
}

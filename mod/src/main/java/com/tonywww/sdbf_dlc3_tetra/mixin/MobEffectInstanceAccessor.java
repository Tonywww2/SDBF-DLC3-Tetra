package com.tonywww.sdbf_dlc3_tetra.mixin;

import net.minecraft.world.effect.MobEffectInstance;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

/** 十字吊坠：在状态效果加到玩家身上之前缩短它的持续时间。 */
@Mixin(MobEffectInstance.class)
public interface MobEffectInstanceAccessor {
    @Accessor("duration")
    void sdbf_dlc3_tetra$setDuration(int duration);
}

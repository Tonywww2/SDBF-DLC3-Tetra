package com.tonywww.sdbf_dlc3_tetra.mixin;

import com.tonywww.sdbf_dlc3_tetra.effect.FluidWalk;
import net.minecraft.tags.FluidTags;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.material.FluidState;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/**
 * 阻力靴的水上、熔岩行走：穿着时能站在水源、熔岩源的表面上（同炽足兽），潜行时沉入。
 * 写法参照 TerraCurio 的水上行走靴；两边的注入都在方法开头，各自生效。
 */
@Mixin(LivingEntity.class)
public abstract class LivingEntityMixin {
    @Unique
    private int sdbf_dlc3_tetra$walkTick = -1;
    @Unique
    private int sdbf_dlc3_tetra$walkMask;

    @Inject(method = "canStandOnFluid", at = @At("HEAD"), cancellable = true)
    private void sdbf_dlc3_tetra$standOnFluid(FluidState fluid, CallbackInfoReturnable<Boolean> cir) {
        LivingEntity self = (LivingEntity) (Object) this;
        if (!(self instanceof Player) || self.isShiftKeyDown() || fluid.isEmpty()) return;
        // 碰撞检测每刻会问很多次，饰品只在每刻第一次时读
        if (sdbf_dlc3_tetra$walkTick != self.tickCount) {
            sdbf_dlc3_tetra$walkTick = self.tickCount;
            sdbf_dlc3_tetra$walkMask = FluidWalk.mask(self);
        }
        int mask = sdbf_dlc3_tetra$walkMask;
        if (mask == 0) return;
        if ((mask & FluidWalk.WATER_BIT) != 0 && fluid.is(FluidTags.WATER)
                || (mask & FluidWalk.LAVA_BIT) != 0 && fluid.is(FluidTags.LAVA)) {
            cir.setReturnValue(true);
        }
    }
}

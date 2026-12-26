package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import com.tonywww.sdbf_dlc3_tetra.client.trail.TrailHooks;
import net.minecraft.client.renderer.MultiBufferSource;
import org.joml.Matrix3f;
import org.joml.Matrix4f;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Coerce;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.ModifyVariable;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(targets = "com.tonywww.slashblade_sendims.client.bladevfx.TrailMesh", remap = false)
abstract class BladeMeshMixin {
    @Unique private static TrailHooks.View dlc3$view;

    @Inject(method = "draw", at = @At("HEAD"))
    private static void dlc3$start(@Coerce Object trail, double now, Matrix4f pose, Matrix3f normal,
                                    double x, double y, double z, MultiBufferSource buffers, int detail, CallbackInfo ci) {
        dlc3$view = (TrailHooks.View) trail;
    }

    // First use of the buffer argument is the body pass, after all early exits.
    @ModifyVariable(method = "draw", argsOnly = true, at = @At(value = "LOAD", ordinal = 0))
    private static MultiBufferSource dlc3$decorate(MultiBufferSource buffers) {
        return TrailHooks.attached(buffers, dlc3$view);
    }
}

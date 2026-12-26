package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.tonywww.sdbf_dlc3_tetra.client.trail.TrailHooks;
import com.tonywww.slashblade_sendims.client.bladevfx.BladeTrailClient;
import mods.flammpfeil.slashblade.client.renderer.model.obj.WavefrontObject;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(value = BladeTrailClient.class, remap = false)
abstract class BladeCaptureMixin {
    // Only the final return has a new pending blade. Early returns include sheath checks
    // which flush the previous pending sample and must not replace it.
    @Inject(method = "capture", at = @At("TAIL"))
    private static void dlc3$capture(ItemStack stack, WavefrontObject model, String target, PoseStack pose, CallbackInfo ci) {
        TrailHooks.capture(stack);
    }
}

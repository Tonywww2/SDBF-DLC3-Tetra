package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.tonywww.sdbf_dlc3_tetra.client.trail.TrailHooks;
import com.tonywww.slashblade_sendims.bladevfx.BladeVfxTable;
import com.tonywww.slashblade_sendims.client.bladevfx.BladeSlashCrescent;
import mods.flammpfeil.slashblade.entity.EntitySlashEffect;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.world.entity.Entity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyVariable;
import org.spongepowered.asm.mixin.injection.Redirect;

@Mixin(value = BladeSlashCrescent.class, remap = false)
abstract class BladeCrescentMixin {
    @ModifyVariable(method = "render", at = @At("HEAD"), argsOnly = true)
    private static MultiBufferSource dlc3$bind(MultiBufferSource buffers, EntitySlashEffect effect) {
        return TrailHooks.crescent(buffers, effect);
    }

    @Redirect(method = "render", at = @At(value = "INVOKE",
            target = "Lcom/tonywww/slashblade_sendims/bladevfx/BladeVfxTable;lookup(Lnet/minecraft/world/entity/Entity;)Lcom/tonywww/slashblade_sendims/bladevfx/BladeVfxTable$Entry;"))
    private static BladeVfxTable.Entry dlc3$original(Entity shooter, EntitySlashEffect effect, float partialTick,
                                                    PoseStack pose, MultiBufferSource buffers) {
        return TrailHooks.original(effect, shooter);
    }
}

package com.tonywww.sdbf_dlc3_tetra.mixin;

import com.tonywww.sdbf_dlc3_tetra.tetra.WorkbenchRules;
import net.minecraft.resources.ResourceLocation;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import se.mickelus.tetra.module.SchematicRegistry;
import se.mickelus.tetra.module.schematic.SchematicDefinition;

@Mixin(value = SchematicRegistry.class, remap = false)
abstract class SchematicRegistryMixin {
    @Inject(method = "createSchematics", at = @At("HEAD"))
    private void dlc3$mergeSocket(ResourceLocation id, SchematicDefinition data, CallbackInfoReturnable<?> cir) {
        WorkbenchRules.mergeSocket(id, data);
    }
}

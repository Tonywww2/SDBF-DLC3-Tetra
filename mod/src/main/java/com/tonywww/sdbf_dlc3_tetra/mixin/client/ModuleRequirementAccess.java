package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;
import se.mickelus.tetra.module.schematic.requirement.ModuleRequirement;

@Mixin(value = ModuleRequirement.class, remap = false)
public interface ModuleRequirementAccess {
    @Accessor("moduleKey")
    String dlc3$moduleKey();

    @Accessor("moduleVariant")
    String dlc3$moduleVariant();
}

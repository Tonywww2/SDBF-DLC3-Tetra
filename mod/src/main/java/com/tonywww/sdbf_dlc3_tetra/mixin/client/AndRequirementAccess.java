package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;
import se.mickelus.tetra.module.schematic.requirement.AndRequirement;
import se.mickelus.tetra.module.schematic.requirement.CraftingRequirement;

@Mixin(value = AndRequirement.class, remap = false)
public interface AndRequirementAccess {
    @Accessor("requirements")
    CraftingRequirement[] dlc3$requirements();
}

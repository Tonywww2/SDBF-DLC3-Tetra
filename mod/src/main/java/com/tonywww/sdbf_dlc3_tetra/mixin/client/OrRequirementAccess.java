package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;
import se.mickelus.tetra.module.schematic.requirement.CraftingRequirement;
import se.mickelus.tetra.module.schematic.requirement.OrRequirement;

@Mixin(value = OrRequirement.class, remap = false)
public interface OrRequirementAccess {
    @Accessor("requirements")
    CraftingRequirement[] dlc3$requirements();
}

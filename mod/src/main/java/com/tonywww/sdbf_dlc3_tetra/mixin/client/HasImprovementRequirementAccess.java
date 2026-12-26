package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;
import se.mickelus.tetra.module.schematic.requirement.HasImprovementRequirement;
import se.mickelus.tetra.module.schematic.requirement.IntegerPredicate;

@Mixin(value = HasImprovementRequirement.class, remap = false)
public interface HasImprovementRequirementAccess {
    @Accessor("improvement")
    String dlc3$improvement();

    @Accessor("level")
    IntegerPredicate dlc3$level();
}

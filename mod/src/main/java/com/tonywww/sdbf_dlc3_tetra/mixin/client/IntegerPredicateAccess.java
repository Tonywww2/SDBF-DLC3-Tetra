package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;
import se.mickelus.tetra.module.schematic.requirement.IntegerPredicate;

@Mixin(value = IntegerPredicate.class, remap = false)
public interface IntegerPredicateAccess {
    @Accessor("min")
    Integer dlc3$min();

    @Accessor("max")
    Integer dlc3$max();
}

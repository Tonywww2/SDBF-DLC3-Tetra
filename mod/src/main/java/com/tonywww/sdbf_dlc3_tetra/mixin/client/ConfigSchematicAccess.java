package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;
import se.mickelus.tetra.module.schematic.ConfigSchematic;
import se.mickelus.tetra.module.schematic.SchematicDefinition;

@Mixin(value = ConfigSchematic.class, remap = false)
public interface ConfigSchematicAccess {
    @Accessor("definition")
    SchematicDefinition dlc3$definition();
}

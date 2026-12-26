package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import com.tonywww.sdbf_dlc3_tetra.client.WorkbenchStyle;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyVariable;
import se.mickelus.tetra.blocks.workbench.gui.GuiSchematicList;
import se.mickelus.tetra.module.schematic.UpgradeSchematic;

@Mixin(value = GuiSchematicList.class, remap = false)
abstract class GuiSchematicListMixin {
    @ModifyVariable(method = "setSchematics", at = @At("HEAD"), argsOnly = true)
    private UpgradeSchematic[] dlc3$beforePagination(UpgradeSchematic[] recipes) {
        return WorkbenchStyle.pinParts(recipes);
    }
}

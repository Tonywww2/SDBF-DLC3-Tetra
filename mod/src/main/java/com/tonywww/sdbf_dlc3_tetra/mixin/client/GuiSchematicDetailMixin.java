package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import com.tonywww.sdbf_dlc3_tetra.client.WorkbenchStyle;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyArg;
import se.mickelus.tetra.blocks.workbench.gui.GuiSchematicDetail;
import se.mickelus.tetra.module.schematic.UpgradeSchematic;

@Mixin(value = GuiSchematicDetail.class, remap = false)
abstract class GuiSchematicDetailMixin {
    @Shadow private UpgradeSchematic schematic;

    @ModifyArg(method = "update", at = @At(value = "INVOKE", target = "Lse/mickelus/mutil/gui/GuiString;setColor(I)V"))
    private int dlc3$titleColor(int original) {
        return WorkbenchStyle.isDlc(schematic) ? WorkbenchStyle.DLC : original;
    }

    @ModifyArg(method = "update", at = @At(value = "INVOKE",
            target = "Lse/mickelus/mutil/gui/GuiTexture;setColor(I)Lse/mickelus/mutil/gui/GuiTexture;"))
    private int dlc3$glyphColor(int original) {
        // 详情还会画一个灰色的改造角标，和列表一样保留它的原色。
        return WorkbenchStyle.isDlc(schematic) && original == schematic.getRarity().tint ? WorkbenchStyle.DLC : original;
    }
}

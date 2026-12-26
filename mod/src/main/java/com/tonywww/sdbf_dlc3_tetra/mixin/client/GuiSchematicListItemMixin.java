package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import com.tonywww.sdbf_dlc3_tetra.client.WorkbenchStyle;
import org.spongepowered.asm.mixin.Final;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import se.mickelus.mutil.gui.GuiString;
import se.mickelus.mutil.gui.GuiTexture;
import se.mickelus.tetra.blocks.workbench.gui.GuiSchematicListItem;
import se.mickelus.tetra.module.schematic.UpgradeSchematic;

@Mixin(value = GuiSchematicListItem.class, remap = false)
abstract class GuiSchematicListItemMixin {
    @Shadow @Final private GuiString label;
    @Shadow private GuiTexture glyph;
    @Shadow private GuiTexture border;
    @Unique private boolean dlc3$tinted;

    @Inject(method = "<init>(IIILse/mickelus/tetra/module/schematic/UpgradeSchematic;Ljava/lang/Runnable;)V",
            at = @At("RETURN"))
    private void dlc3$color(int x, int y, int width, UpgradeSchematic recipe, Runnable click, CallbackInfo ci) {
        dlc3$tinted = WorkbenchStyle.isDlc(recipe);
        if (!dlc3$tinted) return;
        label.setColor(WorkbenchStyle.DLC);
        glyph.setColor(WorkbenchStyle.DLC);
        if (border != null) border.setColor(WorkbenchStyle.DLC);
    }

    @Inject(method = "onFocus", at = @At("RETURN"))
    private void dlc3$highlight(CallbackInfo ci) {
        if (dlc3$tinted) label.setColor(WorkbenchStyle.HOVER);
    }

    @Inject(method = "onBlur", at = @At("RETURN"))
    private void dlc3$restore(CallbackInfo ci) {
        if (dlc3$tinted) label.setColor(WorkbenchStyle.DLC);
    }
}

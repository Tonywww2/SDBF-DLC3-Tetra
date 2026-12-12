package com.tonywww.sdbf_dlc3_tetra.mixin;

import com.tonywww.sdbf_dlc3_tetra.tetra.TribulationSchematic;
import com.tonywww.sdbf_dlc3_tetra.tetra.WorkbenchRules;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import se.mickelus.tetra.blocks.workbench.WorkbenchTile;
import se.mickelus.tetra.module.schematic.CraftingContext;
import se.mickelus.tetra.module.schematic.UpgradeSchematic;

/** Tetra 6.9 在列出原理图时检查 requirement，但 craft 只调用 canApplyUpgrade。 */
@Mixin(value = WorkbenchTile.class, remap = false)
public abstract class WorkbenchTileMixin {
    @Inject(method = "craft", at = @At("HEAD"), cancellable = true)
    private void sdbf_dlc3_tetra$checkPrerequisite(Player player, CallbackInfo ci) {
        WorkbenchTile bench = (WorkbenchTile) (Object) this;
        UpgradeSchematic recipe = bench.getCurrentSchematic();
        if (recipe == null || (!(recipe instanceof TribulationSchematic)
                && !WorkbenchRules.isDlcImprovement(recipe.getKey()))) return;

        // 以确认时的物品、部位和实际改造为准。失效时沿用工作台取消配方的退料流程。
        ItemStack stack = bench.getTargetItemStack();
        String slot = bench.getCurrentSlot();
        if (slot != null && !stack.isEmpty() && recipe.isRelevant(stack) && recipe.isApplicableForSlot(slot, stack)) {
            CraftingContext context = new CraftingContext(bench.getLevel(), bench.getBlockPos(), bench.getBlockState(),
                    player, stack, slot, bench.getUnlockedSchematics());
            if (context.targetMajorModule != null && recipe.matchesRequirements(context)) return;
        }
        if (!player.level().isClientSide) bench.update(null, null, player);
        ci.cancel();
    }
}

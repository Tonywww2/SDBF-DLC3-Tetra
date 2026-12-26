package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import com.tonywww.sdbf_dlc3_tetra.registry.DlcItems;
import net.minecraft.world.level.ItemLike;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyArg;

/**
 * 将主包 JEI「千机重构 · 材料词条」分类图标从原版钻石替换为 DLC 代表材料「绯赤磁钕锭」。
 * 仅在 JEI 加载并实例化该分类时生效，不引入对 JEI 或新版主包的硬依赖。
 */
@Pseudo
@Mixin(targets = "com.tonywww.slashblade_sendims.compat.jei.MaterialTraitCategory", remap = false)
abstract class MaterialTraitCategoryMixin {
    @ModifyArg(
            method = "<init>(Lmezz/jei/api/helpers/IGuiHelper;)V",
            at = @At(
                    value = "INVOKE",
                    target = "Lmezz/jei/api/helpers/IGuiHelper;createDrawableItemLike(Lnet/minecraft/world/level/ItemLike;)Lmezz/jei/api/gui/drawable/IDrawable;"
            ),
            index = 0,
            require = 0
    )
    private static ItemLike dlc3$materialCategoryIcon(ItemLike original) {
        return DlcItems.SCARLET_NEODYMIUM_INGOT.get();
    }
}

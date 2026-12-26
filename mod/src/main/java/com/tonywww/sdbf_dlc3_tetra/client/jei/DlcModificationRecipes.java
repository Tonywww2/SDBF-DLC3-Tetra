package com.tonywww.sdbf_dlc3_tetra.client.jei;

import mezz.jei.api.constants.VanillaTypes;
import mezz.jei.api.ingredients.ITypedIngredient;
import mezz.jei.api.recipe.advanced.ISimpleRecipeManagerPlugin;
import net.minecraft.world.item.ItemStack;

import java.util.ArrayList;
import java.util.List;

/**
 * 动态查询 DLC 部件改造配方：
 * - 以 {@link DlcModification} 为输出（在 JEI 搜索改造后按 R / 点击查看全部档位）；
 * - 以任意 {@link ItemStack} 为输入（指向任意原料按 U 查看全部消耗它的 DLC 改造）。
 */
public final class DlcModificationRecipes implements ISimpleRecipeManagerPlugin<DlcModificationRecipe> {
    @Override
    public boolean isHandledInput(ITypedIngredient<?> input) {
        return input.getIngredient(VanillaTypes.ITEM_STACK)
                .map(stack -> !stack.isEmpty() && !findByItem(stack).isEmpty())
                .orElse(false);
    }

    @Override
    public boolean isHandledOutput(ITypedIngredient<?> output) {
        return output.getIngredient(DlcModificationIngredient.TYPE)
                .map(mod -> DlcModificationCollector.snapshot().byModId().containsKey(mod.id()))
                .orElse(false);
    }

    @Override
    public List<DlcModificationRecipe> getRecipesForInput(ITypedIngredient<?> input) {
        return input.getIngredient(VanillaTypes.ITEM_STACK)
                .map(DlcModificationRecipes::findByItem)
                .orElse(List.of());
    }

    @Override
    public List<DlcModificationRecipe> getRecipesForOutput(ITypedIngredient<?> output) {
        return output.getIngredient(DlcModificationIngredient.TYPE)
                .map(mod -> DlcModificationCollector.snapshot().byModId().getOrDefault(mod.id(), List.of()))
                .orElse(List.of());
    }

    @Override
    public List<DlcModificationRecipe> getAllRecipes() {
        return DlcModificationCollector.snapshot().recipes();
    }

    private static List<DlcModificationRecipe> findByItem(ItemStack query) {
        if (query.isEmpty()) return List.of();
        List<DlcModificationRecipe> candidates = DlcModificationCollector.snapshot().byItem().get(query.getItem());
        if (candidates == null || candidates.isEmpty()) return List.of();
        List<DlcModificationRecipe> matches = new ArrayList<>();
        for (DlcModificationRecipe recipe : candidates) {
            if (matchesInput(recipe, query)) matches.add(recipe);
        }
        return matches;
    }

    private static boolean matchesInput(DlcModificationRecipe recipe, ItemStack query) {
        for (DlcModificationRecipe.MaterialSlot slot : recipe.inputs()) {
            for (ItemStack stack : slot.stacks()) {
                if (stack.getItem() != query.getItem()) continue;
                if (!stack.hasTag() || ItemStack.isSameItemSameTags(stack, query)) return true;
            }
        }
        return false;
    }
}

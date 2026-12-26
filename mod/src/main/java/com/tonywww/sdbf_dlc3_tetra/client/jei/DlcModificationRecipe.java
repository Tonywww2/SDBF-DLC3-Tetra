package com.tonywww.sdbf_dlc3_tetra.client.jei;

import net.minecraft.network.chat.Component;
import net.minecraft.world.item.ItemStack;

import java.util.List;

/**
 * JEI「千机重构 · 部件改造」分类中的单页配方（对应某项改造的某一档位或等级）。
 */
public record DlcModificationRecipe(
        DlcModification modification,
        String schematicKey,
        int level,
        Component title,
        Component groupAndSlot,
        List<MaterialSlot> inputs,
        int hammerLevel,
        int integrityDelta,
        float durabilityMultiplier,
        boolean hone,
        double tribulationRate,
        Component craftTag,
        int craftTagColor,
        List<Component> prerequisites,
        Component mechanism,
        List<Component> detailLines,
        List<Component> fullTooltip
) {
    public record MaterialSlot(int index, Component label, List<ItemStack> stacks) {}
}

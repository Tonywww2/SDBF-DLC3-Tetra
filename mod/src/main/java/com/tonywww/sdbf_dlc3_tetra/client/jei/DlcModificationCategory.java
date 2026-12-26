package com.tonywww.sdbf_dlc3_tetra.client.jei;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.registry.DlcItems;
import mezz.jei.api.gui.builder.IRecipeLayoutBuilder;
import mezz.jei.api.gui.builder.IRecipeSlotBuilder;
import mezz.jei.api.gui.builder.ITooltipBuilder;
import mezz.jei.api.gui.ingredient.IRecipeSlotsView;
import mezz.jei.api.helpers.IGuiHelper;
import mezz.jei.api.recipe.IFocusGroup;
import mezz.jei.api.recipe.RecipeIngredientRole;
import mezz.jei.api.recipe.RecipeType;
import mezz.jei.api.recipe.category.AbstractRecipeCategory;
import net.minecraft.ChatFormatting;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.FormattedText;
import net.minecraft.util.FormattedCharSequence;

import java.util.List;

/**
 * JEI 分类「千机重构 · 部件改造」：展示每项 DLC 部件改造的原料消耗、锻锤等级、完整度、前置条件与具体效果。
 */
public final class DlcModificationCategory extends AbstractRecipeCategory<DlcModificationRecipe> {
    public static final RecipeType<DlcModificationRecipe> TYPE = RecipeType.create(
            SdbfDlc3Tetra.MOD_ID, "part_modifications", DlcModificationRecipe.class);

    private static final String PREFIX = "jei.sdbf_dlc3_tetra.mod.";
    private static final int WIDTH = 180;
    private static final int HEIGHT = 154;
    private static final int PAD = 4;
    private static final int CONTENT_W = WIDTH - PAD * 2;
    private static final int DIVIDER = 0xFFC2CECC;
    private static final int TITLE_COLOR = 0x006457;
    private static final int INK = 0x292E31;
    private static final int MUTED = 0x555D62;
    private static final int AMBER = 0x8A4B00;
    private static final int GREEN = 0x1B6E3A;
    private static final int RED = 0xA63A3A;
    private static final int HOVER_BG = 0x55D8EBE4;

    private static final int HEADER_DIV_Y = 24;
    private static final int MAT_SLOT_Y = 28;
    private static final int MAT_DIV_Y = 50;
    private static final int BODY_TOP = 53;
    private static final int BODY_BOTTOM = 142;
    private static final int FOOTER_Y = 144;

    public DlcModificationCategory(IGuiHelper guiHelper) {
        super(TYPE, Component.translatable(PREFIX + "title"),
                guiHelper.createDrawableItemLike(DlcItems.SWAP_TOOL.get()), WIDTH, HEIGHT);
    }

    @Override
    public void setRecipe(IRecipeLayoutBuilder builder, DlcModificationRecipe recipe, IFocusGroup focuses) {
        // 顶部左侧：自定义部件改造输出槽（支持从 JEI 搜索栏按 R/点击跳转）
        builder.addSlot(RecipeIngredientRole.OUTPUT, PAD, 4)
                .setStandardSlotBackground()
                .addIngredient(DlcModificationIngredient.TYPE, recipe.modification());

        // 原料输入槽（最多 3 个，按实际数量显示并附槽位名称提示）
        int x = PAD;
        for (DlcModificationRecipe.MaterialSlot slot : recipe.inputs()) {
            IRecipeSlotBuilder slotBuilder = builder.addSlot(RecipeIngredientRole.INPUT, x, MAT_SLOT_Y)
                    .setStandardSlotBackground()
                    .addItemStacks(slot.stacks());
            Component slotLabel = slot.label();
            slotBuilder.addRichTooltipCallback((view, tooltip) ->
                    tooltip.add(Component.translatable(PREFIX + "slot_role", slotLabel).withStyle(ChatFormatting.GRAY)));
            x += 22;
        }
    }

    @Override
    public void draw(DlcModificationRecipe recipe, IRecipeSlotsView slots, GuiGraphics gui, double mouseX, double mouseY) {
        Font font = Minecraft.getInstance().font;

        // 1. 标题与分组/部位
        drawClipped(gui, font, recipe.title().getString(), 25, 4, WIDTH - 29, TITLE_COLOR);
        drawClipped(gui, font, recipe.groupAndSlot().getString(), 25, 14, WIDTH - 29, MUTED);
        gui.fill(PAD, HEADER_DIV_Y, WIDTH - PAD, HEADER_DIV_Y + 1, DIVIDER);

        // 2. 原料栏右侧：锻锤等级、完整度与工艺标记
        int infoX = Math.max(26, PAD + recipe.inputs().size() * 22 + 4);
        int infoW = WIDTH - PAD - infoX;
        int lineY = 29;
        if (recipe.hammerLevel() > 0 || recipe.integrityDelta() != 0) {
            StringBuilder spec = new StringBuilder();
            if (recipe.hammerLevel() > 0) {
                spec.append(Component.translatable(PREFIX + "hammer", recipe.hammerLevel()).getString());
            }
            if (recipe.integrityDelta() != 0) {
                if (!spec.isEmpty()) spec.append(" · ");
                String delta = (recipe.integrityDelta() > 0 ? "+" : "") + recipe.integrityDelta();
                spec.append(Component.translatable(PREFIX + "integrity", delta).getString());
            }
            int color = recipe.integrityDelta() < 0 && recipe.hammerLevel() == 0 ? RED
                    : (recipe.integrityDelta() > 0 ? GREEN : INK);
            drawClipped(gui, font, spec.toString(), infoX, lineY, infoW, color);
            lineY += 10;
        }
        drawClipped(gui, font, recipe.craftTag().getString(), infoX, lineY, infoW, recipe.craftTagColor());
        gui.fill(PAD, MAT_DIV_Y, WIDTH - PAD, MAT_DIV_Y + 1, DIVIDER);

        // 3. 悬停高亮（前置条件与具体效果区域）
        if (inDetailArea(mouseX, mouseY)) {
            gui.fill(PAD - 1, BODY_TOP - 1, WIDTH - PAD + 1, BODY_BOTTOM, HOVER_BG);
        }

        // 4. 前置条件段（最多占 2 行，超出则在悬停浮窗完整展示）
        int y = BODY_TOP;
        if (recipe.prerequisites().isEmpty()) {
            drawClipped(gui, font, Component.translatable(PREFIX + "prereq_none").getString(), PAD, y, CONTENT_W, MUTED);
            y += 10;
        } else {
            String sep = Component.translatable(PREFIX + "prereq_sep").getString();
            String joined = joinText(recipe.prerequisites(), sep);
            String fullPrereq = Component.translatable(PREFIX + "prereq_inline", joined).getString();
            List<FormattedCharSequence> wrapped = font.split(FormattedText.of(fullPrereq), CONTENT_W);
            int maxPrereqLines = Math.min(2, wrapped.size());
            for (int i = 0; i < maxPrereqLines; i++) {
                gui.drawString(font, wrapped.get(i), PAD, y, AMBER, false);
                y += 9;
            }
            if (wrapped.size() > 2) {
                // 在第 2 行末尾轻提示还有更多前置
                y += 1;
            }
        }

        // 分割线
        y += 2;
        gui.fill(PAD, y, WIDTH - PAD, y + 1, DIVIDER);
        y += 4;

        // 5. 具体效果段：机制主说明 + 本档明细（严格在 BODY_BOTTOM 内截断）
        int maxEffectY = BODY_BOTTOM - 9;
        boolean overflow = false;
        String mechText = recipe.mechanism().getString();
        if (!mechText.isEmpty()) {
            List<FormattedCharSequence> lines = font.split(FormattedText.of(mechText), CONTENT_W);
            for (int i = 0; i < lines.size(); i++) {
                if (y > maxEffectY) {
                    overflow = true;
                    break;
                }
                gui.drawString(font, lines.get(i), PAD, y, INK, false);
                y += 9;
            }
            y += 2;
        }
        for (Component detail : recipe.detailLines()) {
            if (y > maxEffectY) {
                overflow = true;
                break;
            }
            String prefixed = "▪ " + detail.getString();
            List<FormattedCharSequence> lines = font.split(FormattedText.of(prefixed), CONTENT_W);
            for (FormattedCharSequence seq : lines) {
                if (y > maxEffectY) {
                    overflow = true;
                    break;
                }
                gui.drawString(font, seq, PAD, y, GREEN, false);
                y += 9;
            }
        }
        if (overflow) {
            drawClipped(gui, font, Component.translatable(PREFIX + "more_hint").getString(),
                    PAD, BODY_BOTTOM - 9, CONTENT_W, TITLE_COLOR);
        }

        // 6. 页底提示
        String footer = Component.translatable(PREFIX + "hover").getString();
        int fw = font.width(footer);
        gui.drawString(font, footer, (WIDTH - fw) / 2, FOOTER_Y, MUTED, false);
    }

    @Override
    public void getTooltip(ITooltipBuilder tooltip, DlcModificationRecipe recipe, IRecipeSlotsView slots,
                           double mouseX, double mouseY) {
        if (inDetailArea(mouseX, mouseY)) {
            tooltip.addAll(recipe.fullTooltip());
        }
    }

    private static boolean inDetailArea(double mouseX, double mouseY) {
        return mouseX >= PAD && mouseX <= WIDTH - PAD && mouseY >= BODY_TOP - 1 && mouseY <= BODY_BOTTOM;
    }

    private static void drawClipped(GuiGraphics gui, Font font, String text, int x, int y, int maxWidth, int color) {
        if (maxWidth <= 0 || text.isEmpty()) return;
        String shown = font.width(text) <= maxWidth ? text : font.plainSubstrByWidth(text, Math.max(0, maxWidth - 6)) + "…";
        gui.drawString(font, shown, x, y, color, false);
    }

    private static String joinText(List<Component> items, String sep) {
        StringBuilder sb = new StringBuilder();
        for (Component c : items) {
            if (!sb.isEmpty()) sb.append(sep);
            sb.append(c.getString());
        }
        return sb.toString();
    }
}

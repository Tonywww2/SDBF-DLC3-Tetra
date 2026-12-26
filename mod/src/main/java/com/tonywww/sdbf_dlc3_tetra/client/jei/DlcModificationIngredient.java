package com.tonywww.sdbf_dlc3_tetra.client.jei;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import mezz.jei.api.gui.builder.ITooltipBuilder;
import mezz.jei.api.ingredients.IIngredientHelper;
import mezz.jei.api.ingredients.IIngredientRenderer;
import mezz.jei.api.ingredients.IIngredientType;
import mezz.jei.api.ingredients.subtypes.UidContext;
import net.minecraft.ChatFormatting;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.TooltipFlag;
import org.jetbrains.annotations.Nullable;
import se.mickelus.tetra.gui.GuiTextures;

import java.util.ArrayList;
import java.util.List;

/**
 * DLC 部件改造的 JEI 自定义原料类型、辅助器与图标渲染器。
 */
public final class DlcModificationIngredient
        implements IIngredientHelper<DlcModification>, IIngredientRenderer<DlcModification> {
    public static final IIngredientType<DlcModification> TYPE = () -> DlcModification.class;
    public static final DlcModificationIngredient INSTANCE = new DlcModificationIngredient();

    private static final String PREFIX = "jei.sdbf_dlc3_tetra.mod.";
    private static final String[] ROMAN = {"", "I", "II", "III", "IV", "V"};

    private DlcModificationIngredient() {}

    // ------------------------------------------------------------------ IIngredientHelper

    @Override
    public IIngredientType<DlcModification> getIngredientType() {
        return TYPE;
    }

    @Override
    public String getDisplayName(DlcModification ingredient) {
        return ingredient.displayName().getString();
    }

    @Override
    public String getUniqueId(DlcModification ingredient, UidContext context) {
        return ingredient.id();
    }

    @Override
    public ResourceLocation getResourceLocation(DlcModification ingredient) {
        return ingredient.resourceLocation();
    }

    @Override
    public String getDisplayModId(DlcModification ingredient) {
        return SdbfDlc3Tetra.MOD_ID;
    }

    @Override
    public DlcModification copyIngredient(DlcModification ingredient) {
        return ingredient;
    }

    @Override
    public String getErrorInfo(@Nullable DlcModification ingredient) {
        return ingredient == null ? "null" : ingredient.id();
    }

    // ------------------------------------------------------------------ IIngredientRenderer

    @Override
    public void render(GuiGraphics gui, DlcModification mod) {
        int accent = mod.accentColor();
        int border = 0xFF000000 | accent;
        int inner = 0xFF172024;
        // 16x16 暗石底框 + 部位分组描边
        gui.fill(1, 1, 15, 15, inner);
        gui.fill(1, 0, 15, 1, border);
        gui.fill(1, 15, 15, 16, border);
        gui.fill(0, 1, 1, 15, border);
        gui.fill(15, 1, 16, 15, border);

        // 叠绘 Tetra 原生工艺符号作底纹
        float r = ((accent >> 16) & 0xFF) / 255f;
        float g = ((accent >> 8) & 0xFF) / 255f;
        float b = (accent & 0xFF) / 255f;
        gui.setColor(r, g, b, 0.38f);
        gui.blit(GuiTextures.glyphs, 0, 0, mod.glyphX(), mod.glyphY(), 16, 16);
        gui.setColor(1f, 1f, 1f, 1f);

        // 居中首字，方便在 JEI 检索面板里一眼区分改造名称
        Font font = Minecraft.getInstance().font;
        String letter = mod.badgeLetter();
        var pose = gui.pose();
        pose.pushPose();
        float scale = letter.codePointAt(0) > 127 ? 0.85f : 0.95f;
        pose.scale(scale, scale, 1f);
        int tw = font.width(letter);
        float tx = (16f / scale - tw) * 0.5f;
        float ty = (16f / scale - font.lineHeight) * 0.5f + 0.5f;
        gui.drawString(font, letter, Math.round(tx), Math.round(ty), 0xFFF4FAFA, true);
        pose.popPose();

        // 右下角小组色点
        gui.fill(12, 12, 14, 14, border);
    }

    @Override
    public void getTooltip(ITooltipBuilder tooltip, DlcModification mod, TooltipFlag flag) {
        tooltip.addAll(buildTooltip(mod));
    }

    @Override
    @SuppressWarnings("removal")
    public List<Component> getTooltip(DlcModification mod, TooltipFlag flag) {
        return buildTooltip(mod);
    }

    private static List<Component> buildTooltip(DlcModification mod) {
        List<Component> lines = new ArrayList<>();
        lines.add(mod.displayName().copy().withStyle(ChatFormatting.AQUA, ChatFormatting.BOLD));

        MutableComponent meta = Component.translatable(PREFIX + "group." + mod.group()).withStyle(ChatFormatting.GRAY)
                .append(Component.literal(" · ").withStyle(ChatFormatting.DARK_GRAY))
                .append(Component.translatable(PREFIX + "slot." + mod.slotScope()).withStyle(ChatFormatting.GRAY));
        if (mod.maxLevel() > 0) {
            String range = mod.minLevel() == mod.maxLevel()
                    ? roman(mod.maxLevel())
                    : roman(mod.minLevel()) + "–" + roman(mod.maxLevel());
            meta.append(Component.literal(" ｜ ").withStyle(ChatFormatting.DARK_GRAY))
                    .append(Component.literal(range).withStyle(ChatFormatting.YELLOW));
        }
        lines.add(meta);

        if (!mod.system().isEmpty()) {
            String sysKey = PREFIX + "system." + mod.system();
            lines.add(Component.translatable(PREFIX + "label.system").withStyle(ChatFormatting.DARK_AQUA)
                    .append(Component.translatableWithFallback(sysKey, mod.system()).withStyle(ChatFormatting.GRAY)));
        }

        Component desc = mod.description();
        if (!desc.getString().isEmpty()) {
            lines.add(desc.copy().withStyle(ChatFormatting.WHITE));
        }
        lines.add(Component.translatable(PREFIX + "ingredient_hint").withStyle(ChatFormatting.DARK_GRAY));
        return lines;
    }

    static String roman(int level) {
        return level > 0 && level < ROMAN.length ? ROMAN[level] : Integer.toString(level);
    }
}

package com.tonywww.sdbf_dlc3_tetra.client;

import com.tonywww.sdbf_dlc3_tetra.state.EffectNotices;
import net.minecraft.client.AttackIndicatorStatus;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.resources.language.I18n;
import net.minecraft.locale.Language;
import net.minecraft.world.entity.HumanoidArm;
import net.minecraftforge.client.gui.overlay.ForgeGui;

import java.util.List;

/** 快捷栏左侧的小型战斗日志。副手、攻击指示器和窄屏均留出间距。 */
public final class EffectLogHud {
    private static final String TRIGGERED = "hud.sdbf_dlc3_tetra.triggered";
    private static final EffectFeed FEED = new EffectFeed();
    private static final Layout[] CACHE = new Layout[EffectNotices.LIMIT];

    private record Layout(String name, Language language, int available, String text, float scale, int width) {}

    private EffectLogHud() {}

    public static void receive(List<String> names) {
        if (Minecraft.getInstance().player != null) FEED.receive(names);
    }

    static void clear() {
        FEED.clear();
        java.util.Arrays.fill(CACHE, null);
    }

    static void tick() {
        if (!Minecraft.getInstance().isPaused()) FEED.advance();
    }

    // 同一行在淡出期间只改变透明度，语言或 GUI 尺寸变化时才需要重新量字。
    private static Layout layout(int index, Font font, String name, int available) {
        Language language = Language.getInstance();
        Layout old = CACHE[index];
        if (old != null && old.available == available && old.language == language && old.name.equals(name)) return old;
        String text = I18n.get(TRIGGERED, name);
        int textWidth = font.width(text);
        int limit = (int) (available / 0.72f);
        if (textWidth > limit) {
            int remaining = Math.max(0, limit - font.width(I18n.get(TRIGGERED, "…")));
            text = I18n.get(TRIGGERED, font.plainSubstrByWidth(name, remaining) + "…");
            textWidth = font.width(text);
        }
        float scale = Math.min(1, available / (float) Math.max(1, textWidth));
        return CACHE[index] = new Layout(name, language, available, text, scale, (int) Math.ceil(textWidth * scale));
    }

    static void render(ForgeGui gui, GuiGraphics graphics, float partialTick, int width, int height) {
        List<EffectFeed.Line> lines = FEED.lines();
        if (lines.isEmpty()) return;
        Minecraft mc = Minecraft.getInstance();
        if (mc.options.hideGui || mc.player == null || mc.player.isSpectator() || !mc.player.isAlive()) return;
        boolean offhandLeft = mc.player.getMainArm() == HumanoidArm.RIGHT;
        boolean occupied = offhandLeft ? !mc.player.getOffhandItem().isEmpty()
                : mc.options.attackIndicator().get() == AttackIndicatorStatus.HOTBAR;
        int right = width / 2 - 97;
        int bottom = height - 5;
        if (occupied) {
            if (right >= 124) right -= 29;
            else bottom -= 24;
        }
        int available = Math.min(158, right - 14);
        if (available < 32) return;
        Font font = mc.font;
        for (int i = lines.size() - 1; i >= 0; i--, bottom -= 15) {
            EffectFeed.Line line = lines.get(i);
            float opacity = FEED.opacity(line, partialTick);
            int alpha = Math.round(245 * opacity);
            if (alpha < 5) continue; // 原版字体会把接近零的 alpha 当作不透明。
            Layout layout = layout(i, font, line.name(), available);
            float scale = layout.scale;
            int left = right - 10 - layout.width;
            graphics.fill(left, bottom - 14, right, bottom, (Math.round(130 * opacity) << 24) | 0x0C1B22);
            graphics.fill(right - 1, bottom - 14, right, bottom, (alpha << 24) | WorkbenchStyle.DLC);
            var pose = graphics.pose();
            pose.pushPose();
            pose.translate(left + 5, bottom - 7 - font.lineHeight * scale / 2, 0);
            pose.scale(scale, scale, 1);
            graphics.drawString(font, layout.text, 0, 0, (alpha << 24) | 0xE2FAF6, false);
            pose.popPose();
        }
    }
}

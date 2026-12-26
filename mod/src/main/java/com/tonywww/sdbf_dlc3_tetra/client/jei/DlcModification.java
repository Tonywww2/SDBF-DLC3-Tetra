package com.tonywww.sdbf_dlc3_tetra.client.jei;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import net.minecraft.client.resources.language.I18n;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;

import java.util.Locale;
import java.util.Objects;

/**
 * JEI 中可搜索的 DLC 部件改造条目（按改造线归并，例如「焰形刃」「护心镜」「渊海纹样」「超频」）。
 * 身份与相等性仅取决于 {@link #id}，确保数据重载刷新元数据时 JEI 运行时索引稳定。
 */
public final class DlcModification {
    private final String id;
    private final String group;
    private final String slotScope;
    private final int minLevel;
    private final int maxLevel;
    private final int glyphX;
    private final int glyphY;
    private final int accentColor;
    private final String system;
    private final String fallbackName;
    private final ResourceLocation resourceLocation;

    public DlcModification(String id, String group, String slotScope, int minLevel, int maxLevel,
                           int glyphX, int glyphY, int accentColor, String system, String fallbackName) {
        this.id = Objects.requireNonNull(id);
        this.group = Objects.requireNonNull(group);
        this.slotScope = Objects.requireNonNull(slotScope);
        this.minLevel = minLevel;
        this.maxLevel = maxLevel;
        this.glyphX = glyphX;
        this.glyphY = glyphY;
        this.accentColor = accentColor;
        this.system = system == null ? "" : system;
        this.fallbackName = fallbackName == null || fallbackName.isEmpty() ? id : fallbackName;
        this.resourceLocation = SdbfDlc3Tetra.id("mod/" + sanitize(id));
    }

    private static String sanitize(String raw) {
        String lower = raw.toLowerCase(Locale.ROOT);
        StringBuilder sb = new StringBuilder(lower.length());
        for (int i = 0; i < lower.length(); i++) {
            char c = lower.charAt(i);
            if ((c >= 'a' && c <= 'z') || (c >= '0' && c <= '9') || c == '_' || c == '-' || c == '.' || c == '/') {
                sb.append(c);
            } else {
                sb.append('_');
            }
        }
        return sb.toString();
    }

    public String id() { return id; }
    public String group() { return group; }
    public String slotScope() { return slotScope; }
    public int minLevel() { return minLevel; }
    public int maxLevel() { return maxLevel; }
    public int glyphX() { return glyphX; }
    public int glyphY() { return glyphY; }
    public int accentColor() { return accentColor; }
    public String system() { return system; }
    public ResourceLocation resourceLocation() { return resourceLocation; }

    public Component displayName() {
        String key = "tetra.improvement." + id + ".name";
        return I18n.exists(key) ? Component.translatable(key) : Component.literal(fallbackName);
    }

    public Component description() {
        String key = "tetra.improvement." + id + ".description";
        return I18n.exists(key) ? Component.translatable(key) : Component.empty();
    }

    public String badgeLetter() {
        String name = displayName().getString().trim();
        if (name.isEmpty()) return "?";
        int cp = name.codePointAt(0);
        return new String(Character.toChars(cp));
    }

    @Override
    public boolean equals(Object obj) {
        return this == obj || (obj instanceof DlcModification other && id.equals(other.id));
    }

    @Override
    public int hashCode() {
        return id.hashCode();
    }

    @Override
    public String toString() {
        return "DlcModification[" + id + "]";
    }
}

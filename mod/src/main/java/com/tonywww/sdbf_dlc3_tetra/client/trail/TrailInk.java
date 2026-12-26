package com.tonywww.sdbf_dlc3_tetra.client.trail;

import com.tonywww.sdbf_dlc3_tetra.client.trail.BladeLook.Mark;
import com.tonywww.sdbf_dlc3_tetra.client.trail.Patterns.Pattern;

import java.util.HashMap;
import java.util.Map;

/**
 * A single static body tile for both meshes. Coordinates run from tip to tail, inner to outer.
 * Rasterisation is pure CPU work. The original alpha (including the seven special blades' dips)
 * comes from SenDims. The additive core and all of its scrolling detail stay in SenDims.
 */
final class TrailInk {
    static final int W = 512, H = 128;
    private static final int LIGHT = 0xeaffff, DARK = 0x091125;
    private final Patterns data;
    private final boolean preserve;
    private final int primary;
    private final int[] pixels = new int[W * H];
    private final byte[] coverage = new byte[W * H];
    private final int[] accents = {-1, -1};

    TrailInk(Patterns data, String id, int primary, int secondary, int core, boolean dark, boolean prism) {
        this.data = data;
        this.primary = primary;
        preserve = data.preserve.contains(id);
        for (int y = 0; y < H; y++) {
            double v = y / (double) (H - 1);
            int mid = dark ? secondary : mix(secondary, primary, .6);
            int upper = dark ? mix(secondary, primary, .32) : primary;
            int rim = dark ? mix(secondary, primary, .55) : mix(primary, core, .35);
            int color = v < .46 ? mix(secondary, mid, v / .46)
                    : v < .8 ? mix(mid, upper, (v - .46) / .34)
                    : v < .93 ? mix(upper, rim, (v - .8) / .13)
                    : mix(rim, primary, (v - .93) / .07);
            // The animated hue for prismatic blades is still supplied by the vertex colors.
            java.util.Arrays.fill(pixels, y * W, (y + 1) * W, prism ? 0xffffff : color);
        }
    }

    int[] paint(BladeLook look) {
        Map<String, Mark> groups = new HashMap<>();
        Map<String, Integer> totals = new HashMap<>(), done = new HashMap<>();
        for (Mark mark : look.marks()) {
            if (mark.kind().equals("material")) material(mark);
            else if (mark.kind().equals("shared") || !data.patterns.containsKey(mark.key()))
                totals.merge(mark.slot(), 1, Integer::sum);
            else groups.put(mark.kind(), mark);
        }
        for (String kind : new String[]{"edge", "fuller", "core", "charm", "hone", "form"}) {
            Mark m = groups.get(kind);
            if (m != null) draw(m, data.patterns.get(m.key()));
        }
        for (Mark m : look.marks()) {
            if (m.kind().equals("material") || groups.containsKey(m.kind())) continue;
            shared(m, done.merge(m.slot(), 1, Integer::sum) - 1, totals.get(m.slot()));
        }
        return pixels;
    }

    // Alpha compensates for the brighter body vertices only under the local ornament.
    int rgba(int index, int originalAlpha) {
        int rgb = pixels[index];
        double ink = (coverage[index] & 255) / 255.0;
        int alpha = (int) Math.round(originalAlpha * .59 + ink * (255 - originalAlpha * .59));
        return alpha << 24 | (rgb & 255) << 16 | rgb & 0xff00 | rgb >>> 16;
    }

    private void draw(Mark mark, Pattern pattern) {
        int level = mark.level(), color = pattern.colors()[0];
        boolean soften = false;
        if (accents[0] == -1) accents[0] = color;
        else if (color != accents[0] && accents[1] == -1) accents[1] = color;
        else soften = color != accents[0] && color != accents[1];
        int[] palette = pattern.colors();
        if (soften) {
            palette = palette.clone();
            for (int i = 0; i < palette.length; i++) palette[i] = mix(palette[i], primary, .33);
            color = palette[0];
        }
        String code = pattern.shape();
        switch (mark.kind()) {
            case "edge" -> edge(pattern.count(), code, palette, level);
            case "fuller" -> {
                double mid = preserve ? .741 : .582;
                int n = pattern.count();
                double width = .448 / n;
                glow(.415, mid, .245, .14, color, .28);
                for (int i = 0; i < n; i++)
                    glyph(code, .193 + width * (i + .5), mid, width, preserve ? .09 : .18,
                            palette, 1.65 + level * .65);
                for (int i = 0; i < level; i++) glow(.172 + i * .009, mid, .005, .043, LIGHT, 1);
            }
            case "core" -> {
                glow(.80, .47, .14, .46, color, .6);
                glow(.80, .47, .092, .34, DARK, .73);
                glyph(code, .80, .48, .117 + level * .012, .48 + level * .064, palette, 2 + level * .63);
            }
            case "charm" -> {
                glow(.683, .628, .049, .292, DARK, 1);
                glyph("0549954105", .683, .628, .072, .465, palette, 2.1);
                glyph(code, .683, .628, .043, .28, palette, 1.3 + .28 * level);
            }
            case "hone" -> {
                for (int i = 0; i < level; i++) {
                    double t = .395 + (i - (level - 1) * .5) * .061;
                    glow(t, .86, .03, .104, DARK, .95);
                    glyph(code, t, .86, .04, .136, palette, 2.3);
                }
            }
            case "form" -> {
                switch (mark.key().substring(mark.key().lastIndexOf('/') + 1)) {
                    case "break" -> {
                        line(.05, .85, .15, .85, 12, color, .94);
                        line(.117, .795, .125, .91, 4, DARK, .95);
                    }
                    case "chain" -> {
                        glow(.218, .89, .057, .074, color, 1);
                        glow(.60, .89, .057, .074, color, 1);
                    }
                    case "spread" -> {
                        for (int j = 0; j < 3; j++)
                            line(.185, .895, .28, .80 + .058 * j, 2.5, color, 1);
                    }
                    case "strike" -> glow(.466, .921, .218, .041, color, 1);
                }
            }
        }
    }

    private void edge(int count, String heights, int[] colors, int level) {
        double step = .554 / count;
        glow(.442, .222, .36, .29, colors[0], .39);
        for (int x = (int) (.169 * W); x < .723 * W; x++) {
            double position = Math.max(0, (x / (double) W - .169) / step);
            int tooth = (int) position;
            double f = (position - tooth) * (heights.length() - 1);
            int a = Math.min((int) f, heights.length() - 2);
            double ridge = (heights.charAt(a) - '0' + (heights.charAt(a + 1) - heights.charAt(a)) * (f - a)) / 9;
            double base = .082, top = base + .038 + (.17 + .043 * level) * ridge;
            int color = colors[tooth % colors.length];
            for (int y = (int) (base * H); y < top * H + 2; y++) {
                double d = top * H - y, t = (y / (double) H - base) / (top - base);
                int c = d < 1.85 ? mix(color, LIGHT, .65) : t < .25 ? color : t < .68 ? mix(color, DARK, .52) : color;
                plot(x, y, c, .97 * Math.min(1, (d + 2) * .45));
            }
        }
    }

    private void material(Mark m) {
        var material = data.materials.get(m.slot() + "/" + m.key());
        int serial = material == null ? m.key().hashCode() : material.serial();
        int color = material == null ? mix(primary, serial & 0xffffff, .46) : mix(material.rgb(), LIGHT, .18);
        double x, v, width;
        switch (m.slot()) {
            case "blade", "brittle_blade" -> {
                x = .463; v = .062; width = .21;
                line(.075, .072, .885, .072, 8, color, .91);
                for (int i = 0; i < 6; i++) {
                    double t = .22 + i * .076;
                    line(t, .037, t + (m.slot().equals("blade") ? .019 : -.014), .105, 2, DARK, .9);
                }
            }
            case "handle" -> {
                x = .132; v = .73; width = .062;
                for (int i = 0; i < 4; i++) line(.084 + i * .019, .606, .098 + i * .019, .74, 3, color, .98);
            }
            case "tsuba" -> {
                x = .11; v = .55; width = .071;
                glow(x, .385, .081, .214, color, .95);
                glow(x, .385, .046, .14, DARK, .82);
            }
            case "socket" -> {
                x = .11; v = .383; width = .045;
                glow(x, v, .028, .159, color, 1);
                glyph("0549954105", x, v, .049, .28, new int[]{color}, 3);
            }
            case "wrap" -> {
                x = .11; v = .143; width = .066;
                for (int i = 0; i < 4; i++) glyph("1872.1288", .08 + i * .021, .138, .022, .14, new int[]{color}, 2);
            }
            case "scabbard" -> {
                x = .851; v = .165; width = .119;
                glow(.818, .41, .17, .52, color, .71);
            }
            default -> { return; }
        }
        // Four base-4 cuts distinguish even two materials with identical tints.
        for (int i = 0; i < 4; i++) {
            double t = x + width * (i - 1.5) * .24, h = .013 + .012 * ((serial >>> (2 * i)) & 3);
            line(t, v - h, t, v + h, 2.25, LIGHT, .98);
        }
        for (int i = 0; i < m.level() - 2; i++)
            line(x - width / 2, v + .045 * (i + 1), x + width / 2, v + .045 * (i + 1), 2.6, mix(color, LIGHT, .76), 1);
        String stamp = data.stamps.get(m.stamp());
        if (stamp != null) glyph(stamp, x - width * .58, v + .051, .026, .132, new int[]{LIGHT}, 1.6);
    }

    private void shared(Mark mark, int index, int count) {
        double center, v, width;
        switch (mark.slot()) {
            case "handle" -> { center = .142; v = .846; width = .084; }
            case "tsuba" -> { center = .054; v = .68; width = .056; }
            case "scabbard" -> { center = .793; v = .859; width = .14; }
            default -> { center = .274; v = preserve ? .39 : .73; width = .118; }
        }
        double span = width / count;
        double x = center - width / 2 + span * (index + .5);
        Pattern pattern = data.patterns.get(mark.key());
        if (pattern == null) {
            int hash = mark.key().hashCode();
            pattern = new Pattern(new int[]{mix(primary, hash & 0xffffff, .6)}, 1, (hash & 1) == 1 ? "1288" : "1881");
        }
        glow(x, v, span * .5, .073, DARK, .68);
        double size = span / mark.level();
        for (int i = 0; i < mark.level(); i++)
            glyph(pattern.shape(), x + size * (i + .5) - span * .5, v, Math.min(.029, size * .82), .102, pattern.colors(), 1.55);
    }

    private void glyph(String code, double x, double v, double width, double height, int[] colors, double stroke) {
        boolean start = true;
        int pen = 0;
        double a = 0, b = 0;
        for (int i = 0; i < code.length();) {
            char digit = code.charAt(i++);
            if (digit == '.') { start = true; pen++; continue; }
            double u = x + (4.5 - (digit - '0')) / 9 * width;
            double y = v + (code.charAt(i++) - '0' - 4.5) / 9 * height;
            if (!start) {
                int color = colors[pen % colors.length];
                line(a, b, u, y, stroke + 2.3, DARK, .69);
                line(a, b, u, y, stroke, color, 1);
                if (stroke > 2.5) line(a, b, u, y, stroke * .38, LIGHT, .65);
            }
            a = u; b = y; start = false;
        }
    }

    private void glow(double u, double v, double w, double h, int color, double amount) {
        for (int y = Math.max(0, (int) ((v - h) * H)); y <= (v + h) * H && y < H; y++) {
            double dy = (y / (double) H - v) / h;
            for (int x = Math.max(0, (int) ((u - w) * W)); x <= (u + w) * W && x < W; x++) {
                double dx = (x / (double) W - u) / w;
                plot(x, y, color, (1 - dx * dx - dy * dy) * amount);
            }
        }
    }

    private void line(double a, double b, double u, double v, double stroke, int color, double amount) {
        a *= W; u *= W; b *= H; v *= H;
        double dx = u - a, dy = v - b, d = Math.max(.001, dx * dx + dy * dy);
        double r = stroke / 2 + .5;
        int x0 = Math.max(0, (int) (Math.min(a, u) - r)), x1 = Math.min(W - 1, (int) (Math.max(a, u) + r));
        int y0 = Math.max(0, (int) (Math.min(b, v) - r)), y1 = Math.min(H - 1, (int) (Math.max(b, v) + r));
        for (int y = y0; y <= y1; y++) for (int x = x0; x <= x1; x++) {
            double t = Math.max(0, Math.min(1, ((x - a) * dx + (y - b) * dy) / d));
            double i = x - a - t * dx, j = y - b - t * dy;
            plot(x, y, color, Math.min(1, r - Math.sqrt(i * i + j * j)) * amount);
        }
    }

    private void plot(int x, int y, int rgb, double amount) {
        if (amount <= 0 || y >= H * .96) return;
        int i = y * W + x;
        pixels[i] = mix(pixels[i], rgb, amount);
        coverage[i] = (byte) Math.max(coverage[i] & 255, (int) (amount * 255));
    }

    static int mix(int a, int b, double t) {
        int r = (int) ((a >> 16 & 255) * (1 - t) + (b >> 16 & 255) * t);
        int g = (int) ((a >> 8 & 255) * (1 - t) + (b >> 8 & 255) * t);
        int blue = (int) ((a & 255) * (1 - t) + (b & 255) * t);
        return r << 16 | g << 8 | blue;
    }
}

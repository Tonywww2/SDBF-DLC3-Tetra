package com.tonywww.sdbf_dlc3_tetra.client.trail;

import com.mojang.blaze3d.platform.NativeImage;
import com.mojang.blaze3d.platform.TextureUtil;
import com.mojang.blaze3d.vertex.DefaultVertexFormat;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.blaze3d.vertex.VertexFormat;
import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.mixin.client.BladeTextureAccess;
import com.tonywww.slashblade_sendims.client.bladevfx.BladeVfxStyle;
import com.tonywww.slashblade_sendims.client.bladevfx.BladeVfxStyle.Palette;
import com.tonywww.slashblade_sendims.client.bladevfx.VfxShaders;
import net.minecraft.Util;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderStateShard;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.texture.AbstractTexture;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.packs.resources.ResourceManager;
import net.minecraftforge.client.model.pipeline.VertexConsumerWrapper;

import java.io.IOException;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.concurrent.CompletableFuture;

import static com.tonywww.sdbf_dlc3_tetra.client.trail.TrailInk.H;
import static com.tonywww.sdbf_dlc3_tetra.client.trail.TrailInk.W;

/** Fixed size GPU atlas. An entry is never overwritten while a batch using it can still be queued. */
final class TrailAtlas extends AbstractTexture {
    private static final int COLS = 4, ROWS = 8, MIPS = 3;
    private static final ResourceLocation ID = SdbfDlc3Tetra.id("dynamic/forged_blades");
    private static final ResourceLocation PATTERNS = SdbfDlc3Tetra.id("blade_trails/patterns.json");
    private static final LinkedHashMap<BladeLook, Cell> READY = new LinkedHashMap<>(32, .75f, true);
    private static final Map<BladeLook, CompletableFuture<int[]>> JOBS = new HashMap<>();
    private static TrailAtlas atlas;
    private static Patterns patterns;
    private static boolean failed;

    private static final class Cell {
        final int index;
        long lastUsed;
        Cell(int index) { this.index = index; }
    }

    @Override public void load(ResourceManager manager) {
        READY.clear();
        TextureUtil.prepareImage(getId(), MIPS, W * COLS, H * ROWS);
    }

    static void clear() {
        READY.clear();
        JOBS.clear();
        patterns = null;
        failed = false;
    }

    /** Start the local player's tile while the blade is still at rest. No GL work here. */
    static void prewarm(BladeLook look) {
        if (failed || look.marks().isEmpty() || READY.containsKey(look) || JOBS.containsKey(look)) return;
        try {
            schedule(Minecraft.getInstance(), look, Palette.of(look.blade()));
        } catch (IOException | RuntimeException | LinkageError error) {
            disable(error);
        }
    }

    private static void disable(Throwable error) {
        failed = true;
        SdbfDlc3Tetra.LOGGER.warn("Trail decoration disabled until resource reload. Using SenDims trails.", error);
    }

    static MultiBufferSource wrap(MultiBufferSource source, BladeLook look, float scroll, boolean crescent) {
        if (look == null || look.marks().isEmpty() || failed) return source;
        var mc = Minecraft.getInstance();
        if (mc.level == null || VfxShaders.shadowPass()) return source;
        try {
            Palette pal = Palette.of(look.blade());
            long tick = mc.level.getGameTime();
            Cell cell = READY.get(look);
            if (cell == null) cell = resolve(mc, look, pal, tick);
            if (cell == null) return source;
            cell.lastUsed = tick;
            return new Buffers(source, pal, cell.index, scroll, crescent);
        } catch (IOException | RuntimeException | LinkageError error) {
            disable(error);
            return source;
        }
    }

    private static void schedule(Minecraft mc, BladeLook look, Palette pal) throws IOException {
        if (JOBS.size() >= 8) {
            // Completed but no longer used (a quick weapon swap) must not fill the work queue.
            JOBS.entrySet().removeIf(e -> e.getValue().isDone());
            if (JOBS.size() >= 8) return;
        }
        if (patterns == null) {
            patterns = Patterns.read(mc.getResourceManager().open(PATTERNS));
            patterns.useTetraTints();
        }
        Patterns table = patterns;
        JOBS.put(look, CompletableFuture.supplyAsync(() -> bake(table, look, pal), Util.backgroundExecutor()));
    }

    private static Cell resolve(Minecraft mc, BladeLook look, Palette pal, long tick) throws IOException {
        var job = JOBS.get(look);
        if (job == null) {
            schedule(mc, look, pal);
            return null;
        }
        if (!job.isDone()) return null;
        Cell cell;
        if (READY.size() < COLS * ROWS) {
            cell = new Cell(READY.size());
        } else {
            var oldest = READY.entrySet().iterator().next();
            cell = oldest.getValue();
            if (Math.abs(tick - cell.lastUsed) <= 1) return null;
            READY.remove(oldest.getKey());
        }
        JOBS.remove(look);
        if (atlas == null) {
            var texture = new TrailAtlas();
            mc.getTextureManager().register(ID, texture);
            atlas = texture;
        }
        atlas.upload(cell.index, job.join());
        READY.put(look, cell);
        return cell;
    }

    private static int[] bake(Patterns table, BladeLook look, Palette pal) {
        var ink = new TrailInk(table, pal.bladeId(), pal.primary(), pal.secondary(), pal.core(),
                pal.style().darkBody, pal.style() == BladeVfxStyle.PRISM);
        int[] pixels = ink.paint(look);
        try (NativeImage base = BladeTextureAccess.dlc3$mask(pal.style().texture, false, pal.var().seed())) {
            for (int y = 0; y < H; y++) {
                int row = y * base.getHeight() / H;
                for (int x = 0; x < W; x++) {
                    int alpha = base.getPixelRGBA(x * base.getWidth() / W, row) >>> 24;
                    int i = y * W + x;
                    pixels[i] = ink.rgba(i, alpha);
                }
            }
        }
        return pixels;
    }

    // Box-filter each tile separately so a distant blade cannot bleed into its neighbour.
    private void upload(int index, int[] pixels) {
        bind();
        for (int level = 0; level <= MIPS; level++) {
            int w = W >> level, h = H >> level;
            if (level > 0) shrink(pixels, w, h);
            try (var image = new NativeImage(w, h, false)) {
                for (int y = 0; y < h; y++)
                    for (int x = 0; x < w; x++) image.setPixelRGBA(x, y, pixels[y * w + x]);
                image.upload(level, index % COLS * w, index / COLS * h, 0, 0, w, h, true, false, true, false);
            }
        }
    }

    static void shrink(int[] pixels, int w, int h) {
        int stride = w * 2;
        for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) {
            int i = y * 2 * stride + x * 2;
            int a = pixels[i], b = pixels[i + 1], c = pixels[i + stride], d = pixels[i + stride + 1];
            int lo = ((a & 0xff00ff) + (b & 0xff00ff) + (c & 0xff00ff) + (d & 0xff00ff)) >>> 2;
            int hi = ((a >>> 8 & 0xff00ff) + (b >>> 8 & 0xff00ff) + (c >>> 8 & 0xff00ff) + (d >>> 8 & 0xff00ff)) >>> 2;
            pixels[y * w + x] = lo & 0xff00ff | (hi & 0xff00ff) << 8;
        }
    }

    private static final class Layers extends RenderStateShard {
        static final RenderType EMISSIVE = create(false), LIT = create(true);
        private Layers() { super("dlc3_trails", () -> {}, () -> {}); }

        private static RenderType create(boolean lit) {
            var state = RenderType.CompositeState.builder()
                    .setShaderState(lit ? RENDERTYPE_ENTITY_TRANSLUCENT_SHADER : RENDERTYPE_ENTITY_TRANSLUCENT_EMISSIVE_SHADER)
                    .setTextureState(new TextureStateShard(ID, true, true))
                    .setTransparencyState(TRANSLUCENT_TRANSPARENCY)
                    .setCullState(NO_CULL).setLightmapState(LIGHTMAP).setOverlayState(OVERLAY)
                    .setWriteMaskState(COLOR_WRITE).createCompositeState(false);
            return RenderType.create(lit ? "dlc3_trail_lit" : "dlc3_trail", DefaultVertexFormat.NEW_ENTITY,
                    VertexFormat.Mode.QUADS, 16384, true, true, state);
        }
    }

    /** The host requests body first, then core. Only replace the first consumer. */
    private static final class Buffers implements MultiBufferSource {
        private final MultiBufferSource parent;
        private final Palette pal;
        private final int index;
        private final float scroll, span;
        private boolean body = true;

        Buffers(MultiBufferSource parent, Palette pal, int index, float scroll, boolean crescent) {
            this.parent = parent;
            this.pal = pal;
            this.index = index;
            this.scroll = scroll;
            this.span = pal.var().uScale() * (crescent ? 1 : .9f);
        }

        @Override public VertexConsumer getBuffer(RenderType type) {
            if (!body) return parent.getBuffer(type);
            body = false;
            var layer = pal.style().darkBody && VfxShaders.packInUse() ? Layers.LIT : Layers.EMISSIVE;
            return new Body(parent.getBuffer(layer), index, scroll, span, pal.style() == BladeVfxStyle.PRISM);
        }
    }

    private static final class Body extends VertexConsumerWrapper {
        private static final float PAD = 1 << (MIPS - 1);
        private static final float DU = (W - 2 * PAD) / (W * COLS), DV = (H - 2 * PAD) / (H * ROWS);
        private final float u0, v0, scroll, inverse;
        private final boolean prism;

        Body(VertexConsumer parent, int cell, float scroll, float span, boolean prism) {
            super(parent);
            this.u0 = (cell % COLS + PAD / W) / COLS;
            this.v0 = (cell / COLS + PAD / H) / ROWS;
            this.scroll = scroll;
            inverse = 1 / span;
            this.prism = prism;
        }

        @Override public void vertex(float x, float y, float z, float r, float g, float b, float a, float u, float v,
                                     int overlay, int light, float nx, float ny, float nz) {
            float t = Math.min(1, Math.max(0, (u - scroll) * inverse));
            // Counter a little of the native tail falloff so the sheath mark survives. Ends still fade to zero.
            float tail = 1 + Math.max(0, t - .52f) * 1.85f;
            parent.vertex(x, y, z, prism ? r : 1, prism ? g : 1, prism ? b : 1, Math.min(1, a * 1.69f * tail),
                    u0 + DU * t, v0 + DV * v, overlay, light, nx, ny, nz);
        }
    }
}

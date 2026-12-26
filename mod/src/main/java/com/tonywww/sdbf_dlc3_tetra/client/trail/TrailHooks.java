package com.tonywww.sdbf_dlc3_tetra.client.trail;

import com.mojang.blaze3d.systems.RenderSystem;
import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.slashblade_sendims.bladevfx.BladeVfxTable;
import com.tonywww.slashblade_sendims.config.SenDimsConfig;
import mods.flammpfeil.slashblade.entity.EntitySlashEffect;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.ClientPlayerNetworkEvent;
import net.minecraftforge.client.event.RegisterClientReloadListenersEvent;
import net.minecraftforge.event.entity.EntityJoinLevelEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import se.mickelus.tetra.items.modular.IModularItem;

import java.util.List;
import java.util.Map;
import java.util.WeakHashMap;

/** Mirrors the pending sample in BladeTrailClient. All state is confined to the client thread. */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID, value = Dist.CLIENT)
public final class TrailHooks {
    public interface View {
        BladeLook dlc3$look();
        int dlc3$id();
    }

    private static final BladeLook UNSTYLED = new BladeLook(null, List.of());
    private static final Map<ItemStack, Cached> STACKS = new WeakHashMap<>();
    private static final Map<EntitySlashEffect, BladeLook> SLASHES = new WeakHashMap<>();
    private static ItemStack pending;
    private static boolean warned;

    private static final class Cached {
        long tick = Long.MIN_VALUE;
        CompoundTag tags;
        BladeLook look;
    }

    public static void capture(ItemStack stack) {
        pending = stack;
    }

    public static BladeLook consume(BladeVfxTable.Entry entry) {
        ItemStack stack = pending;
        pending = null;
        return stack != null ? read(entry, stack) : null;
    }

    private static BladeLook read(BladeVfxTable.Entry entry, ItemStack stack) {
        if (entry == null || !(stack.getItem() instanceof IModularItem item)) return null;
        var level = Minecraft.getInstance().level;
        if (level == null) return null;
        long now = level.getGameTime();
        Cached cached = STACKS.computeIfAbsent(stack, ignored -> new Cached());
        boolean sameBlade = cached.look != null && cached.look.blade() == entry;
        if (sameBlade && cached.tick == now) return cached.look;
        cached.tick = now;
        CompoundTag tag = stack.getTag();
        if (sameBlade && matches(cached.tags, tag)) return cached.look;
        cached.tags = snapshot(tag);
        try {
            cached.look = BladeLook.read(entry, stack, item);
            var player = Minecraft.getInstance().player;
            if (player != null && player.getMainHandItem() == stack) TrailAtlas.prewarm(cached.look);
        } catch (RuntimeException error) {
            if (!warned) SdbfDlc3Tetra.LOGGER.warn("Cannot read blade improvements, keeping the original trail", error);
            warned = true;
            cached.look = new BladeLook(entry, List.of());
        }
        return cached.look;
    }

    // Tetra uses slot, slot_material and slot:improvement tags. Do not fingerprint the
    // SlashBlade state, durability or progression, which change during a single swing.
    private static boolean relevant(String key) {
        return key.startsWith("slashblade/") && !key.endsWith("/settle_progress");
    }

    static boolean matches(CompoundTag saved, CompoundTag tag) {
        int n = 0;
        if (tag != null) for (String key : tag.getAllKeys()) {
            if (!relevant(key)) continue;
            if (!tag.get(key).equals(saved.get(key))) return false;
            n++;
        }
        return n == saved.size();
    }

    static CompoundTag snapshot(CompoundTag tag) {
        CompoundTag saved = new CompoundTag();
        if (tag != null) for (String key : tag.getAllKeys()) {
            if (relevant(key)) saved.put(key, tag.get(key).copy());
        }
        return saved;
    }

    @SubscribeEvent
    public static void onJoin(EntityJoinLevelEvent event) {
        if (event.getLevel().isClientSide && event.getEntity() instanceof EntitySlashEffect effect
                && RenderSystem.isOnRenderThread()) remember(effect);
    }

    /** Network spawn can precede the shooter's entity data. Retry at the first valid render. */
    private static BladeLook remember(EntitySlashEffect effect) {
        BladeLook existing = SLASHES.get(effect);
        if (existing != null) return existing;
        int marker = effect.getColor() >>> 24;
        if ((marker != 0 && marker != 255) || !BladeVfxTable.enabled() || !SenDimsConfig.BLADE_VFX_SLASHES.get()
                || !(effect.getShooter() instanceof LivingEntity shooter)) return null;
        var stack = shooter.getMainHandItem();
        if (stack.isEmpty()) return null;
        if (!(stack.getItem() instanceof IModularItem)) {
            // Never borrow a newly equipped Tetra blade for a previously ordinary projectile.
            SLASHES.put(effect, UNSTYLED);
            return null;
        }
        var entry = BladeVfxTable.lookup(stack);
        if (entry == null) return null;
        BladeLook look = read(entry, stack);
        if (look != null) SLASHES.put(effect, look);
        return look;
    }

    public static BladeVfxTable.Entry original(EntitySlashEffect effect, Entity shooter) {
        BladeLook saved = SLASHES.get(effect);
        return saved != null && saved != UNSTYLED ? saved.blade() : BladeVfxTable.lookup(shooter);
    }

    public static MultiBufferSource crescent(MultiBufferSource source, EntitySlashEffect effect) {
        var look = remember(effect);
        var level = Minecraft.getInstance().level;
        float scroll = level == null ? 0 : (level.getGameTime() % 64) / 64f;
        return TrailAtlas.wrap(source, look, scroll, true);
    }

    public static MultiBufferSource attached(MultiBufferSource source, View view) {
        return TrailAtlas.wrap(source, view.dlc3$look(), (view.dlc3$id() & 15) / 16f, false);
    }

    @SubscribeEvent
    public static void onLeave(ClientPlayerNetworkEvent.LoggingOut event) {
        pending = null;
        STACKS.clear();
        SLASHES.clear();
        TrailAtlas.clear();
    }

    @Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID, value = Dist.CLIENT, bus = Mod.EventBusSubscriber.Bus.MOD)
    public static final class Reload {
        @SubscribeEvent
        public static void register(RegisterClientReloadListenersEvent event) {
            event.registerReloadListener((net.minecraft.server.packs.resources.ResourceManagerReloadListener) manager -> {
                STACKS.clear();
                TrailAtlas.clear();
            });
        }
    }

    private TrailHooks() {}
}

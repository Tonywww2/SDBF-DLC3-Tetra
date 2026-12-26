package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import com.tonywww.sdbf_dlc3_tetra.client.trail.BladeLook;
import com.tonywww.sdbf_dlc3_tetra.client.trail.TrailHooks;
import com.tonywww.slashblade_sendims.bladevfx.BladeVfxTable;
import org.spongepowered.asm.mixin.Final;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

import java.util.Objects;

@Mixin(targets = "com.tonywww.slashblade_sendims.client.bladevfx.BladeTrailClient$Trail", remap = false)
abstract class BladeSampleMixin implements TrailHooks.View {
    @Shadow @Final int entityId;
    @Shadow BladeVfxTable.Entry entry;
    @Unique private BladeLook dlc3$appearance;

    @Override public BladeLook dlc3$look() { return dlc3$appearance; }
    @Override public int dlc3$id() { return entityId; }

    @Inject(method = "push", at = @At("HEAD"))
    private void dlc3$bind(BladeVfxTable.Entry blade, double now, boolean attack, boolean sheathed,
                           double bx, double by, double bz, double tx, double ty, double tz,
                           double ox, double oy, double oz, CallbackInfo ci) {
        BladeLook next = TrailHooks.consume(blade);
        // Reuse the host's switch-blade reset even for two builds with the same translation key.
        if (!Objects.equals(next, dlc3$appearance)) entry = null;
        dlc3$appearance = next;
    }
}

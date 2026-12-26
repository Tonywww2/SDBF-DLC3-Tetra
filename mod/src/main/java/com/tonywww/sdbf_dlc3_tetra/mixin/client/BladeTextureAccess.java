package com.tonywww.sdbf_dlc3_tetra.mixin.client;

import com.mojang.blaze3d.platform.NativeImage;
import com.tonywww.slashblade_sendims.client.bladevfx.BladeVfxStyle;
import com.tonywww.slashblade_sendims.client.bladevfx.BladeVfxTextures;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Invoker;

@Mixin(value = BladeVfxTextures.class, remap = false)
public interface BladeTextureAccess {
    @Invoker("trail")
    static NativeImage dlc3$mask(BladeVfxStyle.Texture kind, boolean core, int bladeSeed) {
        throw new AssertionError();
    }
}

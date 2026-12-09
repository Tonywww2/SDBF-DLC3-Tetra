package com.tonywww.sdbf_dlc3_tetra.mixin;

import com.tonywww.sdbf_dlc3_tetra.engine.ProfileCache;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.monster.piglin.PiglinAi;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** 猪鼻纹样 2 件：猪灵把装着它的玩家视作穿着金甲（2026-12-03 作者定用 Mixin）。 */
@Mixin(PiglinAi.class)
public abstract class PiglinAiMixin {
    @Inject(method = "isWearingGold", at = @At("HEAD"), cancellable = true)
    private static void sdbf_dlc3_tetra$snoutTrim(LivingEntity entity, CallbackInfoReturnable<Boolean> cir) {
        if (entity instanceof ServerPlayer player && ProfileCache.peek(player).hasKind("piglin_neutral")) {
            cir.setReturnValue(true);
        }
    }
}

package com.tonywww.sdbf_dlc3_tetra.mixin;

import com.tonywww.sdbf_dlc3_tetra.tetra.WorkbenchRules;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import se.mickelus.tetra.module.ModuleRegistry;
import se.mickelus.tetra.module.data.ModuleData;

/** 客户端与服务端在加载模块时统一完整度，保留主包动态生成的材料和其他属性。 */
@Mixin(value = ModuleRegistry.class, remap = false)
public abstract class ModuleRegistryMixin {
    @Inject(method = "expandMaterialVariants", at = @At("RETURN"))
    private void sdbf_dlc3_tetra$integrity(ModuleData data, CallbackInfo ci) {
        WorkbenchRules.applyIntegrity(data);
    }
}

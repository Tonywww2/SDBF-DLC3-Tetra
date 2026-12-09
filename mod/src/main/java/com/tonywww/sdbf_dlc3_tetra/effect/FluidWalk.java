package com.tonywww.sdbf_dlc3_tetra.effect;

import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemStack;
import se.mickelus.tetra.effect.ItemEffect;
import se.mickelus.tetra.items.modular.IModularItem;
import top.theillusivec4.curios.api.CuriosApi;

/**
 * 阻力靴的水上、熔岩行走（见 mixin.LivingEntityMixin）。客户端和服务端都要判断（玩家的移动在客户端算），
 * 所以直接读饰品位上的 Tetra 效果，不走服务端的配装缓存：dlc3_water_walk、dlc3_lava_walk。
 */
public final class FluidWalk {
    public static final int WATER_BIT = 1;
    public static final int LAVA_BIT = 2;
    public static final ItemEffect WATER = ItemEffect.get("dlc3_water_walk");
    public static final ItemEffect LAVA = ItemEffect.get("dlc3_lava_walk");

    private FluidWalk() {
    }

    public static int mask(LivingEntity entity) {
        int[] mask = {0};
        CuriosApi.getCuriosInventory(entity).ifPresent(inv -> inv.getStacksHandler("feet").ifPresent(handler -> {
            for (int i = 0; i < handler.getSlots(); i++) {
                ItemStack stack = handler.getStacks().getStackInSlot(i);
                if (stack.isEmpty() || !(stack.getItem() instanceof IModularItem item)) continue;
                if (item.getEffectLevel(stack, WATER) > 0) mask[0] |= WATER_BIT;
                if (item.getEffectLevel(stack, LAVA) > 0) mask[0] |= LAVA_BIT;
            }
        }));
        return mask[0];
    }
}

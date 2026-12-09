package com.tonywww.sdbf_dlc3_tetra.client;

import com.mojang.blaze3d.platform.InputConstants;
import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.network.Dlc3Network;
import net.minecraft.client.KeyMapping;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.RegisterKeyMappingsEvent;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import org.lwjgl.glfw.GLFW;

/** 主动技能键：默认 I（实例里未占用），可在控制设置里改。 */
public final class ClientEvents {
    public static final KeyMapping ACTIVE_SKILL = new KeyMapping("key.sdbf_dlc3_tetra.active_skill",
            InputConstants.Type.KEYSYM, GLFW.GLFW_KEY_I, "key.categories.sdbf_dlc3_tetra");

    @Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID, value = Dist.CLIENT, bus = Mod.EventBusSubscriber.Bus.MOD)
    public static final class ModBus {
        @SubscribeEvent
        public static void onRegisterKeys(RegisterKeyMappingsEvent event) {
            event.register(ACTIVE_SKILL);
        }
    }

    @Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID, value = Dist.CLIENT)
    public static final class ForgeBus {
        @SubscribeEvent
        public static void onClientTick(TickEvent.ClientTickEvent event) {
            if (event.phase != TickEvent.Phase.END) return;
            while (ACTIVE_SKILL.consumeClick()) {
                Dlc3Network.CHANNEL.sendToServer(new Dlc3Network.ActivateSkills());
            }
        }
    }

    private ClientEvents() {
    }
}

package com.tonywww.sdbf_dlc3_tetra.client;

import com.mojang.blaze3d.platform.InputConstants;
import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.network.Dlc3Network;
import net.minecraft.client.KeyMapping;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.ClientPlayerNetworkEvent;
import net.minecraftforge.client.event.RegisterGuiOverlaysEvent;
import net.minecraftforge.client.event.RegisterKeyMappingsEvent;
import net.minecraftforge.client.gui.overlay.VanillaGuiOverlay;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.level.LevelEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.event.lifecycle.FMLClientSetupEvent;
import org.lwjgl.glfw.GLFW;

/** 主动技能默认 J，避开主包的指南手册。 */
public final class ClientEvents {
    public static final KeyMapping ACTIVE_SKILL = new KeyMapping("key.sdbf_dlc3_tetra.active_skill",
            InputConstants.Type.KEYSYM, GLFW.GLFW_KEY_J, "key.categories.sdbf_dlc3_tetra");

    @Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID, value = Dist.CLIENT, bus = Mod.EventBusSubscriber.Bus.MOD)
    public static final class ModBus {
        @SubscribeEvent
        public static void onClientSetup(FMLClientSetupEvent event) {
            event.enqueueWork(MaterialIndex::watchSchematics);
        }

        @SubscribeEvent
        public static void onOverlays(RegisterGuiOverlaysEvent event) {
            event.registerAbove(VanillaGuiOverlay.HOTBAR.id(), "effect_log", EffectLogHud::render);
        }

        @SubscribeEvent
        public static void onRegisterKeys(RegisterKeyMappingsEvent event) {
            event.register(ACTIVE_SKILL);
        }
    }

    @Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID, value = Dist.CLIENT)
    public static final class ForgeBus {
        @SubscribeEvent
        public static void onLogout(ClientPlayerNetworkEvent.LoggingOut event) {
            ClientTraits.clear();
            EffectLogHud.clear();
        }

        @SubscribeEvent
        public static void onUnload(LevelEvent.Unload event) {
            if (event.getLevel().isClientSide()) EffectLogHud.clear();
        }

        @SubscribeEvent
        public static void onRespawn(ClientPlayerNetworkEvent.Clone event) {
            EffectLogHud.clear();
        }

        @SubscribeEvent
        public static void onClientTick(TickEvent.ClientTickEvent event) {
            if (event.phase != TickEvent.Phase.END) return;
            EffectLogHud.tick();
            while (ACTIVE_SKILL.consumeClick()) {
                Dlc3Network.CHANNEL.sendToServer(new Dlc3Network.ActivateSkills());
            }
        }
    }

    private ClientEvents() {
    }
}

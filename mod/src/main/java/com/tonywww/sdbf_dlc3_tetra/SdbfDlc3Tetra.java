package com.tonywww.sdbf_dlc3_tetra;

import com.mojang.logging.LogUtils;
import com.tonywww.sdbf_dlc3_tetra.network.Dlc3Network;
import com.tonywww.sdbf_dlc3_tetra.registry.DlcItems;
import com.tonywww.sdbf_dlc3_tetra.registry.DlcMobEffects;
import net.minecraft.resources.ResourceLocation;
import net.minecraftforge.eventbus.api.IEventBus;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.event.lifecycle.FMLCommonSetupEvent;
import net.minecraftforge.fml.javafmlmod.FMLJavaModLoadingContext;
import org.slf4j.Logger;

@Mod(SdbfDlc3Tetra.MOD_ID)
public final class SdbfDlc3Tetra {
    public static final String MOD_ID = "sdbf_dlc3_tetra";
    public static final Logger LOGGER = LogUtils.getLogger();

    public SdbfDlc3Tetra() {
        IEventBus modBus = FMLJavaModLoadingContext.get().getModEventBus();
        DlcItems.ITEMS.register(modBus);
        DlcItems.TABS.register(modBus);
        DlcMobEffects.EFFECTS.register(modBus);
        modBus.addListener(this::commonSetup);
    }

    private void commonSetup(FMLCommonSetupEvent event) {
        event.enqueueWork(() -> {
            Dlc3Network.register();
            com.tonywww.sdbf_dlc3_tetra.tetra.TribulationSchematic.registerAll();
        });
    }

    public static ResourceLocation id(String path) {
        return new ResourceLocation(MOD_ID, path);
    }
}

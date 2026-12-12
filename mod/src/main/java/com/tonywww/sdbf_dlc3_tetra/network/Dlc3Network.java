package com.tonywww.sdbf_dlc3_tetra.network;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.engine.ActiveSkills;
import net.minecraft.server.level.ServerPlayer;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.event.OnDatapackSyncEvent;
import net.minecraftforge.event.entity.player.PlayerEvent;
import net.minecraftforge.event.server.ServerStoppedEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.DistExecutor;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.network.NetworkDirection;
import net.minecraftforge.network.NetworkEvent;
import net.minecraftforge.network.NetworkRegistry;
import net.minecraftforge.network.PacketDistributor;
import net.minecraftforge.network.simple.SimpleChannel;

import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.function.Supplier;

/**
 * 两个包：客户端到服务端的「按下了主动技能键」；服务端到客户端的物品提示数据
 * （材料词条表与词条名，登录和数据重载时发送）。
 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID)
public final class Dlc3Network {
    private static final String VERSION = "2";
    public static final SimpleChannel CHANNEL = NetworkRegistry.newSimpleChannel(
            SdbfDlc3Tetra.id("main"), () -> VERSION, VERSION::equals, VERSION::equals);
    /** 同一玩家两次按键至少隔这么多 tick，防止连发。 */
    private static final int MIN_INTERVAL = 5;
    /** 提示数据压缩后的上限。 */
    private static final int MAX_PAYLOAD = 1 << 20;
    private static final Map<UUID, Long> LAST = new ConcurrentHashMap<>();

    public static void register() {
        CHANNEL.messageBuilder(ActivateSkills.class, 0, NetworkDirection.PLAY_TO_SERVER)
                .encoder((msg, buf) -> {
                })
                .decoder(buf -> new ActivateSkills())
                .consumerMainThread(Dlc3Network::handle)
                .add();
        CHANNEL.messageBuilder(TooltipData.class, 1, NetworkDirection.PLAY_TO_CLIENT)
                .encoder((msg, buf) -> buf.writeByteArray(msg.payload()))
                .decoder(buf -> new TooltipData(buf.readByteArray(MAX_PAYLOAD)))
                .consumerMainThread(Dlc3Network::handleTooltipData)
                .add();
    }

    public record ActivateSkills() {
    }

    /** gzip 压缩的 JSON：{"names": {词条: 名称}, "slots": {部件位: {材料 key: [[词条, 档]]}}}。 */
    public record TooltipData(byte[] payload) {
    }

    private static void handle(ActivateSkills msg, Supplier<NetworkEvent.Context> context) {
        ServerPlayer player = context.get().getSender();
        if (player != null) {
            long tick = player.server.getTickCount();
            Long last = LAST.put(player.getUUID(), tick);
            if (last == null || tick - last >= MIN_INTERVAL) {
                ActiveSkills.activateAll(player);
            }
        }
        context.get().setPacketHandled(true);
    }

    private static void handleTooltipData(TooltipData msg, Supplier<NetworkEvent.Context> context) {
        DistExecutor.unsafeRunWhenOn(Dist.CLIENT, () -> () ->
                com.tonywww.sdbf_dlc3_tetra.client.ClientTraits.load(msg.payload()));
        context.get().setPacketHandled(true);
    }

    /** 登录时发给这名玩家；数据重载后发给全部玩家。 */
    @SubscribeEvent
    public static void onDatapackSync(OnDatapackSyncEvent event) {
        TooltipData msg = new TooltipData(Dlc3Data.get().clientPayload);
        if (event.getPlayer() != null) {
            CHANNEL.send(PacketDistributor.PLAYER.with(event::getPlayer), msg);
        } else {
            CHANNEL.send(PacketDistributor.ALL.noArg(), msg);
        }
    }

    @SubscribeEvent
    public static void onLogout(PlayerEvent.PlayerLoggedOutEvent event) {
        if (event.getEntity() instanceof ServerPlayer player) LAST.remove(player.getUUID());
    }

    @SubscribeEvent
    public static void onStop(ServerStoppedEvent event) {
        LAST.clear();
    }

    private Dlc3Network() {
    }
}

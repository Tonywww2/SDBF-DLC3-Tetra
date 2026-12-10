package com.tonywww.sdbf_dlc3_tetra.engine;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.entity.living.LivingEquipmentChangeEvent;
import net.minecraftforge.event.entity.player.PlayerEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.server.ServerLifecycleHooks;
import top.theillusivec4.curios.api.event.CurioChangeEvent;

import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * 每名玩家一份配装档案。换刀、换装、饰品变化、登录、重生、换维度时重建；
 * 另外每 40 tick 抽查一次物品指纹，补上漏掉的变化（例如在工作台上改造了手里的刀）。
 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID)
public final class ProfileCache {
    private static final Map<UUID, Loadout> CACHE = new ConcurrentHashMap<>();
    private static volatile boolean rebuildAll;

    public static Loadout get(ServerPlayer player) {
        Loadout cached = CACHE.get(player.getUUID());
        if (cached != null) return cached;
        Loadout built = LoadoutParser.parse(player, Dlc3Data.get());
        CACHE.put(player.getUUID(), built);
        // 分连段内外的数值先按玩家当前的连段族取值，属性修饰按这个值写入
        Families.refresh(player, built, PlayerState.get(player), Scheduler.now());
        AttributeApplier.apply(player, built);
        return built;
    }

    /** 已有档案时直接返回，不触发解析（给只关心「有没有 DLC 配装」的热路径用）。 */
    public static Loadout peek(ServerPlayer player) {
        Loadout cached = CACHE.get(player.getUUID());
        return cached != null ? cached : get(player);
    }

    public static void invalidate(ServerPlayer player) {
        CACHE.remove(player.getUUID());
        get(player);
    }

    /** 数据重载后：下一个服务端 tick 为所有在线玩家重建。 */
    public static void invalidateAll() {
        CACHE.clear();
        rebuildAll = true;
    }

    @SubscribeEvent
    public static void onEquipmentChange(LivingEquipmentChangeEvent event) {
        if (event.getEntity() instanceof ServerPlayer player
                && (event.getSlot() == EquipmentSlot.MAINHAND || event.getSlot().getType() == EquipmentSlot.Type.ARMOR)) {
            if (event.getSlot() == EquipmentSlot.MAINHAND && event.getFrom().getItem() != event.getTo().getItem()) {
                PlayerState.get(player).onBladeChange(player);
            }
            invalidate(player);
        }
    }

    @SubscribeEvent
    public static void onCurioChange(CurioChangeEvent event) {
        if (event.getEntity() instanceof ServerPlayer player
                && java.util.Arrays.asList(LoadoutParser.CURIO_SLOTS).contains(event.getIdentifier())) {
            invalidate(player);
        }
    }

    @SubscribeEvent
    public static void onLogin(PlayerEvent.PlayerLoggedInEvent event) {
        if (event.getEntity() instanceof ServerPlayer player) {
            PlayerState.load(player);
            invalidate(player);
        }
    }

    @SubscribeEvent
    public static void onRespawn(PlayerEvent.PlayerRespawnEvent event) {
        if (event.getEntity() instanceof ServerPlayer player) {
            PlayerState.get(player).onDeathOrRespawn(player);
            invalidate(player);
        }
    }

    @SubscribeEvent
    public static void onChangeDimension(PlayerEvent.PlayerChangedDimensionEvent event) {
        if (event.getEntity() instanceof ServerPlayer player) {
            PlayerState.get(player).onDimensionChange(player);
            invalidate(player);
        }
    }

    @SubscribeEvent
    public static void onLogout(PlayerEvent.PlayerLoggedOutEvent event) {
        if (event.getEntity() instanceof ServerPlayer player) {
            PlayerState.save(player);
            PlayerState.remove(player);
            CACHE.remove(player.getUUID());
            AttributeApplier.forget(player);
        }
    }

    @SubscribeEvent
    public static void onServerTick(TickEvent.ServerTickEvent event) {
        if (event.phase != TickEvent.Phase.END) return;
        MinecraftServer server = ServerLifecycleHooks.getCurrentServer();
        if (server == null) return;
        int tick = server.getTickCount();
        if (rebuildAll) {
            rebuildAll = false;
            server.getPlayerList().getPlayers().forEach(ProfileCache::invalidate);
            return;
        }
        for (ServerPlayer player : server.getPlayerList().getPlayers()) {
            // 按玩家错开，每名玩家每 40 tick 抽查一次
            if ((tick + (player.getUUID().hashCode() & 0x7fffffff)) % 40 != 0) continue;
            Loadout cached = CACHE.get(player.getUUID());
            if (cached == null || cached.fingerprint != LoadoutParser.fingerprint(player)) {
                invalidate(player);
            }
        }
    }

    private ProfileCache() {
    }
}

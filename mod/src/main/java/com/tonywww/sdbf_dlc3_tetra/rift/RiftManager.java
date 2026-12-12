package com.tonywww.sdbf_dlc3_tetra.rift;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerBossEvent;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.util.RandomSource;
import net.minecraft.world.BossEvent;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.Level;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.entity.EntityJoinLevelEvent;
import net.minecraftforge.event.entity.player.PlayerInteractEvent;
import net.minecraftforge.event.server.ServerStoppingEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.registries.ForgeRegistries;

import javax.annotation.Nullable;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

/**
 * 裂隙挑战的会话（裂隙挑战文档第 1、4、6、7 节）：手持裂隙珍珠右键地面开启，DLC 自己刷怪、计时与结算。
 * <ul>
 *   <li>开场扣当前核心 1 次；首波生成失败时退还。失败照扣：已发的每波奖励保留，完成奖励取消。</li>
 *   <li>不设场地范围：全部参与者都离起点超过设定距离（或换维度、下线、死亡）才判负；某波超时也判负。</li>
 *   <li>奖励掉在起点的地上，多人只掉一份。</li>
 *   <li>会话不跨服务器重启保存：重启后留在世界里的裂隙怪在加载时移除，这一场视为失败。</li>
 * </ul>
 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID)
public final class RiftManager {
    public static final ResourceLocation SHARD = new ResourceLocation(SdbfDlc3Tetra.MOD_ID, "rift_shard");
    private static final Map<UUID, Session> SESSIONS = new LinkedHashMap<>();
    private static final double SITE_RADIUS = 32;

    static final class Session {
        final UUID id = UUID.randomUUID();
        final ResourceKey<Level> dim;
        final BlockPos origin;
        final RiftConfig.Region region;
        final RiftConfig.Pool pool;
        final RiftPearl.Info pearl;
        final int rewardTier;
        final int totalWaves;
        final boolean torch;
        @Nullable final String torchBoss;
        final UUID starter;
        final Set<UUID> participants = new LinkedHashSet<>();
        final Map<UUID, Long> mobs = new HashMap<>();
        final ServerBossEvent bar;
        int wave = 1;
        int spawned;
        boolean fighting;
        int timer;
        long tick;

        Session(ServerLevel level, BlockPos origin, RiftConfig.Region region, RiftConfig.Pool pool, RiftPearl.Info pearl,
                int totalWaves, boolean torch, @Nullable String torchBoss, ServerPlayer starter) {
            this.dim = level.dimension();
            this.origin = origin;
            this.region = region;
            this.pool = pool;
            this.pearl = pearl;
            this.rewardTier = Math.min(pearl.tier(), region.tier());
            this.totalWaves = totalWaves;
            this.torch = torch;
            this.torchBoss = torchBoss;
            this.starter = starter.getUUID();
            this.bar = new ServerBossEvent(Component.empty(), BossEvent.BossBarColor.PURPLE, BossEvent.BossBarOverlay.PROGRESS);
        }
    }

    // ------------------------------------------------------------------ 开启

    @SubscribeEvent
    public static void onRightClickBlock(PlayerInteractEvent.RightClickBlock event) {
        ItemStack stack = event.getItemStack();
        if (event.getHand() != InteractionHand.MAIN_HAND || !RiftPearl.is(stack)) return;
        // 点工作台、箱子这类带方块实体的方块时照常交互（放进 Tetra 工作台施工）
        if (event.getLevel().getBlockEntity(event.getPos()) != null) return;
        event.setCanceled(true);
        event.setCancellationResult(InteractionResult.SUCCESS);
        if (!(event.getEntity() instanceof ServerPlayer player) || !(player.level() instanceof ServerLevel level)) return;
        Direction face = event.getFace() == null ? Direction.UP : event.getFace();
        start(player, level, stack, event.getPos().relative(face));
    }

    /** 装了坚冰之炬时潜行对空气右键：轮换复战目标。 */
    @SubscribeEvent
    public static void onRightClickItem(PlayerInteractEvent.RightClickItem event) {
        ItemStack stack = event.getItemStack();
        if (!RiftPearl.is(stack) || !event.getEntity().isShiftKeyDown()) return;
        RiftPearl.Info info = RiftPearl.read(stack);
        if (info == null || !info.torch()) return;
        event.setCanceled(true);
        event.setCancellationResult(InteractionResult.SUCCESS);
        if (!(event.getEntity() instanceof ServerPlayer player) || !(player.level() instanceof ServerLevel level)) return;
        RiftConfig.Region region = RiftConfig.get().regionFor(level, player);
        List<String> bosses = region == null ? List.of() : RiftSpawner.bossesFor(region, level);
        if (bosses.isEmpty()) {
            tell(player, "no_bosses");
            return;
        }
        int index = (RiftPearl.target(stack) + 1) % bosses.size();
        RiftPearl.setTarget(stack, index);
        player.displayClientMessage(Component.translatable("sdbf_dlc3_tetra.rift.target", bossName(bosses.get(index)),
                index + 1, bosses.size()).withStyle(ChatFormatting.AQUA), true);
    }

    private static void start(ServerPlayer player, ServerLevel level, ItemStack stack, BlockPos origin) {
        RiftPearl.Info info = RiftPearl.read(stack);
        if (info == null) {
            tell(player, "no_core");
            return;
        }
        RiftConfig config = RiftConfig.get();
        RiftConfig.Region region = config.regionFor(level, player);
        if (region == null || region.pools().isEmpty()) {
            tell(player, "no_region");
            return;
        }
        for (Session s : SESSIONS.values()) {
            if (s.participants.contains(player.getUUID())) {
                tell(player, "in_session");
                return;
            }
            if (s.dim == level.dimension() && s.origin.distSqr(origin) < SITE_RADIUS * SITE_RADIUS) {
                tell(player, "busy");
                return;
            }
        }
        RandomSource rand = level.getRandom();
        RiftConfig.Pool pool = region.pools().get(rand.nextInt(region.pools().size()));
        // 先确认起点附近有落点，免得扣了次数却刷不出怪
        ResourceLocation first = ResourceLocation.tryParse(pool.normals().get(0));
        EntityType<?> probe = first == null || !ForgeRegistries.ENTITY_TYPES.containsKey(first) ? null
                : ForgeRegistries.ENTITY_TYPES.getValue(first);
        if (probe == null || RiftSpawner.findSpot(level, origin, probe, rand, config.spawnRadius) == null) {
            tell(player, "no_spot");
            return;
        }
        Session session;
        if (info.torch()) {
            if (info.tier() < config.torch.minCore()) {
                tell(player, "torch_core");
                return;
            }
            List<String> bosses = RiftSpawner.bossesFor(region, level);
            if (bosses.isEmpty()) {
                tell(player, "no_bosses");
                return;
            }
            String boss = bosses.get(Math.floorMod(RiftPearl.target(stack), bosses.size()));
            Item shard = ForgeRegistries.ITEMS.getValue(SHARD);
            Item material = item(region.materials().get(0));
            if (count(player, shard) < config.torch.shards() || material == null || count(player, material) < config.torch.materials()) {
                player.displayClientMessage(Component.translatable("sdbf_dlc3_tetra.rift.torch_cost", config.torch.shards(),
                        config.torch.materials(), material == null ? Component.literal("?") : material.getDescription())
                        .withStyle(ChatFormatting.RED), true);
                return;
            }
            consume(player, shard, config.torch.shards());
            consume(player, material, config.torch.materials());
            session = new Session(level, origin, region, pool, info, 2, true, boss, player);
        } else {
            int charges = RiftPearl.charges(stack, info.tier(), info.cap());
            if (charges < 1) {
                tell(player, "no_charge");
                return;
            }
            RiftPearl.register(stack, info.tier(), info.cap());
            RiftPearl.setCharges(stack, info.tier(), charges - 1);
            int waves = config.waveCount(info.tier()) + (extraWave(info) ? 1 : 0);
            session = new Session(level, origin, region, pool, info, waves, false, null, player);
        }
        session.participants.add(player.getUUID());
        joinNearby(session, level, config);
        session.timer = config.setupTicks;
        SESSIONS.put(session.id, session);
        broadcast(level.getServer(), session, Component.translatable(session.torch ? "sdbf_dlc3_tetra.rift.torch_started"
                : "sdbf_dlc3_tetra.rift.started", roman(info.tier()), session.totalWaves).withStyle(ChatFormatting.LIGHT_PURPLE));
    }

    // ------------------------------------------------------------------ 压力与奖励的取法

    /** 超频 I 与金属探针都是「多一波」，两者取高。 */
    static boolean extraWave(RiftPearl.Info info) {
        return info.overclock() >= 1 || info.probe() == RiftPearl.Probe.WAVE;
    }

    /** 超频 IV 与石材探针都是「每波多一名」，两者取高。 */
    static boolean extraMob(RiftPearl.Info info) {
        return info.overclock() >= 4 || info.probe() == RiftPearl.Probe.COUNT;
    }

    /** 探针的 1 份残片：与超频重复的那一项已由超频给过，不再加。 */
    static int probeShard(RiftPearl.Info info) {
        return switch (info.probe()) {
            case WAVE -> info.overclock() >= 1 ? 0 : 1;
            case COUNT -> info.overclock() >= 4 ? 0 : 1;
            case SWAP -> 1;
            case NONE -> 0;
        };
    }

    // ------------------------------------------------------------------ 每刻

    @SubscribeEvent
    public static void onServerTick(TickEvent.ServerTickEvent event) {
        if (event.phase != TickEvent.Phase.END || SESSIONS.isEmpty()) return;
        MinecraftServer server = event.getServer();
        RiftConfig config = RiftConfig.get();
        for (Iterator<Session> it = SESSIONS.values().iterator(); it.hasNext(); ) {
            Session s = it.next();
            ServerLevel level = server.getLevel(s.dim);
            boolean done = level == null || tick(s, level, config);
            if (done) {
                s.bar.removeAllPlayers();
                it.remove();
            }
        }
    }

    /** 推进一场裂隙；结束（完成或失败）时返回 true。 */
    private static boolean tick(Session s, ServerLevel level, RiftConfig config) {
        s.tick++;
        s.timer--;
        if (s.tick % 20 == 0) {
            joinNearby(s, level, config);
            if (!anyPresent(s, level, config)) return fail(s, level, "left");
        }
        if (!s.fighting) {
            if (s.timer <= 0) {
                spawnWave(s, level, config);
                if (s.spawned == 0 && s.wave == 1) {
                    refund(s, level);
                    broadcast(level.getServer(), s, Component.translatable("sdbf_dlc3_tetra.rift.spawn_failed").withStyle(ChatFormatting.RED));
                    return true;
                }
                s.fighting = true;
                s.timer = (config.waveSeconds(s.wave) + s.pearl.stabTime()) * 20;
            }
        } else {
            if (s.tick % 20 == 0) {
                trackMobs(s, level, config);
                if (s.mobs.isEmpty()) {
                    if (waveCleared(s, level, config)) return true;
                }
            }
            if (s.fighting && s.timer <= 0) return fail(s, level, "timeout");
        }
        if (s.tick % 10 == 0) updateBar(s, level, config);
        return false;
    }

    private static void spawnWave(Session s, ServerLevel level, RiftConfig config) {
        RandomSource rand = level.getRandom();
        boolean last = s.wave == s.totalWaves;
        List<Mob> spawned = new ArrayList<>();
        List<Boolean> boss = new ArrayList<>();
        if (s.torch && last) {
            Mob m = RiftSpawner.spawnBoss(level, s.torchBoss, s.origin, rand, config.spawnRadius, s.id);
            if (m != null) {
                spawned.add(m);
                boss.add(true);
            }
        } else {
            int count = config.countFor(s.pearl.tier(), s.wave) + (!s.torch && extraMob(s.pearl) ? 1 : 0);
            for (String id : compose(s, config, count, rand)) {
                Mob m = RiftSpawner.spawnMob(level, id, s.origin, rand, config.spawnRadius, s.id);
                if (m != null) {
                    spawned.add(m);
                    boss.add(false);
                }
            }
            if (!s.torch && last && s.pearl.overclock() >= 5) {
                List<String> bosses = RiftSpawner.bossesFor(s.region, level);
                if (!bosses.isEmpty()) {
                    Mob m = RiftSpawner.spawnBoss(level, bosses.get(rand.nextInt(bosses.size())), s.origin, rand,
                            config.spawnRadius, s.id);
                    if (m != null) {
                        spawned.add(m);
                        boss.add(true);
                    }
                }
            }
        }
        s.mobs.clear();
        for (int i = 0; i < spawned.size(); i++) {
            Mob m = spawned.get(i);
            RiftSpawner.applyModifiers(m, s.region, s.wave - 1, s.pearl, boss.get(i), config);
            ServerPlayer target = nearest(s, level, m);
            if (target != null) m.setTarget(target);
            s.mobs.put(m.getUUID(), s.tick);
        }
        s.spawned = spawned.size();
    }

    /**
     * 一波的普通怪：第 1 波全是常见怪，第 2–3 波换入 1 名精英，第 4 波起 2 名。
     * 宝石探针每波再换 1 名别类的怪（本地区的精英，没有时取同档其他地区的常见怪）。
     */
    private static List<String> compose(Session s, RiftConfig config, int count, RandomSource rand) {
        List<String> normals = s.pool.normals(), extras = s.pool.extras();
        int elite = extras.isEmpty() ? 0 : Math.min(count - 1, s.wave >= 4 ? 2 : s.wave >= 2 ? 1 : 0);
        List<String> out = new ArrayList<>();
        for (int i = 0; i < count - elite; i++) out.add(normals.get(i % normals.size()));
        for (int i = 0; i < elite; i++) out.add(extras.get(i % extras.size()));
        if (!s.torch && s.pearl.probe() == RiftPearl.Probe.SWAP && !out.isEmpty()) {
            List<String> other = new ArrayList<>(extras);
            if (other.isEmpty()) {
                for (RiftConfig.Region r : config.regions) {
                    if (r != s.region && r.tier() == s.region.tier()) r.pools().forEach(p -> other.addAll(p.normals()));
                }
            }
            if (!other.isEmpty()) out.set(0, other.get(rand.nextInt(other.size())));
        }
        return out;
    }

    /** 每秒看一次这一波的怪：死了的划掉，跑远的传回起点附近，丢了目标的重新盯住最近的参与者。 */
    private static void trackMobs(Session s, ServerLevel level, RiftConfig config) {
        double far = config.mobReturnDistance * config.mobReturnDistance;
        for (Iterator<Map.Entry<UUID, Long>> it = s.mobs.entrySet().iterator(); it.hasNext(); ) {
            Map.Entry<UUID, Long> e = it.next();
            Entity entity = level.getEntity(e.getKey());
            if (entity == null) {
                if (s.tick - e.getValue() > 200) it.remove();          // 卸载或被别的方式移除超过 10 秒，不再等它
                continue;
            }
            if (!entity.isAlive()) {
                it.remove();
                continue;
            }
            e.setValue(s.tick);
            if (entity.blockPosition().distSqr(s.origin) > far) {
                BlockPos spot = RiftSpawner.findSpot(level, s.origin, entity.getType(), level.getRandom(), config.spawnRadius);
                if (spot != null) entity.teleportTo(spot.getX() + 0.5, spot.getY(), spot.getZ() + 0.5);
            }
            if (entity instanceof Mob mob && (mob.getTarget() == null || !mob.getTarget().isAlive())) {
                ServerPlayer target = nearest(s, level, mob);
                if (target != null) mob.setTarget(target);
            }
        }
    }

    /** 一波清完：发这一波的奖励，进下一波；最后一波清完时结算完成。返回是否结束。 */
    private static boolean waveCleared(Session s, ServerLevel level, RiftConfig config) {
        if (!s.torch) {
            for (String id : s.region.materials()) drop(level, s.origin, id, s.wave);
        }
        if (s.wave >= s.totalWaves) {
            complete(s, level, config);
            return true;
        }
        s.wave++;
        s.fighting = false;
        s.timer = config.setupTicks;
        return false;
    }

    private static void complete(Session s, ServerLevel level, RiftConfig config) {
        if (s.torch) {
            drop(level, s.origin, SHARD.toString(), config.torch.rewardShards());
            for (String id : s.region.materials()) drop(level, s.origin, id, config.torch.rewardMaterials());
        } else {
            int shards = config.shardBase.getOrDefault(s.rewardTier, 0) + s.pearl.overclock() + probeShard(s.pearl);
            drop(level, s.origin, SHARD.toString(), shards);
            for (RiftConfig.Stack st : config.completion.getOrDefault(s.rewardTier, List.of())) {
                drop(level, s.origin, st.item(), st.count());
            }
        }
        broadcast(level.getServer(), s, Component.translatable(s.torch ? "sdbf_dlc3_tetra.rift.torch_completed"
                : "sdbf_dlc3_tetra.rift.completed").withStyle(ChatFormatting.GOLD));
    }

    private static boolean fail(Session s, ServerLevel level, String reason) {
        for (UUID id : s.mobs.keySet()) {
            Entity e = level.getEntity(id);
            if (e != null) e.discard();
        }
        broadcast(level.getServer(), s, Component.translatable("sdbf_dlc3_tetra.rift.failed." + reason).withStyle(ChatFormatting.RED));
        return true;
    }

    /** 首波没刷出来：把次数退给发起人身上同档核心的珍珠。 */
    private static void refund(Session s, ServerLevel level) {
        if (s.torch) return;
        ServerPlayer player = level.getServer().getPlayerList().getPlayer(s.starter);
        if (player == null) return;
        for (ItemStack stack : player.getInventory().items) {
            RiftPearl.Info info = RiftPearl.read(stack);
            if (info != null && info.tier() == s.pearl.tier()) {
                RiftPearl.setCharges(stack, info.tier(), Math.min(info.cap(), RiftPearl.charges(stack, info.tier(), info.cap()) + 1));
                return;
            }
        }
    }

    // ------------------------------------------------------------------ 参与者、血条与提示

    private static void joinNearby(Session s, ServerLevel level, RiftConfig config) {
        double r = config.joinRadius * config.joinRadius;
        for (ServerPlayer p : level.players()) {
            if (p.isAlive() && !p.isSpectator() && p.blockPosition().distSqr(s.origin) <= r) s.participants.add(p.getUUID());
        }
    }

    private static boolean present(ServerPlayer p, Session s, ServerLevel level, RiftConfig config) {
        return p != null && p.isAlive() && p.level() == level
                && p.blockPosition().distSqr(s.origin) <= config.leaveDistance * config.leaveDistance;
    }

    private static boolean anyPresent(Session s, ServerLevel level, RiftConfig config) {
        for (UUID id : s.participants) {
            if (present(level.getServer().getPlayerList().getPlayer(id), s, level, config)) return true;
        }
        return false;
    }

    @Nullable
    private static ServerPlayer nearest(Session s, ServerLevel level, Entity from) {
        ServerPlayer best = null;
        double bestDist = Double.MAX_VALUE;
        for (UUID id : s.participants) {
            ServerPlayer p = level.getServer().getPlayerList().getPlayer(id);
            if (p == null || !p.isAlive() || p.level() != level || p.isCreative() || p.isSpectator()) continue;
            double d = p.distanceToSqr(from);
            if (d < bestDist) {
                best = p;
                bestDist = d;
            }
        }
        return best;
    }

    private static void updateBar(Session s, ServerLevel level, RiftConfig config) {
        String kind = s.torch ? "torch" : "rift";
        if (s.fighting) {
            s.bar.setName(Component.translatable("sdbf_dlc3_tetra.rift.bar.fight." + kind, s.wave, s.totalWaves, s.mobs.size(),
                    Math.max(0, s.timer / 20)));
            s.bar.setProgress(s.spawned == 0 ? 0 : Math.min(1f, s.mobs.size() / (float) s.spawned));
        } else {
            s.bar.setName(Component.translatable("sdbf_dlc3_tetra.rift.bar.setup." + kind, s.wave, s.totalWaves,
                    Math.max(0, (s.timer + 19) / 20)));
            s.bar.setProgress(Math.max(0f, s.timer / (float) Math.max(1, config.setupTicks)));
        }
        for (UUID id : s.participants) {
            ServerPlayer p = level.getServer().getPlayerList().getPlayer(id);
            if (p == null) continue;
            if (present(p, s, level, config)) s.bar.addPlayer(p);
            else s.bar.removePlayer(p);
        }
    }

    private static void broadcast(MinecraftServer server, Session s, Component message) {
        for (UUID id : s.participants) {
            ServerPlayer p = server.getPlayerList().getPlayer(id);
            if (p != null) p.sendSystemMessage(message);
        }
    }

    private static void tell(Player player, String key) {
        player.displayClientMessage(Component.translatable("sdbf_dlc3_tetra.rift." + key).withStyle(ChatFormatting.RED), true);
    }

    static Component bossName(String id) {
        EntityType<?> type = RiftSpawner.bossType(id);
        return type == null ? Component.literal(id) : type.getDescription();
    }

    static String roman(int n) {
        return switch (n) {
            case 1 -> "I";
            case 2 -> "II";
            case 3 -> "III";
            case 4 -> "IV";
            case 5 -> "V";
            default -> String.valueOf(n);
        };
    }

    // ------------------------------------------------------------------ 物品

    @Nullable
    static Item item(String id) {
        ResourceLocation rl = ResourceLocation.tryParse(id);
        Item item = rl == null ? null : ForgeRegistries.ITEMS.getValue(rl);
        return item == null || item == Items.AIR ? null : item;
    }

    static int count(Player player, Item item) {
        if (item == null) return 0;
        int n = 0;
        for (ItemStack st : player.getInventory().items) if (st.is(item)) n += st.getCount();
        for (ItemStack st : player.getInventory().offhand) if (st.is(item)) n += st.getCount();
        return n;
    }

    static void consume(Player player, Item item, int n) {
        for (List<ItemStack> list : List.of(player.getInventory().items, player.getInventory().offhand)) {
            for (ItemStack st : list) {
                if (n <= 0) return;
                if (!st.is(item)) continue;
                int take = Math.min(n, st.getCount());
                st.shrink(take);
                n -= take;
            }
        }
    }

    private static void drop(ServerLevel level, BlockPos origin, String id, int count) {
        Item item = item(id);
        if (item == null) {
            SdbfDlc3Tetra.LOGGER.warn("裂隙：找不到奖励物品 {}", id);
            return;
        }
        while (count > 0) {
            int n = Math.min(count, item.getMaxStackSize());
            ItemEntity e = new ItemEntity(level, origin.getX() + 0.5, origin.getY() + 1, origin.getZ() + 0.5, new ItemStack(item, n));
            e.setDefaultPickUpDelay();
            level.addFreshEntity(e);
            count -= n;
        }
    }

    // ------------------------------------------------------------------ 收尾

    /** 服务器重启后留下的裂隙怪：所属的会话已不存在，加载时移除。 */
    @SubscribeEvent
    public static void onEntityJoin(EntityJoinLevelEvent event) {
        if (event.getLevel().isClientSide()) return;
        // RiftSpawner 只给 Mob 写会话标记。避免为幻影剑、掉落物等实体创建 Forge 持久化 NBT。
        if (!(event.getEntity() instanceof Mob mob)) return;
        var tag = mob.getPersistentData();
        if (tag.hasUUID(RiftSpawner.MOB_TAG) && !SESSIONS.containsKey(tag.getUUID(RiftSpawner.MOB_TAG))) event.setCanceled(true);
    }

    @SubscribeEvent
    public static void onServerStopping(ServerStoppingEvent event) {
        SESSIONS.values().forEach(s -> s.bar.removeAllPlayers());
        SESSIONS.clear();
    }

    private RiftManager() {
    }
}

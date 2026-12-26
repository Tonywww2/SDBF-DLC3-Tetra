package com.tonywww.sdbf_dlc3_tetra.state;

import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.engine.EffectInstance;
import it.unimi.dsi.fastutil.objects.Object2LongOpenHashMap;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.effect.MobEffect;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraft.server.level.ServerPlayer;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * 玩家的运行时状态：冷却、资源层数、增益窗口、护盾、当前动作。只在服务端主线程读写。
 * 标了 persistent 的资源在登出时写进玩家持久数据，登录时读回；其余只在内存里。
 */
public final class PlayerState {
    public static final int CLEAR_ON_DEATH = 1;
    public static final int CLEAR_ON_DIMENSION = 2;
    public static final int CLEAR_ON_BLADE_CHANGE = 4;
    private static final String NBT_KEY = "sdbf_dlc3_tetra";
    /** 「上一次发生在」的初值：取 Long.MIN_VALUE / 2，now − NEVER 不会溢出成负数（原先用 MIN_VALUE 时「最近几秒内」的判断一开始就成立）。 */
    public static final long NEVER = Long.MIN_VALUE / 2;
    private static final Map<UUID, PlayerState> STATES = new ConcurrentHashMap<>();
    public final EffectNotices notices = new EffectNotices();

    public static PlayerState peek(ServerPlayer player) {
        return STATES.get(player.getUUID());
    }

    public static PlayerState get(ServerPlayer player) {
        return STATES.computeIfAbsent(player.getUUID(), k -> new PlayerState());
    }

    public static void remove(ServerPlayer player) {
        STATES.remove(player.getUUID());
    }

    public static void clearAll() {
        STATES.clear();
    }

    // ------------------------------------------------------------------ 冷却

    private final Object2LongOpenHashMap<String> cooldowns = new Object2LongOpenHashMap<>(8);

    public boolean ready(String id, long now) {
        return cooldowns.getOrDefault(id, NEVER) <= now;
    }

    public long cooldownLeft(String id, long now) {
        return Math.max(0, cooldowns.getOrDefault(id, NEVER) - now);
    }

    public void startCooldown(String id, long now, double seconds) {
        if (seconds > 0) cooldowns.put(id, now + Math.round(seconds * 20));
    }

    // ------------------------------------------------------------------ 资源层数

    public static final class Resource {
        public int amount;
        public int max;
        public long until;
        public int clearFlags;
        public boolean persistent;
        /** 显示用状态效果的 id（gain_resource 的 display），可为 null。 */
        public String display;
    }

    private final Map<String, Resource> resources = new HashMap<>();

    public int resource(String id, long now) {
        Resource r = resources.get(id);
        if (r == null) return 0;
        if (r.until > 0 && r.until <= now) {
            resources.remove(id);
            return 0;
        }
        return r.amount;
    }

    /** 加层并刷新持续时间；durationTicks ≤ 0 表示不过期。返回加后的层数。 */
    public int addResource(String id, int amount, int max, int durationTicks, long now, int clearFlags, boolean persistent) {
        Resource r = resources.computeIfAbsent(id, k -> new Resource());
        if (r.until > 0 && r.until <= now) r.amount = 0;
        r.max = max;
        r.amount = Math.max(0, Math.min(max, r.amount + amount));
        r.until = durationTicks > 0 ? now + durationTicks : 0;
        r.clearFlags = clearFlags;
        r.persistent = persistent;
        return r.amount;
    }

    /** 扣除至多 amount 层（amount ≤ 0 表示全部），返回实际扣除的层数。 */
    public int consumeResource(String id, int amount, long now) {
        int have = resource(id, now);
        int used = amount <= 0 ? have : Math.min(have, amount);
        if (used > 0) {
            Resource r = resources.get(id);
            r.amount -= used;
            if (r.amount <= 0 && !r.persistent) resources.remove(id);
        }
        return used;
    }

    public Map<String, Resource> resources() {
        return resources;
    }

    /** 资源条目（不判过期）；没有时为 null。 */
    public Resource resourceEntry(String id) {
        return resources.get(id);
    }

    // ------------------------------------------------------------------ 增益窗口与护盾

    /**
     * 增益窗口。family 不为空时（平衡调整方案）只在这个连段族里全额生效，族外 × out；directOnly 只加成直击（溢出窗口）。
     */
    public record Window(String source, double bonus, long until, List<Dlc3Data.Condition> family,
                         double out, boolean directOnly) {
    }

    private final List<Window> windows = new ArrayList<>();
    private long nextExpiry = Long.MAX_VALUE;

    /** 同一来源的窗口不叠加，取新值并刷新时间。 */
    public void addWindow(String source, double bonus, int durationTicks, long now) {
        addWindow(source, bonus, durationTicks, now, List.of(), 1, false);
    }

    public void addWindow(String source, double bonus, int durationTicks, long now,
                          List<Dlc3Data.Condition> family, double out, boolean directOnly) {
        windows.removeIf(w -> w.source.equals(source) || w.until <= now);
        appendWindow(new Window(source, bonus, now + durationTicks, family, out, directOnly));
    }

    /** 溢出窗口的编号：每次溢出单独计时、可以叠加（平衡调整方案）。 */
    private int overflowSeq;

    public void addOverflow(String effectId, double bonus, int durationTicks, long now,
                            List<Dlc3Data.Condition> family) {
        // 每次溢出都有唯一编号，不用逐个查找并替换同名窗口。
        expireWindows(now);
        appendWindow(new Window("overflow:" + effectId + "#" + (++overflowSeq), bonus, now + durationTicks, family, 0, true));
    }

    private void appendWindow(Window w) {
        windows.add(w);
        nextExpiry = Math.min(nextExpiry, w.until);
    }

    private void expireWindows(long now) {
        if (now < nextExpiry) return;
        windows.removeIf(w -> w.until <= now);
        nextExpiry = Long.MAX_VALUE;
        for (Window w : windows) nextExpiry = Math.min(nextExpiry, w.until);
    }

    /** 该来源的窗口仍是 until 时刻结束的那一个（没有被替换或提前结束）。 */
    public boolean hasWindow(String source, long until, long now) {
        for (Window w : windows) {
            if (w.source.equals(source)) return w.until == until && until > now;
        }
        return false;
    }

    public void removeWindow(String source) {
        windows.removeIf(w -> w.source.equals(source));
    }

    /** 当前全部窗口的全伤害加成之和。direct：这次是玩家的直击（不是派生伤害）；只加成直击的窗口只在直击时算。 */
    public double damageBonus(long now, boolean direct) {
        if (windows.isEmpty()) return 0;
        expireWindows(now);
        double sum = 0;
        for (int i = 0; i < windows.size(); i++) {
            Window w = windows.get(i);
            if (w.directOnly && !direct) continue;
            double b = w.bonus;
            if (!w.family.isEmpty() && !com.tonywww.sdbf_dlc3_tetra.engine.Families.test(w.family, this, now)) b *= w.out;
            sum += b;
        }
        return sum;
    }

    // ------------------------------------------------------------------ 连段族（平衡调整方案）

    /** 当前连段族：最近一次出招的招式所属的族（A、B、C、AIR、RUSH）；SA 等不在表里的招式不改。 */
    public String comboFamily;
    /** 各连段族最近一次出招的时刻。 */
    public final Object2LongOpenHashMap<String> familyLast = new Object2LongOpenHashMap<>(8);
    /** 效果最近一次生效的时刻（条件 recent_effect）。 */
    public final Object2LongOpenHashMap<String> effectFired = new Object2LongOpenHashMap<>(8);

    public List<Window> windows() {
        return windows;
    }

    /**
     * DLC 吸收护盾写进原版吸收值（黄心），各来源相加（2026-12-03 作者定）。shieldGranted 记 DLC 给的量，
     * 全部到期时移除还没用完的部分（不超过当前吸收值）。
     */
    public float shieldGranted;
    public long shieldUntil;

    public void grantShield(ServerPlayer player, float amount, int durationTicks, long now) {
        if (amount <= 0) return;
        player.setAbsorptionAmount(player.getAbsorptionAmount() + amount);
        shieldGranted += amount;
        long until = now + durationTicks;
        if (until > shieldUntil) shieldUntil = until;
        long expected = shieldUntil;
        com.tonywww.sdbf_dlc3_tetra.engine.Scheduler.schedule(durationTicks, () -> {
            if (shieldUntil != expected || !player.isAlive()) return;
            player.setAbsorptionAmount(Math.max(0, player.getAbsorptionAmount() - Math.min(shieldGranted, player.getAbsorptionAmount())));
            shieldGranted = 0;
        });
    }

    public boolean hasShield(ServerPlayer player, long now) {
        return shieldUntil > now && shieldGranted > 0 && player.getAbsorptionAmount() > 0;
    }

    /** 一次性减伤（守护核心、护持、护心、砺护）：效果 id → {减伤, 到期}，各自独立，下一次敌对直接伤害全部生效后清掉。 */
    public final Map<String, double[]> guards = new HashMap<>();
    /** 承伤代价（狂暴血槽）：到期前受到的敌对直接伤害 × (1 + selfVulnerable)，不叠加。 */
    public double selfVulnerable;
    public long selfVulnerableUntil = Long.MIN_VALUE;
    /** 时之沙：记录到期与累计的敌对伤害。 */
    public long recordUntil = Long.MIN_VALUE;
    public float recordSum;
    /** 最近的位置（每 5 刻一个，最多 5 个），用于「前 1 秒内移动过」。 */
    public final java.util.ArrayDeque<net.minecraft.world.phys.Vec3> recentPositions = new java.util.ArrayDeque<>();

    // ------------------------------------------------------------------ 当前动作与一轮幻影剑

    /** 入口事件没有目标时先「上膛」，下一次有效直击时对那个目标生效（例如 SA 首个命中、闪避后的下一击）。 */
    public record Armed(EffectInstance inst, String entry, long until) {
    }

    public final List<Armed> armed = new ArrayList<>();

    public long actionKey = Long.MIN_VALUE;
    public final Set<String> firedThisAction = new HashSet<>();
    public long volleyStart = NEVER;
    public boolean volleyEntryFired;

    // ------------------------------------------------------------------ SA 蓄力记录（贯虹蓄力）

    /** 当前这次 SA：编号、释放 tick、招式状态与蓄力 c；首个命中之后的命中才吃贯虹。 */
    public int saId;
    public long saTick = NEVER;
    public ResourceLocation saCombo;
    public double saCharge;
    public long saFirstHitTick = NEVER;
    /** 本次 SA 招式生成的拔刀剑投射物。 */
    public final Set<UUID> saProjectiles = new HashSet<>();
    /** 这次 SA 是否吃贯虹（贯虹冷却中的 SA 照常出招、不加）。 */
    public boolean saFollowupActive;
    /** 回蓄的储量与到期；稳蓄给下一次 SA 的蓄力下限与到期。 */
    public double chargeStorage;
    public long chargeStorageUntil;
    public double chargeFloor;
    public long chargeFloorUntil;
    /** 效果 id → 已经结算过的 SA 编号（每次 SA 一次的效果）。 */
    public final Map<String, Integer> firedForSa = new HashMap<>();

    // ------------------------------------------------------------------ 受击记录

    /** 上一次受到敌对伤害的 tick（受击后若干秒内的减伤）。 */
    public long lastHostileHit = NEVER;
    /** 最近一次敌对近战伤害：攻击者、伤害量与 tick（蔚蓝回流）。 */
    public UUID lastMeleeAttacker;
    public float lastMeleeAmount;
    public long lastMeleeTick = NEVER;
    /** 上一次受伤（任何来源）的 tick（复苏叶）；勋章证印下一次可格挡的 tick；石像之心的减伤与到期。 */
    /** 独木难支（solo_enemy）每秒判一次的缓存。 */
    public long soloCheckTick = Long.MIN_VALUE / 2;
    public boolean soloResult;
    public long lastHurtTick = NEVER;
    public long blockReadyAt = Long.MIN_VALUE;
    public double petrifyValue;
    public long petrifyUntil = Long.MIN_VALUE;
    /** 最近一次敌对直接伤害的攻击者与 tick（暴怒）；这一次受到的伤害量（归途判断受伤后的生命）。 */
    public UUID lastHostileAttacker;
    public float lastHurtAmount;

    // ------------------------------------------------------------------ 时间窗口与定时效果

    /** 上一次击杀、闪避成功的 tick；入口 → 上一次本玩家在该入口命中的 tick。 */
    public long lastKill = NEVER;
    public long lastDodge = NEVER;
    public final Object2LongOpenHashMap<String> lastEntryHit = new Object2LongOpenHashMap<>(8);
    /** 资源 → 上一次加层的 tick（加层间隔）。 */
    public final Map<String, Long> lastResourceGain = new HashMap<>();
    /** 定时效果 → 下一次检查的 tick。 */
    public final Map<String, Long> periodicNext = new HashMap<>();
    /** 临时属性窗口 → 到期 tick（新窗口覆盖旧窗口时，旧的到期不移除）。 */
    public final Map<String, Long> attributeWindows = new HashMap<>();

    /** 下一击加成（推进器）：效果与到期 tick。 */
    public record NextHit(EffectInstance inst, long until) {
    }

    public final List<NextHit> nextHits = new ArrayList<>();

    // ------------------------------------------------------------------ 调试

    public boolean trace;
    public Meter meter;

    public static final class Meter {
        public final long start;
        public final Map<String, Double> bySource = new HashMap<>();

        public Meter(long start) {
            this.start = start;
        }
    }

    // ------------------------------------------------------------------ 清空规则与存取

    public void onDeathOrRespawn(ServerPlayer player) {
        notices.clear();
        clear(CLEAR_ON_DEATH);
        windows.clear();
        nextExpiry = Long.MAX_VALUE;
        armed.clear();
        nextHits.clear();
        guards.clear();
        recordUntil = Long.MIN_VALUE;
        selfVulnerableUntil = Long.MIN_VALUE;
        shieldGranted = 0;
        shieldUntil = Long.MIN_VALUE;
        lastMeleeAttacker = null;
        clearCharge();
        TargetStates.clearOwner(player.getUUID(), CLEAR_ON_DEATH);
    }

    private void clearCharge() {
        chargeStorage = 0;
        chargeFloor = 0;
        saTick = NEVER;
        saFirstHitTick = NEVER;
        saProjectiles.clear();
        saFollowupActive = false;
    }

    public void onDimensionChange(ServerPlayer player) {
        notices.clear();
        clear(player, CLEAR_ON_DIMENSION);
        clearCharge();
        TargetStates.clearOwner(player.getUUID(), CLEAR_ON_DIMENSION);
    }

    public void onBladeChange(ServerPlayer player) {
        clear(player, CLEAR_ON_BLADE_CHANGE);
        clearCharge();
        TargetStates.clearOwner(player.getUUID(), CLEAR_ON_BLADE_CHANGE);
    }

    private void clear(int flag) {
        resources.values().removeIf(r -> (r.clearFlags & flag) != 0);
    }

    /** 清空资源，并去掉它们的显示图标。 */
    private void clear(ServerPlayer player, int flag) {
        resources.values().removeIf(r -> {
            if ((r.clearFlags & flag) == 0) return false;
            if (r.display != null) {
                MobEffect effect = ForgeRegistries.MOB_EFFECTS.getValue(Dlc3Data.get().location(r.display));
                if (effect != null) player.removeEffect(effect);
            }
            return true;
        });
    }

    public static void save(ServerPlayer player) {
        PlayerState state = STATES.get(player.getUUID());
        if (state == null) return;
        CompoundTag tag = new CompoundTag();
        state.resources.forEach((id, r) -> {
            if (r.persistent) {
                CompoundTag t = new CompoundTag();
                t.putInt("amount", r.amount);
                t.putInt("max", r.max);
                t.putInt("clear", r.clearFlags);
                tag.put(id, t);
            }
        });
        player.getPersistentData().put(NBT_KEY, tag);
    }

    public static void load(ServerPlayer player) {
        CompoundTag tag = player.getPersistentData().getCompound(NBT_KEY);
        PlayerState state = get(player);
        for (String id : tag.getAllKeys()) {
            CompoundTag t = tag.getCompound(id);
            Resource r = new Resource();
            r.amount = t.getInt("amount");
            r.max = t.getInt("max");
            r.clearFlags = t.getInt("clear");
            r.persistent = true;
            state.resources.put(id, r);
        }
    }
}

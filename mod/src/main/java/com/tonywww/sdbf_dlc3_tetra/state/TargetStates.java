package com.tonywww.sdbf_dlc3_tetra.state;

import it.unimi.dsi.fastutil.ints.Int2ObjectOpenHashMap;
import net.minecraft.world.entity.LivingEntity;

import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

/**
 * 目标身上的 DLC 标记与减益，按实体 id 存在内存里；目标死亡、离开或全部到期后清掉。
 * 标记记录施加者，效果只认本玩家施加的标记。
 */
public final class TargetStates {
    private static final Int2ObjectOpenHashMap<Target> BY_ENTITY = new Int2ObjectOpenHashMap<>();

    public static Target get(LivingEntity entity) {
        return get(entity.getId());
    }

    static Target get(int id) {
        Target target = BY_ENTITY.get(id);
        if (target == null) {
            target = new Target();
            BY_ENTITY.put(id, target);
        }
        return target;
    }

    public static Target peek(LivingEntity entity) {
        return BY_ENTITY.isEmpty() ? null : BY_ENTITY.get(entity.getId());
    }

    public static void remove(LivingEntity entity) {
        if (!BY_ENTITY.isEmpty()) BY_ENTITY.remove(entity.getId());
    }

    // ------------------------------------------------------------------ 独占标记：施加者 → 带这个标记的目标

    private record OwnerKey(String id, UUID owner) {
    }

    private static final Map<OwnerKey, java.util.Deque<Integer>> EXCLUSIVE = new HashMap<>();
    /** 标记 id → 清除时机（PlayerState.CLEAR_ON_*），由 apply_mark 的 clear 参数登记。 */
    private static final Map<String, Integer> CLEAR_FLAGS = new HashMap<>();
    private static int registeredFlags;

    /** 独占标记：一名玩家同一标记最多挂在 limit 个目标上，超出时去掉最早的。 */
    public static void claimExclusive(String id, UUID owner, LivingEntity target, int limit) {
        claimExclusive(id, owner, target.getId(), limit);
    }

    static void claimExclusive(String id, UUID owner, int targetId, int limit) {
        java.util.Deque<Integer> list = EXCLUSIVE.computeIfAbsent(new OwnerKey(id, owner), k -> new java.util.ArrayDeque<>());
        if (!list.isEmpty() && list.peekLast() == targetId && list.size() <= Math.max(1, limit)) return;
        list.remove(targetId);
        list.addLast(targetId);
        while (list.size() > Math.max(1, limit)) {
            Target old = BY_ENTITY.get(list.removeFirst().intValue());
            if (old != null) old.marks.remove(new Target.Key(id, owner));
        }
    }

    public static void registerClear(String id, int flags) {
        if (flags == 0) return;
        registeredFlags |= flags;
        CLEAR_FLAGS.merge(id, flags, (a, b) -> a | b);
    }

    /** 换刀、死亡、跨维度时：清掉这名玩家施加的、登记了对应时机的标记。 */
    public static void clearOwner(UUID owner, int flag) {
        if ((registeredFlags & flag) == 0) return;
        for (Target t : BY_ENTITY.values()) {
            if (t.marks.isEmpty()) continue;
            t.marks.keySet().removeIf(k -> k.owner().equals(owner) && (CLEAR_FLAGS.getOrDefault(k.id(), 0) & flag) != 0);
        }
        EXCLUSIVE.keySet().removeIf(k -> k.owner().equals(owner) && (CLEAR_FLAGS.getOrDefault(k.id(), 0) & flag) != 0);
    }

    /** 每 100 tick 由调度器调用：去掉全部到期的条目。 */
    public static void sweep(long now) {
        if (!BY_ENTITY.isEmpty()) BY_ENTITY.values().removeIf(t -> {
            t.expire(now);
            return t.isEmpty(now);
        });
        // 死亡、消耗、自然到期都可能让独占队列持有旧实体 id，避免长期保留离线玩家。
        if (!EXCLUSIVE.isEmpty()) EXCLUSIVE.entrySet().removeIf(entry -> {
            OwnerKey owner = entry.getKey();
            Target.Key key = new Target.Key(owner.id(), owner.owner());
            entry.getValue().removeIf(id -> {
                Target target = BY_ENTITY.get(id.intValue());
                return target == null || !target.marks.containsKey(key);
            });
            return entry.getValue().isEmpty();
        });
    }

    public static void clearAll() {
        BY_ENTITY.clear();
        EXCLUSIVE.clear();
        CLEAR_FLAGS.clear();
        registeredFlags = 0;
    }

    public static int size() {
        return BY_ENTITY.size();
    }

    public static final class Target {
        record Key(String id, UUID owner) {
        }

        public static final class Mark {
            public int stacks;
            public long until;
            /** 已兑现但保留到期（例如凝滞时碎冰兑现后的冻态）：条件照常成立，不能再兑现。 */
            public boolean spent;
            /** 上一次加层的 tick，用于按目标限速。 */
            public long lastAdd = Long.MIN_VALUE;
        }

        private final Map<Key, Mark> marks = new HashMap<>();
        /** 受到的全部伤害提高（取最大值），与到期时间。 */
        public double vulnerable;
        public long vulnerableUntil;
        /** 正在进行的持续掉血（效果 id:施加者）。 */
        public record DotKey(String effectId, UUID owner) {}
        public final java.util.Set<DotKey> dots = new java.util.HashSet<>();
        /** 裂甲超过上限的部分折成的直击增伤：施加者 → {增伤, 到期}。 */
        private final Map<UUID, double[]> shredOverflow = new HashMap<>();

        public void setShredOverflow(UUID owner, double bonus, int durationTicks, long now) {
            shredOverflow.put(owner, new double[]{bonus, now + durationTicks});
        }

        public double shredOverflow(UUID owner, long now) {
            double[] v = shredOverflow.get(owner);
            return v == null || v[1] <= now ? 0 : v[0];
        }

        /** 护甲降低比例（取最大值），与到期时间。 */
        public double armorShred;
        public long armorShredUntil;

        public int stacks(String id, UUID owner, long now) {
            Mark m = marks.get(new Key(id, owner));
            if (m == null || m.until <= now) return 0;
            return m.stacks;
        }

        /** 加层并刷新持续时间，返回加后的层数。 */
        public int add(String id, UUID owner, int stacks, int max, int durationTicks, long now) {
            return add(id, owner, stacks, max, durationTicks, 0, now);
        }

        /** 加层；intervalTicks &gt; 0 时同一施加者对这个目标每隔这么多 tick 才加一次，没加时返回 -1。 */
        public int add(String id, UUID owner, int stacks, int max, int durationTicks, int intervalTicks, long now) {
            Mark m = marks.computeIfAbsent(new Key(id, owner), k -> new Mark());
            if (m.until <= now) {
                m.stacks = 0;
                m.spent = false;
            }
            if (intervalTicks > 0 && m.lastAdd != Long.MIN_VALUE && now - m.lastAdd < intervalTicks) return -1;
            m.lastAdd = now;
            m.stacks = Math.min(max, m.stacks + stacks);
            m.until = now + durationTicks;
            return m.stacks;
        }

        /** 去掉标记（不论是否兑现过）。 */
        public void remove(String id, UUID owner) {
            marks.remove(new Key(id, owner));
        }

        /** 清除并返回层数；已兑现过的返回 0。keep 为 true 时不清除，只记为已兑现。 */
        public int consume(String id, UUID owner, long now, boolean keep) {
            Key key = new Key(id, owner);
            Mark m = marks.get(key);
            if (m == null || m.until <= now || m.spent) {
                if (m != null && m.until <= now) marks.remove(key);
                return 0;
            }
            if (keep) m.spent = true;
            else marks.remove(key);
            return m.stacks;
        }

        public int consume(String id, UUID owner, long now) {
            return consume(id, owner, now, false);
        }

        // ---------------------------------------------------------------- 控制的间隔（定身、浮空等，按种类记）

        private final Map<String, Long> controlReady = new HashMap<>();

        /** 这种控制现在能否施加；能时记下下一次可施加的 tick。 */
        public boolean tryControl(String kind, int intervalTicks, long now) {
            Long ready = controlReady.get(kind);
            if (ready != null && ready > now) return false;
            controlReady.put(kind, now + intervalTicks);
            return true;
        }

        public double vulnerable(long now) {
            return vulnerableUntil > now ? vulnerable : 0;
        }

        public double armorShred(long now) {
            return armorShredUntil > now ? armorShred : 0;
        }

        public void applyVulnerable(double pct, int durationTicks, long now) {
            if (vulnerableUntil <= now) vulnerable = 0;
            vulnerable = Math.max(vulnerable, pct);
            vulnerableUntil = Math.max(vulnerableUntil, now + durationTicks);
        }

        public void applyArmorShred(double pct, int durationTicks, long now) {
            if (armorShredUntil <= now) armorShred = 0;
            armorShred = Math.max(armorShred, pct);
            armorShredUntil = Math.max(armorShredUntil, now + durationTicks);
        }

        void expire(long now) {
            if (!marks.isEmpty()) marks.values().removeIf(m -> m.until <= now);
        }

        boolean isEmpty(long now) {
            if (!controlReady.isEmpty()) controlReady.values().removeIf(t -> t <= now);
            if (!shredOverflow.isEmpty()) shredOverflow.values().removeIf(v -> v[1] <= now);
            return marks.isEmpty() && vulnerableUntil <= now && armorShredUntil <= now && controlReady.isEmpty()
                    && dots.isEmpty() && shredOverflow.isEmpty();
        }

        public Map<String, Integer> describe(long now) {
            Map<String, Integer> out = new HashMap<>();
            marks.forEach((k, m) -> {
                if (m.until > now) out.merge(k.id(), m.stacks, Integer::sum);
            });
            return out;
        }
    }

    private TargetStates() {
    }
}

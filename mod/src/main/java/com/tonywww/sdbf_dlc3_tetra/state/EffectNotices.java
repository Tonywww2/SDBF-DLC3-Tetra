package com.tonywww.sdbf_dlc3_tetra.state;

import it.unimi.dsi.fastutil.objects.Object2LongOpenHashMap;

import java.util.ArrayList;
import java.util.List;

/** 每名玩家独立的短日志。只在服务端主线程写入，不影响战斗的冷却或触发记录。 */
public final class EffectNotices {
    public static final int LIMIT = 4;
    public static final int MAX_NAME = 96;
    private final Object2LongOpenHashMap<String> last = new Object2LongOpenHashMap<>();
    private final ArrayList<String> pending = new ArrayList<>(LIMIT);

    public void add(String name, long now) {
        if (name == null || name.isBlank() || name.length() > MAX_NAME) return;
        if (now - last.getOrDefault(name, PlayerState.NEVER) < 20) return;
        last.put(name, now);
        if (pending.size() == LIMIT) pending.remove(0);
        pending.add(name);
    }

    public List<String> drain() {
        if (pending.isEmpty()) return List.of();
        List<String> batch = List.copyOf(pending);
        pending.clear();
        return batch;
    }

    public void clear() {
        pending.clear();
        last.clear();
    }
}

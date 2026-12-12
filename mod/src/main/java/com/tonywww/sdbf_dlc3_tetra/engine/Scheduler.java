package com.tonywww.sdbf_dlc3_tetra.engine;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import com.tonywww.sdbf_dlc3_tetra.state.TargetStates;
import it.unimi.dsi.fastutil.longs.Long2ObjectOpenHashMap;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.server.ServerStoppedEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;

import java.util.ArrayList;
import java.util.List;

/**
 * 按 tick 分桶的调度器：延迟伤害、分跳伤害、窗口与标记到期都放进来，每 tick 只处理到期的桶。
 * 不给玩家或实体挂 tick 处理器。
 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID)
public final class Scheduler {
    private static final Long2ObjectOpenHashMap<List<Runnable>> TASKS = new Long2ObjectOpenHashMap<>();
    private static long now;

    /** 当前服务端 tick（全部冷却、持续时间都用它计时）。 */
    public static long now() {
        return now;
    }

    public static void schedule(int delayTicks, Runnable task) {
        long at = now + Math.max(1, delayTicks);
        List<Runnable> bucket = TASKS.get(at);
        if (bucket == null) {
            bucket = new ArrayList<>(2);
            TASKS.put(at, bucket);
        }
        bucket.add(task);
    }

    @SubscribeEvent
    public static void onServerTick(TickEvent.ServerTickEvent event) {
        if (event.phase == TickEvent.Phase.START) {
            now = event.getServer().getTickCount();
            return;
        }
        runDue();
    }

    static void runDue() {
        List<Runnable> due = TASKS.isEmpty() ? null : TASKS.remove(now);
        if (due != null) {
            for (Runnable task : due) {
                try {
                    task.run();
                } catch (RuntimeException e) {
                    SdbfDlc3Tetra.LOGGER.error("DLC3 调度任务出错", e);
                }
            }
        }
        if (now % 100 == 0) {
            TargetStates.sweep(now);
            if (!TASKS.isEmpty()) TASKS.keySet().removeIf((long t) -> t < now);
        }
    }

    @SubscribeEvent
    public static void onServerStopped(ServerStoppedEvent event) {
        TASKS.clear();
        now = 0;
        TargetStates.clearAll();
        PlayerState.clearAll();
        ProfileCache.clear();
        AttributeApplier.clear();
    }

    private Scheduler() {
    }
}

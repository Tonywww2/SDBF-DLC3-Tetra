package com.tonywww.sdbf_dlc3_tetra.engine;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.state.TargetStates;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.server.ServerStoppedEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.server.ServerLifecycleHooks;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * 按 tick 分桶的调度器：延迟伤害、分跳伤害、窗口与标记到期都放进来，每 tick 只处理到期的桶。
 * 不给玩家或实体挂 tick 处理器。
 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID)
public final class Scheduler {
    private static final Map<Long, List<Runnable>> TASKS = new HashMap<>();
    private static long now;

    /** 当前服务端 tick（全部冷却、持续时间都用它计时）。 */
    public static long now() {
        return now;
    }

    public static void schedule(int delayTicks, Runnable task) {
        TASKS.computeIfAbsent(now + Math.max(1, delayTicks), k -> new ArrayList<>()).add(task);
    }

    @SubscribeEvent
    public static void onServerTick(TickEvent.ServerTickEvent event) {
        if (event.phase == TickEvent.Phase.START) {
            var server = ServerLifecycleHooks.getCurrentServer();
            if (server != null) now = server.getTickCount();
            return;
        }
        List<Runnable> due = TASKS.remove(now);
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
            TASKS.keySet().removeIf(t -> t < now);
        }
    }

    @SubscribeEvent
    public static void onServerStopped(ServerStoppedEvent event) {
        TASKS.clear();
    }

    private Scheduler() {
    }
}

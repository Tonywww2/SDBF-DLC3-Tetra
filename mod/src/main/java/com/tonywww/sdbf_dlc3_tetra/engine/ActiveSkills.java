package com.tonywww.sdbf_dlc3_tetra.engine;

import com.tonywww.sdbf_dlc3_tetra.effect.Conditions;
import com.tonywww.sdbf_dlc3_tetra.effect.EffectContext;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * 主动技能键：按下时释放当前可用的全部主动技能。
 * 效果数据 active = true，params.action 选处理器；可用 = 已装备、不在冷却、条件满足、处理器认为有作用对象。
 * 不可用的不进入冷却。各体系实装时用 {@link #register} 登记处理器。
 */
public final class ActiveSkills {
    public interface Handler {
        boolean available(EffectContext ctx, EffectInstance inst);

        void activate(EffectContext ctx, EffectInstance inst);
    }

    private static final Map<String, Handler> HANDLERS = new HashMap<>();

    public static void register(String action, Handler handler) {
        HANDLERS.put(action, handler);
    }

    public static void activateAll(ServerPlayer player) {
        com.tonywww.sdbf_dlc3_tetra.effect.EffectKinds.ensureLoaded();
        Loadout loadout = ProfileCache.get(player);
        PlayerState state = PlayerState.get(player);
        long now = Scheduler.now();
        EffectContext ctx = new EffectContext(player, null, null, loadout, state, now);
        List<String> used = new ArrayList<>();
        for (EffectInstance inst : loadout.actives) {
            if (!state.ready(inst.id(), now) || !Conditions.all(inst.def.conditions(), ctx)) continue;
            String action = inst.params().has("action") ? inst.params().get("action").getAsString() : "";
            Handler handler = HANDLERS.get(action);
            if (handler == null || !handler.available(ctx, inst)) continue;
            handler.activate(ctx, inst);
            state.notices.add(inst.def.name(), now);
            state.startCooldown(inst.id(), now, inst.def.cooldownSeconds());
            used.add(inst.def.name());
        }
        player.displayClientMessage(used.isEmpty()
                ? Component.translatable("message.sdbf_dlc3_tetra.active_none")
                : Component.translatable("message.sdbf_dlc3_tetra.active_used", String.join("、", used)), true);
    }

    private ActiveSkills() {
    }
}

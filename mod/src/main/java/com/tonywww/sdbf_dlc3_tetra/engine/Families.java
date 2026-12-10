package com.tonywww.sdbf_dlc3_tetra.engine;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerPlayer;

import java.util.List;

/**
 * 平衡调整方案（2026-12-09）的连段族：招式 → 族（entries.json 的 families），玩家的当前连段族，
 * 以及按「连段内」判定切换配装里分内外的数值。
 * 连段内的判定只用三种条件：combo_family（当前招式属于这些族；带 seconds 时为这些族的招式在这么多秒内出过）、
 * recent_entry、recent_dodge，只读玩家状态，不看目标。
 */
public final class Families {
    /** 招式所属的连段族；收招的 _end、_end2 等子状态归到所属招式；不在表里的（SA 等）为 null。 */
    public static String of(ResourceLocation combo) {
        if (combo == null) return null;
        var map = Dlc3Data.get().comboToFamily;
        String path = combo.getPath();
        String fam = map.get(path);
        if (fam != null) return fam;
        String base = path.replaceAll("_end\\d*$", "");
        return base.equals(path) ? null : map.get(base);
    }

    /** 出招或命中时记下这一招的连段族；不在表里的招式不改当前连段族。 */
    public static void observe(PlayerState state, ResourceLocation combo, long now) {
        String fam = of(combo);
        if (fam == null) return;
        state.comboFamily = fam;
        state.familyLast.put(fam, now);
    }

    public static boolean test(List<Dlc3Data.Condition> conditions, PlayerState state, long now) {
        for (Dlc3Data.Condition c : conditions) {
            if (!test(c, state, now)) return false;
        }
        return true;
    }

    public static boolean test(Dlc3Data.Condition c, PlayerState state, long now) {
        JsonObject p = c.params();
        return switch (c.type()) {
            case "combo_family" -> {
                long window = p.has("seconds") ? Math.round(p.get("seconds").getAsDouble() * 20) : -1;
                boolean any = false;
                for (JsonElement f : p.getAsJsonArray("families")) {
                    String fam = f.getAsString();
                    if (window < 0 ? fam.equals(state.comboFamily)
                            : now - state.familyLast.getOrDefault(fam, Long.MIN_VALUE / 2) <= window) {
                        any = true;
                        break;
                    }
                }
                yield any;
            }
            case "recent_entry" -> now - state.lastEntryHit.getOrDefault(p.get("entry").getAsString(), Long.MIN_VALUE / 2)
                    <= Math.round(p.get("seconds").getAsDouble() * 20);
            case "recent_dodge" -> now - state.lastDodge <= Math.round(p.get("seconds").getAsDouble() * 20);
            default -> false;
        };
    }

    /**
     * 按当前连段族给配装里分连段内外的效果取值；属性类的同时改写属性修饰（命中时取值）。
     * 每次入口事件、伤害结算与出招时调用，开销是几条效果的几个条件。
     */
    public static void refresh(ServerPlayer player, Loadout loadout, PlayerState state, long now) {
        for (EffectInstance inst : loadout.tuned) {
            boolean in = test(inst.tuning.family(), state, now);
            double v = in ? inst.valueIn : inst.valueOut;
            if (v == inst.value) continue;
            inst.value = v;
            if ("attribute".equals(inst.def.kind())) AttributeApplier.update(player, inst);
        }
    }

    private Families() {
    }
}

package com.tonywww.sdbf_dlc3_tetra.state;

import java.util.Map;
import java.util.UUID;

import static com.tonywww.sdbf_dlc3_tetra.engine.CombatProbe.check;

public final class StateProbe {
    public static void verify() throws Exception {
        UUID owner = new UUID(0, 1), other = new UUID(0, 2);
        TargetStates.clearAll();
        TargetStates.registerClear("mark", PlayerState.CLEAR_ON_BLADE_CHANGE);
        var target = TargetStates.get(1001);
        check(target.add("mark", owner, 2, 4, 20, 5, 1) == 2, "mark");
        check(target.add("mark", owner, 1, 4, 20, 5, 5) == -1, "throttle");
        check(target.add("mark", owner, 3, 4, 20, 5, 6) == 4, "cap");
        check(target.consume("mark", owner, 7, true) == 4 && target.consume("mark", owner, 7) == 0, "spent");
        target.add("mark", other, 1, 4, 20, 10);
        TargetStates.clearOwner(owner, PlayerState.CLEAR_ON_DEATH);
        check(target.stacks("mark", owner, 10) == 4, "unrelated clear flag");
        TargetStates.clearOwner(owner, PlayerState.CLEAR_ON_BLADE_CHANGE);
        check(target.stacks("mark", owner, 10) == 0 && target.stacks("mark", other, 10) == 1, "owner isolation");
        target.setShredOverflow(owner, 0.3, 10, 10);
        target.applyVulnerable(0.2, 20, 10);
        target.applyArmorShred(0.4, 30, 10);
        check(target.tryControl("test", 20, 10) && !target.tryControl("test", 20, 29), "control");
        TargetStates.sweep(30);
        check(target.armorShred(30) == 0.4 && target.shredOverflow(owner, 30) == 0 && target.vulnerable(30) == 0, "expiry");
        TargetStates.sweep(40);
        check(TargetStates.size() == 0, "empty target");

        for (int i = 0; i < 5000; i++) {
            var t = TargetStates.get(i);
            t.add("seal", owner, 1, 1, 20, 1);
            TargetStates.claimExclusive("seal", owner, i, 2);
            t.add("personal", new UUID(1, i), 1, 1, 10, 1);
            TargetStates.claimExclusive("personal", new UUID(1, i), i, 1);
        }
        TargetStates.sweep(11);
        check(TargetStates.size() == 2, "exclusive target count");
        check(TargetStates.get(4998).stacks("seal", owner, 11) == 1, "older of two");
        check(TargetStates.get(4999).stacks("seal", owner, 11) == 1, "newest of two");
        TargetStates.sweep(21);
        var field = TargetStates.class.getDeclaredField("EXCLUSIVE");
        field.setAccessible(true);
        check(TargetStates.size() == 0 && ((Map<?, ?>) field.get(null)).isEmpty(), "exclusive cleanup");
        TargetStates.clearAll();
    }
}

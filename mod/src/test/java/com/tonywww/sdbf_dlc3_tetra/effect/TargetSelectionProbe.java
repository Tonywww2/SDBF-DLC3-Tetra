package com.tonywww.sdbf_dlc3_tetra.effect;

import com.tonywww.sdbf_dlc3_tetra.engine.CombatProbe;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Random;

public final class TargetSelectionProbe {
    private record Hit(int id, double distance) {}

    private static List<Hit> original(List<Hit> hits, int n) {
        return hits.stream().sorted(Comparator.comparingDouble(Hit::distance)).limit(Math.max(0, n)).toList();
    }

    public static void verify(boolean bench) {
        Random random = new Random(412);
        for (int length = 0; length <= 128; length++) {
            List<Hit> hits = new ArrayList<>();
            for (int i = 0; i < length; i++) hits.add(new Hit(i, random.nextInt(10)));
            for (int n = -1; n <= 20; n++) {
                var actual = TargetSelection.nearest(hits, n, Hit::distance);
                CombatProbe.check(actual.equals(original(hits, n)), "stable selection length=" + length + " n=" + n);
            }
        }
        if (!bench) return;
        List<List<Hit>> samples = new ArrayList<>();
        for (int i = 0; i < 64; i++) {
            List<Hit> hits = new ArrayList<>();
            for (int j = 0; j < 96; j++) hits.add(new Hit(j, random.nextDouble()));
            samples.add(hits);
        }
        CombatProbe.measure("sorted96", 20_000, i -> original(samples.get(i & 63), 3).hashCode());
        CombatProbe.measure("nearest96", 20_000,
                i -> TargetSelection.nearest(samples.get(i & 63), 3, Hit::distance).hashCode());
    }
}

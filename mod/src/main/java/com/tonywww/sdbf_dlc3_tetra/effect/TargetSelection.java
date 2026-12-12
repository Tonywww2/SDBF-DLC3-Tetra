package com.tonywww.sdbf_dlc3_tetra.effect;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.function.ToDoubleFunction;

/** 距离相同时保留世界查询顺序，与原有稳定排序一致。 */
final class TargetSelection {
    static <T> List<T> nearest(List<T> candidates, int limit, ToDoubleFunction<T> distance) {
        int n = Math.min(limit, candidates.size());
        if (n <= 0) return List.of();
        if (n == 1) {
            T best = candidates.get(0);
            double min = distance.applyAsDouble(best);
            for (int i = 1; i < candidates.size(); i++) {
                T next = candidates.get(i);
                double d = distance.applyAsDouble(next);
                if (Double.compare(d, min) < 0) {
                    min = d;
                    best = next;
                }
            }
            return List.of(best);
        }
        // 兼容数据包自定义的大范围上限，避免在 n 接近总数时进行二次方级别的移动。
        if (n > 16) return candidates.stream().sorted(Comparator.comparingDouble(distance)).limit(n).toList();

        List<T> best = new ArrayList<>(n);
        double[] distances = new double[n];
        for (T next : candidates) {
            double d = distance.applyAsDouble(next);
            int i = best.size();
            if (i == n && Double.compare(d, distances[n - 1]) >= 0) continue;
            if (i < n) best.add(next);
            while (i > 0 && Double.compare(d, distances[i - 1]) < 0) {
                if (i < n) {
                    distances[i] = distances[i - 1];
                    best.set(i, best.get(i - 1));
                }
                i--;
            }
            distances[i] = d;
            best.set(i, next);
        }
        return List.copyOf(best);
    }

    private TargetSelection() {
    }
}

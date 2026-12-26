package com.tonywww.sdbf_dlc3_tetra.client;

import com.tonywww.sdbf_dlc3_tetra.state.EffectNotices;

import java.util.ArrayList;
import java.util.List;

/** 最新一项靠近快捷栏。按游戏刻计时，暂停时保留当前日志。 */
final class EffectFeed {
    static final int LIFETIME = 80;
    private static final int FADE = 20;
    private final ArrayList<Line> lines = new ArrayList<>(EffectNotices.LIMIT);
    private int tick;

    record Line(String name, int start) {}

    void receive(List<String> names) {
        for (String name : names) {
            lines.removeIf(line -> line.name().equals(name));
            if (lines.size() == EffectNotices.LIMIT) lines.remove(0);
            lines.add(new Line(name, tick));
        }
    }

    void advance() {
        if (lines.isEmpty()) return;
        tick++;
        while (!lines.isEmpty() && tick - lines.get(0).start() >= LIFETIME) lines.remove(0);
    }

    void clear() {
        tick = 0;
        lines.clear();
    }

    List<Line> lines() {
        return lines;
    }

    float opacity(Line line, float partialTick) {
        return Math.max(0, Math.min(1, (LIFETIME - (tick - line.start()) - partialTick) / FADE));
    }
}

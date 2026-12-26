package com.tonywww.sdbf_dlc3_tetra.client;

import com.tonywww.sdbf_dlc3_tetra.state.EffectNotices;

import java.util.List;

import static com.tonywww.sdbf_dlc3_tetra.engine.CombatProbe.check;

public final class EffectFeedProbe {
    public static void verify() {
        EffectNotices queue = new EffectNotices();
        EffectFeed feed = new EffectFeed();
        for (int i = 0; i < 500; i++) queue.add("贯虹", i % 20);
        check(queue.drain().equals(List.of("贯虹")) && queue.drain().isEmpty(), "coalesce rapid hits");
        queue.add("贯虹", 20);
        queue.add("动力", 20);
        feed.receive(queue.drain());
        for (int i = 0; i < 40; i++) feed.advance();
        feed.receive(List.of("贯虹"));
        check(feed.lines().size() == 2 && feed.lines().get(1).name().equals("贯虹"), "refresh newest row");
        for (int i = 0; i < 30; i++) feed.advance();
        check(feed.opacity(feed.lines().get(0), 0) == 0.5f && feed.opacity(feed.lines().get(1), 0) == 1,
                "independent fade");
        for (int i = 0; i < 10; i++) feed.advance();
        check(feed.lines().size() == 1, "expired row");
        for (int i = 0; i < 40; i++) feed.advance();
        check(feed.lines().isEmpty(), "hide empty feed");
        for (int i = 0; i < 20; i++) queue.add("效果" + i, 100);
        feed.receive(queue.drain());
        check(feed.lines().size() == 4 && feed.lines().get(0).name().equals("效果16"), "bounded burst");
        feed.clear();
        queue.clear();
        check(feed.lines().isEmpty() && queue.drain().isEmpty(), "world reset");
        System.out.println("PASS effect HUD batching, refresh, overflow and fade");
    }
}

package com.tonywww.sdbf_dlc3_tetra.network;

import com.tonywww.sdbf_dlc3_tetra.state.EffectNotices;
import io.netty.buffer.Unpooled;
import net.minecraft.network.FriendlyByteBuf;
import java.util.List;

import static com.tonywww.sdbf_dlc3_tetra.engine.CombatProbe.check;

public final class EffectLogProbe {
    public static void verify() {
        FriendlyByteBuf buf = new FriendlyByteBuf(Unpooled.buffer());
        try {
            var batch = new Dlc3Network.EffectLog(List.of("狂痕", "超载", "流风", "幽静纹样 4 件"));
            batch.encode(buf);
            check(batch.equals(Dlc3Network.EffectLog.decode(buf)) && !buf.isReadable(), "HUD packet round-trip");
            buf.writeByte(EffectNotices.LIMIT + 1);
            try {
                Dlc3Network.EffectLog.decode(buf);
                throw new AssertionError("oversized HUD packet");
            } catch (IllegalArgumentException expected) {
                System.out.println("PASS effect log packet round-trip and bounds");
            }
        } finally {
            buf.release();
        }
    }
}

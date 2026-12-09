package com.tonywww.sdbf_dlc3_tetra.client;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.rift.RiftPearl;
import net.minecraft.ChatFormatting;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.event.entity.player.ItemTooltipEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;

import java.util.ArrayList;
import java.util.List;

/** 裂隙珍珠的物品提示：核心与剩余次数、其他档的剩余次数、超频、稳定器、探针或坚冰之炬，列表风格。 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID, value = Dist.CLIENT)
public final class RiftTooltip {
    private static final String[] ROMAN = {"", "I", "II", "III", "IV", "V"};
    private static final String K = "tooltip.sdbf_dlc3_tetra.rift.";

    @SubscribeEvent
    public static void onTooltip(ItemTooltipEvent event) {
        ItemStack stack = event.getItemStack();
        if (!RiftPearl.is(stack)) return;
        RiftPearl.Info info = RiftPearl.read(stack);
        List<Component> lines = event.getToolTip();
        if (info == null) {
            lines.add(line("no_core"));
            return;
        }
        lines.add(Component.translatable(K + "core", ROMAN[info.tier()], RiftPearl.charges(stack, info.tier(), info.cap()),
                info.cap()).withStyle(ChatFormatting.LIGHT_PURPLE));
        CompoundTag tag = stack.getTagElement("sdbf_rift");
        if (tag != null) {
            List<String> others = new ArrayList<>();
            for (int t = 1; t <= 4; t++) {
                if (t == info.tier() || (tag.getInt("reg") & (1 << t)) == 0) continue;
                others.add(ROMAN[t] + " " + tag.getInt("c" + t));
            }
            if (!others.isEmpty()) lines.add(Component.translatable(K + "others", String.join("｜", others)).withStyle(ChatFormatting.GRAY));
        }
        if (info.overclock() > 0) lines.add(Component.translatable(K + "overclock", ROMAN[info.overclock()]).withStyle(ChatFormatting.GRAY));
        if (info.stabHealth() > 0) lines.add(Component.translatable(K + "stab_health", pct(info.stabHealth())).withStyle(ChatFormatting.GRAY));
        if (info.stabAttack() > 0) lines.add(Component.translatable(K + "stab_attack", pct(info.stabAttack())).withStyle(ChatFormatting.GRAY));
        if (info.stabTime() > 0) lines.add(Component.translatable(K + "stab_time", info.stabTime()).withStyle(ChatFormatting.GRAY));
        if (info.probe() != RiftPearl.Probe.NONE) {
            lines.add(Component.translatable(K + "probe." + info.probe().name().toLowerCase()).withStyle(ChatFormatting.GRAY));
        }
        if (info.torch()) lines.add(line("torch"));
        lines.add(Component.translatable(info.torch() ? K + "use_torch" : K + "use").withStyle(ChatFormatting.DARK_GRAY));
    }

    private static Component line(String key) {
        return Component.translatable(K + key).withStyle(ChatFormatting.GRAY);
    }

    private static String pct(double v) {
        return String.format("%.1f", v * 100);
    }

    private RiftTooltip() {
    }
}

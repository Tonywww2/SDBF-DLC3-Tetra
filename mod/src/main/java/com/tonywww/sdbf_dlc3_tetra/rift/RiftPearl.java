package com.tonywww.sdbf_dlc3_tetra.rift;

import net.minecraft.nbt.CompoundTag;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.registries.ForgeRegistries;
import se.mickelus.tetra.effect.ItemEffect;
import se.mickelus.tetra.items.modular.IModularItem;
import se.mickelus.tetra.module.ItemModule;
import se.mickelus.tetra.module.ItemModuleMajor;
import se.mickelus.tetra.module.data.VariantData;

/**
 * 读裂隙珍珠：核心的档与次数上限、超频、稳定器、探针或坚冰之炬都从 Tetra 模块读（客户端的物品提示也能用）；
 * 各档的剩余次数记在物品 NBT 的 sdbf_rift 下。
 */
public final class RiftPearl {
    public static final ResourceLocation ID = new ResourceLocation("sdbf_dlc3_tetra", "rift_pearl");
    public static final String CORE = "rift_pearl/core", STABILIZER = "rift_pearl/stabilizer", PROBE = "rift_pearl/probe";
    public static final String TORCH_MODULE = "rift_pearl/torch", OVERCLOCK = "rift_pearl/overclock";
    static final String TAG = "sdbf_rift";

    private static final ItemEffect TIER = ItemEffect.get("dlc3_tier");
    private static final ItemEffect CAP = ItemEffect.get("dlc3_rift_cap");
    private static final ItemEffect STAB_HEALTH = ItemEffect.get("dlc3_rift_stab_health");
    private static final ItemEffect STAB_ATTACK = ItemEffect.get("dlc3_rift_stab_attack");
    private static final ItemEffect STAB_TIME = ItemEffect.get("dlc3_rift_stab_time");
    private static final ItemEffect PROBE_TYPE = ItemEffect.get("dlc3_rift_probe");

    public enum Probe { NONE, WAVE, COUNT, SWAP }

    /**
     * 珍珠的配置。stabHealth、stabAttack 为降幅（0.05 即 5%），stabTime 为每波延长的秒数。
     */
    public record Info(int tier, int cap, int overclock, double stabHealth, double stabAttack, int stabTime,
                       Probe probe, boolean torch) {
    }

    public static boolean is(ItemStack stack) {
        return !stack.isEmpty() && ID.equals(ForgeRegistries.ITEMS.getKey(stack.getItem()));
    }

    public static Info read(ItemStack stack) {
        if (!is(stack) || !(stack.getItem() instanceof IModularItem item)) return null;
        ItemModule core = item.getModuleFromSlot(stack, CORE);
        if (core == null) return null;
        VariantData cv = core.getVariantData(stack);
        int tier = level(cv, TIER);
        if (tier <= 0) return null;
        int overclock = core instanceof ItemModuleMajor major ? Math.max(0, major.getImprovementLevel(stack, OVERCLOCK)) : 0;
        double health = 0, attack = 0;
        int time = 0;
        ItemModule stab = item.getModuleFromSlot(stack, STABILIZER);
        if (stab != null) {
            VariantData sv = stab.getVariantData(stack);
            health = level(sv, STAB_HEALTH) / 1000.0;
            attack = level(sv, STAB_ATTACK) / 1000.0;
            time = level(sv, STAB_TIME);
        }
        Probe probe = Probe.NONE;
        boolean torch = false;
        ItemModule p = item.getModuleFromSlot(stack, PROBE);
        if (p != null) {
            if (TORCH_MODULE.equals(p.getKey())) {
                torch = true;
            } else {
                probe = switch (level(p.getVariantData(stack), PROBE_TYPE)) {
                    case 1 -> Probe.WAVE;
                    case 2 -> Probe.COUNT;
                    case 3 -> Probe.SWAP;
                    default -> Probe.NONE;
                };
            }
        }
        return new Info(tier, Math.max(1, level(cv, CAP)), overclock, health, attack, time, probe, torch);
    }

    private static int level(VariantData v, ItemEffect effect) {
        return v == null || v.effects == null ? 0 : v.effects.getLevel(effect);
    }

    private static CompoundTag data(ItemStack stack) {
        return stack.getOrCreateTagElement(TAG);
    }

    private static boolean registered(ItemStack stack, int tier) {
        CompoundTag t = stack.getTagElement(TAG);
        return t != null && (t.getInt("reg") & (1 << tier)) != 0;
    }

    /** 该档的剩余次数；还没登记的核心算作首次施工的 1 次。 */
    public static int charges(ItemStack stack, int tier, int cap) {
        CompoundTag t = stack.getTagElement(TAG);
        int stored = t == null ? 0 : t.getInt("c" + tier);
        return registered(stack, tier) ? stored : Math.min(cap, stored + 1);
    }

    /** 首次用到某档核心时登记 1 次（文档第 1 节：首次施工登记 1 次）。 */
    public static void register(ItemStack stack, int tier, int cap) {
        if (registered(stack, tier)) return;
        CompoundTag t = data(stack);
        t.putInt("reg", t.getInt("reg") | (1 << tier));
        t.putInt("c" + tier, Math.min(cap, t.getInt("c" + tier) + 1));
    }

    public static void setCharges(ItemStack stack, int tier, int value) {
        data(stack).putInt("c" + tier, Math.max(0, value));
    }

    /** 坚冰之炬的复战目标（地区首领表里的序号）。 */
    public static int target(ItemStack stack) {
        CompoundTag t = stack.getTagElement(TAG);
        return t == null ? 0 : t.getInt("target");
    }

    public static void setTarget(ItemStack stack, int index) {
        data(stack).putInt("target", index);
    }

    private RiftPearl() {
    }
}

package com.tonywww.sdbf_dlc3_tetra.effect;

import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.engine.EffectInstance;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import net.minecraft.server.level.ServerPlayer;
import net.minecraftforge.common.capabilities.ForgeCapabilities;
import net.minecraftforge.energy.IEnergyStorage;

/**
 * 效果的付费（params.cost、params.food_cost）：先判付得起，生效后再扣。
 * <ul>
 *   <li>cost {id, amount}：扣玩家资源的固定层数（动力、营养、招魂凭证），不够就不生效；</li>
 *   <li>配装有「资源 id.fe_cost」修正时（动力核心的电机），每次另扣主手刀上的 FE（Forge 能量接口，FluxOfTetra 的通量注入），
 *       FE 不够同样不生效；</li>
 *   <li>food_cost：扣饥饿值（恶性刃）。</li>
 * </ul>
 * cost.defer 为真时（推进器）触发时不扣，等下一击生效时再付。
 */
public final class Costs {
    public static boolean canPay(EffectContext ctx, EffectInstance inst) {
        return canPay(ctx.player(), ctx.state(), ctx.loadout(), inst.params(), ctx.now());
    }

    public static boolean canPay(ServerPlayer player, PlayerState state, com.tonywww.sdbf_dlc3_tetra.engine.Loadout loadout,
                                 JsonObject p, long now) {
        if (p.has("cost")) {
            JsonObject c = p.getAsJsonObject("cost");
            String id = c.get("id").getAsString();
            if (state.resource(id, now) < amount(c)) return false;
            int fe = (int) Math.round(loadout.modifier(id, "fe_cost"));
            if (fe > 0 && bladeEnergy(player) < fe) return false;
        }
        if (p.has("food_cost") && player.getFoodData().getFoodLevel() < p.get("food_cost").getAsInt()) return false;
        if (p.has("xp_cost") && player.totalExperience < p.get("xp_cost").getAsInt()) return false;
        if (p.has("item_cost")) {
            JsonObject c = p.getAsJsonObject("item_cost");
            var item = net.minecraftforge.registries.ForgeRegistries.ITEMS.getValue(
                    Dlc3Data.get().location(c.get("item").getAsString()));
            if (item == null || player.getInventory().countItem(item) < amount(c)) return false;
        }
        return true;
    }

    public static void pay(EffectContext ctx, EffectInstance inst) {
        pay(ctx.player(), ctx.state(), ctx.loadout(), inst.params(), ctx.now());
    }

    public static void pay(ServerPlayer player, PlayerState state, com.tonywww.sdbf_dlc3_tetra.engine.Loadout loadout,
                           JsonObject p, long now) {
        if (p.has("cost")) {
            JsonObject c = p.getAsJsonObject("cost");
            String id = c.get("id").getAsString();
            state.consumeResource(id, amount(c), now);
            int fe = (int) Math.round(loadout.modifier(id, "fe_cost"));
            if (fe > 0) {
                player.getMainHandItem().getCapability(ForgeCapabilities.ENERGY).ifPresent(e -> e.extractEnergy(fe, false));
            }
            EffectKinds.refreshResourceDisplay(player, state, id);
        }
        if (p.has("xp_cost")) player.giveExperiencePoints(-p.get("xp_cost").getAsInt());    // 回响衬：扣经验点
        if (p.has("food_cost")) {
            var food = player.getFoodData();
            food.setFoodLevel(Math.max(0, food.getFoodLevel() - p.get("food_cost").getAsInt()));
        }
        if (p.has("item_cost")) {
            // 从背包扣物品（奢侈打击：1 个金粒）
            JsonObject c = p.getAsJsonObject("item_cost");
            var item = net.minecraftforge.registries.ForgeRegistries.ITEMS.getValue(
                    Dlc3Data.get().location(c.get("item").getAsString()));
            int left = amount(c);
            var inv = player.getInventory();
            for (int i = 0; i < inv.getContainerSize() && left > 0; i++) {
                var stack = inv.getItem(i);
                if (stack.is(item)) {
                    int take = Math.min(left, stack.getCount());
                    stack.shrink(take);
                    left -= take;
                }
            }
        }
    }

    /** 付费是否推迟到下一击（推进器）。 */
    public static boolean deferred(JsonObject p) {
        return p.has("cost") && p.getAsJsonObject("cost").has("defer") && p.getAsJsonObject("cost").get("defer").getAsBoolean();
    }

    private static int amount(JsonObject c) {
        return c.has("amount") ? c.get("amount").getAsInt() : 1;
    }

    private static int bladeEnergy(ServerPlayer player) {
        return player.getMainHandItem().getCapability(ForgeCapabilities.ENERGY)
                .map(IEnergyStorage::getEnergyStored).orElse(0);
    }

    private Costs() {
    }
}

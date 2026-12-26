package com.tonywww.sdbf_dlc3_tetra.engine;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.damage.DamageKind;
import com.tonywww.sdbf_dlc3_tetra.damage.DerivedDamage;
import com.tonywww.sdbf_dlc3_tetra.state.PlayerState;
import com.tonywww.sdbf_dlc3_tetra.network.Dlc3Network;
import com.tonywww.sdbf_dlc3_tetra.state.TargetStates;
import com.tonywww.slashblade_sendims.api.ComboHitContext;
import com.tonywww.slashblade_sendims.api.leader.event.LeaderParriedEvent;
import com.tonywww.slashblade_sendims.events.SprintDodgeSuccessEvent;
import com.tonywww.slashblade_sendims.events.SuperSlashArtsReleaseEvent;
import mods.flammpfeil.slashblade.capability.slashblade.ISlashBladeState;
import mods.flammpfeil.slashblade.event.SlashBladeEvent;
import mods.flammpfeil.slashblade.item.ItemSlashBlade;
import mods.flammpfeil.slashblade.slasharts.SlashArts;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraftforge.event.entity.EntityJoinLevelEvent;
import net.minecraftforge.event.entity.living.LivingDamageEvent;
import net.minecraftforge.event.entity.living.LivingDeathEvent;
import net.minecraftforge.event.entity.living.LivingHurtEvent;
import net.minecraftforge.eventbus.api.EventPriority;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;

/**
 * 事件统一入口：每种游戏事件一个处理器，第一步做最便宜的排除，再按配装分发到入口 E01–E19。
 * 可取消的事件用最低优先级订阅且不接收已取消的，排在主包与 SenDims 的判定之后。
 * 引擎造成的派生伤害期间（{@link DerivedDamage#active()}）不触发入口。
 */
@Mod.EventBusSubscriber(modid = SdbfDlc3Tetra.MOD_ID)
public final class EventRouter {
    /** 一轮幻影剑：首个命中后这么多 tick 内的命中算同一轮。 */
    private static final int VOLLEY_TICKS = 20;

    // ------------------------------------------------------------------ 拔刀剑

    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void onBladeHit(SlashBladeEvent.HitEvent event) {
        if (DerivedDamage.active() || !(event.getUser() instanceof ServerPlayer player)) return;
        PlayerState state = PlayerState.get(player);
        Loadout loadout = ProfileCache.peek(player);
        if (loadout.isEmpty() && !state.trace) return;
        ISlashBladeState blade = event.getSlashBladeState();
        syncAction(state, blade);
        ResourceLocation combo = hitCombo(player, blade);
        Families.observe(state, combo, Scheduler.now());
        String entry = EntryResolver.entry(combo);
        if (state.trace) EffectRuntime.trace(player, state, "命中 " + combo + " → " + (entry == null ? "无入口" : entry));
        LivingEntity target = event.getTarget();
        EffectRuntime.fire(player, target, "E01", loadout, state);
        if (entry != null) EffectRuntime.fire(player, target, entry, loadout, state);
        long now = Scheduler.now();
        state.lastEntryHit.put("E01", now);
        if (entry != null) state.lastEntryHit.put(entry, now);
    }

    /**
     * 出招（每次斩击）：记下这一招的连段族，并按它切换分连段内外的数值（属性类的改写属性修饰），
     * 让这一招的命中按新的连段族结算（平衡调整方案）。
     */
    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void onDoSlash(SlashBladeEvent.DoSlashEvent event) {
        if (DerivedDamage.active() || !(event.getUser() instanceof ServerPlayer player)) return;
        Loadout loadout = ProfileCache.peek(player);
        if (loadout.tuned.isEmpty()) return;
        PlayerState state = PlayerState.get(player);
        long now = Scheduler.now();
        Families.observe(state, event.getSlashBladeState().getComboSeq(), now);
        Families.refresh(player, loadout, state, now);
    }

    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void onSlashArt(SlashBladeEvent.PerformSlashArtEvent event) {
        if (!(event.getEntityLiving() instanceof ServerPlayer player) || event.getType() == SlashArts.ArtsType.Fail) return;
        Loadout loadout = ProfileCache.peek(player);
        PlayerState state = PlayerState.get(player);
        ChargeTracker.onSlashArt(player, event, loadout, state);
        if (state.trace) EffectRuntime.trace(player, state, "SA " + event.getComboState() + "（" + event.getType() + "） → E13");
        if (!loadout.isEmpty() || state.trace) EffectRuntime.fire(player, null, "E13", loadout, state);
    }

    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void onProjectileSpawn(EntityJoinLevelEvent event) {
        if (!event.getLevel().isClientSide() && !event.loadedFromDisk()) ChargeTracker.recordProjectile(event.getEntity());
    }

    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void onSuperSlashArt(SuperSlashArtsReleaseEvent event) {
        route(event.getPlayer(), null, "E14", "超 SA");
    }

    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void onSummonedSwordHit(SlashBladeEvent.SummonedSwordOnHitEntityEvent event) {
        if (DerivedDamage.active() || !(event.getSummonedSword().getShooter() instanceof ServerPlayer player)) return;
        if (!(event.getTarget() instanceof LivingEntity target)) return;
        PlayerState state = PlayerState.get(player);
        long now = Scheduler.now();
        if (now - state.volleyStart > VOLLEY_TICKS) {
            state.volleyStart = now;
            state.volleyEntryFired = false;
        }
        if (state.volleyEntryFired) return;
        state.volleyEntryFired = true;
        route(player, target, "E15", "一轮幻影剑首中");
    }

    // ------------------------------------------------------------------ SenDims

    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void onDodge(SprintDodgeSuccessEvent event) {
        Entity attacker = event.getAttacker();
        if (event.getPlayer() != null) PlayerState.get(event.getPlayer()).lastDodge = Scheduler.now();
        route(event.getPlayer(), attacker instanceof LivingEntity living ? living : null, "E16", "闪避成功");
    }

    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void onParried(LeaderParriedEvent event) {
        if (event.getActor() instanceof ServerPlayer player) {
            route(player, event.getTarget(), "E18", "招架破防");
        }
    }

    // ------------------------------------------------------------------ 伤害与击杀

    /** 输出侧（护甲前）：易伤、增益窗口、并入命中，以及执行上膛的效果。 */
    @SubscribeEvent(priority = EventPriority.LOW)
    public static void onLivingHurt(LivingHurtEvent event) {
        LivingEntity victim = event.getEntity();
        if (victim.level().isClientSide()) return;
        long now = Scheduler.now();
        float amount = event.getAmount();
        TargetStates.Target target = TargetStates.peek(victim);
        if (target != null) {
            amount *= (float) (1 + target.vulnerable(now));
        }
        if (!DerivedDamage.active() && event.getSource().getEntity() instanceof ServerPlayer player && player != victim) {
            Loadout loadout = ProfileCache.peek(player);
            if (!loadout.isEmpty()) {
                PlayerState state = PlayerState.get(player);
                var blade = player.getMainHandItem().getCapability(ItemSlashBlade.BLADESTATE).orElse(null);
                ResourceLocation combo = blade != null ? hitCombo(player, blade) : null;
                if (combo != null) Families.observe(state, combo, now);
                Families.refresh(player, loadout, state, now);
                double shredOverflow = target == null ? 0 : target.shredOverflow(player.getUUID(), now);
                double followup = amount > 0 ? ChargeTracker.followupBonus(player, event.getSource(), loadout, state, now) : 0;
                amount *= (float) (1 + state.damageBonus(now, true) + EffectRuntime.conditionalBonus(player, victim, loadout, state, now, false)
                        + followup + shredOverflow);
                if (blade != null) {
                    syncAction(state, blade);
                    if (loadout.hasMerges()) {
                        String entry = EntryResolver.entry(combo);
                        amount *= (float) EffectRuntime.mergeMultiplier(player, victim, entry, loadout, state, amount);
                    }
                }
                if (event.getSource().getDirectEntity() == player) {
                    amount *= (float) EffectRuntime.nextHitMultiplier(player, victim, loadout, state, amount);
                }
                EffectRuntime.onDirectHit(player, victim, loadout, state);
            }
        }
        event.setAmount(amount);
    }

    /** 承伤侧（护甲后）：DLC 减免与护盾，然后是 E17 受击；另给 /dlc3 meter 记账。 */
    @SubscribeEvent(priority = EventPriority.LOW)
    public static void onLivingDamage(LivingDamageEvent event) {
        LivingEntity victim = event.getEntity();
        if (victim.level().isClientSide()) return;
        DamageSource source = event.getSource();
        if (source.getEntity() instanceof ServerPlayer attacker && attacker != victim) {
            PlayerState.Meter meter = PlayerState.get(attacker).meter;
            if (meter != null) {
                DamageKind kind = DerivedDamage.currentKind();
                meter.bySource.merge(kind == null ? "direct" : kind.id(), (double) event.getAmount(), Double::sum);
            }
        }
        if (!(victim instanceof ServerPlayer player)) return;
        Loadout loadout = ProfileCache.peek(player);
        if (loadout.isEmpty()) return;
        PlayerState state = PlayerState.get(player);
        long now = Scheduler.now();
        float amount = event.getAmount() * (float) (1 - EffectRuntime.defenseReduction(source, loadout, state, now, player));
        boolean hostile = source.getEntity() instanceof LivingEntity a && a != player && !(a instanceof Player);
        state.lastHurtTick = now;
        if (state.petrifyUntil > now) amount *= (float) (1 - state.petrifyValue);      // 石像之心
        if (hostile) {
            // 勋章证印：每隔一段时间完全格挡一次敌对直接伤害
            EffectInstance block = loadout.firstOfKind("periodic_block");
            if (block != null && state.blockReadyAt <= now && amount > 0) {
                amount = 0;
                state.blockReadyAt = now + Math.round(block.value * 20);
                state.notices.add(block.def.name(), now);
            }
        }
        if (hostile && !state.guards.isEmpty()) {
            // 一次性减伤（守护核心、护持、护心、砺护）：窗口内的下一次敌对直接伤害，各自独立
            for (double[] g : state.guards.values()) {
                if (g[1] > now) amount *= (float) (1 - g[0]);
            }
            state.guards.clear();
        }
        if (hostile && state.selfVulnerableUntil > now) amount *= (float) (1 + state.selfVulnerable);
        if (hostile && state.recordUntil > now) state.recordSum += amount;
        event.setAmount(amount);
        state.lastHurtAmount = amount;
        if (amount > 0 && !DerivedDamage.active() && source.getEntity() instanceof LivingEntity attacker
                && attacker != player && !(attacker instanceof Player)) {
            state.lastHostileAttacker = attacker.getUUID();
            EffectRuntime.fire(player, attacker, "E17", loadout, state, source);
            state.lastHostileHit = now;
            if (source.getDirectEntity() == attacker && !source.is(net.minecraft.tags.DamageTypeTags.IS_PROJECTILE)) {
                state.lastMeleeAttacker = attacker.getUUID();
                state.lastMeleeAmount = amount;
                state.lastMeleeTick = now;
            }
        }
    }

    /** 白垩胸针：受到的治疗降低。 */
    @SubscribeEvent(priority = EventPriority.LOW)
    public static void onHeal(net.minecraftforge.event.entity.living.LivingHealEvent event) {
        if (!(event.getEntity() instanceof ServerPlayer player)) return;
        EffectInstance penalty = ProfileCache.peek(player).firstOfKind("heal_penalty");
        if (penalty != null) event.setAmount(event.getAmount() * (float) (1 - penalty.value));
    }

    /**
     * 十字吊坠：有害状态加到玩家身上之前，按吊坠选定的状态缩短持续时间（几枚章片选同一状态时取最大的缩短）。
     * 无限时长与 1 刻以内的状态不处理。
     */
    @SubscribeEvent(priority = EventPriority.LOW)
    public static void onEffectAdded(net.minecraftforge.event.entity.living.MobEffectEvent.Added event) {
        if (!(event.getEntity() instanceof ServerPlayer player)) return;
        net.minecraft.world.effect.MobEffectInstance added = event.getEffectInstance();
        if (added.getEffect().getCategory() != net.minecraft.world.effect.MobEffectCategory.HARMFUL
                || added.isInfiniteDuration() || added.getDuration() <= 1) return;
        Loadout loadout = ProfileCache.peek(player);
        if (!loadout.hasKind("effect_shorten")) return;
        ResourceLocation id = net.minecraftforge.registries.ForgeRegistries.MOB_EFFECTS.getKey(added.getEffect());
        if (id == null) return;
        EffectInstance strongest = null;
        String key = id.toString();
        for (EffectInstance inst : loadout.ofKind("effect_shorten")) {
            if (key.equals(inst.params().get("effect").getAsString())
                    && inst.value > (strongest == null ? 0 : strongest.value)) strongest = inst;
        }
        if (strongest == null) return;
        int shorter = Math.max(1, (int) Math.round(added.getDuration() * (1 - Math.min(strongest.value, 0.9))));
        if (shorter >= added.getDuration()) return;
        ((com.tonywww.sdbf_dlc3_tetra.mixin.MobEffectInstanceAccessor) added)
                .sdbf_dlc3_tetra$setDuration(shorter);
        PlayerState.get(player).notices.add(strongest.def.name(), Scheduler.now());
    }

    /** 进食：按恢复的饥饿值加营养（活体）。 */
    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void onEat(net.minecraftforge.event.entity.living.LivingEntityUseItemEvent.Finish event) {
        if (!(event.getEntity() instanceof ServerPlayer player) || !event.getItem().isEdible()) return;
        Loadout loadout = ProfileCache.peek(player);
        if (loadout.isEmpty()) return;
        var food = event.getItem().getFoodProperties(player);
        if (food == null || food.getNutrition() <= 0) return;
        com.tonywww.sdbf_dlc3_tetra.effect.EffectKinds.onEat(player, loadout, PlayerState.get(player), food.getNutrition(),
                Scheduler.now());
    }

    /** 每秒一次的定时效果（活体支架、水息）。 */
    @SubscribeEvent
    public static void onPlayerTick(net.minecraftforge.event.TickEvent.PlayerTickEvent event) {
        if (event.phase != net.minecraftforge.event.TickEvent.Phase.END || !(event.player instanceof ServerPlayer player)
                || player.tickCount % 5 != 0) return;
        PlayerState existing = PlayerState.peek(player);
        if (existing != null) Dlc3Network.flushNotices(player, existing.notices);
        // 储能磨刀石的存量与溢出磨石的标记（与配装无关）
        if (player.tickCount % 20 == 0) com.tonywww.sdbf_dlc3_tetra.item.WhetstoneItem.tickStock(player);
        Loadout loadout = ProfileCache.peek(player);
        if (loadout.isEmpty()) return;
        PlayerState state = PlayerState.get(player);
        // 每 5 刻记一次位置（步骤卷轴「前 1 秒内移动过」）
        state.recentPositions.addLast(player.position());
        while (state.recentPositions.size() > 5) state.recentPositions.removeFirst();
        if (player.tickCount % 20 != 0) return;
        Families.refresh(player, loadout, state, Scheduler.now());
        com.tonywww.sdbf_dlc3_tetra.effect.EffectKinds.periodic(player, loadout, state, Scheduler.now());
    }

    /** 拾遗：本人直击击杀的普通掉落直接进背包，背包满时留在原地；首领掉落不吸。 */
    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void onDrops(net.minecraftforge.event.entity.living.LivingDropsEvent event) {
        if (!(event.getSource().getEntity() instanceof ServerPlayer player) || event.getSource().getDirectEntity() != player
                || DerivedDamage.active()) return;
        EffectInstance scavenge = ProfileCache.peek(player).firstOfKind("scavenge");
        if (scavenge == null || com.tonywww.sdbf_dlc3_tetra.effect.Conditions.isBoss(event.getEntity())) return;
        event.getDrops().removeIf(item -> {
            var stack = item.getItem();
            int before = stack.getCount();
            player.getInventory().add(stack);
            if (stack.getCount() < before) PlayerState.get(player).notices.add(scavenge.def.name(), Scheduler.now());
            if (stack.isEmpty()) return true;
            item.setItem(stack);
            return false;
        });
    }

    /** 经验修复：击杀掉落经验时取最多 2 点，给主手刀修 3 点耐久（5 秒一次，刀满耐久时不取）。 */
    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void onExperienceDrop(net.minecraftforge.event.entity.living.LivingExperienceDropEvent event) {
        if (!(event.getAttackingPlayer() instanceof ServerPlayer player) || event.getDroppedExperience() <= 0) return;
        Loadout loadout = ProfileCache.peek(player);
        EffectInstance inst = loadout.firstOfKind("xp_repair");
        if (inst == null) return;
        PlayerState state = PlayerState.get(player);
        long now = Scheduler.now();
        var blade = player.getMainHandItem();
        if (!state.ready(inst.id(), now) || !blade.isDamageableItem() || blade.getDamageValue() <= 0) return;
        int taken = Math.min(2, event.getDroppedExperience());
        event.setDroppedExperience(event.getDroppedExperience() - taken);
        blade.setDamageValue(Math.max(0, blade.getDamageValue() - (taken >= 2 ? 3 : 2)));
        state.startCooldown(inst.id(), now, inst.def.cooldownSeconds());
        state.notices.add(inst.def.name(), now);
    }

    /** 掠夺（蓝色刚玉簇镶嵌）：击杀时按概率把抢夺等级 +1。 */
    @SubscribeEvent(priority = EventPriority.LOW)
    public static void onLooting(net.minecraftforge.event.entity.living.LootingLevelEvent event) {
        if (event.getDamageSource() == null || !(event.getDamageSource().getEntity() instanceof ServerPlayer player)) return;
        EffectInstance inst = ProfileCache.peek(player).firstOfKind("looting_chance");
        if (inst == null) return;
        double chance = inst.params().has("chance") ? inst.params().get("chance").getAsDouble() : 0.3;
        if (player.getRandom().nextDouble() < chance) {
            int extra = (int) Math.round(inst.value);
            event.setLootingLevel(event.getLootingLevel() + extra);
            if (extra > 0) PlayerState.get(player).notices.add(inst.def.name(), Scheduler.now());
        }
    }

    /** E19 击杀：击杀者为玩家（含其 DLC 派生伤害）；顺带清掉目标身上的标记。 */
    @SubscribeEvent(priority = EventPriority.LOWEST)
    public static void onDeath(LivingDeathEvent event) {
        LivingEntity victim = event.getEntity();
        if (victim.level().isClientSide()) return;
        if (event.getSource().getEntity() instanceof ServerPlayer player && player != victim && !(victim instanceof Player)) {
            PlayerState state = PlayerState.get(player);
            state.lastKill = Scheduler.now();
            Loadout loadout = ProfileCache.peek(player);
            if (!loadout.isEmpty() || state.trace) {
                EffectRuntime.trace(player, state, "击杀 → E19");
                EffectRuntime.fire(player, victim, "E19", loadout, state, event.getSource());
            }
        }
        TargetStates.remove(victim);
    }

    // ------------------------------------------------------------------ 工具

    private static void route(ServerPlayer player, LivingEntity target, String entry, String what) {
        if (player == null) return;
        PlayerState state = PlayerState.get(player);
        Loadout loadout = ProfileCache.peek(player);
        if (loadout.isEmpty() && !state.trace) return;
        if (state.trace) EffectRuntime.trace(player, state, what + " → " + entry);
        EffectRuntime.fire(player, target, entry, loadout, state);
    }

    /**
     * 这次命中所属的招式：斩击实体造成的命中取斩击生成时记下的招式（SenDims {@link ComboHitContext}），
     * 其余（召唤剑、SA 实体、直接挥砍等）取刀当前的招式。
     */
    private static ResourceLocation hitCombo(LivingEntity attacker, ISlashBladeState blade) {
        ResourceLocation combo = ComboHitContext.current(attacker);
        return combo != null ? combo : blade.getComboSeq();
    }

    /** 刀状态的「上次出招时间」变了就是新的一次动作，清空「首个有效直击」记录。 */
    private static void syncAction(PlayerState state, ISlashBladeState blade) {
        long key = blade.getLastActionTime();
        if (state.actionKey != key) {
            state.actionKey = key;
            state.firedThisAction.clear();
        }
    }

    private EventRouter() {
    }
}

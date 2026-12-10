package com.tonywww.sdbf_dlc3_tetra.effect;

import com.google.gson.JsonObject;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import com.tonywww.sdbf_dlc3_tetra.state.TargetStates;
import mods.flammpfeil.slashblade.capability.concentrationrank.CapabilityConcentrationRank;
import mods.flammpfeil.slashblade.capability.concentrationrank.IConcentrationRank;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.tags.TagKey;
import net.minecraft.world.entity.EntityType;

import java.util.List;

/**
 * 效果的触发条件。type 与参数：
 * target_burning；target_mark（id，min）；player_resource（id，min）；crouching；rank（min：S、SS、SSS）；
 * in_water_or_rain；target_airborne；player_airborne；low_health（below，最大生命比例）；night；boss；not_boss；
 * on_cooldown（id：另一效果正在冷却）；any（conditions：其中任一成立）；source_melee（触发的伤害是近战）；
 * sa_recent（seconds：上一次 SA 在这么多秒内）；target_effects（effects、min：目标身上至少几种列出的状态）；
 * health_above（min：玩家生命不低于最大生命的比例）；chance_attribute（attribute、scale：按玩家属性值 × scale 的概率成立）；
 * recent_kill、recent_dodge（seconds：上一次击杀、闪避成功在这么多秒内）；recent_entry（entry、seconds：本玩家上一次在该入口命中）；
 * food_level（min：饥饿值不低于）；nearby_enemies（radius、min：目标周围的敌人，含目标）；target_far（fraction：命中距离不小于触及 × fraction）；
 * durability_above（min：主手刀耐久比例不低于）；moved_recently（blocks、seconds：前这么多秒内移动过的距离）；
 * target_last_attacker（seconds：目标是这么多秒内最近一次打过本玩家的敌人）；recent_hostile_hit（seconds）；has_shield（DLC 吸收护盾还在）；
 * hp_after_hit_below（below：这次受伤后生命低于最大生命的比例，E17 用）；target_within（radius：目标在这么多格内）；
 * light_below（level：玩家所在位置的光照低于）；solo_enemy（radius：玩家周围恰好只有一个敌人，每秒判一次）；
 * combo_family（families：当前招式属于其中一族；带 seconds 时为这些族的招式在这么多秒内出过，见 engine.Families）；
 * recent_effect（id、seconds：另一效果在这么多秒内生效过）。
 */
public final class Conditions {
    public static boolean all(List<Dlc3Data.Condition> conditions, EffectContext ctx) {
        for (Dlc3Data.Condition c : conditions) {
            if (!test(c, ctx)) return false;
        }
        return true;
    }

    public static boolean test(Dlc3Data.Condition c, EffectContext ctx) {
        JsonObject p = c.params();
        ServerPlayer player = ctx.player();
        LivingEntity target = ctx.target();
        return switch (c.type()) {
            case "target_burning" -> target != null && target.isOnFire();
            case "target_mark" -> target != null && markStacks(ctx, p.get("id").getAsString()) >= min(p);
            case "player_resource" -> ctx.state().resource(p.get("id").getAsString(), ctx.now()) >= min(p);
            case "crouching" -> player.isShiftKeyDown();
            case "rank" -> rankLevel(player) >= rankLevel(p.get("min").getAsString());
            case "in_water_or_rain" -> player.isInWaterRainOrBubble();
            case "target_airborne" -> target != null && !target.onGround();
            case "player_airborne" -> !player.onGround();
            case "low_health" -> player.getHealth() < player.getMaxHealth() * p.get("below").getAsDouble();
            case "night" -> player.level().isNight();
            case "on_cooldown" -> !ctx.state().ready(p.get("id").getAsString(), ctx.now());
            case "any" -> {
                boolean any = false;
                for (com.google.gson.JsonElement e : p.getAsJsonArray("conditions")) {
                    JsonObject co = e.getAsJsonObject();
                    if (test(new Dlc3Data.Condition(co.get("type").getAsString(), co), ctx)) {
                        any = true;
                        break;
                    }
                }
                yield any;
            }
            case "source_melee" -> ctx.source() != null && ctx.source().getDirectEntity() != null
                    && ctx.source().getDirectEntity() == ctx.source().getEntity()
                    && !ctx.source().is(net.minecraft.tags.DamageTypeTags.IS_PROJECTILE);
            case "sa_recent" -> ctx.now() - ctx.state().saTick <= Math.round(p.get("seconds").getAsDouble() * 20);
            case "target_effects" -> target != null && EffectKinds.countEffects(target, p.getAsJsonArray("effects")) >= min(p);
            case "health_above" -> player.getHealth() >= player.getMaxHealth() * p.get("min").getAsDouble();
            case "chance_attribute" -> {
                var attr = net.minecraftforge.registries.ForgeRegistries.ATTRIBUTES.getValue(new ResourceLocation(p.get("attribute").getAsString()));
                double chance = attr == null || player.getAttribute(attr) == null ? 0 : player.getAttributeValue(attr);
                yield player.getRandom().nextDouble() < chance * (p.has("scale") ? p.get("scale").getAsDouble() : 1);
            }
            case "recent_kill" -> ctx.now() - ctx.state().lastKill <= ticks(p);
            case "recent_dodge" -> ctx.now() - ctx.state().lastDodge <= ticks(p);
            case "recent_entry" -> ctx.now() - ctx.state().lastEntryHit.getOrDefault(p.get("entry").getAsString(), Long.MIN_VALUE / 2) <= ticks(p);
            case "combo_family" -> com.tonywww.sdbf_dlc3_tetra.engine.Families.test(c, ctx.state(), ctx.now());
            case "recent_effect" -> ctx.now() - ctx.state().effectFired.getOrDefault(p.get("id").getAsString(), Long.MIN_VALUE / 2) <= ticks(p);
            case "food_level" -> player.getFoodData().getFoodLevel() >= min(p);
            case "nearby_enemies" -> target != null && 1 + EffectKinds.nearbyEnemies(player, target, p.get("radius").getAsDouble(),
                    min(p)).size() >= min(p);
            case "target_far" -> {
                if (target == null) yield false;
                var reach = player.getAttribute(net.minecraftforge.common.ForgeMod.ENTITY_REACH.get());
                double r = reach == null ? 3 : reach.getValue();
                yield Math.sqrt(player.distanceToSqr(target.position().add(0, target.getBbHeight() / 2, 0)))
                        - target.getBbWidth() / 2 >= r * p.get("fraction").getAsDouble();
            }
            case "durability_above" -> {
                var stack = player.getMainHandItem();
                yield !stack.isDamageableItem()
                        || 1 - stack.getDamageValue() / (double) stack.getMaxDamage() >= p.get("min").getAsDouble();
            }
            case "moved_recently" -> {
                double dist = 0;
                net.minecraft.world.phys.Vec3 prev = null;
                for (var pos : ctx.state().recentPositions) {
                    if (prev != null) dist += pos.distanceTo(prev);
                    prev = pos;
                }
                if (prev != null) dist += player.position().distanceTo(prev);
                yield dist >= p.get("blocks").getAsDouble();
            }
            case "target_last_attacker" -> target != null && target.getUUID().equals(ctx.state().lastHostileAttacker)
                    && ctx.now() - ctx.state().lastHostileHit <= ticks(p);
            case "recent_hostile_hit" -> ctx.now() - ctx.state().lastHostileHit <= ticks(p);
            case "has_shield" -> ctx.state().hasShield(player, ctx.now());
            case "target_within" -> target != null && player.distanceTo(target) <= p.get("radius").getAsDouble();
            case "solo_enemy" -> {
                // 独木难支：玩家 radius 格内恰好只有一个敌人；每秒判一次，结果缓存（2026-12-03 作者定）
                if (ctx.now() - ctx.state().soloCheckTick >= 20) {
                    ctx.state().soloCheckTick = ctx.now();
                    ctx.state().soloResult = EffectKinds.nearbyEnemies(player, player, p.get("radius").getAsDouble(), 2).size() == 1;
                }
                yield ctx.state().soloResult;
            }
            case "light_below" -> player.level().getMaxLocalRawBrightness(player.blockPosition()) < p.get("level").getAsInt();
            case "hp_after_hit_below" -> player.getHealth() - ctx.state().lastHurtAmount
                    < player.getMaxHealth() * p.get("below").getAsDouble();
            case "boss" -> target != null && isBoss(target);
            case "not_boss" -> target != null && !isBoss(target);
            default -> false;
        };
    }

    private static long ticks(JsonObject p) {
        return Math.round(p.get("seconds").getAsDouble() * 20);
    }

    private static int min(JsonObject p) {
        return p.has("min") ? p.get("min").getAsInt() : 1;
    }

    private static int markStacks(EffectContext ctx, String id) {
        TargetStates.Target t = TargetStates.peek(ctx.target());
        return t == null ? 0 : t.stacks(id, ctx.player().getUUID(), ctx.now());
    }

    /** 主包的首领标签（由怪物模板的 isBoss 生成）。 */
    public static final TagKey<EntityType<?>> SDBF_BOSSES = TagKey.create(Registries.ENTITY_TYPE, new ResourceLocation("sdbf", "bosses"));
    /** 神化（Apotheosis）首领写在实体持久数据里的标记。 */
    public static final String APOTH_BOSS = "apoth.boss";

    /** 首领：实体类型在主包 sdbf:bosses 标签里，或是神化首领（2026-12-02 作者定）。 */
    public static boolean isBoss(LivingEntity entity) {
        return entity.getType().is(SDBF_BOSSES) || entity.getPersistentData().getBoolean(APOTH_BOSS);
    }

    /** SlashBlade 评分（ConcentrationRanks）的 level；拿不到评分时为 0。 */
    public static int rankLevel(ServerPlayer player) {
        return player.getCapability(CapabilityConcentrationRank.RANK_POINT)
                .map(r -> r.getRank(player.level().getGameTime()).level)
                .orElse(0);
    }

    private static int rankLevel(String name) {
        return IConcentrationRank.ConcentrationRanks.valueOf(name).level;
    }

    private Conditions() {
    }
}

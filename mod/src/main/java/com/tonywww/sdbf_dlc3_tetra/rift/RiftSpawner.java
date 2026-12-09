package com.tonywww.sdbf_dlc3_tetra.rift;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import dev.shadowsoffire.apotheosis.adventure.boss.ApothBoss;
import dev.shadowsoffire.apotheosis.adventure.boss.BossRegistry;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.RandomSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.MobSpawnType;
import net.minecraft.world.entity.ai.attributes.Attribute;
import net.minecraft.world.entity.ai.attributes.AttributeInstance;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraftforge.event.ForgeEventFactory;
import net.minecraftforge.fml.ModList;
import net.minecraftforge.registries.ForgeRegistries;

import javax.annotation.Nullable;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

/** 裂隙的落点、刷怪、神话首领与属性加成。 */
final class RiftSpawner {
    static final String MOB_TAG = "sdbf_dlc3_rift";
    private static final UUID WAVE_HEALTH = UUID.fromString("6f1c2b8e-1f0a-4c55-9b51-7c1c0d3a0001");
    private static final UUID WAVE_ATTACK = UUID.fromString("6f1c2b8e-1f0a-4c55-9b51-7c1c0d3a0002");
    private static final UUID WAVE_SPEED = UUID.fromString("6f1c2b8e-1f0a-4c55-9b51-7c1c0d3a0003");
    private static final UUID KNOCKBACK = UUID.fromString("6f1c2b8e-1f0a-4c55-9b51-7c1c0d3a0004");
    private static final UUID FOLLOW = UUID.fromString("6f1c2b8e-1f0a-4c55-9b51-7c1c0d3a0005");
    private static final UUID STAB_HEALTH = UUID.fromString("6f1c2b8e-1f0a-4c55-9b51-7c1c0d3a0006");
    private static final UUID STAB_ATTACK = UUID.fromString("6f1c2b8e-1f0a-4c55-9b51-7c1c0d3a0007");
    private static final UUID OC_HEALTH = UUID.fromString("6f1c2b8e-1f0a-4c55-9b51-7c1c0d3a0008");
    private static final UUID OC_ATTACK = UUID.fromString("6f1c2b8e-1f0a-4c55-9b51-7c1c0d3a0009");

    /** 起点周围的合法落点：脚下是实心方块、身体处没有碰撞也没有液体。 */
    @Nullable
    static BlockPos findSpot(ServerLevel level, BlockPos origin, EntityType<?> type, RandomSource rand, double radius) {
        for (int attempt = 0; attempt < 24; attempt++) {
            double angle = rand.nextDouble() * Math.PI * 2;
            double dist = radius * Math.sqrt(rand.nextDouble());
            int x = origin.getX() + (int) Math.round(Math.cos(angle) * dist);
            int z = origin.getZ() + (int) Math.round(Math.sin(angle) * dist);
            for (int dy = 6; dy >= -6; dy--) {
                BlockPos pos = new BlockPos(x, origin.getY() + dy, z);
                if (fits(level, pos, type)) return pos;
            }
        }
        return fits(level, origin, type) ? origin : null;
    }

    private static boolean fits(ServerLevel level, BlockPos pos, EntityType<?> type) {
        BlockPos below = pos.below();
        if (!level.getBlockState(below).isFaceSturdy(level, below, Direction.UP)) return false;
        if (!level.getFluidState(pos).isEmpty()) return false;
        return level.noCollision(type.getAABB(pos.getX() + 0.5, pos.getY(), pos.getZ() + 0.5));
    }

    /** 刷一只普通怪；实体 ID 不存在、不是生物或找不到落点时返回 null。 */
    @Nullable
    static Mob spawnMob(ServerLevel level, String id, BlockPos origin, RandomSource rand, double radius, UUID session) {
        ResourceLocation rl = ResourceLocation.tryParse(id);
        EntityType<?> type = rl == null || !ForgeRegistries.ENTITY_TYPES.containsKey(rl) ? null : ForgeRegistries.ENTITY_TYPES.getValue(rl);
        if (type == null) {
            SdbfDlc3Tetra.LOGGER.warn("裂隙：找不到实体 {}", id);
            return null;
        }
        BlockPos pos = findSpot(level, origin, type, rand, radius);
        if (pos == null) return null;
        Entity entity = type.create(level);
        if (!(entity instanceof Mob mob)) {
            if (entity != null) entity.discard();
            return null;
        }
        mob.moveTo(pos.getX() + 0.5, pos.getY(), pos.getZ() + 0.5, rand.nextFloat() * 360, 0);
        ForgeEventFactory.onFinalizeSpawn(mob, level, level.getCurrentDifficultyAt(pos), MobSpawnType.MOB_SUMMONED, null, null);
        return add(level, mob, session);
    }

    /** 刷一名 Apotheosis 神话首领；没装 Apotheosis 或首领不存在时返回 null。 */
    @Nullable
    static Mob spawnBoss(ServerLevel level, String id, BlockPos origin, RandomSource rand, double radius, UUID session) {
        if (!ModList.get().isLoaded("apotheosis")) return null;
        return Apoth.spawn(level, id, origin, rand, radius, session);
    }

    /** 地区可复战的神话首领：有清单时取清单里已注册的；清单为空时取维度含该地区的首领，按 ID 排序。 */
    static List<String> bossesFor(RiftConfig.Region region, ServerLevel level) {
        if (!ModList.get().isLoaded("apotheosis")) return List.of();
        return Apoth.bossesFor(region, level);
    }

    @Nullable
    static EntityType<?> bossType(String id) {
        if (!ModList.get().isLoaded("apotheosis")) return null;
        return Apoth.type(id);
    }

    private static Mob add(ServerLevel level, Mob mob, UUID session) {
        mob.setPersistenceRequired();
        for (EquipmentSlot slot : EquipmentSlot.values()) mob.setDropChance(slot, 0f);
        mob.getPersistentData().putUUID(MOB_TAG, session);
        level.addFreshEntityWithPassengers(mob);
        return mob;
    }

    /**
     * 开场后的加成：逐波生命与攻击（同主包网关）、移速、击退抗性、追踪距离，再乘稳定器与超频（超频只加普通怪）。
     * 主包的地区阶段倍率与 DLC 生命倍率在实体加入世界时已经写进基础值。
     */
    static void applyModifiers(Mob mob, RiftConfig.Region region, int waveIndex, RiftPearl.Info pearl, boolean boss,
                               RiftConfig config) {
        modifier(mob, Attributes.MAX_HEALTH, WAVE_HEALTH, RiftConfig.at(region.health(), waveIndex), AttributeModifier.Operation.MULTIPLY_TOTAL);
        modifier(mob, Attributes.ATTACK_DAMAGE, WAVE_ATTACK, RiftConfig.at(region.attack(), waveIndex), region.attackOp());
        modifier(mob, Attributes.MOVEMENT_SPEED, WAVE_SPEED, region.speed(), AttributeModifier.Operation.MULTIPLY_TOTAL);
        modifier(mob, Attributes.KNOCKBACK_RESISTANCE, KNOCKBACK, region.knockback(), AttributeModifier.Operation.ADDITION);
        modifier(mob, Attributes.FOLLOW_RANGE, FOLLOW, 32, AttributeModifier.Operation.ADDITION);
        modifier(mob, Attributes.MAX_HEALTH, STAB_HEALTH, -pearl.stabHealth(), AttributeModifier.Operation.MULTIPLY_TOTAL);
        modifier(mob, Attributes.ATTACK_DAMAGE, STAB_ATTACK, -pearl.stabAttack(), AttributeModifier.Operation.MULTIPLY_TOTAL);
        if (!boss && pearl.overclock() >= 2) {
            modifier(mob, Attributes.MAX_HEALTH, OC_HEALTH, config.overclockHealth, AttributeModifier.Operation.MULTIPLY_TOTAL);
        }
        if (!boss && pearl.overclock() >= 3) {
            modifier(mob, Attributes.ATTACK_DAMAGE, OC_ATTACK, config.overclockAttack, AttributeModifier.Operation.MULTIPLY_TOTAL);
        }
        mob.setHealth(mob.getMaxHealth());
    }

    private static void modifier(Mob mob, Attribute attribute, UUID id, double amount, AttributeModifier.Operation op) {
        if (amount == 0) return;
        AttributeInstance inst = mob.getAttribute(attribute);
        if (inst == null) return;
        inst.removeModifier(id);
        inst.addPermanentModifier(new AttributeModifier(id, "sdbf_dlc3_rift", amount, op));
    }

    /** Apotheosis 的调用单独放一处，没装 Apotheosis 时不加载这些类。 */
    private static final class Apoth {
        @Nullable
        static Mob spawn(ServerLevel level, String id, BlockPos origin, RandomSource rand, double radius, UUID session) {
            ResourceLocation rl = ResourceLocation.tryParse(id);
            ApothBoss boss = rl == null ? null : BossRegistry.INSTANCE.getValue(rl);
            if (boss == null) {
                SdbfDlc3Tetra.LOGGER.warn("裂隙：找不到神话首领 {}", id);
                return null;
            }
            BlockPos pos = findSpot(level, origin, boss.getEntity(), rand, radius);
            if (pos == null) return null;
            Mob mob = boss.createBoss(level, pos, rand, 0f);
            return mob == null ? null : add(level, mob, session);
        }

        static List<String> bossesFor(RiftConfig.Region region, ServerLevel level) {
            List<String> out = new ArrayList<>();
            if (!region.bosses().isEmpty()) {
                for (String id : region.bosses()) {
                    ResourceLocation rl = ResourceLocation.tryParse(id);
                    if (rl != null && BossRegistry.INSTANCE.getValue(rl) != null) out.add(id);
                }
                return out;
            }
            ResourceLocation dim = level.dimension().location();
            for (ResourceLocation key : BossRegistry.INSTANCE.getKeys()) {
                ApothBoss boss = BossRegistry.INSTANCE.getValue(key);
                if (boss != null && boss.getDimensions().contains(dim)) out.add(key.toString());
            }
            out.sort(String::compareTo);
            return out;
        }

        @Nullable
        static EntityType<?> type(String id) {
            ResourceLocation rl = ResourceLocation.tryParse(id);
            ApothBoss boss = rl == null ? null : BossRegistry.INSTANCE.getValue(rl);
            return boss == null ? null : boss.getEntity();
        }
    }

    private RiftSpawner() {
    }
}

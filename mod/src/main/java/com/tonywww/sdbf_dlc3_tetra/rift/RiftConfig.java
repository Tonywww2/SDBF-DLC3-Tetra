package com.tonywww.sdbf_dlc3_tetra.rift;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;

import javax.annotation.Nullable;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * 裂隙的地区与波次表（data/sdbf_dlc3_tetra/dlc3/rift.json，由 tools/design_model/gen_rift.py 导出）。
 * 珍珠本身的档、次数上限、稳定器、探针与超频从 Tetra 模块读，不在这里。
 */
public final class RiftConfig {
    public record Pool(List<String> normals, List<String> extras) {
    }

    public record Region(String id, List<String> dims, int tier, @Nullable String requiresTag, List<Pool> pools,
                         List<String> bosses, List<String> materials, double[] health, double[] attack,
                         AttributeModifier.Operation attackOp, double speed, double knockback) {
    }

    public record Stack(String item, int count) {
    }

    public record Torch(int minCore, int shards, int materials, int rewardShards, int rewardMaterials) {
    }

    public static final RiftConfig EMPTY = new RiftConfig();
    private static volatile RiftConfig current = EMPTY;

    public final Map<Integer, Integer> waves = new HashMap<>();
    public final Map<Integer, int[]> counts = new HashMap<>();
    public final Map<Integer, Integer> shardBase = new HashMap<>();
    public final Map<Integer, List<Stack>> completion = new HashMap<>();
    public final List<Region> regions = new ArrayList<>();
    public int timeBase = 70, timeStep = 10, setupTicks = 100, chargeShards = 1;
    public double leaveDistance = 128, spawnRadius = 16, mobReturnDistance = 128, joinRadius = 32;
    public double overclockHealth = 0.12, overclockAttack = 0.08;
    public Torch torch = new Torch(2, 1, 4, 1, 2);

    public static RiftConfig get() {
        return current;
    }

    public static void set(RiftConfig config) {
        current = config;
    }

    /** 玩家所在维度的地区；主世界等带阶段要求的地区要玩家有对应的阶段标记。 */
    @Nullable
    public Region regionFor(ServerLevel level, ServerPlayer player) {
        String dim = level.dimension().location().toString();
        for (Region r : regions) {
            if (!r.dims().contains(dim)) continue;
            if (r.requiresTag() != null && !player.getTags().contains(r.requiresTag())) return null;
            return r;
        }
        return null;
    }

    public int waveCount(int tier) {
        return waves.getOrDefault(tier, 3);
    }

    /** 第 n 波（从 1 起）的普通怪数；超过表长按最后一波 +1 延伸。 */
    public int countFor(int tier, int wave) {
        int[] c = counts.getOrDefault(tier, new int[]{4});
        if (wave <= c.length) return c[wave - 1];
        return c[c.length - 1] + (wave - c.length);
    }

    public int waveSeconds(int wave) {
        return timeBase + timeStep * wave;
    }

    static double at(double[] values, int index) {
        if (values.length == 0) return 0;
        if (index < values.length) return values[index];
        double step = values.length >= 2 ? values[values.length - 1] - values[values.length - 2] : 0;
        return values[values.length - 1] + step * (index - values.length + 1);
    }

    public static RiftConfig parse(JsonObject json) {
        RiftConfig c = new RiftConfig();
        json.getAsJsonObject("waves").entrySet().forEach(e -> c.waves.put(Integer.parseInt(e.getKey()), e.getValue().getAsInt()));
        json.getAsJsonObject("counts").entrySet().forEach(e -> c.counts.put(Integer.parseInt(e.getKey()), ints(e.getValue().getAsJsonArray())));
        json.getAsJsonObject("shard_base").entrySet().forEach(e -> c.shardBase.put(Integer.parseInt(e.getKey()), e.getValue().getAsInt()));
        json.getAsJsonObject("completion").entrySet().forEach(e -> {
            List<Stack> list = new ArrayList<>();
            for (JsonElement s : e.getValue().getAsJsonArray()) {
                JsonObject o = s.getAsJsonObject();
                list.add(new Stack(o.get("item").getAsString(), o.get("count").getAsInt()));
            }
            c.completion.put(Integer.parseInt(e.getKey()), list);
        });
        JsonObject time = json.getAsJsonObject("wave_time");
        c.timeBase = time.get("base").getAsInt();
        c.timeStep = time.get("step").getAsInt();
        c.setupTicks = json.get("setup_ticks").getAsInt();
        c.chargeShards = json.get("charge_shards").getAsInt();
        c.leaveDistance = json.get("leave_distance").getAsDouble();
        c.spawnRadius = json.get("spawn_radius").getAsDouble();
        c.mobReturnDistance = json.get("mob_return_distance").getAsDouble();
        c.joinRadius = json.get("join_radius").getAsDouble();
        JsonObject oc = json.getAsJsonObject("overclock_pressure");
        c.overclockHealth = oc.get("health").getAsDouble();
        c.overclockAttack = oc.get("attack").getAsDouble();
        JsonObject t = json.getAsJsonObject("torch");
        c.torch = new Torch(t.get("min_core").getAsInt(), t.get("shards").getAsInt(), t.get("materials").getAsInt(),
                t.get("reward_shards").getAsInt(), t.get("reward_materials").getAsInt());
        for (JsonElement e : json.getAsJsonArray("regions")) {
            JsonObject r = e.getAsJsonObject();
            List<Pool> pools = new ArrayList<>();
            for (JsonElement p : r.getAsJsonArray("pools")) {
                JsonObject o = p.getAsJsonObject();
                pools.add(new Pool(strings(o.getAsJsonArray("normals")), strings(o.getAsJsonArray("extras"))));
            }
            String op = r.get("attack_op").getAsString();
            c.regions.add(new Region(r.get("id").getAsString(), strings(r.getAsJsonArray("dims")), r.get("tier").getAsInt(),
                    r.has("requires_tag") && !r.get("requires_tag").isJsonNull() ? r.get("requires_tag").getAsString() : null,
                    pools, strings(r.getAsJsonArray("bosses")), strings(r.getAsJsonArray("materials")),
                    doubles(r.getAsJsonArray("health")), doubles(r.getAsJsonArray("attack")),
                    switch (op) {
                        case "multiply_base" -> AttributeModifier.Operation.MULTIPLY_BASE;
                        case "multiply_total" -> AttributeModifier.Operation.MULTIPLY_TOTAL;
                        default -> AttributeModifier.Operation.ADDITION;
                    },
                    r.get("speed").getAsDouble(), r.get("knockback").getAsDouble()));
        }
        return c;
    }

    private static List<String> strings(JsonArray a) {
        List<String> out = new ArrayList<>();
        a.forEach(e -> out.add(e.getAsString()));
        return List.copyOf(out);
    }

    private static int[] ints(JsonArray a) {
        int[] out = new int[a.size()];
        for (int i = 0; i < out.length; i++) out[i] = a.get(i).getAsInt();
        return out;
    }

    private static double[] doubles(JsonArray a) {
        double[] out = new double[a.size()];
        for (int i = 0; i < out.length; i++) out[i] = a.get(i).getAsDouble();
        return out;
    }
}

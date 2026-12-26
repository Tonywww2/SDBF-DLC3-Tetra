package com.tonywww.sdbf_dlc3_tetra.tetra;

import com.tonywww.sdbf_dlc3_tetra.client.WorkbenchStyle;
import com.tonywww.sdbf_dlc3_tetra.mixin.client.ConfigSchematicAccess;
import net.minecraft.resources.ResourceLocation;
import se.mickelus.tetra.module.data.ItemProperties;
import se.mickelus.tetra.module.data.MaterialData;
import se.mickelus.tetra.module.data.ModuleData;
import se.mickelus.tetra.module.data.VariantData;
import se.mickelus.tetra.module.schematic.ConfigSchematic;
import se.mickelus.tetra.module.schematic.InvalidSchematicException;
import se.mickelus.tetra.module.schematic.MaterialOutcomeDefinition;
import se.mickelus.tetra.module.schematic.OutcomeDefinition;
import se.mickelus.tetra.module.schematic.OutcomeMaterial;
import se.mickelus.tetra.module.schematic.SchematicDefinition;
import se.mickelus.tetra.module.schematic.SchematicType;
import se.mickelus.tetra.module.schematic.UpgradeSchematic;

import java.util.Map;

import static com.tonywww.sdbf_dlc3_tetra.engine.CombatProbe.check;

/** 直接用 Tetra 的完整度合并逻辑验证，不依赖客户端或存档。 */
public final class WorkbenchProbe {
    private static VariantData part(String slot, String key, int initial) {
        ModuleData data = new ModuleData();
        data.type = ResourceLocation.fromNamespaceAndPath("slashbladetetra", "blade");
        data.slots = new String[]{slot};
        VariantData variant = new VariantData();
        variant.key = key;
        variant.integrity = initial;
        variant.durability = 730;
        data.variants = new VariantData[]{variant};
        WorkbenchRules.applyIntegrity(data);
        WorkbenchRules.applyIntegrity(data);
        check(variant.durability == 730, "changed durability");
        return variant;
    }

    private static class Recipe extends ConfigSchematic implements ConfigSchematicAccess {
        private final SchematicDefinition data;

        Recipe(String key, SchematicType type, String localization) throws InvalidSchematicException {
            this(new SchematicDefinition());
            data.key = key;
            data.displayType = type;
            data.localizationKey = localization;
        }

        private Recipe(SchematicDefinition data) throws InvalidSchematicException {
            super(data);
            this.data = data;
        }

        public SchematicDefinition dlc3$definition() { return data; }
    }

    private static void verifyPages() throws InvalidSchematicException {
        UpgradeSchematic[] input = new UpgradeSchematic[148];
        for (int i = 0; i < 146; i++) {
            input[i] = new Recipe("slashblade/dlc3_edge/" + i, SchematicType.improvement, "sdbf_dlc3_tetra/edge/" + i);
        }
        input[146] = new Recipe("slashblade/blade/brittle_blade", SchematicType.major, null);
        input[147] = new Recipe("slashblade/blade/blade", SchematicType.major, null);
        UpgradeSchematic[] sorted = WorkbenchStyle.pinParts(input);
        check(sorted[0] == input[147] && sorted[1] == input[146], "blade parts on page one");
        for (int i = 0; i < 146; i++) check(sorted[i + 2] == input[i], "stable improvement order");
        check(WorkbenchStyle.isDlc(sorted[2]) && !WorkbenchStyle.isDlc(sorted[0]), "workbench colors");
        check(WorkbenchStyle.isDlc(new Recipe("crown/gem", SchematicType.major, "sdbf_dlc3_tetra/crown/gem")),
                "accessory color");
        for (String slot : new String[]{"handle", "tsuba", "scabbard"}) {
            String key = switch (slot) {
                case "handle" -> "slashblade/handle/wrap";
                case "tsuba" -> "slashblade/tsuba/socket";
                default -> "slashblade/shared/hone/soul_infusion_3";
            };
            input[146] = new Recipe(key, SchematicType.improvement, null);
            input[147] = new Recipe("slashblade/" + slot + "/" + slot, SchematicType.major, null);
            sorted = WorkbenchStyle.pinParts(input);
            check(sorted[0] == input[147], "first part " + slot);
            check(sorted[slot.equals("scabbard") ? 147 : 1] == input[146], "base recipe priority " + key);
            check(!WorkbenchStyle.isDlc(input[146]), "main recipe uses base color");
        }
    }

    private static void verifySocket() {
        ResourceLocation id = ResourceLocation.fromNamespaceAndPath("tetra", "slashblade/tsuba/socket");
        SchematicDefinition data = new SchematicDefinition();
        MaterialOutcomeDefinition normal = new MaterialOutcomeDefinition();
        normal.countFactor = 2;
        normal.improvements.put("slashblade/socket/", 0);
        data.outcomes = new OutcomeDefinition[]{normal};
        WorkbenchRules.mergeSocket(ResourceLocation.fromNamespaceAndPath("other", id.getPath()), data);
        check(data.outcomes.length == 1, "other sockets unchanged");
        WorkbenchRules.mergeSocket(id, data);
        WorkbenchRules.mergeSocket(id, data);
        check(data.outcomes.length == 2 && data.outcomes[0] == normal, "one extra socket outcome");
        MaterialOutcomeDefinition dlc = (MaterialOutcomeDefinition) data.outcomes[1];
        check(dlc.materials.length == 1 && dlc.materials[0].toString().equals("tetra:dlc3_socket/"), "DLC materials");
        MaterialData material = new MaterialData();
        material.key = "gem";
        material.material = new OutcomeMaterial();
        material.material.count = 1;
        material.experienceCost = 3;
        OutcomeDefinition a = normal.combine(material);
        OutcomeDefinition b = dlc.combine(material);
        check(a.material.count == 2 && a.improvements.equals(Map.of("slashblade/socket/gem", 0)), "base cost and key");
        check(b.material.count == 1 && b.experienceCost == 3
                && b.improvements.equals(Map.of("slashblade/dlc3_socket/gem", 0)), "DLC cost and key");
        data.outcomes = new OutcomeDefinition[]{a, b};
        WorkbenchRules.mergeSocket(id, data);
        check(data.outcomes.length == 2, "expanded socket reload");
    }

    public static void verify() throws InvalidSchematicException {
        verifyPages();
        verifySocket();
        System.out.println("PASS Tetra workbench pagination, colors and shared tsuba socket");
        ItemProperties total = new ItemProperties();
        for (String part : new String[]{"blade", "handle", "scabbard", "tsuba"}) {
            String slot = "slashblade/" + part;
            check(part(slot, part + "/unnamed", 9).integrity == 0, "unnamed " + slot);
            total = ItemProperties.merge(total, part(slot, part + "/iron", 0));
        }
        check(part("slashblade/blade", "brittle_blade/bone", -8).integrity == 1, "brittle blade");
        check(part("slashblade/soul", "soul/test", 7).integrity == 7, "soul");
        check(part("head/base", "heavy/iron", 5).integrity == 5, "armor");
        for (int cost : new int[]{-2, -1, -1}) {
            ItemProperties improvement = new ItemProperties();
            improvement.integrity = cost;
            total = ItemProperties.merge(total, improvement);
        }
        check(total.integrity == 4 && total.integrityUsage == 4, "full blade budget");
        ItemProperties infusion = new ItemProperties();
        infusion.integrity = 3;
        check(ItemProperties.merge(total, infusion).integrity == 7, "soul infusion");
        for (int current : new int[]{-1, 0, 1, 2, 3, 4}) {
            for (int next = 1; next <= 4; next++) {
                boolean allowed = current == -1 ? next == 1 : current > 0 && next == current + 1;
                check(WorkbenchRules.canAdvanceTribulation(current, next) == allowed, "tribulation " + current + " -> " + next);
            }
        }
        check(WorkbenchRules.isDlcImprovement("slashblade/dlc3_edge/armor_killer_4")
                && WorkbenchRules.isDlcImprovement("armor/dlc3_trim/sentry_2")
                && WorkbenchRules.isDlcImprovement("rift_pearl/overclock_5"), "DLC3 scope");
        check(!WorkbenchRules.isDlcImprovement("slashblade/shared/hone/soul_infusion_3")
                && !WorkbenchRules.isDlcImprovement("slashblade/blade/blade"), "main pack scope");
        System.out.println("PASS Tetra integrity, tiered tribulation and workbench scope");
    }
}

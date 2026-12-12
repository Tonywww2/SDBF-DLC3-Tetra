package com.tonywww.sdbf_dlc3_tetra.tetra;

import net.minecraft.resources.ResourceLocation;
import se.mickelus.tetra.module.data.ItemProperties;
import se.mickelus.tetra.module.data.ModuleData;
import se.mickelus.tetra.module.data.VariantData;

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

    public static void verify() {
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

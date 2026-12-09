package com.tonywww.sdbf_dlc3_tetra.registry;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;

import java.util.List;

/** DLC 注册的部件材料（新增物品规则第 3 节）。 */
public final class DlcItems {
    public static final DeferredRegister<Item> ITEMS = DeferredRegister.create(ForgeRegistries.ITEMS, SdbfDlc3Tetra.MOD_ID);
    public static final DeferredRegister<CreativeModeTab> TABS = DeferredRegister.create(Registries.CREATIVE_MODE_TAB, SdbfDlc3Tetra.MOD_ID);

    public static final RegistryObject<Item> SCORCHED_PLANKS = simple("scorched_planks");
    public static final RegistryObject<Item> PAPER_CORE_ROD = simple("paper_core_rod");
    public static final RegistryObject<Item> SCARLET_NEODYMIUM_INGOT = simple("scarlet_neodymium_ingot");
    public static final RegistryObject<Item> AZURE_NEODYMIUM_INGOT = simple("azure_neodymium_ingot");

    // 可换采集工具文档：可换头工具与磨刀石
    public static final RegistryObject<Item> SWAP_TOOL = ITEMS.register("swap_tool",
            () -> new com.tonywww.sdbf_dlc3_tetra.item.SwapToolItem(new Item.Properties()));
    public static final RegistryObject<Item> WHETSTONE_1 = whetstone("whetstone_1", com.tonywww.sdbf_dlc3_tetra.item.WhetstoneItem.Kind.BASIC, 16);
    public static final RegistryObject<Item> WHETSTONE_2 = whetstone("whetstone_2", com.tonywww.sdbf_dlc3_tetra.item.WhetstoneItem.Kind.FINE, 16);
    public static final RegistryObject<Item> CHARGED_WHETSTONE = whetstone("charged_whetstone",
            com.tonywww.sdbf_dlc3_tetra.item.WhetstoneItem.Kind.CHARGED, 16);
    public static final RegistryObject<Item> OVERFLOW_STONE = whetstone("overflow_stone",
            com.tonywww.sdbf_dlc3_tetra.item.WhetstoneItem.Kind.OVERFLOW, 1);

    // 裂隙挑战文档：裂隙残片、能量供应 I–IV、坚冰之炬（裂隙珍珠本身由内容包的 Tetra JS 注册）
    public static final RegistryObject<Item> RIFT_SHARD = ITEMS.register("rift_shard",
            () -> new com.tonywww.sdbf_dlc3_tetra.item.DescribedItem(new Item.Properties()));
    public static final RegistryObject<Item> ENERGY_SUPPLY_1 = energySupply(1);
    public static final RegistryObject<Item> ENERGY_SUPPLY_2 = energySupply(2);
    public static final RegistryObject<Item> ENERGY_SUPPLY_3 = energySupply(3);
    public static final RegistryObject<Item> ENERGY_SUPPLY_4 = energySupply(4);
    public static final RegistryObject<Item> FROST_TORCH = ITEMS.register("frost_torch",
            () -> new com.tonywww.sdbf_dlc3_tetra.item.DescribedItem(new Item.Properties().stacksTo(1)));

    private static final List<RegistryObject<Item>> TAB_ITEMS =
            List.of(SCORCHED_PLANKS, PAPER_CORE_ROD, SCARLET_NEODYMIUM_INGOT, AZURE_NEODYMIUM_INGOT,
                    SWAP_TOOL, WHETSTONE_1, WHETSTONE_2, CHARGED_WHETSTONE, OVERFLOW_STONE,
                    RIFT_SHARD, ENERGY_SUPPLY_1, ENERGY_SUPPLY_2, ENERGY_SUPPLY_3, ENERGY_SUPPLY_4, FROST_TORCH);

    public static final RegistryObject<CreativeModeTab> TAB = TABS.register("main", () -> CreativeModeTab.builder()
            .title(Component.translatable("itemGroup." + SdbfDlc3Tetra.MOD_ID))
            .icon(() -> new ItemStack(SCORCHED_PLANKS.get()))
            .displayItems((params, output) -> TAB_ITEMS.forEach(item -> output.accept(item.get())))
            .build());

    private static RegistryObject<Item> whetstone(String name, com.tonywww.sdbf_dlc3_tetra.item.WhetstoneItem.Kind kind, int stack) {
        return ITEMS.register(name, () -> new com.tonywww.sdbf_dlc3_tetra.item.WhetstoneItem(kind, new Item.Properties().stacksTo(stack)));
    }

    private static RegistryObject<Item> energySupply(int tier) {
        return ITEMS.register("energy_supply_" + tier,
                () -> new com.tonywww.sdbf_dlc3_tetra.item.EnergySupplyItem(tier, new Item.Properties().stacksTo(16)));
    }

    private static RegistryObject<Item> simple(String name) {
        return ITEMS.register(name, () -> new Item(new Item.Properties()));
    }

    private DlcItems() {
    }
}

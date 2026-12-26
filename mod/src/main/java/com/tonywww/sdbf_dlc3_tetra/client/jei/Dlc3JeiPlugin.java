package com.tonywww.sdbf_dlc3_tetra.client.jei;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.client.ClientTraits;
import com.tonywww.sdbf_dlc3_tetra.client.MaterialIndex;
import mezz.jei.api.IModPlugin;
import mezz.jei.api.JeiPlugin;
import mezz.jei.api.constants.VanillaTypes;
import mezz.jei.api.registration.IAdvancedRegistration;
import mezz.jei.api.registration.IGuiHandlerRegistration;
import mezz.jei.api.registration.IIngredientAliasRegistration;
import mezz.jei.api.registration.IModIngredientRegistration;
import mezz.jei.api.registration.IRecipeCatalystRegistration;
import mezz.jei.api.registration.IRecipeCategoryRegistration;
import mezz.jei.api.runtime.IIngredientManager;
import mezz.jei.api.runtime.IJeiRuntime;
import net.minecraft.client.Minecraft;
import net.minecraft.client.resources.language.I18n;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraftforge.registries.ForgeRegistries;

import java.util.ArrayList;
import java.util.Collection;
import java.util.HashSet;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.concurrent.atomic.AtomicBoolean;

/**
 * DLC3 的 JEI 插件：仅在 JEI 存在时由 JEI 注解扫描加载，不产生对 JEI 的硬依赖。
 * 提供可搜索的 DLC 部件改造原料与「千机重构 · 部件改造」分类。
 */
@JeiPlugin
public final class Dlc3JeiPlugin implements IModPlugin {
    private static final ResourceLocation UID = SdbfDlc3Tetra.id("jei");
    private static final String PREFIX = "jei.sdbf_dlc3_tetra.mod.";
    private static final AtomicBoolean CLIENT_HOOKED = new AtomicBoolean();
    private static volatile IJeiRuntime runtime;
    /** JEI 上次读取物品提示时各原料的词条。词条名写在物品提示里，JEI 按提示建搜索索引。 */
    private static volatile Map<Item, Set<MaterialIndex.Trait>> searchable = Map.of();

    @Override
    public ResourceLocation getPluginUid() {
        return UID;
    }

    @Override
    public void registerIngredients(IModIngredientRegistration registration) {
        ensureHooks();
        DlcModificationCollector.invalidate();
        List<DlcModification> mods = DlcModificationCollector.snapshot().ingredients();
        registration.register(
                DlcModificationIngredient.TYPE,
                mods,
                DlcModificationIngredient.INSTANCE,
                DlcModificationIngredient.INSTANCE
        );
    }

    @Override
    public void registerCategories(IRecipeCategoryRegistration registration) {
        registration.addRecipeCategories(new DlcModificationCategory(registration.getJeiHelpers().getGuiHelper()));
    }

    @Override
    public void registerAdvanced(IAdvancedRegistration registration) {
        registration.addTypedRecipeManagerPlugin(DlcModificationCategory.TYPE, new DlcModificationRecipes());
    }

    @Override
    public void registerRecipeCatalysts(IRecipeCatalystRegistration registration) {
        addCatalyst(registration, "tetra:basic_workbench");
        addCatalyst(registration, "tetra:forged_workbench");
    }

    private static void addCatalyst(IRecipeCatalystRegistration registration, String id) {
        Item item = ForgeRegistries.ITEMS.getValue(ResourceLocation.tryParse(id));
        if (item != null && item != Items.AIR) {
            registration.addRecipeCatalyst(new ItemStack(item), DlcModificationCategory.TYPE);
        }
    }

    @Override
    public void registerIngredientAliases(IIngredientAliasRegistration registration) {
        for (DlcModification mod : DlcModificationCollector.snapshot().ingredients()) {
            Set<String> aliases = new LinkedHashSet<>();
            addAlias(aliases, PREFIX + "group." + mod.group());
            addAlias(aliases, PREFIX + "slot." + mod.slotScope());
            if (!mod.system().isEmpty()) {
                addAlias(aliases, PREFIX + "system." + mod.system());
            }
            if ("head".equals(mod.slotScope()) || "chest".equals(mod.slotScope())) {
                addAlias(aliases, PREFIX + "slot.armor");
            }
            if ("blade".equals(mod.slotScope()) || "scabbard".equals(mod.slotScope())) {
                addAlias(aliases, PREFIX + "alias.slashblade");
            }
            if (!aliases.isEmpty()) {
                registration.addAliases(DlcModificationIngredient.TYPE, mod, aliases);
            }
        }
    }

    /** 这一步之后 JEI 才读取物品提示、建立搜索索引，在此记下当时的词条。 */
    @Override
    public void registerGuiHandlers(IGuiHandlerRegistration registration) {
        searchable = MaterialIndex.traitsByItem();
    }

    @Override
    public void onRuntimeAvailable(IJeiRuntime jeiRuntime) {
        runtime = jeiRuntime;
        ensureHooks();
        syncRuntimeIngredients();
    }

    @Override
    public void onRuntimeUnavailable() {
        runtime = null;
    }

    private static void ensureHooks() {
        DlcModificationCollector.ensureReloadHook(Dlc3JeiPlugin::scheduleSync);
        if (CLIENT_HOOKED.compareAndSet(false, true)) {
            ClientTraits.addReloadListener(Dlc3JeiPlugin::scheduleSync);
        }
    }

    private static void scheduleSync() {
        DlcModificationCollector.invalidate();
        Minecraft mc = Minecraft.getInstance();
        if (mc != null) {
            mc.execute(Dlc3JeiPlugin::syncRuntimeIngredients);
        }
    }

    /**
     * 独立服务端上 Tetra 的数据可能晚于 JEI 启动到达，那时读到的物品提示还没有词条。
     * 只让 JEI 重读词条有变化的物品，其余索引不动。
     */
    private static void syncMaterialSearch(IIngredientManager manager) {
        if (ClientTraits.materialSlots() == null) return;
        Map<Item, Set<MaterialIndex.Trait>> before = searchable;
        Map<Item, Set<MaterialIndex.Trait>> latest = MaterialIndex.traitsByItem();
        searchable = latest;
        Set<Item> changed = new HashSet<>(before.keySet());
        changed.addAll(latest.keySet());
        changed.removeIf(item -> Objects.equals(before.get(item), latest.get(item)));
        if (changed.isEmpty()) return;
        List<ItemStack> stacks = manager.getAllIngredients(VanillaTypes.ITEM_STACK).stream()
                .filter(stack -> changed.contains(stack.getItem())).toList();
        manager.refreshIngredientsAtRuntime(VanillaTypes.ITEM_STACK, stacks);
        SdbfDlc3Tetra.LOGGER.info("DLC3 JEI：已刷新 {} 种原料的词条搜索", stacks.size());
    }

    private static void syncRuntimeIngredients() {
        IJeiRuntime active = runtime;
        if (active == null) return;
        try {
            IIngredientManager manager = active.getIngredientManager();
            syncMaterialSearch(manager);
            Collection<DlcModification> existing = List.copyOf(manager.getAllIngredients(DlcModificationIngredient.TYPE));
            List<DlcModification> latest = DlcModificationCollector.snapshot().ingredients();

            Set<String> existingIds = new LinkedHashSet<>();
            for (DlcModification m : existing) existingIds.add(m.id());
            Set<String> latestIds = new LinkedHashSet<>();
            for (DlcModification m : latest) latestIds.add(m.id());

            List<DlcModification> toRemove = new ArrayList<>();
            for (DlcModification m : existing) {
                if (!latestIds.contains(m.id())) toRemove.add(m);
            }
            List<DlcModification> toAdd = new ArrayList<>();
            for (DlcModification m : latest) {
                if (!existingIds.contains(m.id())) toAdd.add(m);
            }
            if (!toRemove.isEmpty()) {
                manager.removeIngredientsAtRuntime(DlcModificationIngredient.TYPE, toRemove);
            }
            if (!toAdd.isEmpty()) {
                manager.addIngredientsAtRuntime(DlcModificationIngredient.TYPE, toAdd);
            }
            // 客户端数据晚于 JEI 启动到达时，刷新已有条目的体系和元数据
            if (!latest.isEmpty() && toAdd.isEmpty() && toRemove.isEmpty()) {
                manager.refreshIngredientsAtRuntime(DlcModificationIngredient.TYPE, latest);
            }
        } catch (RuntimeException ex) {
            SdbfDlc3Tetra.LOGGER.warn("DLC3 JEI：刷新部件改造列表失败", ex);
        }
    }

    private static void addAlias(Set<String> out, String langKey) {
        if (I18n.exists(langKey)) {
            String value = I18n.get(langKey).trim();
            if (!value.isEmpty()) out.add(value);
        }
    }
}

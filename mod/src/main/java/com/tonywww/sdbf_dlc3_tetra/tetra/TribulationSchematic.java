package com.tonywww.sdbf_dlc3_tetra.tetra;

import com.tonywww.sdbf_dlc3_tetra.SdbfDlc3Tetra;
import com.tonywww.sdbf_dlc3_tetra.data.Dlc3Data;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.common.ToolAction;
import se.mickelus.tetra.items.modular.IModularItem;
import se.mickelus.tetra.module.ItemModule;
import se.mickelus.tetra.module.ItemModuleMajor;
import se.mickelus.tetra.module.SchematicRegistry;
import se.mickelus.tetra.module.data.GlyphData;
import se.mickelus.tetra.module.data.MaterialMultiplier;
import se.mickelus.tetra.module.schematic.CraftingContext;
import se.mickelus.tetra.module.schematic.OutcomePreview;
import se.mickelus.tetra.module.schematic.SchematicRarity;
import se.mickelus.tetra.module.schematic.SchematicType;
import se.mickelus.tetra.module.schematic.UpgradeSchematic;

import java.util.List;
import java.util.Map;
import java.util.concurrent.ThreadLocalRandom;

/**
 * 「渡劫」施工（雷霆体系的雷劫刃）：把数据原理图（requirement 为 tetra:never，不单独出现在工作台）包一层，
 * 服务端施工时按成功率判定。成功照常施工；失败时材料照扣，雷劫刃退一档（I 档拆除）。
 * 成功率在数据 dlc3/tribulation.json（由 tools/design_model 导出），说明文字在语言文件里。
 */
public final class TribulationSchematic implements UpgradeSchematic {
    /** 包装的数据原理图（tetra:slashblade/dlc3_edge/tribulation_1..4）。 */
    private static final int TIERS = 4;
    private static final String DATA_PREFIX = "slashblade/dlc3_edge/tribulation_";
    private static final String IMPROVEMENT = "slashblade/dlc3_edge/tribulation";

    private final String key;
    private final ResourceLocation delegateKey;
    private final int tier;

    private TribulationSchematic(int tier) {
        this.tier = tier;
        this.key = SdbfDlc3Tetra.MOD_ID + "/tribulation_" + tier;
        this.delegateKey = new ResourceLocation("tetra", DATA_PREFIX + tier);
    }

    /** 客户端和服务端都在启动时登记（工作台的原理图列表在客户端生成）。 */
    public static void registerAll() {
        for (int tier = 1; tier <= TIERS; tier++) {
            SchematicRegistry.instance.registerSchematic(new TribulationSchematic(tier));
        }
    }

    private UpgradeSchematic delegate() {
        UpgradeSchematic s = SchematicRegistry.getSchematic(delegateKey);
        return s == this ? null : s;
    }

    private boolean canAdvance(ItemStack stack, String slot) {
        return "slashblade/blade".equals(slot) && stack.getItem() instanceof IModularItem item
                && item.getModuleFromSlot(stack, slot) instanceof ItemModuleMajor major
                && major.acceptsImprovementLevel(IMPROVEMENT, tier)
                && WorkbenchRules.canAdvanceTribulation(major.getImprovementLevel(stack, IMPROVEMENT), tier);
    }

    @Override
    public ItemStack applyUpgrade(ItemStack itemStack, ItemStack[] materials, boolean consumeMaterials, String slot, Player player) {
        UpgradeSchematic d = delegate();
        if (d == null || !canAdvance(itemStack, slot)) return itemStack;
        if (!consumeMaterials || player == null || player.level().isClientSide) {
            return d.applyUpgrade(itemStack, materials, consumeMaterials, slot, player);
        }
        double rate = Dlc3Data.get().tribulation.getOrDefault(delegateKey.getPath(), 1.0);
        if (ThreadLocalRandom.current().nextDouble() < rate) {
            return d.applyUpgrade(itemStack, materials, true, slot, player);
        }
        // 失败：照常扣料（结果丢弃），刀上的雷劫刃退一档
        d.applyUpgrade(itemStack.copy(), materials, true, slot, player);
        ItemStack result = itemStack.copy();
        if (result.getItem() instanceof IModularItem item) {
            ItemModule module = item.getModuleFromSlot(result, slot);
            if (module instanceof ItemModuleMajor major) {
                int level = major.getImprovementLevel(result, IMPROVEMENT);
                if (level == 1) {
                    ItemModuleMajor.removeImprovement(result, slot, IMPROVEMENT);
                } else if (level > 1) {
                    ItemModuleMajor.addImprovement(result, slot, IMPROVEMENT, level - 1);
                }
            }
        }
        player.displayClientMessage(Component.translatable("message.sdbf_dlc3_tetra.tribulation_failed"), true);
        return result;
    }

    // ------------------------------------------------------------------ 其余全部交给数据原理图

    @Override
    public boolean matchesRequirements(CraftingContext context) {
        return delegate() != null && canAdvance(context.targetStack, context.slot);
    }

    @Override
    public boolean canPreview(CraftingContext context, boolean isCreative) {
        return matchesRequirements(context);
    }

    @Override
    public List<Component> getRequirementDescription() {
        return List.of();
    }

    @Override
    public String getKey() {
        return key;
    }

    @Override
    public String getName() {
        UpgradeSchematic d = delegate();
        return d == null ? key : d.getName();
    }

    @Override
    public String[] getSources() {
        UpgradeSchematic d = delegate();
        return d == null ? new String[0] : d.getSources();
    }

    @Override
    public String getDescription(ItemStack itemStack) {
        UpgradeSchematic d = delegate();
        return d == null ? "" : d.getDescription(itemStack);
    }

    @Override
    public MaterialMultiplier getMaterialTranslation() {
        UpgradeSchematic d = delegate();
        return d == null ? null : d.getMaterialTranslation();
    }

    @Override
    public String[] getApplicableMaterials() {
        UpgradeSchematic d = delegate();
        return d == null ? new String[0] : d.getApplicableMaterials();
    }

    @Override
    public int getNumMaterialSlots() {
        UpgradeSchematic d = delegate();
        return d == null ? 0 : d.getNumMaterialSlots();
    }

    @Override
    public String getSlotName(ItemStack itemStack, int index) {
        UpgradeSchematic d = delegate();
        return d == null ? "" : d.getSlotName(itemStack, index);
    }

    @Override
    public ItemStack[] getSlotPlaceholders(ItemStack itemStack, int index) {
        UpgradeSchematic d = delegate();
        return d == null ? new ItemStack[0] : d.getSlotPlaceholders(itemStack, index);
    }

    @Override
    public int getRequiredQuantity(ItemStack itemStack, int index, ItemStack materialStack) {
        UpgradeSchematic d = delegate();
        return d == null ? 0 : d.getRequiredQuantity(itemStack, index, materialStack);
    }

    @Override
    public boolean acceptsMaterial(ItemStack itemStack, String itemSlot, int index, ItemStack materialStack) {
        UpgradeSchematic d = delegate();
        return d != null && d.acceptsMaterial(itemStack, itemSlot, index, materialStack);
    }

    @Override
    public boolean isMaterialsValid(ItemStack itemStack, String itemSlot, ItemStack[] materials) {
        UpgradeSchematic d = delegate();
        return d != null && d.isMaterialsValid(itemStack, itemSlot, materials);
    }

    @Override
    public boolean isRelevant(ItemStack itemStack) {
        UpgradeSchematic d = delegate();
        return d != null && d.isRelevant(itemStack);
    }

    @Override
    public boolean isApplicableForSlot(String slot, ItemStack targetStack) {
        UpgradeSchematic d = delegate();
        return d != null && d.isApplicableForSlot(slot, targetStack);
    }

    @Override
    public boolean canApplyUpgrade(Player player, ItemStack itemStack, ItemStack[] materials, String slot,
                                   Map<ToolAction, Integer> availableTools) {
        UpgradeSchematic d = delegate();
        return d != null && canAdvance(itemStack, slot)
                && d.canApplyUpgrade(player, itemStack, materials, slot, availableTools);
    }

    @Override
    public boolean isIntegrityViolation(Player player, ItemStack itemStack, ItemStack[] materials, String slot) {
        UpgradeSchematic d = delegate();
        return d == null || d.isIntegrityViolation(player, itemStack, materials, slot);
    }

    @Override
    public boolean checkTools(ItemStack targetStack, ItemStack[] materials, Map<ToolAction, Integer> availableTools) {
        UpgradeSchematic d = delegate();
        return d != null && d.checkTools(targetStack, materials, availableTools);
    }

    @Override
    public Map<ToolAction, Integer> getRequiredToolLevels(ItemStack targetStack, ItemStack[] materials) {
        UpgradeSchematic d = delegate();
        return d == null ? Map.of() : d.getRequiredToolLevels(targetStack, materials);
    }

    @Override
    public int getExperienceCost(ItemStack targetStack, ItemStack[] materials, String slot) {
        UpgradeSchematic d = delegate();
        return d == null ? 0 : d.getExperienceCost(targetStack, materials, slot);
    }

    @Override
    public SchematicType getType() {
        UpgradeSchematic d = delegate();
        return d == null ? SchematicType.improvement : d.getType();
    }

    @Override
    public SchematicRarity getRarity() {
        UpgradeSchematic d = delegate();
        return d == null ? SchematicRarity.basic : d.getRarity();
    }

    @Override
    public GlyphData getGlyph() {
        UpgradeSchematic d = delegate();
        return d == null ? new GlyphData() : d.getGlyph();
    }

    @Override
    public OutcomePreview[] getPreviews(ItemStack targetStack, String slot) {
        UpgradeSchematic d = delegate();
        return d == null ? new OutcomePreview[0] : d.getPreviews(targetStack, slot);
    }

    @Override
    public float getSeverity(ItemStack itemStack, ItemStack[] materials, String slot) {
        UpgradeSchematic d = delegate();
        return d == null ? 0 : d.getSeverity(itemStack, materials, slot);
    }

    @Override
    public boolean willReplace(ItemStack itemStack, ItemStack[] materials, String slot) {
        UpgradeSchematic d = delegate();
        return d != null && d.willReplace(itemStack, materials, slot);
    }
}

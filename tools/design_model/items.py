"""施工、打磨、着色用料的中文名 → 物品 ID（各体系共用；`#` 开头为物品标签）。

export.py 先按材料词条表与主包材料自动对上名称，再用这张表与各体系脚本的 ITEMS 补齐和覆盖。
"""
ITEMS = {
    # 原版
    '铁锭': 'minecraft:iron_ingot', '铜锭': 'minecraft:copper_ingot', '金锭': 'minecraft:gold_ingot',
    '红石': 'minecraft:redstone', '红石块': 'minecraft:redstone_block', '青金石': 'minecraft:lapis_lazuli',
    '绿宝石': 'minecraft:emerald', '下界石英': 'minecraft:quartz', '紫水晶碎片': 'minecraft:amethyst_shard',
    '钻石': 'minecraft:diamond', '下界合金锭': 'minecraft:netherite_ingot', '下界合金块': 'minecraft:netherite_block',
    '铁块': 'minecraft:iron_block', '纸': 'minecraft:paper', '书与笔': 'minecraft:writable_book',
    '末影珍珠': 'minecraft:ender_pearl', '荧石粉': 'minecraft:glowstone_dust', '冰': 'minecraft:ice',
    '蓝冰': 'minecraft:blue_ice', '骨头': 'minecraft:bone', '避雷针': 'minecraft:lightning_rod',
    '线': 'minecraft:string', '白色羊毛': 'minecraft:white_wool', '皮革': 'minecraft:leather',
    '火焰弹': 'minecraft:fire_charge', '黏液球': 'minecraft:slime_ball', '烈焰粉': 'minecraft:blaze_powder',
    '岩浆膏': 'minecraft:magma_cream',
    # 标签
    '钢锭': '#forge:ingots/steel', '霜钢锭': '#forge:ingots/froststeel',
    # 汇流来世
    '坚固化石': 'confluence:sturdy_fossil', '组织样本': 'confluence:tissue_sample',
    '水晶碎块': 'confluence:crystal_shards', '狱石锭': 'confluence:hellstone_ingot',
    '力量之魂': 'confluence:soul_of_might', '视域之魂': 'confluence:soul_of_sight',
    '飞翔之魂': 'confluence:soul_of_flight',
    # 其他模组与主包
    '瓶装云': 'quark:bottled_cloud', '冰霜炸弹': 'twilightforest:ice_bomb', '娜迦鳞片': 'twilightforest:naga_scale',
    '极地毛皮': 'twilightforest:arctic_fur', '雪怪首领毛皮': 'twilightforest:alpha_yeti_fur',
    '渡鸦羽毛': 'twilightforest:raven_feather', '铁木锭': 'twilightforest:ironwood_ingot',
    '天蓝境云': 'aether:blue_aercloud', '寒风境云': 'aether:cold_aercloud', '银青境云': 'deep_aether:sterling_aercloud',
    '天根木板': 'aether:skyroot_planks', '神能晶片': 'aether:ambrosium_shard', '紫晶石': 'aether:zanite_gemstone',
    '石械核芯': 'aether_redux:sentry_chip', '风锻板': 'deep_aether:squall_plate', '幻境石水晶': 'quark:myalite_crystal',
    '水星石': 'ad_astra:mercury_stone', '虚空核心': 'cataclysm:void_core', '远古金属锭': 'cataclysm:ancient_metal_ingot',
    '遗忆锭': 'undergarden:forgotten_ingot', '耀魂碎片': 'slashblade:proudsoul', '生物电池': 'titan_moon:bio_battery',
    '陨铁锭': 'titan_moon:meteoric_iron_ingot', '强韧神经腺': 'titan_moon:tough_neural_gland',
    '氮质体膜片': 'titan_moon:azotosome_sheet', '冰晶合金锭': 'titan_moon:cryo_alloy_ingot',
    '泰坦二型复合锭': 'kubejs:titan-ii_composite_ingot', '奇点合金': 'kubejs:basepoint_alloy',
    '补天合金锭': 'kubejs:celestial_filling_alloy_ingot', '古代灵魂': 'kubejs:ancient_soul',
    '不融冰': 'kubejs:unmelting_ice', '星浆晶体': 'deeprealm_4th:star_slurry_crystal',
    '星空循环组件': 'kubejs:galatic_cycle_component', '凯金锭': 'sgjourney:trinium_ingot',
    '高级控制水晶': 'sgjourney:advanced_control_crystal', '富硅小行星岩': 'kubejs:silica_rich_asteroid_rock',
    '风暴氢晶': 'kubejs:storm_hydrogen_crystal', '电容器': 'kubejs:capacitor',
    # P4 第二批（瘟疫、癫火、幻影刃、物理破甲、暴击）
    '蜘蛛眼': 'minecraft:spider_eye', '骨粉': 'minecraft:bone_meal', '金粒': 'minecraft:gold_nugget',
    '苔藓块': 'minecraft:moss_block', '骑士金属锭': 'twilightforest:knightmetal_ingot', '霜钢娜迦鳞': 'kubejs:alter_naga_scale',
    '托林粉末': 'titan_moon:tholin_dust', '御腐锭': '#forge:ingots/utherium', '中子锭': '#forge:ingots/neutronium',
    '耐热金属锭': 'ad_astra:calorite_ingot', '戴斯锭': 'ad_astra:desh_ingot', '极限合金锭': 'nuclearcraft:extreme_ingot',
    '夜冥锭': 'midnight:nagrilite_ingot', '远古金属块': 'cataclysm:ancient_metal_block',
    # 纹饰模板（施工表里写作「X或Y纹饰模板」，拆开后前一项只剩纹样名）
    '沙丘': 'minecraft:dune_armor_trim_smithing_template', '向导纹饰模板': 'minecraft:wayfinder_armor_trim_smithing_template',
    '宿主': 'minecraft:host_armor_trim_smithing_template', '眼眸纹饰模板': 'minecraft:eye_armor_trim_smithing_template',
    '牧民': 'minecraft:raiser_armor_trim_smithing_template', '塑造纹饰模板': 'minecraft:shaper_armor_trim_smithing_template',
    '海岸': 'minecraft:coast_armor_trim_smithing_template', '潮汐纹饰模板': 'minecraft:tide_armor_trim_smithing_template',
    # P4 第三批（机械、活体、召唤援击、猎首、渊海）
    '龙首': 'minecraft:dragon_head', '凋灵骷髅头': 'minecraft:wither_skeleton_skull', '幻翼膜': 'minecraft:phantom_membrane',
    '末地石': 'minecraft:end_stone', '锁链': 'minecraft:chain', '回响碎片': 'minecraft:echo_shard',
    '飞龙头颅': 'block_factorys_bosses:dragon_skull', '末影合金块': 'cataclysm:enderite_block',
    '潮汐利爪': 'cataclysm:tidal_claws', '深渊之卵': 'cataclysm:abyssal_egg', '深渊祭品': 'cataclysm:abyssal_sacrifice',
    '骸龙斗士头颅': 'cataclysm:kobolediator_skull', '遗魂头骨': 'cataclysm:remnant_skull',
    '瓶中沙暴': 'cataclysm:sandstorm_in_a_bottle', '空气罐': 'pneumaticcraft:air_canister',
    # P4 第四批（金属、通用镶嵌、石骨、木柄、书页、咒印、卷轴、强化血槽）
    '面包': 'minecraft:bread', '青金石块': 'minecraft:lapis_block', '兔皮': 'minecraft:rabbit_hide',
    '玻璃瓶': 'minecraft:glass_bottle', '紫水晶块': 'minecraft:amethyst_block', '哭泣的黑曜石': 'minecraft:crying_obsidian',
    '凋零骷髅头骨': 'minecraft:wither_skeleton_skull', '遗忆骸骨': 'kubejs:alter_bone', '泰拉钢': 'botania:terrasteel_ingot',
    # P5（护甲、纹样、锻造、工坊、证印、法术石）；金属板用 Forge 标签（主包有几个模组都产板）
    '仙人掌': 'minecraft:cactus', '滴水石块': 'minecraft:dripstone_block', '潜影壳': 'minecraft:shulker_shell',
    '附魔金苹果': 'minecraft:enchanted_golden_apple', '煤炭块': 'minecraft:coal_block', '灵魂灯笼': 'minecraft:soul_lantern',
    '甜浆果': 'minecraft:sweet_berries', '铜块': 'minecraft:copper_block', '钢板': '#forge:plates/steel',
    '青铜板': '#forge:plates/bronze', '殷钢板': '#forge:plates/invar', '铅板': '#forge:plates/lead',
    '骑士金属块': 'twilightforest:knightmetal_block', '盖亚之魂': 'botania:life_essence',
}

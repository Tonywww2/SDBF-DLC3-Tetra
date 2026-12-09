"""裂隙挑战（[裂隙挑战](DLC3-裂隙挑战体系设计.md)）：裂隙珍珠的模块、原理图与超频，以及模组读取的地区与波次表。

不生成文档，裂隙文档是手写的。标「草拟」的数值与清单由实装时拟定，验收时调整（实装计划第 8 节）。
export.py 读 RIFT，写出 Tetra 的模块、原理图、改造与 data/sdbf_dlc3_tetra/dlc3/rift.json。
"""

ITEMS = {
    '铜块': 'minecraft:copper_block', '紫水晶块': 'minecraft:amethyst_block', '末影珍珠': 'minecraft:ender_pearl',
    '铜锭': 'minecraft:copper_ingot', '铁锭': 'minecraft:iron_ingot', '红石块': 'minecraft:redstone_block',
    '感应砖': 'aether_redux:refined_sentrite', '魔力钢锭': 'botania:manasteel_ingot',
    '震动合金锭': 'enderio:vibrant_alloy_ingot', '末地钢锭': 'enderio:end_steel_ingot', '泪宝石': 'cataclysm:lacrima',
    '云母钢锭': 'deep_aether:stratus_ingot', '扼塞锭': 'undergarden:cloggrum_ingot', '幽光紫水晶': 'kubejs:alter_amethyst',
    '极光方块': 'twilightforest:aurora_block', '钻石': 'minecraft:diamond',
    '坚冰之炬': 'sdbf_dlc3_tetra:frost_torch', '裂隙残片': 'sdbf_dlc3_tetra:rift_shard',
}

PEARL = 'sdbf_dlc3_tetra:rift_pearl'

# 核心：施工料定档（文档第 2 节）；IV 核心用料草拟。cap 为该档的次数上限
CORES = [
    dict(key='core_1', tier=1, cap=2, name='裂隙核心 I', items=[('铜块', 1), ('紫水晶块', 1), ('末影珍珠', 1)]),
    dict(key='core_2', tier=2, cap=3, name='裂隙核心 II', items=[('感应砖', 1), ('魔力钢锭', 1), ('震动合金锭', 1)]),
    dict(key='core_3', tier=3, cap=4, name='裂隙核心 III', items=[('虚空核心', 1), ('末地钢锭', 1), ('泪宝石', 1)]),
    dict(key='core_4', tier=4, cap=5, name='裂隙核心 IV', items=[('冰晶合金锭', 1), ('陨铁锭', 1), ('生物电池', 1)]),
]

# 稳定器：三选一的类型 × 用料组。数值按用料的平均硬度换算（草拟）：
# 降幅 = 5% ×（平均硬度 ÷ 首组平均硬度）^b，b 取「首组（铜铁）−5%、末组（魔力钢）−8%」两点拟合，封顶 15%；
# 时限延长 = 降幅 × 200 秒。硬度取主包参考表（铜 0.9、铁 5.0、铁木 2.7、感应砖 3.7、魔力钢 15）。
STAB_TYPES = [('health', '生命'), ('attack', '攻击'), ('time', '时限')]
STAB_GROUPS = [
    dict(key='copper_iron', name='铜铁', items=[('铜锭', 1), ('铁锭', 1)]),
    dict(key='ironwood', name='铁木', items=[('铁木锭', 1)]),
    dict(key='sentrite', name='感应砖', items=[('感应砖', 1)]),
    dict(key='manasteel', name='魔力钢', items=[('魔力钢锭', 1)]),
]
STAB_FIT = dict(v_first=0.05, v_last=0.08, cap=0.15, seconds_per_unit=200)

# 深度探针：按材料类别定类型（2026-12-08 作者定）。金属 +1 普通波，石材每波 +1 普通怪，宝石每波换 1 名别类怪
PROBES = [
    dict(type='wave', category='metal', name='额外一波'),
    dict(type='count', category='stone', name='每波加一名'),
    dict(type='swap', category='gem', name='每波换一名'),
]

# 超频 I–V：核心上的工艺，逐级解锁；用料为原双生一列（IV 改为夜冥锭＋扼塞锭，2026-12-08 作者定）加残片（草拟：N 级 N 份）
OVERCLOCK = {
    1: dict(stage='1.2.3', items=[('紫晶石', 1), ('感应砖', 1), ('裂隙残片', 1)]),
    2: dict(stage='1.2.9', items=[('风锻板', 1), ('云母钢锭', 1), ('裂隙残片', 2)]),
    3: dict(stage='2.2.0', items=[('御腐锭', 1), ('青金石', 1), ('裂隙残片', 3)]),
    4: dict(stage='2.2.2', items=[('夜冥锭', 1), ('扼塞锭', 1), ('裂隙残片', 4)]),
    5: dict(stage='2.2.4', items=[('虚空核心', 1), ('幽光紫水晶', 1), ('裂隙残片', 5)]),
}
OVERCLOCK_PRESSURE = dict(health=0.12, attack=0.08)      # II 普通怪生命 +12%，III 普通怪直接攻击 +8%

# 波次与次数（文档第 2、4 节）
WAVES = {1: 3, 2: 4, 3: 5, 4: 6}
COUNTS = {1: [4, 5, 6], 2: [5, 6, 7, 8], 3: [6, 7, 8, 9, 10], 4: [7, 8, 9, 10, 11, 12]}
WAVE_TIME = dict(base=70, step=10)            # 第 n 波 70＋10n 秒
SETUP_TICKS = 100                             # 每波准备 5 秒（主包网关的普通波为 80–100 刻）
SHARD_BASE = {1: 3, 2: 5, 3: 7, 4: 9}
# 完成时的 DLC 施工料（草拟）：I 耀魂碎片，II–IV 为各档的施工催化
COMPLETION = {1: [('slashblade:proudsoul', 4)], 2: [('kubejs:alter_fiery', 1)],
              3: [('kubejs:basepoint_alloy', 1)], 4: [('titan_moon:tholin_fibre', 1)]}
LEAVE_DISTANCE = 128                          # 全部参与者离起点超过这么远（或换维度）判负
SPAWN_RADIUS = 16                             # 草拟
MOB_RETURN_DISTANCE = 128                     # 草拟：怪离起点超过这么远就传回起点附近
JOIN_RADIUS = 32                              # 起点这么近的玩家算参与者
CHARGE_SHARDS = 1                             # 草拟：每次充能另扣的残片
TORCH = dict(min_core=2, shards=1, materials=4, reward_shards=1, reward_materials=2)

# 逐波加成：同主包网关（gateway_helpers.js、s4_gw.js、s5_0_gateway_helpers.js 的普通波），波数不够时按最后两波的差值延伸
MYTHIC = dict(health=[0.5, 1.0, 2.0], attack=[2, 3, 5], attack_op='addition', speed=0.1, knockback=0.9)
S4 = dict(health=[0.5, 0.75, 1.0, 1.25, 1.5, 1.75], attack=[1, 1.5, 2, 2.5, 3, 3.5], attack_op='addition',
          speed=0.1, knockback=0.6)
TITAN = dict(health=[0.10, 0.15, 0.20, 0.30, 0.35, 0.40], attack=[0.025, 0.025, 0.05, 0.075, 0.075, 0.10],
             attack_op='multiply_base', speed=0.05, knockback=0.5)
DR4 = dict(health=[0.10, 0.15, 0.20, 0.25, 0.30, 0.35], attack=[0.025, 0.025, 0.05, 0.075, 0.075, 0.10],
           attack_op='multiply_base', speed=0.05, knockback=0.5)
SATURN = dict(health=[0.5, 1.0], attack=[0.1, 0.2], attack_op='multiply_total', speed=0.1, knockback=0.9)
DEFAULT = MYTHIC                               # 没有主包网关的地区用神话传送门的普通波


def pool(normals, extras=()):
    return dict(normals=list(normals), extras=list(extras))


def sgj(planet, normals, extras, bosses, material):
    return dict(id=f'sgj_{planet}', name=f'星门星球 {planet}', dims=[f'sgjourney:{planet}'], tier=3,
                pools=[pool(normals, extras)],
                bosses=[f'sdbf:sgjourney/{planet}/{b.replace(":", "_")}' for b in bosses],
                materials=[material], waves=S4)


def dr4(branch, normals, extras, boss, elite):
    return pool(normals, extras), [f'sdbf:deep_realm_4/{branch}/{e.replace(":", "_")}' for e in (boss, elite)]


_DR4 = [dr4('arid', ['minecraft:husk', 'cataclysm:koboleton', 'minecraft:skeleton'], [], 'minecraft:husk', 'cataclysm:koboleton'),
        dr4('infernal', ['minecraft:wither_skeleton', 'thermal:basalz', 'minecraft:blaze'], [],
            'minecraft:wither_skeleton', 'thermal:basalz'),
        dr4('woodland', ['minecraft:vindicator', 'twilightforest:redcap', 'twilightforest:hostile_wolf'],
            ['twilightforest:redcap_sapper'], 'minecraft:vindicator', 'twilightforest:redcap_sapper'),
        dr4('oceanic', ['minecraft:drowned', 'cataclysm:deepling', 'cataclysm:deepling_priest'], [],
            'minecraft:drowned', 'cataclysm:deepling')]

# 地区：主包 enemy_attributes_patterns.js 的 dimensionStages 取大阶为档；怪池逐地区手列（草拟）。
# bosses 为空时取 Apotheosis 里维度含该地区的首领（主包 enemy/boss/ 下按维度注册）。
REGIONS = [
    dict(id='deep_realm_1', name='深境一层', dims=['sdbf:deep_realm_level_1'], tier=1,
         pools=[pool(['minecraft:zombie', 'minecraft:skeleton', 'minecraft:spider'], ['species:ghoul', 'minecraft:witch'])],
         bosses=['sdbf:deep_realm_1/terra_entity_giant_shelly', 'sdbf:deep_realm_1/terra_entity_tomb_crawler'],
         materials=['minecraft:iron_ingot', 'minecraft:gold_ingot'], waves=MYTHIC),
    dict(id='twilight', name='暮色森林', dims=['twilightforest:twilight_forest'], tier=1,
         pools=[pool(['twilightforest:kobold', 'twilightforest:redcap', 'twilightforest:skeleton_druid'],
                     ['twilightforest:fire_beetle'])],
         bosses=[], materials=['twilightforest:ironwood_ingot', 'twilightforest:raven_feather'], waves=DEFAULT),
    dict(id='aether', name='天境', dims=['aether:the_aether'], tier=1,
         pools=[pool(['aether:cockatrice', 'aether:blue_swet', 'deep_aether:venomite'], ['aether:zephyr'])],
         bosses=[], materials=['aether:ambrosium_shard', 'aether:zanite_gemstone'], waves=DEFAULT),
    dict(id='moon', name='月球', dims=['ad_astra:moon'], tier=1,
         pools=[pool(['minecraft:zombie', 'ad_astra:corrupted_lunarian', 'minecraft:stray'],
                     ['minecraft:spider', 'ad_astra:star_crawler'])],
         bosses=['sdbf:moon/ad_astra_corrupted_lunarian', 'sdbf:moon/ad_astra_star_crawler'],
         materials=['ad_astra:desh_ingot', 'minecraft:iron_ingot'], waves=MYTHIC),
    dict(id='nether', name='下界', dims=['minecraft:the_nether'], tier=1,
         pools=[pool(['minecraft:zombified_piglin', 'terra_entity:demon_eye', 'minecraft:blaze'],
                     ['minecraft:zoglin', 'minecraft:wither_skeleton'])],
         bosses=['apotheosis:the_nether/piglin_brute', 'apotheosis:the_nether/wither_skeleton',
                 'apotheosis:the_nether/zombified_piglin'],
         materials=['minecraft:gold_ingot', 'minecraft:blaze_rod'], waves=MYTHIC),
    dict(id='mars', name='火星', dims=['ad_astra:mars'], tier=1,
         pools=[pool(['ad_astra:martian_raptor', 'minecraft:husk', 'minecraft:phantom'],
                     ['minecraft:zoglin', 'minecraft:wither_skeleton'])],
         bosses=['sdbf:mars/ad_astra_martian_raptor', 'sdbf:mars/ad_astra_star_crawler'],
         materials=['minecraft:gold_ingot', 'ad_astra:ostrum_ingot'], waves=MYTHIC),
    dict(id='deep_realm_2', name='深境二层', dims=['sdbf:deep_realm_level_2'], tier=2,
         pools=[pool(['terra_entity:pixie', 'terra_entity:spore_zombie', 'terra_entity:spore_skeleton'],
                     ['terra_entity:granite_elemental', 'terra_entity:possess_armor'])],
         bosses=['sdbf:deep_realm_2/terra_entity_pixie', 'sdbf:deep_realm_2/terra_entity_possess_armor',
                 'sdbf:deep_realm_2/terra_entity_granite_elemental'],
         materials=['kubejs:mysterious_alkali_crystal'], waves=S4),
    dict(id='venus', name='金星', dims=['ad_astra:venus'], tier=2,
         pools=[pool(['ad_astra:pygro', 'ad_astra:zombified_pygro', 'ad_astra:mogler'],
                     ['ad_astra:pygro_brute', 'ad_astra:zombified_mogler'])],
         bosses=[], materials=['ad_astra:calorite_ingot'], waves=DEFAULT),
    dict(id='mercury', name='水星', dims=['ad_astra:mercury'], tier=2,
         pools=[pool(['ad_astra:zombified_mogler', 'minecraft:magma_cube', 'cataclysm:koboleton'], ['cataclysm:wadjet'])],
         bosses=[], materials=['ad_astra:mercury_stone'], waves=DEFAULT),
    dict(id='midnight', name='深境三层', dims=['midnight:the_midnight'], tier=2,
         pools=[pool(['midnight:rifter', 'midnight:stinger', 'midnight:nova'], ['midnight:nightstag'])],
         bosses=[], materials=['midnight:nagrilite_ingot'], waves=DEFAULT),
    dict(id='undergarden', name='深园', dims=['undergarden:undergarden'], tier=2,
         pools=[pool(['undergarden:rotling', 'undergarden:rotwalker', 'undergarden:muncher'],
                     ['undergarden:rotbeast', 'undergarden:nargoyle'])],
         bosses=[], materials=['undergarden:froststeel_ingot', 'undergarden:utherium_crystal'], waves=DEFAULT),
    dict(id='the_end', name='末地', dims=['minecraft:the_end'], tier=2,
         pools=[pool(['minecraft:enderman', 'minecraft:endermite', 'cataclysm:endermaptera'], ['minecraft:shulker'])],
         bosses=[], materials=['minecraft:ender_pearl', 'minecraft:popped_chorus_fruit'], waves=DEFAULT),
    dict(id='asteroid_belt', name='小行星带', dims=['sdbf:asteroid_belt'], tier=3,
         pools=[pool(['minecraft:zombie', 'minecraft:skeleton', 'terra_entity:meteor_head'],
                     ['minecraft:cave_spider', 'terra_entity:demon_eye'])],
         bosses=['sdbf:asteroid_belt/minecraft_zombie', 'sdbf:asteroid_belt/terra_entity_meteor_head',
                 'sdbf:asteroid_belt/terra_entity_wyvern'],
         materials=['nuclearcraft:cobalt_ingot', 'nuclearcraft:platinum_ingot'], waves=DEFAULT),
    dict(id='bumblezone', name='黄蜂领域', dims=['the_bumblezone:the_bumblezone'], tier=3,
         pools=[pool(['the_bumblezone:rootmin', 'the_bumblezone:honey_slime'], ['minecraft:evoker'])],
         bosses=[], materials=['the_bumblezone:honey_crystal_shards', 'minecraft:honeycomb'], waves=DEFAULT),
    dict(id='saturn_ring', name='土星环', dims=['slashblade_sendims:saturn_ring'], tier=3,
         pools=[pool(['twilightforest:lower_goblin_knight', 'twilightforest:pinch_beetle', 'twilightforest:helmet_crab'],
                     ['twilightforest:blockchain_goblin', 'twilightforest:yeti'])],
         bosses=[], materials=['tetra:geode', 'slashblade:proudsoul'], waves=SATURN),
    dict(id='inside_the_end', name='末地里', dims=['sdbf:inside_the_end'], tier=3,
         pools=[pool(['minecraft:endermite', 'terra_entity:ghost', 'terra_entity:possess_armor'],
                     ['minecraft:evoker', 'minecraft:vindicator'])],
         bosses=[f'sdbf:inside_the_end/{e}' for e in ('terra_entity_possess_armor', 'minecraft_vindicator',
                 'minecraft_shulker', 'minecraft_endermite', 'terra_entity_ghost', 'minecraft_evoker', 'terra_entity_wyvern')],
         materials=['draconicevolution:draconium_dust', 'minecraft:ender_pearl'], waves=S4),
    sgj('abydos', ['minecraft:husk', 'minecraft:spider', 'cataclysm:koboleton'], ['undergarden:sploogie', 'cataclysm:wadjet'],
        ['minecraft:spider', 'undergarden:sploogie', 'cataclysm:koboleton', 'cataclysm:wadjet'], 'sgjourney:raw_naquadah'),
    sgj('athos', ['minecraft:zombie', 'minecraft:skeleton', 'minecraft:spider'], ['twilightforest:hostile_wolf', 'species:leaf_hanger'],
        ['minecraft:zombie', 'species:leaf_hanger', 'twilightforest:hostile_wolf', 'minecraft:witch'], 'aether:ambrosium_shard'),
    sgj('chulak', ['minecraft:zombie', 'twilightforest:redcap', 'minecraft:pillager'],
        ['twilightforest:lower_goblin_knight', 'species:ghoul'],
        ['minecraft:zombie', 'twilightforest:redcap', 'minecraft:pillager', 'twilightforest:lower_goblin_knight'],
        'sgjourney:naquadah_nugget'),
    sgj('lantea', ['minecraft:drowned', 'cataclysm:deepling', 'cataclysm:symbiocto'],
        ['cataclysm:deepling_angler', 'cataclysm:deepling_brute'],
        ['minecraft:drowned', 'cataclysm:deepling', 'cataclysm:deepling_angler', 'cataclysm:deepling_brute'],
        'minecraft:prismarine_shard'),
    sgj('rima', ['minecraft:skeleton', 'minecraft:spider', 'species:cliff_hanger'], ['darkerdepths:body_snatcher', 'species:quake'],
        ['minecraft:skeleton', 'minecraft:enderman', 'species:cliff_hanger', 'species:quake'], 'sgjourney:raw_naquadah'),
    sgj('tollan', ['minecraft:magma_cube', 'minecraft:blaze', 'minecraft:wither_skeleton'],
        ['thermal:basalz', 'twilightforest:carminite_ghastling'],
        ['minecraft:magma_cube', 'minecraft:blaze', 'minecraft:wither_skeleton', 'thermal:basalz'], 'sgjourney:raw_trinium'),
    sgj('unitas', ['minecraft:husk', 'midnight:nova', 'midnight:crystal_bug'], ['ad_astra:sulfur_creeper', 'undergarden:scintling'],
        ['minecraft:husk', 'ad_astra:sulfur_creeper', 'midnight:nova', 'species:quake'], 'sgjourney:unity_shard'),
    dict(id='overworld', name='主世界', dims=['minecraft:overworld'], tier=3, requires_tag='sdbf.world_lock',
         pools=[pool(['minecraft:zombie', 'minecraft:skeleton', 'minecraft:spider'], ['minecraft:witch', 'minecraft:vindicator'])],
         bosses=[], materials=['minecraft:echo_shard', 'minecraft:diamond'], waves=DEFAULT),
    dict(id='glacio', name='霜原星', dims=['ad_astra:glacio'], tier=4,
         pools=[pool(['cataclysm:draugr', 'cataclysm:royal_draugr'], ['cataclysm:elite_draugr'])],
         bosses=[], materials=['ad_astra:ice_shard'], waves=DEFAULT),
    dict(id='titan', name='土卫六', dims=['titan_moon:titan'], tier=4,
         pools=[pool(['titan_moon:tholin_weaver', 'titan_moon:ammonia_stalker', 'titan_moon:corrupted_probe'],
                     ['titan_moon:cryo_scavenger'])],
         bosses=[f'sdbf:titan/titan_moon_{e}' for e in ('cryo_scavenger', 'tholin_weaver', 'corrupted_probe', 'ammonia_stalker')],
         materials=['titan_moon:meteoric_iron_ingot', 'titan_moon:cryo_carapace'], waves=TITAN),
    dict(id='deep_realm_4', name='深境四层', dims=['deeprealm_4th:fourth_layer'], tier=4,
         pools=[p for p, _ in _DR4], bosses=[b for _, bs in _DR4 for b in bs],
         materials=['deeprealm_4th:star_slurry_crystal'], waves=DR4),
]

EN = {
    PEARL: ('Rift Pearl', ''),
    'rift_pearl/core': ('Rift Core', ''),
    'rift_pearl/stabilizer': ('Stabilizer', ''),
    'rift_pearl/probe': ('Depth Probe', ''),
    'rift_pearl/torch': ('Frost Torch', ''),
    'rift_pearl/overclock': ('Overclock', ''),
}

RIFT = dict(pearl=PEARL, cores=CORES, stab_types=STAB_TYPES, stab_groups=STAB_GROUPS, stab_fit=STAB_FIT,
            probes=PROBES, overclock=OVERCLOCK, overclock_pressure=OVERCLOCK_PRESSURE, waves=WAVES, counts=COUNTS,
            wave_time=WAVE_TIME, setup_ticks=SETUP_TICKS, shard_base=SHARD_BASE, completion=COMPLETION,
            leave_distance=LEAVE_DISTANCE, spawn_radius=SPAWN_RADIUS, mob_return_distance=MOB_RETURN_DISTANCE,
            join_radius=JOIN_RADIUS, charge_shards=CHARGE_SHARDS, torch=TORCH, regions=REGIONS)

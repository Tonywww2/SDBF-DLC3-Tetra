import os
from tpl import *
R={}; F=0.25
R['疫爆']=per_proc(10,F,1.15); R['疫强4']=per_proc(4,F,1.15); R['疫强3']=per_proc(3,F,1.15)
R['疫核']=per_proc(10,F,1.15); R['传染']=per_proc(6,F,1.15); R['纹样']=per_proc(4,F,1.15)
R['合']=per_proc(10+15+10+4,F,1.15)
R['毒液']=per_proc(10,0.7,0.95); R['迷失']=frac(8,1.0); R['疯狂']=only(per_proc(10,0.2,1.10),'234'); R['撒毒']=per_proc(10,0.25,0.95)
R['毒素瓶']=only(per_proc(7,F,1.15),'234'); R['疫爆级']=per_proc(2,F,1.15); R['迷失级']=frac(2,1.0)
R['纹样防']=defense(6); R['瓶防']=only(scale(defense(10),3),'234')
d=Doc(); w=d.w
w('# DLC3 瘟疫与迷失体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。A 系起手给目标挂疫痕，下劈落地或一轮幻影剑引爆疫痕；血槽的毒液在疫痕期间持续掉血，并挂上虚弱与重伤。目标身上的有害状态越多，镶嵌的迷失给的近战增伤越高。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['疫痕的入口从 B3／B4 改为 A 系起手（`combo_a1`、`combo_a2`），引爆从 A3 改为下劈落地（`aerial_cleave_landing`）或一轮幻影剑。',
 '疫伤、疫强改为份额：刀条给**疫伤**，刀柄、刀鞘、刀镡和缠带给**疫强**，都并入疫爆。原每轮 0.36 × B 的公共预算取消，改由各效果的份额控制。',
 '迷失从「B3 计数状态」改为镶嵌词条：目标每带一种有害状态，本玩家对它的近战直击增伤，最多 3 种。',
 '剧毒法术、毒素、简化传播、永恒疯狂、挥刃撒毒保留，分别落到血槽、纹样、鞘芯和刃形。毒素瓶的六种配方精简为四种，只决定施加哪种状态。',
 '瘟疫伤害为**元素**结算（DLC 毒素伤害类型，无视护甲）。',
 '原包的瘟疫物品多数来自主包没有安装的模组。铀系物品原转给辐射体系；2026-12-02 辐射体系改为[癫火体系](DLC3-癫火体系设计.md)，辐射材料（荒原土、中子、钍锭、辐照土星砂、辐射零件组）和铀系条目并回本体系，作为污染物给疫伤、疫强和迷失。'])
w()
w('## 1. 循环'); w()
for t in ['1. **疫痕。** 装有任一瘟疫词条部件时，A 系起手的首个有效直击给目标挂疫痕 6 秒，并上中毒 I 2 秒（同一目标每 2 秒一次）。',
 '2. **疫爆。** 下劈落地的首个有效直击，或一轮幻影剑的首个命中，打在疫痕目标上时消耗疫痕，分两跳造成瘟疫伤害（间隔 1 秒）。玩家冷却 4 秒。全身疫伤、疫强、疫核或传染、瘟疫纹样和混合毒素打磨的份额相加。',
 '3. **毒液（血槽）。** 疫痕存续期间每秒一跳瘟疫伤害，第一跳时上虚弱 I、重伤各 4 秒。',
 '4. **迷失（镶嵌）。** 目标身上每有一种中毒、虚弱、凋零、重伤，本玩家对它的近战直击伤害提高，最多计 3 种。',
 '5. **刃形（二选一）。** 永恒疯狂（2.x 起）：SA 首个命中至少带两种有害状态的目标时，追加三跳瘟疫伤害。撒毒：B 系中段的首个有效直击把施工时选定的配方洒向 3 格内最多 3 个敌人，并对主目标造成瘟疫伤害。',
 '6. **鞘芯（二选一）。** 疫核：疫爆 +10 份。传染：疫爆 +6 份，并把疫痕传给 4 格内最多 2 个敌人（按范围规则不计预算，各取主目标的 30%）。']: w(t)
w()
w('撒毒的四种配方：箭毒花瓣 `aether:aechor_petal`（中毒 II 3 秒）、疫纤孢子 `aether_redux:blighted_spores`（虚弱 II 3 秒）、凋零玫瑰（凋零 II 3 秒）、毒刺 `sakura:glass_stinger`（重伤 3 秒）。四种配方是四种改造，施工时配方放在最后一格；配方只决定状态，不改伤害。重伤为神话属性的 `attributeslib:grievous`（受到的治疗降低）。'); w()
w('## 2. 效果与数值'); w()
w('数值按平衡模型第 5 节计算。疫爆列两跳合计；迷失按目标平均带 2 种状态、迷失覆盖一半输出时间折算，表中为每种状态的增伤。'); w()
effects(d,[
('疫伤：疫爆','刀条材料','10','E02 挂疫痕；E10 下劈落地或 E15 一轮幻影剑引爆，4 秒','元素，两跳','1.15',v(R['疫爆'])),
('疫强（每件）','刀柄、刀鞘材料；缠带','各 4','并入疫爆','元素','1.15',v(R['疫强4'])),
('疫强（每件）','刀镡材料','3','并入疫爆','元素','1.15',v(R['疫强3'])),
('疫核','鞘芯','10','并入疫爆','元素','1.15',v(R['疫核'])),
('传染','鞘芯（二选一）','6','并入疫爆；疫痕传给 2 个敌人','元素，范围','1.15',v(R['传染'])),
('瘟疫纹样 4 件','纹饰与套装','4','并入疫爆','元素','1.15',v(R['纹样'])),
('疫爆合计','—','39','疫伤＋疫强 4 件＋疫核＋纹样','元素','—',v(R['合'])),
('毒液','血槽','10','疫痕期间每秒一跳','元素','0.95',v(R['毒液'])),
('迷失（每种状态）','镶嵌','8','E20 目标带有害状态','增益：近战直击 +x%（最多 3 种）','1.00',v(R['迷失'],'pct')),
('永恒疯狂','刃形','10','E13 SA 首个命中，需两种状态','元素，三跳合计','1.10',v(R['疯狂'])),
('撒毒','刃形（二选一）','10','E06 B 系中段，4 秒','元素；状态洒向 3 个敌人','0.95',v(R['撒毒'])),
('毒雾','锻核：毒素瓶','7','疫爆后 3 秒内分 3 跳','元素','1.15',v(R['毒素瓶'])),
])
w()
w('疫爆的成套合计在 3.x、4.x 会触到单次上限，多出的部分转为 3 秒全伤害加成。'); w()
w('**打磨**（两条线选一；I 级 1.x、II 级 2.x、III 级 3.x、IV–V 级 4.x 开放，每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['混合毒素 I–V','疫爆伤害 +（每级，并入）',v(R['疫爆级'])],
 ['迷失 I–V','迷失每种状态 +（每级）',v(R['迷失级'],'pct')]],['---','---','---:','---:','---:','---:'])
w()
w('**防御**：'); w()
d.table(['效果','配装位','份额','效果','1 档','2 档','3 档','4 档'],[
 ['瘟疫纹样 2 件','纹饰与套装','防御 6','攻击者每带一种有害状态，受到它的直接伤害 −（最多 3 种）',v(R['纹样防'],'pct')],
 ['毒素瓶','锻核','防御 10','受到的中毒、凋零伤害 −',v(R['瓶防'],'pct')]],['---','---','---:','---','---:','---:','---:','---:'])
w()
w('**毒素瓶**（锻核位的模块化饰品，用随包的 Tetra JS 注册，见[新增物品规则](DLC3-新增物品规则.md)第 4 节）：瓶身腐化晶莲、瓶塞黑木木板、毒芯按档用御腐水晶、腐化晶莲、花粉团、毒性腺体。头盔自然证印（疫化催生、传染病）见[荣耀之证头盔](DLC3-荣耀之证头盔设计.md)。'); w()
w('## 3. 材料词条表'); w()
w('部件的瘟疫词条按材料查表。主包与 Tetra 自带材料不改属性和配方，只在装了 DLC 后多出词条；DLC 材料是单个物品，新定义为 Tetra 材料。'); w()
M=[
('腐肉 `minecraft:rotten_flesh`','DLC 缠带材料','1.1','skin','—','—','疫强 1 档（缠带）',1,1),
('黑木木板 `twilightforest:dark_planks`','DLC 刀柄、刀鞘材料（暮色森林）','1.2','wood','—','疫强 1 档（柄、鞘）','—',1,1),
('御腐水晶 `undergarden:utherium_crystal`','DLC 镶嵌材料（主包月球配方已用）','1.2','dlc3_socket','—','—','迷失 1 档',1,1),
('荒原土 `nuclearcraft:wasteland_earth`','DLC 刀条材料（主包月球配方已用）','1.2','stone','疫伤 1 档（易碎）','—','—',1,1),
('缠怨藤','Tetra `fibre/twisting_vine`','1.3','fibre','—','疫强 1 档（鞘、镡）','疫强 1 档（缠带）',1,0),
('御腐','主包 `utherium`（`forge:ingots/utherium`）','2.2.0','metal','疫伤 2 档','疫强 2 档','—',2,0),
('中子','主包 `neutronium`（`forge:ingots/neutronium`）','2.2.2','metal','疫伤 2 档','疫强 2 档','—',2,0),
('腐化晶莲 `kubejs:corrupted_crystalotus`','DLC 刀条、刀镡材料','2.2','gem','疫伤 2 档','疫强 2 档（镡）','—',2,1),
('晶核莲 `midnight:crystalotus`','DLC 镶嵌材料','2.2','dlc3_socket','—','—','迷失 2 档',2,1),
('油绿木板 `undergarden:grongle_planks`','DLC 刀柄、刀鞘材料（地下花园）','2.2','wood','—','疫强 2 档（柄、鞘）','—',2,1),
('钍锭 `nuclearcraft:thorium_ingot`','DLC 部件材料','3.1','metal','疫伤 3 档','疫强 3 档','—',3,1),
('混沌稳定锚','主包特殊材料 `chaos_anchor`','3.2.1','metal','疫伤 3 档','疫强 3 档','—',3,0),
('花粉团 `the_bumblezone:pollen_puff`','DLC 镶嵌材料','3.2','dlc3_socket','—','—','迷失 3 档',3,1),
('绿色刚玉簇 `quark:green_corundum_cluster`','DLC 刀条材料（主世界 3.3 解锁后可采；镶嵌词条见幻影刃）','3.3','gem','疫伤 3 档','—','—',3,1),
('辐照土星砂 `kubejs:irradiated_saturn_dust`','DLC 镶嵌材料','3.3','dlc3_socket','—','—','迷失 3 档',3,1),
('辐射零件组','主包 `radiation_components`','3.3.4','metal','疫伤 3 档','疫强 3 档','—',3,0),
('毒性腺体 `titan_moon:toxic_gland`','DLC 刀鞘、刀镡与镶嵌材料','4.1','skin','—','疫强 4 档（鞘、镡）','迷失 4 档',4,1),
]
mats_table(d,M)
w()
w('4.x 没有瘟疫刀条材料，4.x 的疫伤靠刀条材料的升格和改造 IV 档。表中的材料都可升格：DLC 材料按目标阶段重算硬度、密度，主包与 Tetra 自带材料只提高词条档（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('毒液','血槽','蜘蛛眼 ×2 ＋ 腐肉 ＋ 骨粉','腐化晶莲 ＋ 蜘蛛眼 ×2','花粉团 ×2 ＋ 腐化晶莲','毒性腺体 ＋ 腐化晶莲',[1,2,3,4]),
('永恒疯狂','刃形','—','虚空核心 ＋ 腐化晶莲','花粉团 ＋ 虚空核心 ＋ 腐化晶莲','毒性腺体 ×2 ＋ 虚空核心',[2,3,4]),
('撒毒','刃形','蜘蛛眼 ×2 ＋ 腐肉 ×2','腐化晶莲 ＋ 晶核莲','花粉团 ＋ 腐化晶莲','毒性腺体 ＋ 花粉团',[1,2,3,4]),
('疫核','鞘芯','黑木木板 ×2 ＋ 蜘蛛眼 ×2','御腐锭 ×2 ＋ 腐化晶莲','混沌稳定锚 ＋ 花粉团','毒性腺体 ＋ 御腐锭 ×2',[1,2,3,4]),
('传染','鞘芯','—','腐化晶莲 ＋ 晶核莲 ＋ 苔藓块','花粉团 ＋ 腐化晶莲 ×2','毒性腺体 ＋ 腐化晶莲',[2,3,4]),
('瘟疫纹样','纹饰与套装','沙丘或向导纹饰模板 ＋ 蜘蛛眼','同 I ＋ 腐化晶莲','同 I ＋ 花粉团','同 I ＋ 毒性腺体',[1,2,3,4]),
]
cons_table(d,C,['打磨（两条线共用用料）','打磨','I：蜘蛛眼','II：腐化晶莲','III：花粉团','IV：毒性腺体；V：托林粉末'])
w()
w('## 5. 规则与上限'); w()
bullets(d,['**疫痕。** 每个目标按玩家分别记录，多人各挂各的。每次疫爆只消耗自己的疫痕。',
 '**状态。** 只认中毒、虚弱、凋零、重伤四种（拔刀剑自带缓慢，失明对多数敌人无效，2026-12-02 改）；免疫某种状态的敌人不计这一种，但照常挂疫痕、吃瘟疫伤害。首领按主包规则免疫控制类状态。',
 '**单次上限。** 疫爆两跳合计、永恒疯狂三跳合计超过上限（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）时，超出部分转为 3 秒全伤害加成。',
 '**污染物。** 原辐射材料按瘟疫词条结算（DLC 毒素伤害类型），DLC 的伤害不给玩家增加 NuclearCraft 辐射值。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 45 项瘟疫材料定义和原辐射体系的 9 项定义按下表落地；其中 2 项转给癫火体系。'); w()
X=[(26,'bone/spider_mandible','1.1','归并撒毒 I（蜘蛛眼）'),(32,'radiation_zone_reborn:radiated_bone','3.x','归并毒液 III'),
(54,'fibre/twisting_ivy','1.3','归并 Tetra 缠怨藤'),(55,'fibre/twisting_vine','1.3','归并 Tetra 缠怨藤（缠带：疫强）'),
(59,'radiation_zone_reborn:wastefiber','1.3','归并 Tetra 缠怨藤'),(60,'fibre/azure_vines','4.1','归并传染 IV'),
(65,'fibre/warped_moss','2.2','传染 II（苔藓块）'),(87,'gem/flawless_green_corundum_cluster','3.3','DLC 刀条材料：绿色刚玉簇'),
(104,'gem/rose_crystal_shard','4.1','归并毒性腺体（镶嵌）'),(106,'gem/eye_crystal','2.2.4','永恒疯狂 II 施工料'),
(140,'heavy_core/uranium_block','2.2','归并疫核 II'),(225,'metal/warpedite_ingot','1.2','归并疫核 I'),
(256,'metal/enriched_uranium','2.2.2','归并主包中子'),(317,'paper/witch_residence_map','2.2','归并瘟疫纹样 II'),
(343,'minecraft:fermented_spider_eye','1.1','归并毒液 I'),(344,'minecraft:spider_eye','1.1','毒液 I'),
(353,'reinforced_fuller/poison_spell','2.2','毒液 II'),(355,'reinforced_fuller/radon_bottle','3.2','归并毒液 III'),
(356,'reinforced_fuller/toxic_paste','3.2','毒液 III'),(367,'rod/anchor_handle','1.2','归并黑木木板（刀柄）'),
(371,'rod/dark_rod','1.2','DLC 刀柄、刀鞘材料：黑木木板'),(373,'rod/keyof_pestilence','1.2','归并黑木木板'),
(381,'rod/uranium_rod','2.2.2','归并主包中子（刀柄）'),(382,'rod/enriched_uranium_rod','3.1','归并钍锭'),
(390,'rong_yao_zhi_zheng/nature_crystal','2.2','头盔自然证印，见荣耀之证头盔'),(404,'rong_yao_zhi_zheng/celestial_coilvine_broken_vine','4.x','头盔自然证印（传染病），见荣耀之证头盔'),
(454,'fibre/haunted_membrane','1.1','归并腐肉（缠带）'),(455,'kubejs:giant_sandworm_skin','1.1','归并腐肉（缠带）'),
(458,'skin/monster_skin','1.1','DLC 缠带材料：腐肉'),(461,'radiation_zone_reborn:tyrant_skin','1.1','归并腐肉（缠带）'),
(507,'socket/envy_gem_ex','1.2','DLC 镶嵌材料：御腐水晶'),(521,'socket/lord_pumpkinheads_lamp','1.2','归并御腐水晶'),
(522,'socket/nature_crystal','2.2','头盔自然证印，见荣耀之证头盔'),(538,'socket/smoldering_infernal_ember','2.2','DLC 镶嵌材料：晶核莲'),
(572,'socket/uranium_shard','3.3','归并辐照土星砂（迷失）'),(573,'socket/uranium','3.1','归并钍锭'),
(605,'socket/envy_gem','4.1','归并毒性腺体（镶嵌）'),(625,'stone/brick','1.2','归并御腐水晶（迷失）'),
(629,'stone/fel_soil','2.2','归并撒毒 II'),(638,'stone/acidic_radrock','1.2','归并荒原土'),
(711,'trim_smithing_template/dune_armor_trim_smithing_template','1.1','瘟疫纹样（模板）'),(721,'trim_smithing_template/wayfinder_armor_trim_smithing_template','1.1','瘟疫纹样（向导模板也可）'),
(739,'upgrade_templates/magicka_scale_upgrade_smithing_template','3.x','归并瘟疫纹样 III'),(748,'wood/azalea_planks','1.2','归并黑木木板'),
(762,'wood/grongle_planks','2.2','DLC 刀柄、刀鞘材料：油绿木板'),
(33,'radiation_zone_reborn:rat_tooth（原辐射）','1.x','归并毒液 I'),(95,'gem/uranium_spurs（原辐射）','2.2','归并毒液 II'),
(108,'gem/phobotite（原辐射）','2.2.4','转给癫火体系：归并狂焰 II'),(258,'radiation_zone_reborn:giantrock_ingot（原辐射）','2.2.2','归并主包中子'),
(563,'socket/nuclear_furnace_component（原辐射）','1.2.4','归并疫核 I'),(580,'radiation_zone_reborn:radiance_crystal_shard（原辐射）','2.2','归并疫核 II'),
(583,'radiation_zone_reborn:radioactive_flame（原辐射）','2.2.3','转给癫火体系：归并狂焰 II'),(584,'radiation_zone_reborn:radiant_pearl（原辐射）','3.3','归并辐照土星砂（迷失）'),
(642,'stone/radrock（原辐射）','1.2','DLC 刀条材料：荒原土')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1,1])
w(f"瘟疫体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['2.x、3.x、4.x 各配一套瘟疫成套配装（疫伤刀条、疫强柄鞘镡与缠带、迷失、毒液、疫核或传染、混合毒素打磨、毒素瓶），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '测状态计数：中毒、虚弱、凋零、重伤分别生效与免疫时迷失的层数。',
 '测疫爆入口：下劈落地与幻影剑谁先命中谁消耗；多人各自的疫痕互不消耗。',
 '测传染的副目标不再继续传染。'])
p=os.path.join(DOCS,'DLC3-瘟疫体系设计.md'); print(d.save(p), cnt)
for k in ['疫爆','合','毒液','疯狂','撒毒','毒素瓶']: print(k, v(R[k]))
print('迷失',v(R['迷失'],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 疫痕：A 系起手首中挂 6 秒（每个目标按玩家），顺带上中毒 I 2 秒（同一目标每 2 秒一次）；装有任一瘟疫词条部件即生效。
# 毒液（kind = mark_dot）在疫痕存续期间每秒一跳，第一跳上虚弱 I、重伤各 4 秒；疫爆消耗疫痕后停。
# 迷失、瘟疫纹样 2 件按目标（攻击者）身上的状态种数计，只认下列四种。
PLAGUE_TRAITS = ['plague_wound', 'plague_power', 'lost']
STATUSES = ['minecraft:poison', 'minecraft:weakness', 'minecraft:wither', 'attributeslib:grievous']
BLIGHT = {'id': 'plague_blight', 'max': 1, 'duration': 6, 'clear': ['death', 'dimension'],
          'apply_effects': [{'effect': 'minecraft:poison', 'amplifier': 0, 'seconds': 2, 'interval': 2}]}
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
# 撒毒的四种配方：改造 key 后缀 → (配方物品, 状态, 等级)
SPRAY = {'aechor': ('箭毒花瓣', 'minecraft:poison', 1), 'blight': ('疫纤孢子', 'minecraft:weakness', 1),
         'wither': ('凋零玫瑰', 'minecraft:wither', 1), 'stinger': ('毒刺', 'attributeslib:grievous', 0)}
EFFECTS = [
 dict(id='plague_blight_hit', name='疫痕', source=('trait', PLAGUE_TRAITS), share=0, entry='E02', kind='mark',
      params={'apply_mark': BLIGHT}, values=ONE),
 dict(id='plague_burst', name='疫伤：疫爆', source=('trait', 'plague_wound'), slots=['blade_material'], share=10, entry='E10',
      cooldown=4, kind='derived_damage',
      params={'damage_type': 'poison', 'consume_mark': 'plague_blight', 'mark_max': 1, 'ticks': 2, 'interval': 20,
              'also_entries': ['E15']}, values=R['疫爆']),
 dict(id='plague_power', name='疫强', source=('trait', 'plague_power'),
      slots=['handle_material', 'scabbard_material', 'tsuba_material', 'wrap'], share=4, kind='derived_damage',
      merge_into='plague_burst', params={'host_if_absent': True}, values=R['疫强4']),
 dict(id='plague_core', name='疫核', source=('improvement', 'slashblade/dlc3_core/plague_core'), share=10,
      kind='derived_damage', merge_into='plague_burst', values=R['疫核']),
 dict(id='plague_contagion', name='传染', source=('improvement', 'slashblade/dlc3_core/contagion'), share=6,
      kind='derived_damage', merge_into='plague_burst',
      params={'merge_params': {'aoe_radius': 4, 'aoe_max': 2, 'aoe_ratio': 0.3,
                               'spread_mark': dict(BLIGHT, radius=4, count=2)}}, values=R['传染']),
 dict(id='plague_trim_4', name='瘟疫纹样 4 件', source=('set', 'plague', 4), share=4, kind='derived_damage',
      merge_into='plague_burst', values=R['纹样']),
 dict(id='plague_trim_2', name='瘟疫纹样 2 件', source=('set', 'plague', 2), share=6, defensive=True, kind='defense',
      params={'categories': ['hostile'], 'per_attacker_effect': {'effects': STATUSES, 'max': 3}}, values=R['纹样防']),
 dict(id='plague_venom', name='毒液', source=('improvement', 'slashblade/dlc3_fuller/venom'), share=10, kind='mark_dot',
      params={'mark': 'plague_blight', 'interval': 1, 'damage_type': 'poison',
              'first_effects': [{'effect': 'minecraft:weakness', 'amplifier': 0, 'seconds': 4},
                                {'effect': 'attributeslib:grievous', 'amplifier': 0, 'seconds': 4}]}, values=R['毒液']),
 dict(id='plague_lost', name='迷失', source=('trait', 'lost'), slots=['socket'], share=8, kind='conditional_bonus',
      params={'direct_only': True, 'per_effect': {'effects': STATUSES, 'max': 3}}, values=R['迷失']),
 dict(id='plague_madness', name='永恒疯狂', source=('improvement', 'slashblade/dlc3_edge/eternal_madness'), share=10,
      entry='E13', kind='derived_damage', conditions=[{'type': 'target_effects', 'effects': STATUSES, 'min': 2}],
      params={'damage_type': 'poison', 'arm_seconds': 2, 'ticks': 3, 'interval': 20}, values=R['疯狂']),
] + [
 dict(id=f'plague_spray_{k}', name=f'撒毒（{n}）', source=('improvement', f'slashblade/dlc3_edge/spray_{k}'), share=10,
      entry='E06', cooldown=4, kind='derived_damage',
      params={'damage_type': 'poison',
              'spray_effects': {'radius': 3, 'count': 3, 'effects': [{'effect': e, 'amplifier': a, 'seconds': 3}]}},
      values=R['撒毒']) for k, (n, e, a) in SPRAY.items()
] + [
 dict(id='plague_mist', name='毒雾', source=('item', 'sdbf_dlc3_tetra:toxin_vial'), share=7, kind='derived_damage',
      params={'damage_type': 'poison', 'after': ['plague_burst'], 'ticks': 3, 'interval': 20}, values=R['毒素瓶']),
 dict(id='plague_vial_guard', name='毒素瓶：防御', source=('item', 'sdbf_dlc3_tetra:toxin_vial'), share=10, defensive=True,
      kind='defense', params={'categories': ['poison']}, values=R['瓶防']),
 dict(id='plague_hone_toxin', name='混合毒素', source=('improvement', 'slashblade/dlc3_hone/mixed_toxin'), share=2,
      kind='derived_damage', merge_into='plague_burst', params={'per_level': True}, values=R['疫爆级']),
 dict(id='plague_hone_lost', name='迷失打磨', source=('improvement', 'slashblade/dlc3_hone/lost'), share=2,
      kind='conditional_bonus', merge_into='plague_lost', params={'per_level': True}, values=R['迷失级']),
]
ITEMS = {'箭毒花瓣': 'aether:aechor_petal', '疫纤孢子': 'aether_redux:blighted_spores', '凋零玫瑰': 'minecraft:wither_rose',
         '毒刺': 'sakura:glass_stinger'}
CONS = {
 '毒液': dict(key='slashblade/dlc3_fuller/venom', desc='疫痕持续期间目标每秒受到瘟疫伤害，首次触发时附加虚弱与重伤。'),
 '永恒疯狂': dict(key='slashblade/dlc3_edge/eternal_madness', desc='SA 命中带两种以上有害状态的目标时，追加三段瘟疫伤害。'),
 '撒毒': dict(key='slashblade/dlc3_edge/spray', variants=[
     dict(suffix='aechor', name='箭毒花瓣', item='箭毒花瓣', desc='B 系中段命中时造成瘟疫伤害，并使周围敌人中毒。'),
     dict(suffix='blight', name='疫纤孢子', item='疫纤孢子', desc='B 系中段命中时造成瘟疫伤害，并使周围敌人虚弱。'),
     dict(suffix='wither', name='凋零玫瑰', item='凋零玫瑰', desc='B 系中段命中时造成瘟疫伤害，并使周围敌人凋零。'),
     dict(suffix='stinger', name='毒刺', item='毒刺', desc='B 系中段命中时造成瘟疫伤害，并使周围敌人重伤。')]),
 '疫核': dict(key='slashblade/dlc3_core/plague_core', desc='加强疫爆。'),
 '传染': dict(key='slashblade/dlc3_core/contagion', desc='加强疫爆；疫爆时将疫痕扩散至附近两个敌人。'),
 '瘟疫纹样': dict(key='armor/dlc3_trim/plague', desc='瘟疫纹样的纹饰。2 件时降低带有害状态的敌人造成的伤害，4 件时加强疫爆。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/mixed_toxin', name='混合毒素', desc='疫爆的伤害提高。'),
 dict(key='slashblade/dlc3_hone/lost', name='迷失打磨', desc='迷失的增伤提高。'),
]
HONE_LEVELS = {1: ('蜘蛛眼', 1), 2: ('腐化晶莲', 1), 3: ('花粉团', 1), 4: ('毒性腺体', 1), 5: ('托林粉末', 1)}
# 毒素瓶（锻核位的模块化饰品）：毒芯的变体决定档；毒雾与防御从 2 档起有数值
ACCESSORY = dict(item='sdbf_dlc3_tetra:toxin_vial', name='毒素瓶', curios_slot='forge_heart',
 desc='锻核饰品。疫爆后追加毒雾；受到的中毒、凋零伤害降低。',
 modules=[
  dict(slot='toxin_vial/bottle', name='瓶身', x=3, y=-1,
       variants=[dict(key='corrupted_crystalotus', name='腐化晶莲', items=[('腐化晶莲', 1)])]),
  dict(slot='toxin_vial/stopper', name='瓶塞', x=-13, y=-1,
       variants=[dict(key='dark_planks', name='黑木木板', items=[('黑木木板', 1)])]),
  dict(slot='toxin_vial/core', name='毒芯', x=3, y=19, variants=[
      dict(key='utherium_crystal', name='御腐水晶', items=[('御腐水晶', 1)], tier=1),
      dict(key='corrupted_crystalotus', name='腐化晶莲', items=[('腐化晶莲', 1)], tier=2),
      dict(key='pollen_puff', name='花粉团', items=[('花粉团', 1)], tier=3),
      dict(key='toxic_gland', name='毒性腺体', items=[('毒性腺体', 1)], tier=4)]),
 ])
EN = {
 'slashblade/dlc3_fuller/venom': ('Venom', 'Blighted targets take plague damage every second; the first tick adds Weakness and Grievous Wounds.'),
 'slashblade/dlc3_edge/eternal_madness': ('Eternal Madness', 'Slash Arts hitting a target with two or more harmful effects add three ticks of plague damage.'),
 'slashblade/dlc3_edge/spray_aechor': ('Poison Spray (Aechor Petal)', 'B-combo middle hits deal plague damage and poison nearby enemies.'),
 'slashblade/dlc3_edge/spray_blight': ('Poison Spray (Blighted Spores)', 'B-combo middle hits deal plague damage and weaken nearby enemies.'),
 'slashblade/dlc3_edge/spray_wither': ('Poison Spray (Wither Rose)', 'B-combo middle hits deal plague damage and wither nearby enemies.'),
 'slashblade/dlc3_edge/spray_stinger': ('Poison Spray (Stinger)', 'B-combo middle hits deal plague damage and inflict Grievous Wounds on nearby enemies.'),
 'slashblade/dlc3_core/plague_core': ('Plague Core', 'Strengthens Plague Burst.'),
 'slashblade/dlc3_core/contagion': ('Contagion', 'Strengthens Plague Burst; bursts pass Blight to two nearby enemies.'),
 'armor/dlc3_trim/plague': ('Plague Trim', 'Plague trim. Two pieces reduce damage from enemies with harmful effects; four pieces strengthen Plague Burst.'),
 'slashblade/dlc3_hone/mixed_toxin': ('Mixed Toxin', 'Raises Plague Burst damage.'),
 'slashblade/dlc3_hone/lost': ('Lost Honing', 'Raises the Lost bonus.'),
 'sdbf_dlc3_tetra:toxin_vial': ('Toxin Vial', 'Forge-heart accessory. Adds Toxic Mist after Plague Bursts; reduces poison and wither damage taken.'),
 'toxin_vial/bottle': ('Bottle', ''), 'toxin_vial/stopper': ('Stopper', ''), 'toxin_vial/core': ('Toxin Core', ''),
}

import os
from tpl import *
R={}
R['哨兵']=only(per_proc(4,0.1,1.10,'merge',0.69),'34'); R['荒野']=per_proc(4,0.2,1.05,'phys'); R['幽静']=only(per_proc(4,0.1,1.10,'phys'),'34')
R['尖塔']=only(per_proc(4,0.2,1.10,'merge',0.69),'234'); R['恼鬼']=only(per_proc(4,0.2,1.05,'magic'),'34')
R['监守']=only(per_proc(4,0.3,1.0,'elem'),'34'); R['猪鼻']=per_proc(4,0.2,1.15,'elem'); R['通用']=defense(6); R['锻甲']={g:x*0.05*30 for g,x in defense(6.25).items()}
d=Doc(); w=d.w
w('# DLC3 护甲纹饰与升格体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。本文档定义两样东西：一是**纹饰**的通用规则（纹样＋着色、套装计数、通用防御）和七种通用纹样；二是甲片强化里的**锻甲**（原「基础甲片升格」）。各体系自己的纹样（霜冻、炼狱、雷纹、极性、天顶、瘟疫、重甲、统御、渊海、珠光、薄荷、咒魂）写在各体系文档里，同样遵守本页规则。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['原「基础甲片升格」改名**锻甲**，避免与材料升格（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）混淆；效果统一为吸收护盾。',
 '着色不再各带一条小效果（韧性 +0.25、采掘 +3%、A3 物理 +2% 等），只决定纹饰的档。',
 '「同名功能按玩家取最高档」改为按份额相加；套装的 2 件、4 件各给一份通用防御。',
 '纹样保留原版纹饰模板：每件纹饰消耗一张对应模板，鼓励玩家收集。模板来源按主包的世界结构定阶段（见第 3 节）。Unusual End、Jerotes Village、Sodom Expansion、Born in Chaos 的模板与着色归并或取消。'])
w()
w('## 1. 纹饰规则'); w()
bullets(d,['**结构。** 每件护甲一份纹饰，由**纹样**和**着色**组成（一张两格原理图：模板格、着色格）。纹样决定效果和套装归属，着色决定这件纹饰的档。',
 '**模板。** 纹样用纹饰模板施工，每件消耗一张；原版的复制配方（模板 ＋ 7 颗钻石 ＋ 对应方块）照常可用。原模板不在主包的体系纹样（霜冻、雷纹、极性、天顶、统御、重甲、战斗姿态、咒纹）沿用各自文档的施工料配方。',
 '**套装计数。** 件数按纹样计。套装奖励的档取所计各件中最低的档。',
 '**通用防御。** 任一纹样凑满 2 件时给「受到的敌对直接伤害 −」防御 6 份，凑满 4 件时再给 6 份。两种纹样各 2 件时两份都生效；纹饰位防御合计 12 份，正好用满。',
 '**输出。** 4 件奖励用纹饰位的 4 份输出。体系纹样的 4 件奖励并入该体系的主效果，见各体系文档；2 件奖励若写了效果，属功能类。',
 '**重新施工。** 纹样、着色都可在工作台替换，替换只消耗新用料。'])
w()
w('**通用防御**（2 件、4 件各一份，防御 6 份）：受到的敌对直接伤害 −'+v(R['通用'],'pct').replace(' | ','／')+'。'); w()
w('## 2. 着色'); w()
w('着色决定纹饰的档。体系纹样的 IV 档若在体系文档里指定了着色，按体系文档；其余纹样用下表任一同档着色。'); w()
d.table(['档','着色材料'],[
 ['I（1.x）','铁锭、铜锭、金锭、红石、青金石、绿宝石、下界石英、紫水晶碎片、钻石、下界合金锭'],
 ['II（2.x）','远古金属锭、遗忆锭、熔核炽铁、末地钢'],
 ['III（3.x）','压缩铁锭、奇点合金、补天合金锭、古代灵魂'],
 ['IV（4.x）','泰坦二型复合锭、陨铁锭、托林纤维、虹移之熵']])
w()
w('## 3. 通用纹样'); w()
effects(d,[
('哨兵纹样 4 件','纹饰与套装','4','E16 闪避成功后 3 秒内的首个直击','并入命中','1.10',v(R['哨兵'],'pct')),
('荒野纹样 4 件','纹饰与套装','4','E15 一轮幻影剑的首个命中，5 秒','独立物理段','1.05',v(R['荒野'],'Bp')),
('幽静纹样 4 件','纹饰与套装','4','E13 SA 后 2 秒内光照低于 8 时的首次有效直击，冷却 5 秒','独立物理段','1.10',v(R['幽静'],'Bp')),
('监守纹样 4 件','纹饰与套装','4','并入反震（见轻重护甲与反击）','独立物理段的加成','1.00',v(R['监守'],'Bnc')),
('猪鼻纹样 4 件','纹饰与套装','4','并入奢侈打击（见金属体系、刀鞘书页）','独立物理段的加成','1.15',v(R['猪鼻'],'Bnc')),
('尖塔纹样 4 件','纹饰与套装','4','E15 幻影剑挂标，3 秒内 E03 A 系收尾兑现','并入命中','1.10',v(R['尖塔'],'pct')),
('恼鬼纹样 4 件','纹饰与套装','4','E15 一轮幻影剑的首个命中，召出恼鬼一击，5 秒','魔法','1.05',v(R['恼鬼'],'Bm')),
])
w()
w('幽静按「一半战斗时间光照低于 8」折算。猪鼻、监守 4 件把 4 份并入对应效果，表中为加上的数值（不再加护甲补偿 r）。'); w()
w('**2 件功能**：哨兵——闪避成功后 1.5 秒内地面移速 +5%；幽静——光照低于 8 时获得夜视；猪鼻——猪灵视为穿着金甲；荒野——触及 +0.05。其余纹样 2 件只有通用防御。功能类计入平衡模型第 6 节的全身上限。'); w()
w('## 4. 锻甲'); w()
w('锻甲是甲片强化（每件防御 6.25 份）的一个选项，与重甲片、轻甲衬、外层板、护心镜和各体系支架四选一。效果：每 30 秒获得最大生命 x% 的吸收护盾，各件的护盾量相加。'); w()
d.table(['效果','配装位','份额','效果','1 档','2 档','3 档','4 档'],[
 ['锻甲','甲片强化（每件）','防御 6.25','每 30 秒吸收护盾（最大生命 x%）',v(R['锻甲'],'pct')]],['---','---','---:','---','---:','---:','---:','---:'])
w()
w('## 5. 施工改造'); w()
C=[
('哨兵纹样','纹饰与套装','—','—','哨兵纹饰模板（3.3）','同左',[3,4]),
('荒野纹样','纹饰与套装','荒野纹饰模板（1.1）','同左','同左','同左',[1,2,3,4]),
('幽静纹样','纹饰与套装','—','—','幽静纹饰模板（3.3）','同左',[3,4]),
('监守纹样','纹饰与套装','—','—','监守纹饰模板（3.3）','同左',[3,4]),
('猪鼻纹样','纹饰与套装','猪鼻纹饰模板（1.3）','同左','同左','同左',[1,2,3,4]),
('尖塔纹样','纹饰与套装','—','尖塔纹饰模板（2.3）','同左','同左',[2,3,4]),
('恼鬼纹样','纹饰与套装','—','—','恼鬼纹饰模板（3.3）','同左',[3,4]),
('锻甲','甲片强化','下界合金锭 ＋ 铁块','遗忆锻造模板 ＋ 遗忆锭','补天合金锭 ＋ 下界合金锭','泰坦二型复合锭 ＋ 下界合金块',[1,2,3,4]),
]
cons_table(d,C,None)
w()
w('纹样的「同左」表示用料不变，档随着色升高（见第 2 节）。纹饰模板的来源与阶段：'); w()
d.table(['模板','主包来源','阶段','对应纹样'],[
 ['荒野、沙丘、向导、宿主','深境一层的繁茂神殿、砂岩神殿、尸壳刷怪笼（Cavernous 结构，主包改过战利品表）','1.1','荒野；瘟疫（沙丘、向导）；珠光（宿主）'],
 ['王庭（Ancient Aether）','以太银色地牢奖励箱','1.2','暂无对应纹样'],
 ['肋骨、猪鼻','下界要塞、堡垒遗迹','1.3','骸骨（轻重护甲）；猪鼻'],
 ['尖塔','末地城','2.3','尖塔'],
 ['哨兵、幽静、监守、恼鬼、海岸、潮汐、眼眸、牧民、塑造','主世界的掠夺者前哨站、远古城市、林地府邸、沉船、海底神殿、要塞、古迹废墟（空岛之下）','3.3','哨兵、幽静、监守、恼鬼；渊海（海岸、潮汐）；珠光（眼眸）；薄荷（牧民、塑造）'],
 ['腾炎、咒魂锻造模板','灾变首领焰魔（烈焰之眼）、咒翼灵骸（诅咒之眼）','2.1、4.1','炼狱（火焰）；咒魂（诅咒戒指）']])
w()
w('## 6. 规则与上限'); w()
bullets(d,['**锻甲护盾**与红石护心等其他 DLC 吸收护盾相加，由 DLC 统一写入吸收值；受伤时先扣吸收值。',
 '**单次上限。** 荒野、幽静按扣护甲后的伤害判断，恼鬼按扣魔抗后的伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）。',
 '**恼鬼一击**是派生伤害，不算召唤援击，不触发召唤体系的驱役。'])
w()
w('## 7. 原材料定义的去向'); w()
w('原包 23 项定义按下表落地。'); w()
X=[(470,'minecraft:amethyst_shard','1.1','通用着色 I 档'),(471,'minecraft:copper_ingot','1.1','通用着色 I 档'),(472,'minecraft:diamond','1.1','通用着色 I 档'),
(474,'minecraft:gold_ingot','1.1','通用着色 I 档'),(475,'minecraft:iron_ingot','1.1','通用着色 I 档'),(477,'smithing_template_materials/manyullyn_ingot','—','取消：原料不在主包'),
(478,'minecraft:redstone_wire','1.1','通用着色 I 档（红石）'),(479,'smithing_template_materials/villager_metal_ingot','—','取消：原料不在主包'),(480,'undergarden:forgotten_ingot','2.2.2','通用着色 II 档'),
(715,'minecraft:sentry_armor_trim_smithing_template','3.3','哨兵纹样（模板）'),(717,'minecraft:silence_armor_trim_smithing_template','3.3','幽静纹样（模板）'),(719,'minecraft:vex_armor_trim_smithing_template','3.3','恼鬼纹样（模板）'),
(720,'minecraft:ward_armor_trim_smithing_template','3.3','监守纹样（模板）'),(722,'minecraft:wild_armor_trim_smithing_template','1.1','荒野纹样（模板）'),(724,'minecraft:snout_armor_trim_smithing_template','1.3','猪鼻纹样（模板）'),
(727,'unusualend:ancient_armor_trim_smithing_template','—','归并监守纹样（原古仪）'),(730,'jerotesvillage:serpent_dominater_armor_trim_smithing_template','—','归并尖塔纹样（原蛇神）'),(731,'minecraft:spire_armor_trim_smithing_template','2.3','尖塔纹样（模板）'),
(734,'born_in_chaos_v1:dark_upgrade','—','归并锻甲 I'),(735,'kubejs:phantom_membrane_upgrade','1.x','转给轻重护甲：轻甲衬'),(736,'undergarden:forgotten_upgrade_smithing_template','2.2','锻甲 II 施工料'),
(738,'minecraft:netherite_upgrade_smithing_template','1.3','锻甲 I（施工改用下界合金锭，不要求模板）'),(740,'jerotesvillage:meror_standard_upgrade_smithing_template','—','归并锻甲 III')]
disp_table(d,X)
w()
cnt=count_options([],[c[6] for c in C],[])
w(f"本文档的配装选项（通用纹样与锻甲）：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。体系纹样计入各体系。"); w()
w('## 8. 验收'); w()
bullets(d,['四件同纹样与两种纹样各 2 件各测一次，确认通用防御分别为 12 份、12 份。',
 '换不同档的着色，确认套装奖励取最低档。',
 '四件锻甲与金属体系红石护心同时装备，确认吸收值相加且每 30 秒刷新。'])
p=os.path.join(DOCS,'DLC3-护甲纹饰与升格体系设计.md'); print(d.save(p), cnt)
for k in R: print(k, v(R[k],'pct'), v(R[k],'B'))

# ---------------------------------------------------------------- 导出（export.py 读取）
# P3 打通纹饰位时先导出通用防御：任一纹样凑满 2 件、4 件各一份（防御 6 份），set 的 key「*」表示任何纹样。
# 「受到的敌对直接伤害」：攻击者是玩家以外的生物（近战、投射物、法术），不含环境与持续伤害。
EFFECTS = [
 dict(id='trim_general_2', name='纹饰通用防御（2 件）', source=('set', '*', 2), share=6, defensive=True,
      kind='defense', params={'categories': ['hostile']}, values=R['通用']),
 dict(id='trim_general_4', name='纹饰通用防御（4 件）', source=('set', '*', 4), share=6, defensive=True,
      kind='defense', params={'categories': ['hostile']}, values=R['通用']),
]
# 第 2 节的通用着色（纹样没写着色时按档取用），名称经 ITEMS 换成物品 ID
COLORING = {1: ['铁锭', '铜锭', '金锭', '红石', '青金石', '绿宝石', '下界石英', '紫水晶碎片', '钻石', '下界合金锭'],
            2: ['远古金属锭', '遗忆锭', '熔核炽铁', '末地钢'],
            3: ['压缩铁锭', '奇点合金', '补天合金锭', '古代灵魂'],
            4: ['泰坦二型复合锭', '陨铁锭', '托林纤维', '虹移之熵']}
# 通用纹样（P5）：4 件奖励按第 3 节；2 件功能类（哨兵移速、幽静夜视、猪鼻猪灵中立、荒野触及）计入全身上限
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
SPIRE = {'id': 'trim_spire', 'max': 1, 'duration': 3, 'clear': ['death', 'dimension']}
EFFECTS += [
 dict(id='trim_sentry_4', name='哨兵纹样 4 件', source=('set', 'sentry', 4), share=4, entry='E16', kind='next_hit',
      params={'window': 3, 'capped': True}, values=R['哨兵']),
 dict(id='trim_sentry_2', name='哨兵纹样：移速', source=('set', 'sentry', 2), share=0, entry='E16', kind='attribute_window',
      params={'attribute': 'minecraft:generic.movement_speed', 'operation': 'multiply_base', 'duration': 1.5,
              'cap_group': 'move_speed', 'group_cap': 0.15}, values=only({g: 0.05 for g in ONE}, '34')),
 dict(id='trim_wild_4', name='荒野纹样 4 件', source=('set', 'wild', 4), share=4, entry='E15', cooldown=5,
      kind='derived_damage', params={'damage_type': 'physical'}, values=R['荒野']),
 dict(id='trim_wild_2', name='荒野纹样 2 件：触及', source=('set', 'wild', 2), share=0, kind='attribute',
      params={'attribute': 'forge:entity_reach', 'operation': 'addition', 'cap_group': 'reach', 'group_cap': 0.3},
      values={g: 0.05 for g in ONE}),
 dict(id='trim_silence_4', name='幽静纹样 4 件', source=('set', 'silence', 4), share=4, entry='E13', cooldown=5,
      kind='derived_damage', conditions=[{'type': 'light_below', 'level': 8}],
      params={'damage_type': 'physical', 'arm_seconds': 2}, values=R['幽静']),
 dict(id='trim_silence_2', name='幽静纹样 2 件：夜视', source=('set', 'silence', 2), share=0, kind='night_vision',
      params={'light_below': 8}, values=only(ONE, '34')),
 dict(id='trim_ward_4', name='监守纹样 4 件', source=('set', 'ward', 4), share=4, kind='derived_damage',
      merge_into='armor_recoil', values=R['监守']),
 dict(id='trim_snout_4', name='猪鼻纹样 4 件', source=('set', 'snout', 4), share=4, kind='derived_damage',
      merge_into='metal_lavish', values=R['猪鼻']),
 dict(id='trim_snout_2', name='猪鼻纹样 2 件：猪灵中立', source=('set', 'snout', 2), share=0, kind='piglin_neutral',
      values=ONE),
 dict(id='trim_spire_mark', name='尖塔纹样：标记', source=('set', 'spire', 4), share=0, entry='E15', kind='mark',
      params={'apply_mark': SPIRE}, values=only(ONE, '234')),
 dict(id='trim_spire_4', name='尖塔纹样 4 件', source=('set', 'spire', 4), share=4, entry='E03', kind='merge_hit',
      conditions=[{'type': 'target_mark', 'id': 'trim_spire'}], params={'consume_mark': 'trim_spire', 'capped': True},
      values=R['尖塔']),
 dict(id='trim_vex_4', name='恼鬼纹样 4 件', source=('set', 'vex', 4), share=4, entry='E15', cooldown=5,
      kind='derived_damage', params={'damage_type': 'magic', 'visual': 'vex'}, values=R['恼鬼']),
 dict(id='trim_forged_plate', name='锻甲', source=('improvement', 'armor/dlc3_plate/forged_plate'), share=6.25,
      defensive=True, kind='periodic_shield', params={'interval': 30}, values=R['锻甲']),
]
CONS = {
 '哨兵纹样': dict(key='armor/dlc3_trim/sentry', desc='哨兵纹样的纹饰。2 件时闪避后移动速度提高，4 件时闪避后的下一击伤害提高。'),
 '荒野纹样': dict(key='armor/dlc3_trim/wild', desc='荒野纹样的纹饰。2 件时触及提高，4 件时一轮幻影剑的首个命中追加物理伤害。'),
 '幽静纹样': dict(key='armor/dlc3_trim/silence', desc='幽静纹样的纹饰。2 件时在暗处获得夜视，4 件时在暗处释放 SA 后追加物理伤害。'),
 '监守纹样': dict(key='armor/dlc3_trim/ward', desc='监守纹样的纹饰。4 件时加强反震。'),
 '猪鼻纹样': dict(key='armor/dlc3_trim/snout', desc='猪鼻纹样的纹饰。2 件时猪灵将你视作穿着金甲，4 件时加强奢侈打击。'),
 '尖塔纹样': dict(key='armor/dlc3_trim/spire', desc='尖塔纹样的纹饰。4 件时幻影剑命中的目标被标记，A 系收尾命中时兑现增伤。'),
 '恼鬼纹样': dict(key='armor/dlc3_trim/vex', desc='恼鬼纹样的纹饰。4 件时一轮幻影剑的首个命中召出恼鬼一击。'),
 '锻甲': dict(key='armor/dlc3_plate/forged_plate', desc='每 30 秒获得一次吸收护盾。'),
}
ITEMS = {'哨兵纹饰模板': 'minecraft:sentry_armor_trim_smithing_template', '荒野纹饰模板': 'minecraft:wild_armor_trim_smithing_template',
         '幽静纹饰模板': 'minecraft:silence_armor_trim_smithing_template', '监守纹饰模板': 'minecraft:ward_armor_trim_smithing_template',
         '猪鼻纹饰模板': 'minecraft:snout_armor_trim_smithing_template', '尖塔纹饰模板': 'minecraft:spire_armor_trim_smithing_template',
         '恼鬼纹饰模板': 'minecraft:vex_armor_trim_smithing_template', '遗忆锻造模板': 'undergarden:forgotten_upgrade_smithing_template'}
EN = {
 'armor/dlc3_trim/sentry': ('Sentry Trim', 'Sentry trim. Two pieces raise speed after dodging; four pieces strengthen the next hit after a dodge.'),
 'armor/dlc3_trim/wild': ('Wild Trim', 'Wild trim. Two pieces raise reach; four pieces add a physical hit to the first hit of a phantom sword volley.'),
 'armor/dlc3_trim/silence': ('Silence Trim', 'Silence trim. Two pieces grant night vision in the dark; four pieces add a physical hit after a Slash Art in the dark.'),
 'armor/dlc3_trim/ward': ('Ward Trim', 'Ward trim. Four pieces strengthen Recoil.'),
 'armor/dlc3_trim/snout': ('Snout Trim', 'Snout trim. Two pieces make piglins treat you as wearing gold; four pieces strengthen Lavish Strike.'),
 'armor/dlc3_trim/spire': ('Spire Trim', 'Spire trim. Four pieces mark phantom sword targets; A-combo finishers cash the mark in for more damage.'),
 'armor/dlc3_trim/vex': ('Vex Trim', 'Vex trim. Four pieces summon a vex strike on the first hit of a phantom sword volley.'),
 'armor/dlc3_plate/forged_plate': ('Forged Plate', 'Grants an absorption shield every 30 seconds.'),
}

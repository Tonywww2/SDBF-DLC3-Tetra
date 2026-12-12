import os
from tpl import *
R={}
R['游侠']=per_proc(10,0.125,0.95,'merge',0.69); R['奢侈']=per_proc(10,0.2,1.15,'phys')
R['坚锋4']=frac(4,0.85); R['坚锋3']=frac(3,0.85); R['沉锋']=frac(10,0.85); R['坚锋级']=frac(2,0.85)
R['护持2']={g:x/0.3 for g,x in defense(2).items()}; R['重护']=defense(6); R['护心']=only({g:x*0.05*30 for g,x in defense(6).items()},'234')
d=Doc(); w=d.w
w('# DLC3 金属刀身与刀鞘重芯体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。金属体系是「通用填位」体系：刀条给游侠或奢侈打击，刀柄、刀鞘、刀镡给坚锋（近战直击增伤），刀鞘另给护持；鞘芯的重芯在沉锋、重护、红石护心三者中选一。没有特定入口要求，任何连段都能吃到大部分收益。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['原包的金属多数只是「面板目标 9x%、耐久 ±x%、完整度 ±1」的侧向替换。按平衡模型，材料自带的属性算在材料的攻击参考里，不占份额，这些条目一律归并到 Tetra 与主包的同阶段金属，不另设词条。',
 '有特效的条目收拢为五个词条：游侠、奢侈打击、坚锋、护持，以及鞘芯的沉锋、重护、红石护心。吸收铸锋并入红石护心，铁卫、巡护、灵魂震荡并入护持，重护保留。',
 '远征、猎怪、爆燃、入梦、稳身、易加工、经验修复与其他体系重复或覆盖面太窄，取消或改为功能类，见第 6 节。',
 '原包的金属物品多来自 Create、Pasterdream、Jerotes Village、Born in Chaos 等主包没有安装的模组。'])
w()
w('## 1. 词条'); w()
for t in ['- **游侠（刀条）。** A 系收尾的首个有效直击若 4 格内有至少 2 个敌人，这一击伤害提高（并入命中），4 秒一次。',
 '- **奢侈打击（刀条，金系材料）。** A 系 EX 收尾的首个有效直击消耗 1 个金粒，追加一段物理伤害，5 秒一次；没有金粒时不触发。与刀鞘书页「奢侈打击」同名，份额相加。',
 '- **坚锋（刀柄、刀鞘、刀镡）。** 近战直击伤害提高，常驻。',
 '- **护持（刀鞘、刀镡的防御份额）。** 近战直击命中后 2 秒内，受到的下一次敌对直接伤害降低，5 秒一次。',
 '- **鞘芯（三选一）。** 沉锋：近战直击伤害提高。重护：受到的敌对直接伤害常驻降低。红石护心（2.x 起）：每 30 秒获得一次吸收护盾。']: w(t)
w()
w('## 2. 效果与数值'); w()
w('游侠按「一半的 A 系收尾身边有 2 个以上敌人」折算，表中为满足条件时那一击的增伤。'); w()
effects(d,[
('游侠','刀条材料','10','E03 A 系收尾，身边至少 2 敌，4 秒','并入命中','0.95',v(R['游侠'],'pct')),
('奢侈打击','刀条材料（金系）','10','E04 A 系 EX 收尾，消耗 1 金粒，5 秒','独立物理段','1.15',v(R['奢侈'],'Bp')),
('坚锋（每件）','刀柄、刀鞘材料','各 4','E20 常驻','近战直击 +x%','0.85',v(R['坚锋4'],'pct')),
('坚锋','刀镡材料','3','E20 常驻','同上','0.85',v(R['坚锋3'],'pct')),
('沉锋','鞘芯','10','E20 常驻','同上','0.85',v(R['沉锋'],'pct')),
])
w()
w('**打磨**（坚锋 I–V，每级 2 份）：每级近战直击 +'+v(R['坚锋级'],'pct').replace(' | ','／')+'（1–4 档）。'); w()
w('**防御**：'); w()
d.table(['效果','配装位','份额','效果','1 档','2 档','3 档','4 档'],[
 ['护持','刀鞘、刀镡材料（每件）','防御 2','命中后 2 秒内下一次敌对直接伤害 −',v(R['护持2'],'pct')],
 ['重护','鞘芯','防御 6','受到的敌对直接伤害 −（常驻）',v(R['重护'],'pct')],
 ['红石护心','鞘芯（三选一）','防御 6','每 30 秒获得最大生命 x% 的吸收护盾',v(R['护心'],'pct')]],['---','---','---:','---','---:','---:','---:','---:'])
w()
w('## 3. 材料词条表'); w()
w('金属材料大多已被其他体系占用了刀柄、刀鞘、刀镡的词条，本体系补空着的位置。'); w()
M=[
('铜','Tetra 与主包 `copper`（柄鞘镡见雷霆）','1.1.0','metal','游侠 1 档','—','—',1,0),
('锡','主包 `tin`','1.1.0','metal','游侠 1 档','坚锋 1 档；护持 1 档（鞘）','—',1,0),
('铁','Tetra 与主包 `iron`','1.1.1','metal','游侠 1 档','坚锋 1 档；护持 1 档（鞘）','—',1,0),
('金','Tetra 与主包 `gold`（柄鞘镡见暴击）','1.1.1','metal','奢侈打击 1 档','—','—',1,0),
('铅','主包 `lead`','1.1.2','metal','游侠 1 档','坚锋 1 档','—',1,0),
('镍','主包 `nickel`','1.1.2','metal','—','坚锋 1 档（鞘、镡）','—',1,0),
('钨','主包 `tungsten`','1.1.2','metal','—','坚锋 1 档（柄）','—',1,0),
('青铜','主包 `bronze`','1.1.3','metal','—','坚锋 1 档','—',1,0),
('铂金','主包 `platinum`','1.1.3','metal','游侠 1 档','—','—',1,0),
('紫霄蜗牛壳','主包 `mykapod_shell`','1.2.4','metal','—','坚锋 1 档；护持 1 档（鞘）','—',1,0),
('辉蓝晶锭','主包 `veridium`','1.2.4','metal','—','坚锋 1 档（柄、鞘）','—',1,0),
('月球陨铁','主包 `meteorite`','1.2.4','metal','—','坚锋 1 档（镡）','—',1,0),
('天晶混合锭','主包 `metal_mixture`','1.2.5','metal','—','坚锋 1 档','—',1,0),
('女武神','主包 `valkyrie`','1.2.7','metal','奢侈打击 1 档','坚锋 1 档','—',1,0),
('精金','主包 `adamantite`','2.1.2','metal','游侠 2 档','—','—',2,0),
('遗忆','主包 `forgotten`（柄鞘镡见物理）','2.2.2','metal','游侠 2 档','—','—',2,0),
('压缩铁锭','主包 `ingot_iron_compressed`（柄鞘镡见磁场）','3.1.3','metal','游侠 3 档','—','—',3,0),
('奇点合金','主包 `basepoint_alloy`','3.3.3','metal','—','坚锋 3 档；护持 3 档（鞘）','—',3,0),
('遗弃青铜锭','主包 `forsaken_bronze_ingot`','3.3.3','metal','游侠 3 档','坚锋 3 档','—',3,0),
('补天合金锭','主包 `celestial_filling_alloy_ingot`','3.3.7','metal','—','坚锋 3 档；护持 3 档（鞘）','—',3,0),
('泰坦二型复合锭','主包 `titan-ii_composite_ingot`','4.1.3','metal','游侠 4 档','坚锋 4 档；护持 4 档（鞘）','—',4,0),
]
mats_table(d,M)
w()
w('本体系全部用 Tetra 与主包材料，没有 DLC 单品材料。表中的材料都可做词条升格（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('沉锋','鞘芯','铁块 ＋ 钢锭 ×2','遗忆锭 ×4 ＋ 铁块','压缩铁锭 ×4 ＋ 遗弃青铜锭','泰坦二型复合锭 ×2 ＋ 陨铁锭',[1,2,3,4]),
('重护','鞘芯','下界合金块','御腐锭 ×3 ＋ 铁块','奇点合金 ×2 ＋ 下界合金块','泰坦二型复合锭 ×2 ＋ 托林纤维',[1,2,3,4]),
('红石护心','鞘芯','—','红石块 ×2 ＋ 金块','补天合金锭 ＋ 红石块','泰坦二型复合锭 ＋ 红石块',[2,3,4]),
]
cons_table(d,C,['打磨（坚锋）','打磨','I：铁锭','II：遗忆锭','III：压缩铁锭','IV：泰坦二型复合锭；V：陨铁锭'])
w()
w('## 5. 规则与上限'); w()
bullets(d,['**坚锋、沉锋。** 加在近战直击上（扣护甲前），与主包的伤害属性同乘区；派生伤害不吃坚锋。',
 '**护持。** 刀鞘、刀镡两处的份额相加；与其他体系的同类短时减伤（架势、守护核心等）各自独立。',
 '**奢侈打击。** 金粒从背包扣除，按刀鞘书页的同名效果合并结算。',
 '**单次上限。** 奢侈打击按对均衡怪扣护甲后的伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B），游侠按加成部分判断。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 56 项金属材料定义按下表落地。「归并」到 Tetra 或主包金属的条目只保留材料属性（侧向替换），不另设词条。'); w()
X=[(109,'heavy_core/sapphire_block','—','取消：Ice and Fire 主包没有，耐久与完整度由材料属性承担'),(118,'heavy_core/brass_block','1.1.3','归并沉锋 I'),
(121,'heavy_core/dark_metal_block','1.3','重护 I'),(122,'heavy_core/diamond_block','—','改为功能类：横扫半径 +0.15 格（钻石块施工，不占份额）'),
(123,'heavy_core/dyedream_block','—','取消：入梦并入石骨与矿晶体系的功能词条'),(125,'heavy_core/experience_block','—','取消：经验修复不另设'),
(126,'heavy_core/forgotten_metal_block','2.2.2','沉锋 II（遗忆块）'),(128,'minecraft:gold_block','2.1','红石护心 II 施工料'),
(131,'minecraft:iron_block','1.1.1','沉锋 I'),(135,'minecraft:redstone_block','2.1','红石护心 II'),
(138,'heavy_core/serpon_alloy_block','2.1.2','归并红石护心 II'),(139,'heavy_core/titanium_block','1.2.4','归并重护 I'),
(141,'heavy_core/utherium_block','2.2','重护 II'),(142,'heavy_core/villager_metal_block','1.2.3','归并护持（刀鞘材料）'),
(143,'heavy_core/zinc_block','—','改为功能类：横扫半径 +0.20 格'),(144,'heavy_core/blackmetal_block','3.1','归并沉锋 III'),
(145,'minecraft:netherite_block','1.3','重护 I'),(147,'cataclysm:witherite_block','1.1','归并重护 I'),
(148,'heavy_core/charged_amethyst_block','4.x','转给石骨与矿晶体系：晶柱'),(150,'heavy_core/etherium_block','4.1','归并重护 IV'),
(181,'metal/creat_netherstar_ingot（隐藏）','—','原包隐藏定义，不进入生存'),(186,'metal/armor_plate_from_dark_metal','1.2.5','归并主包骑士金属（侧向替换）'),
(192,'metal/brass_ingot','1.1.3','归并主包青铜'),(193,'metal/chorusite_ingot','2.2','取消：进身改为木柄体系的功能类'),
(194,'metal/citlali_ingot','2.1','归并红石护心 II（吸收铸锋）'),(195,'minecraft:copper_ingot','1.1.0','归并 Tetra 与主包铜'),
(198,'metal/dark_metal_ingot','1.2.3','归并主包铁木锭（侧向替换）'),(199,'metal/diabolium','1.3.2','归并 Tetra 与主包下界合金'),
(202,'metal/experience_block','—','取消：经验修复不另设'),(207,'minecraft:gold_ingot','1.1.1','归并 Tetra 与主包金（刀条：奢侈打击）'),
(208,'minecraft:iron_block','1.1.1','归并护持（铁卫）'),(209,'minecraft:iron_ingot','1.1.1','归并 Tetra 与主包铁'),
(210,'metal/jing_jin','1.2.7','归并主包女武神（刀条：奢侈打击）'),(211,'metal/jing_tie','1.1.1','归并护持'),
(215,'metal/obsidianite_ingot','1.1.1','归并护持'),(217,'metal/slimeite_ingot','1.1.3','归并主包青铜'),
(218,'metal/soul_ingot','1.3','归并护持（灵魂震荡）'),(219,'minecraft:structure_block（测试）','—','原包测试定义，不进入生存'),
(220,'metal/titanium_block','1.2.4','归并紫霄蜗牛壳（刀鞘：护持）'),(221,'metal/titanium','1.2.4','归并主包辉蓝晶锭（侧向替换）'),
(222,'metal/villager_metal_block','1.2.3','归并护持'),(223,'metal/villager_metal_ingot','1.2.3','归并护持'),
(227,'metal/zinc_ingot','—','改为功能类：横扫半径 +0.15 格'),(232,'metal/blackmetal_block','3.1','归并沉锋 III'),
(233,'metal/blackmetal_ingot','3.1.3','归并主包压缩铁锭（刀条：游侠）'),(235,'metal/dyedream','—','取消：入梦见石骨与矿晶体系'),
(240,'minecraft:netherite_block','1.3','归并重护 I（稳身改为功能类：上挑后击退抗性 +0.1，2 秒）'),(246,'metal/undergarden_forgotten_metal','2.2.2','归并主包遗忆（刀条：游侠）'),
(260,'metal/blazing_steel','—','取消：爆燃与火焰体系重复'),(266,'metal/qoaiku_metal_ingot','3.3.3','归并主包奇点合金'),
(272,'metal/corrial_ingot','3.3.7','归并主包补天合金锭'),(275,'metal/creat_netherstar_ingot（隐藏）','—','原包隐藏定义，不进入生存'),
(810,'minecraft:gold_ingot（重复定义）','1.1.1','同 207'),(811,'minecraft:iron_ingot（重复定义）','1.1.1','同 209'),
(812,'minecraft:iron_ingot（重复定义）','1.1.1','同 209'),(815,'minecraft:structure_block（测试）','—','原包测试定义')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1])
w(f"金属体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['用金属体系填满一把刀的空位（游侠刀条、坚锋柄鞘镡、沉锋）测一轮，确认输出提升与同份额的其他体系相当。',
 '测游侠在单体与群战中的平均收益；奢侈打击的金粒扣除与书页同名效果合并。',
 '测护持、重护、红石护心与其他体系短时减伤同时存在时各自独立。'])
p=os.path.join(DOCS,'DLC3-金属刀身与刀鞘重芯体系设计.md'); print(d.save(p), cnt)
print('游侠',v(R['游侠'],'pct'),'奢侈',v(R['奢侈'],'Bp'),'坚锋4',v(R['坚锋4'],'pct'),'沉锋',v(R['沉锋'],'pct')); print(v(R['护持2'],'pct'),v(R['重护'],'pct'),v(R['护心'],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 游侠的「身边至少 2 个敌人」含目标本身（4 格内）；奢侈打击从背包扣 1 个金粒，与刀鞘书页的奢侈打击合成一次结算。
# 护持、红石护心等护盾写进原版吸收值（2026-12-03 作者定）；护持是「命中后 2 秒内的下一次减伤」，与其他同类各自独立。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
NUGGET = {'item': 'minecraft:gold_nugget', 'amount': 1}
EFFECTS = [
 dict(id='metal_ranger', name='游侠', source=('trait', 'ranger'), slots=['blade_material'], share=10, entry='E03', cooldown=4,
      kind='merge_hit', conditions=[{'type': 'nearby_enemies', 'radius': 4, 'min': 2}], params={'capped': True},
      values=R['游侠']),
 dict(id='metal_lavish', name='奢侈打击', source=('trait', 'lavish_strike'), slots=['blade_material'], share=10, entry='E04',
      cooldown=5, kind='derived_damage', params={'damage_type': 'physical', 'item_cost': NUGGET}, values=R['奢侈']),
 dict(id='metal_hard_edge', name='坚锋', source=('trait', 'hard_edge'), slots=['handle_material', 'scabbard_material', 'tsuba_material'],
      share=4, kind='conditional_bonus', params={'direct_only': True}, values=R['坚锋4']),
 dict(id='metal_ward', name='护持', source=('trait', 'ward'), share=2, defensive=True, entry='E01', first_hit_only=False,
      cooldown=5, kind='guard', params={'window': 2}, values=R['护持2']),
 dict(id='metal_sunk_edge', name='沉锋', source=('improvement', 'slashblade/dlc3_core/sunk_edge'), share=10,
      kind='conditional_bonus', params={'direct_only': True}, values=R['沉锋']),
 dict(id='metal_heavy_guard', name='重护', source=('improvement', 'slashblade/dlc3_core/heavy_guard'), share=6, defensive=True,
      kind='defense', params={'categories': ['hostile']}, values=R['重护']),
 dict(id='metal_redstone_heart', name='红石护心', source=('improvement', 'slashblade/dlc3_core/redstone_heart'), share=6,
      defensive=True, kind='periodic_shield', params={'interval': 30}, values=R['护心']),
 dict(id='metal_hone_edge', name='坚锋打磨', source=('improvement', 'slashblade/dlc3_hone/hard_edge'), share=2,
      kind='conditional_bonus', params={'direct_only': True, 'per_level': True}, values=R['坚锋级']),
]
CONS = {
 '沉锋': dict(key='slashblade/dlc3_core/sunk_edge', desc='近战直击的伤害提高。'),
 '重护': dict(key='slashblade/dlc3_core/heavy_guard', desc='受到的敌对伤害降低。'),
 '红石护心': dict(key='slashblade/dlc3_core/redstone_heart', desc='每 30 秒获得一次吸收护盾。'),
}
HONES = [dict(key='slashblade/dlc3_hone/hard_edge', name='坚锋打磨', desc='近战直击的伤害提高。')]
HONE_LEVELS = {1: ('铁锭', 1), 2: ('遗忆锭', 1), 3: ('压缩铁锭', 1), 4: ('泰坦二型复合锭', 1), 5: ('陨铁锭', 1)}
EN = {
 'slashblade/dlc3_core/sunk_edge': ('Sunken Edge', 'Raises melee hit damage.'),
 'slashblade/dlc3_core/heavy_guard': ('Heavy Guard', 'Reduces hostile damage taken.'),
 'slashblade/dlc3_core/redstone_heart': ('Redstone Heart', 'Grants an absorption shield every 30 seconds.'),
 'slashblade/dlc3_hone/hard_edge': ('Hard Edge Honing', 'Raises melee hit damage.'),
}

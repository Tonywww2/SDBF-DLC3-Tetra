import os
from tpl import *
R={}; M_=0.69
mg=lambda s,k=1.0: per_proc(s,0.25,k,'merge',M_)
R['猛刺']=mg(10); R['纹样']=only(mg(4),'234'); R['合']=mg(24)
R['锐势4']=apierce(4); R['锐势3']=apierce(3); R['重击']=apierce(8)
R['杀手']=per_proc(10,0.15,1.10,'true'); R['裂甲']=ashred(10,0.95,0.8)
R['猛刺级']=mg(2); R['裂甲级']=ashred(2,0.95,0.8); R['纹样防']=only(defense(6),'234')
d=Doc(); w=d.w
w('# DLC3 物理破甲与猛刺体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。迅冲斩打出加强的猛刺；刀柄、刀鞘、刀镡与镶嵌给主包属性护甲穿透；B 系中段裂甲，升龙斩用重甲杀手打一段真实伤害。这一体系对重甲怪最强，是其他物理体系（磁场放电、剑气、虹刃）的通用搭配。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['猛刺的入口从 A3 改为迅冲斩（`rapid_slash`、`rapid_slash_quick`），重甲杀手改到升龙斩（`rising_star`），裂甲保留 B 系中段。',
 '物理增幅改为主包属性**护甲穿透**（`attributeslib:armor_pierce`），按份额换算成点数；4.x 的点数远高于主包材料自带的 1–2 点，是因为 4.x 的怪物护甲高。',
 '猛刺改为并入命中的增伤；重甲杀手改为**真实**结算；裂甲从「每种状态扣 1 点护甲」改为「目标护甲 −x%」，上限 50%，不再要求先有状态。',
 '原包的物理物品多数来自主包没有安装的模组（Create、Endergetic 等），改为归并到 Tetra 与主包的钢、萎天兔獠牙、铁木锭、扼塞锭、幽光、泪宝石、算力锭等。'])
w()
w('## 1. 循环'); w()
for t in ['1. **猛刺。** 刀条材料带猛刺时，迅冲斩的首个有效直击伤害提高（并入命中，加在扣护甲之前）。血槽的直刺、重甲纹样 4 件和猛刺打磨的份额相加。',
 '2. **锐势、重击。** 刀柄、刀鞘、刀镡、缠带带锐势，镶嵌带重击，按份额给护甲穿透点数，常驻生效。',
 '3. **裂甲（鞘芯）。** B 系中段的首个有效直击使目标护甲 −x%，持续 6 秒，每个目标每 3 秒可刷新一次。全身裂甲与裂甲打磨相加，上限 50%。',
 '4. **重甲杀手（刃形）。** 升龙斩的首个有效直击追加一段真实伤害，玩家冷却 2 秒。']: w(t)
w()
w('## 2. 效果与数值'); w()
w('猛刺的百分比是对迅冲斩那一击的增伤（迅冲斩招式倍率 0.69）。护甲穿透按各阶段组的平均玩家攻击换算成点数；穿透超过目标护甲的部分无效。裂甲按均衡怪计算，对重甲怪的收益更高。'); w()
effects(d,[
('猛刺','刀条材料','10','E11 迅冲斩','并入命中','1.00',v(R['猛刺'],'pct')),
('直刺','血槽','10','并入猛刺','并入命中','1.00',v(R['猛刺'],'pct')),
('重甲纹样 4 件','纹饰与套装','4','并入猛刺','并入命中','1.00',v(R['纹样'],'pct')),
('猛刺合计','—','24','刀条＋直刺＋纹样','并入命中','—',v(R['合'],'pct')),
('锐势（每件）','刀柄、刀鞘材料；缠带','各 4','E20 常驻','`armor_pierce` 点数','0.85',v(R['锐势4'],'attr')),
('锐势（每件）','刀镡材料','3','E20 常驻','同上','0.85',v(R['锐势3'],'attr')),
('重击','镶嵌','8','E20 常驻','同上','0.85',v(R['重击'],'attr')),
('裂甲','鞘芯','10','E06 B 系中段，6 秒','减益：目标护甲 −x%（上限 50%）','0.95',v(R['裂甲'],'pct')),
('重甲杀手','刃形','10','E12 升龙斩，2 秒','真实','1.10',v(R['杀手'])),
])
w()
w('**打磨**（两条线选一；每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['猛刺 I–V','猛刺 +（每级，并入）',v(R['猛刺级'],'pct')],
 ['裂甲 I–V','裂甲 +（每级，合计上限 50%）',v(R['裂甲级'],'pct')]],['---','---','---:','---:','---:','---:'])
w()
w('**防御**：重甲纹样 2 件，受到的敌对直接伤害 −'+v(R['纹样防'],'pct').replace(' | ','／')+'（防御 6 份）。'); w()
w('## 3. 材料词条表'); w()
M=[
('钢','Tetra 与主包 `steel`','1.1.3','metal','猛刺 1 档','锐势 1 档','—',1,0),
('竹子','Tetra `rod/bamboo`','1.1','rod','—','锐势 1 档（柄）','—',1,0),
('神能晶片','主包 `ambrosium_shard`','1.2.0','gem','—','—','重击 1 档',1,0),
('萎天兔獠牙','主包 `blightbunny_fang`','1.2.2','metal','猛刺 1 档','锐势 1 档','—',1,0),
('藤蔓','Tetra `fibre/vine`','1.2','fibre','—','锐势 1 档（鞘、镡）','锐势 1 档（缠带）',1,0),
('铁木锭','主包 `ironwood`','1.2.3','metal','猛刺 1 档','锐势 1 档','—',1,0),
('扼塞锭','主包 `cloggrum`','2.2.0','metal','猛刺 2 档','锐势 2 档','—',2,0),
('幽光','主包 `virilux`','2.2.1','gem','猛刺 2 档','锐势 2 档（镡）','重击 2 档',2,0),
('极限合金','主包 `extreme_alloy`（`forge:ingots/extreme`）','2.2.1','metal','猛刺 2 档','锐势 2 档','—',2,0),
('贵豪水晶 `undergarden:regalium_crystal`','DLC 镶嵌材料','2.2','dlc3_socket','—','—','重击 2 档',2,1),
('遗忆','主包 `forgotten`（`forge:ingots/forgotten_metal`）','2.2.2','metal','—','锐势 2 档','—',2,0),
('末地烛','Tetra `rod/end_rod`','2.3','rod','—','锐势 2 档（柄）','—',2,0),
('泪宝石','主包 `lacrima`','3.1.2','gem','猛刺 3 档','锐势 3 档（镡）','重击 3 档',3,0),
('算力锭','主包 `ml_computing_ingot`','3.3.2','metal','猛刺 3 档','锐势 3 档','—',3,0),
('橙色刚玉簇 `quark:orange_corundum_cluster`','DLC 刀条材料（主世界 3.3 解锁后可采）','3.3','gem','猛刺 3 档','—','—',3,1),
('硅岩铁合金','主包 `naquadah_iron_alloy`','3.3.4','metal','猛刺 3 档','锐势 3 档','—',3,0),
('神龙核心','主包 `awakened_core`','3.3.8','gem','猛刺 3 档','锐势 3 档（镡）','重击 3 档',3,0),
('固相星浆 `deeprealm_4th:stabilized_star_slurry`','DLC 刀条材料','4.2','gem','猛刺 4 档','—','—',4,1),
('星界框架 `kubejs:astral_frame`','DLC 刀柄、刀鞘、刀镡材料','4.2','metal','—','锐势 4 档','—',4,1),
]
mats_table(d,M)
w()
w('陨铁锭留在磁场体系。物理是材料最多的体系之一，2.x、3.x 都有多种主包材料可选；4.x 靠两种 4.2 的 DLC 材料、表中材料的升格和改造 IV 档。表中的材料都可升格：DLC 材料按目标阶段重算硬度、密度，主包与 Tetra 自带材料只提高词条档（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('直刺','血槽','铜锭 ＋ 紫晶石 ＋ 钢锭','扼塞锭 ×2 ＋ 幽光','算力锭 ＋ 泪宝石','固相星浆 ＋ 陨铁锭',[1,2,3,4]),
('重甲杀手','刃形','坚固化石 ＋ 线 ＋ 铁木锭 ×2','末地钢 ＋ 虚空核心','硅岩铁合金 ＋ 神龙核心','固相星浆 ＋ 星界框架',[1,2,3,4]),
('裂甲','鞘芯','钢锭 ×4 ＋ 萎天兔獠牙','扼塞锭 ×4 ＋ 极限合金锭','算力锭 ×2 ＋ 泪宝石','星界框架 ×2 ＋ 陨铁锭',[1,2,3,4]),
('重甲纹样','纹饰与套装','—','霜钢娜迦鳞 ＋ 皮革','同 II ＋ 硅岩铁合金','同 II ＋ 陨铁锭着色',[2,3,4]),
]
cons_table(d,C,['打磨（两条线共用用料）','打磨','I：铁木锭','II：扼塞锭','III：算力锭','IV：陨铁锭；V：固相星浆'])
w()
w('## 5. 规则与上限'); w()
bullets(d,['**猛刺。** 每次迅冲斩只加首个有效直击，同一动作后续各段不加。闪避后的迅冲斩照常。',
 '**护甲穿透。** 与主包材料自带的穿透相加，按主包顺序只算一遍；穿透超过目标护甲的部分无效。',
 '**裂甲。** 每个目标按玩家分别记录，但多名玩家的裂甲不叠加，取最高；用临时护甲修饰实现，离开战斗或到期移除。上限 50%；4.x 单装鞘芯就会到上限，超出的部分转为对该目标的直击增伤，每 1% 护甲折 0.2% 伤害（按 4.x 均衡怪的护甲占比）。',
 '**重甲杀手。** 真实伤害无视护甲、魔抗和主包的伤害减免，受首领护盾与锁血约束；按单次上限（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）判断。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 21 项物理材料定义按下表落地。'); w()
X=[(53,'fibre/fig_vine','1.2','归并 Tetra 藤蔓（缠带：锐势）'),(79,'gem/orange_corundum_cluster','3.3','DLC 刀条材料：橙色刚玉簇'),
(89,'gem/flawless_orange_corundum_cluster','4.x','归并橙色刚玉簇的四阶升格'),(105,'gem/rose_crystal','4.2','归并固相星浆'),
(115,'heavy_core/andesite_alloy_block','1.1.3','归并裂甲 I'),(119,'heavy_core/cloggrum_block','2.2.1','裂甲 II'),
(184,'metal/andesite_alloy','1.1.3','归并 Tetra 与主包钢'),(242,'metal/refined_radiance','1.2.1','归并直刺 I'),
(245,'metal/undergarden_cloggrum','2.2.0','归并主包扼塞锭'),(274,'metal/enderitium_ingot','2.3.1','重甲杀手 II'),
(368,'rod/bamboo','1.1','归并 Tetra 竹子（刀柄：锐势）'),(369,'rod/bone_handle','1.2.3','归并重甲杀手 I'),
(387,'rod/end_rod','2.3','归并 Tetra 末地烛（刀柄：锐势）'),(561,'socket/monochrome','3.1.2','归并主包泪宝石（镶嵌：重击）'),
(568,'socket/regalium_crystal','2.2','DLC 镶嵌材料：贵豪水晶'),(628,'stone/eumus_brick','1.2.3','归并重甲杀手 I'),
(653,'stone/stromatolite','4.2','归并固相星浆'),(732,'trim_smithing_template/scaly_bear_upgrade_smithing_template','2.2','重甲纹样'),
(753,'pasterdream:dyedream_planks','1.1','归并 Tetra 竹子'),(768,'wood/azure_planks','4.2','归并星界框架'),
(827,'endergetic:eumus_brick（重复定义）','1.2.3','归并重甲杀手 I')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1,1])
w(f"物理破甲与猛刺体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['2.x、3.x、4.x 各配一套物理成套配装（猛刺刀条、锐势柄鞘镡与缠带、重击、直刺、裂甲、重甲杀手、对应打磨），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '均衡怪与重甲怪各测一轮：重甲怪上的提升应明显高于均衡怪。',
 '测穿透与主包材料自带穿透、撕裂的叠加顺序，确认只算一遍。',
 '测裂甲 50% 上限和多人取最高。'])
p=os.path.join(DOCS,'DLC3-物理破甲与猛刺体系设计.md'); print(d.save(p), cnt)
print('猛刺',v(R['猛刺'],'pct'),'合',v(R['合'],'pct')); print('锐势4',v(R['锐势4'],'attr'),'重击',v(R['重击'],'attr')); print('杀手',v(R['杀手']),'裂甲',v(R['裂甲'],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 猛刺并入迅冲斩首个有效直击（merge_hit，加在扣护甲之前）；裂甲用临时护甲修饰，同一目标每 3 秒刷新一次，
# 上限 50%，超出部分按每 1% 护甲 0.2% 折成对该目标的直击增伤。重甲纹样 2 件即通用防御，不另导出。
EFFECTS = [
 dict(id='phys_lunge', name='猛刺', source=('trait', 'lunge'), slots=['blade_material'], share=10, entry='E11',
      kind='merge_hit', values=R['猛刺']),
 dict(id='phys_thrust', name='直刺', source=('improvement', 'slashblade/dlc3_fuller/thrust'), share=10, kind='merge_hit',
      merge_into='phys_lunge', values=R['猛刺']),
 dict(id='phys_trim_4', name='重甲纹样 4 件', source=('set', 'heavy', 4), share=4, kind='merge_hit', merge_into='phys_lunge',
      values=R['纹样']),
 dict(id='phys_keen', name='锐势', source=('trait', 'keen'), slots=['handle_material', 'scabbard_material', 'tsuba_material', 'wrap'],
      share=4, kind='attribute', params={'attribute': 'attributeslib:armor_pierce', 'operation': 'addition'}, values=R['锐势4']),
 dict(id='phys_heavy_blow', name='重击', source=('trait', 'heavy_blow'), slots=['socket'], share=8, kind='attribute',
      params={'attribute': 'attributeslib:armor_pierce', 'operation': 'addition'}, values=R['重击']),
 dict(id='phys_armor_crack', name='裂甲', source=('improvement', 'slashblade/dlc3_core/armor_crack'), share=10, entry='E06',
      kind='armor_shred', params={'duration': 6, 'interval': 3, 'cap': 0.5, 'overflow_ratio': 0.2}, values=R['裂甲']),
 dict(id='phys_armor_killer', name='重甲杀手', source=('improvement', 'slashblade/dlc3_edge/armor_killer'), share=10,
      entry='E12', cooldown=2, kind='derived_damage', params={'damage_type': 'true'}, values=R['杀手']),
 dict(id='phys_hone_lunge', name='猛刺打磨', source=('improvement', 'slashblade/dlc3_hone/lunge'), share=2, kind='merge_hit',
      merge_into='phys_lunge', params={'per_level': True}, values=R['猛刺级']),
 dict(id='phys_hone_crack', name='裂甲打磨', source=('improvement', 'slashblade/dlc3_hone/armor_crack'), share=2,
      kind='armor_shred', merge_into='phys_armor_crack', params={'per_level': True}, values=R['裂甲级']),
]
CONS = {
 '直刺': dict(key='slashblade/dlc3_fuller/thrust', desc='迅冲斩首个命中的伤害提高。'),
 '重甲杀手': dict(key='slashblade/dlc3_edge/armor_killer', desc='升龙斩命中时追加一段真实伤害。'),
 '裂甲': dict(key='slashblade/dlc3_core/armor_crack', desc='B 系中段命中时降低目标护甲值。'),
 '重甲纹样': dict(key='armor/dlc3_trim/heavy', desc='重甲纹样的纹饰。4 件时加强猛刺。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/lunge', name='猛刺打磨', desc='猛刺的增伤提高。'),
 dict(key='slashblade/dlc3_hone/armor_crack', name='裂甲打磨', desc='裂甲降低的护甲值提高。'),
]
HONE_LEVELS = {1: ('铁木锭', 1), 2: ('扼塞锭', 1), 3: ('算力锭', 1), 4: ('陨铁锭', 1), 5: ('固相星浆', 1)}
EN = {
 'slashblade/dlc3_fuller/thrust': ('Thrust', 'Raises the damage of the first hit of a Rapid Slash.'),
 'slashblade/dlc3_edge/armor_killer': ('Armor Killer', 'Rising Star hits add a segment of true damage.'),
 'slashblade/dlc3_core/armor_crack': ('Armor Crack', 'B-combo middle hits lower the target\'s armor.'),
 'armor/dlc3_trim/heavy': ('Heavy Trim', 'Heavy trim. Four pieces strengthen Lunge.'),
 'slashblade/dlc3_hone/lunge': ('Lunge Honing', 'Raises the Lunge bonus.'),
 'slashblade/dlc3_hone/armor_crack': ('Armor Crack Honing', 'Raises the armor removed by Armor Crack.'),
}

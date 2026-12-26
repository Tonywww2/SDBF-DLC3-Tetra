import os
from tpl import *
R={}; F=fq(50,0.5)
R['唤雷']=per_proc(10,F,1.0,'magic'); R['雷鸣4']=per_proc(4,F,1.0,'magic'); R['雷鸣3']=per_proc(3,F,1.0,'magic'); R['雷鸣8']=per_proc(8,F,1.0,'magic')
R['合33']=per_proc(33,F,1.0,'magic'); R['合47']=only(per_proc(47,F,1.0,'magic'),'34')
R['导雷']=per_proc(10,0.2,1.05,'magic'); R['神怒']=per_proc(10,fq(80,0.25),1.0,'magic'); R['雷灵']=per_proc(10,fq(120,0.3),1.0,'magic')
R['雷纹']=only(per_proc(4,F,1.0,'magic'),'234'); R['充能']=only(per_proc(3,fq(100,0.2),1.05,'magic'),'234')
R['唤雷级']=per_proc(2,F,1.0,'magic'); R['导雷级']=per_proc(2,0.2,1.05,'magic'); R['神怒级']=per_proc(2,0.25,1.0,'magic')
R['聚雷']=only(per_proc(10,F,1.0,'magic'),'34'); R['扩散']=per_proc(6,F,1.0,'magic')
d=Doc(); w=d.w
w('# DLC3 雷霆体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。A 系收尾唤雷，一轮幻影剑导雷，雷伤按魔法结算，吃怪物魔抗，堆魔法穿透收益最高。主包的导电、通量类 Tetra 材料按材料词条表直接带雷霆词条，DLC 只补少量单品材料和施工改造。[磁场体系](DLC3-磁场体系设计.md)改为独立的物理路线，不再共用唤雷预算。'); w()
w('**与修订前的主要变化**'); w()
for t in ['唤雷的入口从 A3 改为 A 系收尾（`combo_a4`）。幻影剑入口独立为血槽的**导雷**，不再与唤雷共用冷却。',
 '原「唤雷等级 × 效率 × 雷霆之怒」的公式取消。刀条给**唤雷**，刀柄、刀鞘、刀镡、缠带和镶嵌给**雷鸣**；雷鸣的份额并入唤雷，单独装雷鸣部件也能唤雷。',
 '雷伤从「雷属性魔法伤害」明确为平衡模型的**魔法**结算：受怪物魔抗削减，魔法穿透按点数抵消。表中为名义值。',
 '雷劫刃、神怒长槊、闪电之斧（扩散）、风暴精华（聚雷）、雷灵保留，按配装位重新定价；蕴灵并入雷灵。',
 '雷抗、雷易伤改为功能类：雷抗全身上限 30%，取消雷易伤。原冰雷「超导」反应取消。',
 '原包的雷系物品多数来自主包没有安装的模组，改为归并到主包的铜、紫水晶、紫晶石、震动合金、星空循环组件等，或者换成主包里的单品。']: w('- '+t)
w()
w('## 1. 循环'); w()
for t in ['1. **唤雷。** 刀条材料带唤雷（或任一部件带雷鸣）时，A 系收尾的首个有效直击对目标落雷。玩家冷却 2.5 秒。全身所有唤雷、雷鸣、雷劫刃、聚雷、扩散和雷纹的份额相加，结算一次。',
 '2. **导雷。** 血槽装导雷时，一轮幻影剑的首个命中落雷，冷却 4 秒，与唤雷各自计算。',
 '3. **刃形（二选一）。** 雷劫刃：唤雷 +10 份，用渡劫施工（见第 4 节）。神怒长槊：迅冲斩的首个有效直击放出定向雷刃。',
 '4. **鞘芯（三选一）。** 聚雷（3.x 起）：唤雷 +10 份，只打主目标。扩散：唤雷 +6 份，并按范围规则波及前方 3 格内最多 2 个敌人，各取主目标的 30%。雷灵：受到敌对伤害后对攻击者落雷，冷却 6 秒。']: w(t)
w()
w('所有雷霆派生伤害的结算方式为**魔法**：DLC 雷霆伤害类型，带 `witch_resistant_to` 判定，受怪物魔抗削减（均衡怪 1.x 约 10、2.x 37、3.x 47、4.x 53），魔法穿透每点抵消 1 点。派生伤害不发攻击事件，不触发命中类 SE。'); w()
w('## 2. 效果与数值'); w()
w('数值按平衡模型第 5 节计算，表中为名义值。单次上限按对均衡怪扣魔抗后的伤害判断，超出部分转为 3 秒全伤害加成。'); w()
effects(d,[
('唤雷','刀条材料','10','E03 A 系收尾，2.5 秒','魔法','1.00',v(R['唤雷'],'Bm')),
('雷鸣（每件）','刀柄、刀鞘材料；缠带','各 4','并入唤雷','魔法','1.00',v(R['雷鸣4'],'Bm')),
('雷鸣（每件）','刀镡材料','3','并入唤雷','魔法','1.00',v(R['雷鸣3'],'Bm')),
('雷鸣','镶嵌','8','并入唤雷','魔法','1.00',v(R['雷鸣8'],'Bm')),
('唤雷合计（部件成套）','—','33','刀条＋柄鞘镡＋缠带＋镶嵌','魔法','—',v(R['合33'],'Bm')),
('雷劫刃','刃形','10','并入唤雷','魔法','1.00',v(R['唤雷'],'Bm')),
('神怒长槊','刃形（二选一）','10','E11 迅冲斩，4 秒','魔法','1.00',v(R['神怒'],'Bm')),
('导雷','血槽','10','E15 一轮幻影剑首个命中，4 秒','魔法','1.05',v(R['导雷'],'Bm')),
('聚雷','鞘芯','10','并入唤雷，只打主目标','魔法','1.00',v(R['聚雷'],'Bm')),
('扩散','鞘芯（三选一）','6','并入唤雷；副目标 2 个各 30%','魔法，范围','1.00',v(R['扩散'],'Bm')),
('雷灵','鞘芯（三选一）','10','E17 受到敌对伤害，6 秒','魔法，对攻击者','1.00',v(R['雷灵'],'Bm')),
('唤雷合计（再加雷劫刃、聚雷、雷纹）','—','57','3.x 起','魔法','—',v(only(per_proc(57,F,1.0,'magic'),'34'),'Bm')),
('雷纹 4 件','纹饰与套装','4','并入唤雷','魔法','1.00',v(R['雷纹'],'Bm')),
('充能核心','护甲镶嵌（一枚生效）','3','E13 SA 首个命中，5 秒','魔法','1.05',v(R['充能'],'Bm')),
])
w()
w('扩散少 4 份，换来范围；副目标的伤害按平衡模型不计预算（合计不超过主目标的 60%）。唤雷的成套合计在 4.x 会触到单次上限，这是有意让雷系的爆发停在上限附近，多出的部分转为全伤害加成。'); w()
w('**打磨**（三条雷系线选一；I 级 1.x、II 级 2.x、III 级 3.x、IV–V 级 4.x 开放，每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['唤雷 I–V','唤雷伤害 +（每级，并入）',v(R['唤雷级'],'Bm')],
 ['导雷 I–V','导雷伤害 +（每级）',v(R['导雷级'],'Bm')],
 ['神怒 I–V','神怒长槊伤害 +（每级），需刃形装神怒长槊',v(R['神怒级'],'Bm')]],['---','---','---:','---:','---:','---:'])
w()
w('**功能类**：雷纹 2 件给雷抗 +15%（DLC 雷霆伤害与原版闪电），雷抗全身上限 30%，不占防御份额。'); w()
w('## 3. 材料词条表'); w()
w('部件的雷霆词条按材料查表。主包材料不改属性和配方，只在装了 DLC 后多出词条，档位按主包材料阶段。DLC 材料是单个物品，新定义为 Tetra 材料。'); w()
M=[
('避雷针 `minecraft:lightning_rod`','DLC 刀柄材料','1.1','rod','—','雷鸣 1 档（柄）','—',1,1),
('电容器 `kubejs:capacitor`','DLC 镶嵌材料','1.1','dlc3_socket','—','—','雷鸣 1 档（镶嵌）',1,1),
('铜','Tetra 与主包 `copper`','1.1.0','metal','—','雷鸣 1 档','—',1,0),
('紫水晶','主包 `amethyst`','1.1.3','gem','唤雷 1 档','雷鸣 1 档（镡）','雷鸣 1 档（镶嵌）',1,0),
('紫晶石','主包 `zanite_gemstone`','1.2.1','gem','唤雷 1 档','雷鸣 1 档（镡）','雷鸣 1 档（镶嵌）',1,0),
('震动合金','主包 `vibrant_alloy_ingot`','2.1.0','metal','唤雷 2 档','雷鸣 2 档（柄、鞘）','—',2,0),
('钴','主包 `cobalt`','2.1.0','metal','—','雷鸣 2 档（镡）','—',2,0),
('门瑞欧结晶','主包 `crystalized_menril_chunk`','2.1.0','gem','唤雷 2 档','雷鸣 2 档（镡）','雷鸣 2 档（镶嵌）',2,0),
('双层电容 `enderio:double_layer_capacitor`','DLC 镶嵌材料','2.3','dlc3_socket','—','—','雷鸣 2 档（镶嵌）',2,1),
('星空循环组件','主包 `galatic_cycle_component`','3.2.2','metal','唤雷 3 档','雷鸣 3 档','—',3,0),
('白色刚玉簇 `quark:white_corundum_cluster`','DLC 刀条材料（主世界 3.3 解锁后可采）','3.3','gem','唤雷 3 档','雷鸣 3 档（镡）','—',3,1),
('废弃高能电池 `titan_moon:depleted_battery`','DLC 镶嵌材料','4.1','dlc3_socket','—','—','雷鸣 4 档（镶嵌）',4,1),
('风暴氢晶','主包 `storm_hydrogen_crystal`（刀条词条见风之力）','4.1.4','gem','—','雷鸣 4 档（镡）','雷鸣 4 档（镶嵌）',4,0),
('球状闪电加工构件 `kubejs:omni_nuclear_30`','DLC 刀条材料','4.2','gem','唤雷 4 档','雷鸣 4 档（镡）','—',4,1),
]
d.table(['材料','来源','阶段','类别','刀条','刀柄、刀鞘、刀镡','镶嵌、缠带'],[list(m[:7]) for m in M])
w()
w('雷系没有 2.x–4.x 的缠带材料，缠带位留给其他体系。风暴精华留在冰霜体系（与其自带的冰霜伤害一致）。主包魔力钢、腾炎锭、硅岩锭等带魔法穿透的材料不加雷霆词条，但与雷系配装最契合。表中的材料都可升格：DLC 材料按目标阶段重算硬度、密度，主包与 Tetra 自带材料只提高词条档（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
w('改造用多格原理图直接消耗原料，按施工所用材料分 I–IV 档。'); w()
C=[
('导雷','血槽','紫晶石 ＋ 天蓝境云 ＋ 铜锭','震动合金 ＋ 荧石粉 ×4','风暴精华 ＋ 星空循环组件','风暴氢晶 ＋ 废弃高能电池',[1,2,3,4]),
('雷劫刃（渡劫）','刃形','避雷针 ＋ 钢锭 ＋ 石械核芯','震动合金 ×2 ＋ 避雷针','星空循环组件 ＋ 白色刚玉簇','风暴氢晶 ＋ 球状闪电加工构件',[1,2,3,4]),
('神怒长槊','刃形','石械核芯 ＋ 风锻板 ＋ 避雷针','双层电容 ＋ 铼碎片','怒涛海皇锭 ＋ 星空循环组件','废弃高能电池 ＋ 风暴氢晶',[1,2,3,4]),
('扩散（闪电之斧）','鞘芯','风锻板 ＋ 避雷针 ×2 ＋ 渡鸦羽毛','震动合金 ＋ 避雷针 ×2','星空循环组件 ＋ 避雷针 ×2','风暴氢晶 ＋ 避雷针 ×2',[1,2,3,4]),
('雷灵','鞘芯','寒风境云 ×2 ＋ 电容器 ＋ 铜锭','虚空核心 ＋ 耀魂碎片 ×2','风暴精华 ×2 ＋ 双层电容','生物电池 ＋ 风暴氢晶',[1,2,3,4]),
('聚雷','鞘芯','—','—','怒涛海皇锭 ＋ 风暴精华','风暴氢晶 ×2',[3,4]),
('雷纹','纹饰与套装','—','娜迦鳞片 ＋ 震动合金','同 II ＋ 星空循环组件','同 II ＋ 风暴氢晶着色',[2,3,4]),
('充能核心','护甲镶嵌','—','震动合金 ＋ 红石块','星空循环组件 ＋ 双层电容','废弃高能电池 ＋ 星空循环组件',[2,3,4]),
]
d.table(['改造','配装位','I（1.x）','II（2.x）','III（3.x）','IV（4.x）'],[list(c[:6]) for c in C]+[['打磨（三条线共用用料）','打磨','I：石械核芯','II：震动合金','III：星空循环组件','IV：风暴氢晶；V：球状闪电加工构件']])
w()
w('**渡劫。** 雷劫刃每次施工由服务器一次扣料并判定：I、II 档成功率 95%、90%，III、IV 档 85%。失败时刀保留，雷劫刃退一档（I 档失败则拆除），材料照扣。工作台显示当前档、成功后档位和成功率。'); w()
w('## 5. 规则与上限'); w()
for t in ['**唤雷。** 每次 A 系收尾最多一次，同一动作的多段命中共用。份额来源全部相加后只结算一次，表现可以画多道雷。',
 '**导雷。** 每轮幻影剑最多一次，按首个命中结算。幻影剑需要刀上有力量附魔。',
 '**单次上限。** 按对均衡怪扣魔抗后的伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B），超出部分转为 3 秒全伤害加成。对低魔抗怪的实际伤害可以高于上限，这是堆魔法穿透的收益。',
 '**雷灵。** 只对造成伤害的敌对攻击者落雷；投射物按发射者算。首领有效。',
 '**首领。** 首领保留本体护盾、锁血和免控。扩散的范围部分对首领无额外效果。',
 '**与冰霜、磁场。** 唤雷不消耗冻态；磁场放电是独立的物理伤害，两边各自结算。']: w('- '+t)
w()
w('## 6. 原材料定义的去向'); w()
w('原包 23 项雷系材料定义按下表落地。修订前文档列出的彩虹系列、星尘和法术石的雷属性部分，随风之力与护甲相关体系处理。'); w()
X=[(19,'bone/chimera_claw','1.1','归并主包铜（刀柄：雷鸣）'),(34,'bone/arc_fang','2.3','神怒长槊 II 施工料'),
(82,'gem/vobrite_crystal','1.1.3','归并主包紫水晶（刀条：唤雷）'),(83,'gem/white_corundum_cluster','3.3','DLC 刀条材料：白色刚玉簇'),
(92,'gem/flawless_white_corundum_cluster','4.x','归并白色刚玉簇的四阶升格'),(201,'metal/endsteel_ingot','1.2.2','归并雷劫刃 I'),
(206,'metal/glowstoneite_ingot','2.1','归并导雷 II（荧石粉）'),(224,'metal/vobrivium_ingot','1.2.1','归并主包紫晶石（刀条：唤雷）'),
(230,'metal/essence_of_the_storm_metal','3.1','聚雷 III'),(273,'metal/ferrum_ingot','2.1.0','归并主包震动合金'),
(279,'misc/air_rune','1.2','归并导雷 I'),(289,'misc/dark_cloud','1.2','雷灵 I（原乌云）'),
(349,'reinforced_fuller/essence_of_the_storm','3.2','导雷 III'),(351,'reinforced_fuller/lightning_spell','1.2','导雷 I'),
(374,'rod/lightning_rod','1.1','DLC 刀柄材料：避雷针'),(416,'scale/lightning_worm_chitin','2.1','归并雷纹 II（娜迦鳞片）'),
(459,'skin/skrythe_wing_membrane','1.2.6','扩散 I 施工料'),(487,'smithing_template_materials/lightning_worm_chitin','2.x','雷纹'),
(491,'socket/ancient_drive_crystal','1.1','归并 DLC 镶嵌材料电容器'),(494,'socket/air_rune','1.1','归并电容器'),
(543,'socket/vobrite_crystal','1.1.3','归并主包紫水晶（镶嵌：雷鸣）'),(548,'socket/guardian_cube','2.3','DLC 镶嵌材料：双层电容'),
(594,'socket/immortal_embryo','2.2.4','雷灵 II（原永恒胚胎，蕴灵并入）')]
d.table(['编号','原定义','新阶段','落点'],[[str(a),f'`{b}`',c,e] for a,b,c,e in X],['---:','---','---','---'])
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1,1,1])
w(f"雷霆体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。雷系在 1.x 最容易入门（铜、紫水晶、避雷针），4.x 主要靠升格和改造 IV 档延续。"); w()
w('## 7. 验收'); w()
for t in ['2.x、3.x、4.x 各配一套雷霆成套配装（唤雷刀条、雷鸣柄鞘镡与镶嵌、雷劫刃、导雷、聚雷或扩散、对应打磨），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '分别测均衡怪、高魔抗怪和首领，再加魔法穿透各测一轮：高魔抗怪上的提升应明显低于均衡怪，堆穿透后回升。',
 '测渡劫：成功率、失败退档和材料扣除；取消预览不扣料。',
 '测唤雷、导雷、雷灵同时触发时各自冷却，彼此不占用。']: w('- '+t)
p=os.path.join(DOCS,'DLC3-雷霆体系设计.md'); print(d.save(p), cnt)
for k in ['唤雷','合33','导雷','神怒','雷灵']: print(k, v(R[k],'Bm'))
print('57',v(only(per_proc(57,F,1.0,'magic'),'34'),'Bm'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 雷伤为魔法结算（DLC 雷霆伤害类型带 witch_resistant_to）；唤雷、导雷、雷灵、神怒长槊配只有视觉的落雷。
# 雷鸣并入唤雷，刀条没有唤雷时雷鸣顺位成唤雷（单独装雷鸣部件也能唤雷）；扩散并入时给唤雷加前方范围。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
LIGHTNING = {'damage_type': 'lightning', 'settle': 'magic', 'visual': 'lightning'}
EFFECTS = [
 dict(id='thunder_call', name='唤雷', source=('trait', 'call_lightning'), slots=['blade_material'], share=10, entry='E03',
      cooldown=2.5, kind='derived_damage', params=dict(LIGHTNING), values=R['唤雷']),
 dict(id='thunder_roll', name='雷鸣', source=('trait', 'thunder'),
      slots=['handle_material', 'scabbard_material', 'tsuba_material', 'wrap', 'socket'], share=4, kind='derived_damage',
      merge_into='thunder_call', params={'host_if_absent': True}, values=R['雷鸣4']),
 dict(id='thunder_tribulation', name='雷劫刃', source=('improvement', 'slashblade/dlc3_edge/tribulation'), share=10,
      kind='derived_damage', merge_into='thunder_call', values=R['唤雷']),
 dict(id='thunder_focus', name='聚雷', source=('improvement', 'slashblade/dlc3_core/focus'), share=10, kind='derived_damage',
      merge_into='thunder_call', values=R['聚雷']),
 dict(id='thunder_spread', name='散雷', source=('improvement', 'slashblade/dlc3_core/spread'), share=6, kind='derived_damage',
      merge_into='thunder_call',
      params={'merge_params': {'aoe_radius': 3, 'aoe_max': 2, 'aoe_ratio': 0.3, 'aoe_front': True}}, values=R['扩散']),
 dict(id='thunder_trim_4', name='雷霆纹样 4 件', source=('set', 'thunder', 4), share=4, kind='derived_damage',
      merge_into='thunder_call', values=R['雷纹']),
 dict(id='thunder_trim_2', name='雷霆纹样：雷抗', source=('set', 'thunder', 2), share=0, defensive=True, kind='defense',
      params={'categories': ['lightning']}, values=only({g: 0.15 for g in ONE}, '234')),
 dict(id='thunder_wrath', name='神怒长槊', source=('improvement', 'slashblade/dlc3_edge/wrath_spear'), share=10, entry='E11',
      cooldown=4, kind='derived_damage', params=dict(LIGHTNING), values=R['神怒']),
 dict(id='thunder_conduct', name='导雷', source=('improvement', 'slashblade/dlc3_fuller/conduction'), share=10, entry='E15',
      cooldown=4, kind='derived_damage', params=dict(LIGHTNING), values=R['导雷']),
 dict(id='thunder_spirit', name='雷灵', source=('improvement', 'slashblade/dlc3_core/thunder_spirit'), share=10, entry='E17',
      cooldown=6, kind='derived_damage', params=dict(LIGHTNING), values=R['雷灵']),
 dict(id='thunder_charge_core', name='充能核心', source=('improvement', 'armor/dlc3_armor_socket/charge_core'), share=3,
      entry='E13', cooldown=5, kind='derived_damage', params=dict(LIGHTNING, arm_seconds=2, single_per_body=True),
      values=R['充能']),
 dict(id='thunder_hone_call', name='唤雷打磨', source=('improvement', 'slashblade/dlc3_hone/call_lightning'), share=2,
      kind='derived_damage', merge_into='thunder_call', params={'per_level': True}, values=R['唤雷级']),
 dict(id='thunder_hone_conduct', name='导雷打磨', source=('improvement', 'slashblade/dlc3_hone/conduction'), share=2,
      kind='derived_damage', merge_into='thunder_conduct', params={'per_level': True}, values=R['导雷级']),
 dict(id='thunder_hone_wrath', name='神怒打磨', source=('improvement', 'slashblade/dlc3_hone/wrath'), share=2,
      kind='derived_damage', merge_into='thunder_wrath', params={'per_level': True}, values=R['神怒级']),
]
CONS = {
 '导雷': dict(key='slashblade/dlc3_fuller/conduction', desc='一轮幻影剑的首个命中落雷，造成雷霆伤害。'),
 '雷劫刃（渡劫）': dict(key='slashblade/dlc3_edge/tribulation', name='雷劫刃', desc='加强唤雷。',
                     tribulation={1: 0.95, 2: 0.90, 3: 0.85, 4: 0.85}),
 '神怒长槊': dict(key='slashblade/dlc3_edge/wrath_spear', desc='迅冲斩的首个命中放出雷刃，造成雷霆伤害。'),
 '扩散（闪电之斧）': dict(key='slashblade/dlc3_core/spread', name='散雷', desc='加强唤雷，并波及前方的敌人。'),
 '雷灵': dict(key='slashblade/dlc3_core/thunder_spirit', desc='受到敌对伤害时对攻击者落雷。'),
 '聚雷': dict(key='slashblade/dlc3_core/focus', desc='加强唤雷。'),
 '雷纹': dict(key='armor/dlc3_trim/thunder', name='雷霆纹样', desc='雷霆纹样的纹饰。2 件时受到的雷霆伤害降低，4 件时加强唤雷。'),
 '充能核心': dict(key='armor/dlc3_armor_socket/charge_core', desc='SA 的首个命中追加雷霆伤害。护甲镶嵌的输出效果全身仅一枚生效。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/call_lightning', name='唤雷打磨', desc='唤雷的伤害提高。'),
 dict(key='slashblade/dlc3_hone/conduction', name='导雷打磨', desc='导雷的伤害提高。'),
 dict(key='slashblade/dlc3_hone/wrath', name='神怒打磨', desc='神怒长槊的伤害提高。', requires='slashblade/dlc3_edge/wrath_spear'),
]
HONE_LEVELS = {1: ('石械核芯', 1), 2: ('震动合金', 1), 3: ('星空循环组件', 1), 4: ('风暴氢晶', 1), 5: ('球状闪电加工构件', 1)}
EN = {
 'slashblade/dlc3_fuller/conduction': ('Conduction', 'The first hit of a phantom sword volley calls lightning for lightning damage.'),
 'slashblade/dlc3_edge/tribulation': ('Tribulation Edge', 'Strengthens Call Lightning.'),
 'slashblade/dlc3_edge/wrath_spear': ('Wrath Spear', 'The first hit of Rapid Slash releases a lightning blade for lightning damage.'),
 'slashblade/dlc3_core/spread': ('Arc Spread', 'Strengthens Call Lightning and hits enemies ahead.'),
 'slashblade/dlc3_core/thunder_spirit': ('Thunder Spirit', 'Calls lightning on attackers when taking hostile damage.'),
 'slashblade/dlc3_core/focus': ('Focus', 'Strengthens Call Lightning.'),
 'armor/dlc3_trim/thunder': ('Thunder Trim', 'Thunder trim. Two pieces reduce lightning damage taken; four pieces strengthen Call Lightning.'),
 'armor/dlc3_armor_socket/charge_core': ('Charge Core', 'The first hit of a Slash Art adds lightning damage. Only one armor socket offense effect takes effect at a time.'),
 'slashblade/dlc3_hone/call_lightning': ('Call Lightning Honing', 'Raises Call Lightning damage.'),
 'slashblade/dlc3_hone/conduction': ('Conduction Honing', 'Raises Conduction damage.'),
 'slashblade/dlc3_hone/wrath': ('Wrath Honing', 'Raises Wrath Spear damage.'),
}

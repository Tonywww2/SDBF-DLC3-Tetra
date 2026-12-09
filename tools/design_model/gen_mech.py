import os
from tpl import *
R={}; F=0.25; K=1.10
inc=lambda s: per_proc(s,F,K,'elem')
R['锯齿']=inc(10); R['传动4']=inc(4); R['传动3']=inc(3); R['链锯刃']=inc(10); R['星']=inc(8); R['核']=only(inc(7),'234')
R['每跳']={g:inc(50)[g]/3+G[g]['r'] for g in '1234'}; R['每跳20']={g:inc(20)[g]/3+G[g]['r'] for g in '1234'}
R['推进']=per_proc(10,0.1,1.15,'merge',0.69); R['电驱']=only(per_proc(10,0.2,1.10,'phys'),'234')
R['链锯级']=inc(2); R['推进级']=per_proc(2,0.1,1.15,'merge',0.69)
R['支架']={g:x/0.8 for g,x in defense(6.25).items()}
R['透析']={g:x*0.05/0.15 for g,x in defense(2).items()}
R['盾']=only({g:x/2 for g,x in defense(10).items()},'234')
d=Doc(); w=d.w
w('# DLC3 机械体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。普攻积攒动力，C 系消耗动力开动链锯，三跳撕裂；闪避成功后用推进器加强下一击；SA 可用电驱追加一段伤害。动力核心放在锻核位，护甲用机械支架换取减伤。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['链锯的入口从 B3 改为 C 系（`combo_c`），推进保留「闪避成功后的下一击」。',
 '应力、负载和转速档取消，只保留「动力」一种资源；原高速档、控制器、排气并入打磨与支架。',
 '刀条给**锯齿**，刀柄、刀鞘、刀镡与缠带给**传动**，镶嵌给**机械之星**，都并入链锯；链锯每跳都是独立物理段，吃护甲。',
 '原包的机械物品来自 Create、Create Jetpack、Protection Pixel 等主包没有安装的模组，改为用主包的 Thermal 齿轮、PneumaticCraft 压缩铁与强化石，以及石械核芯、墨丘利耐火结构组件。',
 '原暴击体系的机械之星（`socket/machine_star`）归到本体系的镶嵌。'])
w()
w('## 1. 循环'); w()
for t in ['1. **动力。** 装有任一机械词条部件或动力核心时，普攻有效直击每 12 刻积 1 格动力，最多 3 格（装动力核心 4 格）。5 秒没有有效命中则清空。',
 '2. **链锯。** C 系的首个有效直击消耗 1 格动力，在 10 刻内对目标撕裂三跳。玩家冷却 3 秒。全身锯齿、传动、链锯刃、机械之星、动力核心和转速打磨的份额相加。',
 '3. **推进器（鞘芯）。** 闪避成功后 1.5 秒内的下一次有效近战直击消耗 1 格动力，伤害提高（并入命中）。冷却 4 秒。在空中闪避时附带一次上升。',
 '4. **电驱（血槽，2.x 起）。** SA 的首个命中消耗 1 格动力，追加一段物理伤害。',
 '5. **护甲。** 机械支架（甲片强化）在有动力时减伤。透析器（护甲镶嵌）在受击且带有害状态时消耗 1 格动力，清除一种有害状态，6 秒一次；这是功能类效果，不占防御份额（原「按状态回 0.5 点生命」按份额折算后不到 0.2% 最大生命，没有意义）。']: w(t)
w()
w('## 2. 效果与数值'); w()
w('「链锯」各行是该部件给三跳合计加的量；成套时每跳的完整数值（含补给均衡怪护甲的部分）见合计行。推进按招式倍率 0.69 折算成对那一击的增伤。'); w()
effects(d,[
('锯齿','刀条材料','10','并入链锯','—','1.10',v(R['锯齿'])),
('传动（每件）','刀柄、刀鞘材料；缠带','各 4','并入链锯','—','1.10',v(R['传动4'])),
('传动（每件）','刀镡材料','3','并入链锯','—','1.10',v(R['传动3'])),
('链锯刃','刃形','10','并入链锯','—','1.10',v(R['链锯刃'])),
('机械之星','镶嵌','8','并入链锯','—','1.10',v(R['星'])),
('动力核心','锻核','7','并入链锯；动力上限 +1','—','1.10',v(R['核'])),
('链锯每跳（刀条＋链锯刃）','—','20','E05 C 系，消耗 1 格，3 秒','独立物理段，三跳','1.10',v(R['每跳20'],'Bp')),
('链锯每跳（成套 50 份）','—','50','同上','独立物理段，三跳','1.10',v(R['每跳'],'Bp')),
('推进器','鞘芯','10','E16 闪避成功后的下一击，消耗 1 格，4 秒','并入命中','1.15',v(R['推进'],'pct')),
('电驱','血槽','10','E13 SA 首个命中，消耗 1 格','独立物理段','1.10',v(R['电驱'],'Bp')),
])
w()
w('链锯按每跳判单次上限，成套时每跳仍低于上限。'); w()
w('**打磨**（两条线选一；每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['转速 I–V','链锯三跳合计 +（每级，并入）',v(R['链锯级'])],
 ['推进 I–V','推进增伤 +（每级）',v(R['推进级'],'pct')]],['---','---','---:','---:','---:','---:'])
w()
w('**防御**：'); w()
d.table(['效果','配装位','份额','效果','1 档','2 档','3 档','4 档'],[
 ['机械支架','甲片强化（每件）','防御 6.25','有动力时受到的敌对直接伤害 −',v(R['支架'],'pct')],
 ['宙斯盾（动力核心）','锻核','防御 10','每格剩余动力，受到的物理伤害 −（最多 4 格）',v(R['盾'],'pct')]],['---','---','---:','---','---:','---:','---:','---:'])
w()
w('**动力核心**（锻核位的模块化饰品，用随包的 Tetra JS 注册，见[新增物品规则](DLC3-新增物品规则.md)第 4 节）：外壳定档，用铜锭（I）、青铜锭（II）、钢锭（III）、压缩铁锭（IV），I 档没有数值；动力源为锅炉（熔炉与水桶，1.x）、电机（NuclearCraft 马达，2.x）、裂变引擎（NuclearCraft 裂变反应堆燃料单元，3.x），只改外观，数值按锻核份额。装电机时每次消耗动力另扣刀上 1000 FE（刀要有 FluxOfTetra 的通量注入才能存 FE），FE 不够时这次不触发（2026-12-02 作者定）。成品配方给青铜外壳与锅炉。'); w()
w('## 3. 材料词条表'); w()
M=[
('青铜齿轮 `thermal:bronze_gear`','DLC 镶嵌材料','1.1.3','dlc3_socket','—','—','机械之星 1 档',1,1),
('钢齿轮 `thermal:steel_gear`','DLC 刀柄、刀鞘、刀镡材料','1.1.3','metal','—','传动 1 档','—',1,1),
('石械核芯','主包 `sentry_chip`','1.2.2','metal','锯齿 1 档','传动 1 档','—',1,0),
('墨丘利耐火结构组件','主包 `mercury_refractory`','2.2.4','metal','锯齿 2 档','传动 2 档','—',2,0),
('压缩铁齿轮 `pneumaticcraft:compressed_iron_gear`','DLC 镶嵌材料','3.1.3','dlc3_socket','—','—','机械之星 3 档',3,1),
('强化石 `pneumaticcraft:reinforced_stone`','DLC 刀条材料','3.3','stone','锯齿 3 档（易碎）','—','—',3,1),
]
mats_table(d,M)
w()
w('石械核芯原在雷霆体系，改到机械（与雷霆的施工料用法不冲突）。机械的材料少，各档主要靠施工改造和升格。'+'表中的材料都可升格：DLC 材料按目标阶段重算硬度、密度，主包与 Tetra 自带材料只提高词条档（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('链锯刃','刃形','钢齿轮 ×2 ＋ 铁锭 ＋ 锁链','墨丘利耐火结构组件 ＋ 钢齿轮 ×2','压缩铁齿轮 ×2 ＋ 强化石','陨铁锭 ＋ 压缩铁齿轮 ×2',[1,2,3,4]),
('推进器','鞘芯','钢齿轮 ＋ 戴斯锭 ＋ 天蓝境云','墨丘利耐火结构组件 ＋ 下界合金锭 ＋ 天蓝境云','压缩铁齿轮 ＋ 空气罐','氢气瓶 ＋ 压缩铁齿轮',[1,2,3,4]),
('电驱','血槽','—','震动合金 ＋ 红石块 ＋ 钢齿轮','压缩铁齿轮 ＋ 铌钛合金电磁铁','废弃高能电池 ＋ 压缩铁齿轮',[2,3,4]),
('机械支架','甲片强化','青铜齿轮 ＋ 铜锭 ＋ 皮革','震动合金 ＋ 铁木锭','压缩铁锭 ＋ 压缩铁齿轮','泰坦二型复合锭 ＋ 压缩铁齿轮',[1,2,3,4]),
('透析器','护甲镶嵌','青铜齿轮 ＋ 皮革 ＋ 蜘蛛眼','悲哀线圈 ＋ 铜锭','压缩铁齿轮 ＋ 生命精华','生物电池 ＋ 压缩铁齿轮',[1,2,3,4]),
]
cons_table(d,C,['打磨（两条线共用用料）','打磨','I：钢齿轮','II：墨丘利耐火结构组件','III：压缩铁齿轮','IV：陨铁锭；V：泰坦二型复合锭'])
w()
w('## 5. 规则与上限'); w()
bullets(d,['**动力。** 每名玩家一份，换刀不清空，换维度、死亡清空。同一动作最多消耗 1 格。',
 '**链锯。** 每次 C 系最多一次；三跳对同一目标，目标死亡时剩余跳数作废。',
 '**推进。** 只认主包闪避的成功分支（SenDims 1.1.6 的 `SprintDodgeSuccessEvent`，见平衡模型第 11 节）。',
 '**单次上限。** 链锯按每跳判断，推进按加成部分、电驱按扣护甲后的伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B），超出部分转为 3 秒全伤害加成。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 23 项机械材料定义，以及暴击体系转来的机械之星，按下表落地。'); w()
X=[(151,'jixie/blooddialysisdevice','1.1.3','透析器 I'),(152,'jixie/dong_li_ju','1.1.3','链锯刃 I'),
(153,'create_jetpack:jetpack','1.2.4','归并推进器 I（空中闪避上升）'),(154,'jixie/jia_su_qi','2.2.4','归并转速打磨 II 用料（高速档取消）'),
(155,'create_jetpack:netherite_jetpack','2.2.4','推进器 II'),(156,'create:precision_mechanism','1.1.3','归并机械支架 I'),
(157,'create:steam_engine','1.1.3','动力核心的动力源：锅炉'),(158,'jixie/tui_jin_qi','1.2.4','归并推进器 I'),
(159,'create:copper_casing','1.1','动力核心外壳：铜'),(160,'create:andesite_casing','1.1','归并动力核心外壳：铜'),
(161,'create:brass_casing','1.1.3','动力核心外壳：青铜'),(162,'create:railway_casing','1.1.3','归并动力核心外壳：钢'),
(163,'eeeabsmobs:chain_gear','2.2.4','链锯刃 II'),(164,'jixie/aegis','2.1','机械支架 II（宙斯盾）'),
(165,'jixie/harbinger_exhaust_vents','3.1.3','归并机械支架 III'),(166,'rainbowcompound:radiance_mechanism','2.1','归并电驱 II'),
(167,'rainbowcompound:shadow_mechanism','3.1','归并电驱 III'),(168,'create:refined_radiance_casing','3.1.3','动力核心外壳：压缩铁'),
(169,'create:shadow_steel_casing','3.1.3','归并动力核心外壳：压缩铁'),(170,'rainbowcompound:radiance_resonant_assembly','4.1','归并电驱 IV'),
(171,'rainbowcompound:shadow_resonant_assembly','4.1','归并机械支架 IV'),(323,'power_saw/power_saw','2.2.4','归并链锯刃（作为维修施工的工作台装配件）'),
(372,'rod/ji_xie_shou_bing','1.1.3','归并钢齿轮（刀柄：传动）'),(558,'socket/machine_star（暴击转来）','1.1.3','归并机械之星（镶嵌）')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1,1])
w(f"机械体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['2.x、3.x、4.x 各配一套机械成套配装（锯齿刀条、传动柄鞘镡、机械之星、链锯刃、推进器、电驱、动力核心、转速打磨），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '测动力的积攒、上限和清空；同一动作只消耗 1 格。',
 '测链锯三跳在均衡怪与重甲怪上的差别，以及堆护甲穿透后的回升。',
 '测电机动力源在刀上 FE 不足时只取消外观，不影响数值。'])
p=os.path.join(DOCS,'DLC3-机械体系设计.md'); print(d.save(p), cnt)
print('每跳20',v(R['每跳20'],'Bp'),'每跳',v(R['每跳'],'Bp')); print('推进',v(R['推进'],'pct'),'电驱',v(R['电驱'],'Bp')); print(v(R['支架'],'pct'),v(R['透析'],'pct'),v(R['盾'],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 动力：普攻有效直击每 12 刻至多积 1 格（gain_resource.interval），间隔内的命中只续 5 秒；上限 3 格，动力核心 +1。
# 链锯、推进器、电驱、透析器每次付 1 格（cost）；推进器等下一击生效时才付（defer）。装电机时另扣刀上的 FE（modifier fe_cost）。
# 装有任一机械词条部件、链锯刃或动力核心时都能开链锯（并入项顺位成主效果）。链锯三跳的主效果补回均衡怪护甲（3 跳 × r）。
POWER = {'id': 'mech_power', 'amount': 1, 'max': 3, 'duration': 5, 'interval': 12, 'clear': ['death', 'dimension'],
         'display': 'sdbf_dlc3_tetra:power'}
COST = {'id': 'mech_power', 'amount': 1}
CORE = 'sdbf_dlc3_tetra:power_core'
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
SAW = 'mech_chainsaw'
EFFECTS = [
 dict(id='mech_power_hit', name='动力', source=('trait', ['serration', 'drive_train', 'mech_star']), share=0, entry='E01',
      first_hit_only=False, kind='resource', params={'gain_resource': POWER}, values=ONE),
 dict(id='mech_power_hit_core', name='动力（动力核心）', source=('item', CORE), share=0, entry='E01', first_hit_only=False,
      kind='resource', params={'gain_resource': POWER}, values=ONE),
 dict(id=SAW, name='锯齿：链锯', source=('trait', 'serration'), slots=['blade_material'], share=10, entry='E05', cooldown=3,
      kind='derived_damage', params={'damage_type': 'physical', 'ticks': 3, 'interval': 5, 'cost': COST},
      values={g: R['锯齿'][g] + 3 * G[g]['r'] for g in '1234'}),
 dict(id='mech_drive_train', name='传动', source=('trait', 'drive_train'),
      slots=['handle_material', 'scabbard_material', 'tsuba_material', 'wrap'], share=4, kind='derived_damage',
      merge_into=SAW, params={'host_if_absent': True}, values=R['传动4']),
 dict(id='mech_star', name='机械之星', source=('trait', 'mech_star'), slots=['socket'], share=8, kind='derived_damage',
      merge_into=SAW, params={'host_if_absent': True}, values=R['星']),
 dict(id='mech_chain_edge', name='链锯刃', source=('improvement', 'slashblade/dlc3_edge/chain_edge'), share=10,
      kind='derived_damage', merge_into=SAW, params={'host_if_absent': True}, values=R['链锯刃']),
 dict(id='mech_core_saw', name='动力核心：链锯', source=('item', CORE), share=7, kind='derived_damage', merge_into=SAW,
      params={'host_if_absent': True}, values=R['核']),
 dict(id='mech_core_capacity', name='动力核心：动力上限', source=('item', CORE), share=0, kind='modifier',
      params={'target': 'mech_power', 'param': 'resource_max', 'add': 1}, values=ONE),
 dict(id='mech_core_motor', name='动力核心：电机耗 FE', source=('item', CORE + '#power_source/motor'), share=0,
      kind='modifier', params={'target': 'mech_power', 'param': 'fe_cost', 'add': 1000}, values=ONE),
 dict(id='mech_aegis', name='宙斯盾', source=('item', CORE), share=10, defensive=True, kind='defense',
      params={'categories': ['physical'], 'per_resource': {'id': 'mech_power', 'max': 4}}, values=R['盾']),
 dict(id='mech_thruster', name='推进器', source=('improvement', 'slashblade/dlc3_core/thruster'), share=10, entry='E16',
      cooldown=4, kind='next_hit', params={'window': 1.5, 'lift': 0.5, 'capped': True, 'cost': dict(COST, defer=True)},
      values=R['推进']),
 dict(id='mech_electric_drive', name='电驱', source=('improvement', 'slashblade/dlc3_fuller/electric_drive'), share=10,
      entry='E13', kind='derived_damage', params={'damage_type': 'physical', 'arm_seconds': 2, 'cost': COST},
      values=R['电驱']),
 dict(id='mech_frame', name='机械支架', source=('improvement', 'armor/dlc3_plate/mech_frame'), share=6.25, defensive=True,
      kind='defense', conditions=[{'type': 'player_resource', 'id': 'mech_power', 'min': 1}],
      params={'categories': ['hostile']}, values=R['支架']),
 dict(id='mech_dialyzer', name='透析器', source=('improvement', 'armor/dlc3_armor_socket/dialyzer'), share=0, entry='E17',
      cooldown=6, kind='cleanse', params={'cost': COST}, values=ONE),
 dict(id='mech_hone_saw', name='转速', source=('improvement', 'slashblade/dlc3_hone/rpm'), share=2, kind='derived_damage',
      merge_into=SAW, params={'per_level': True}, values=R['链锯级']),
 dict(id='mech_hone_thrust', name='推进打磨', source=('improvement', 'slashblade/dlc3_hone/thrust'), share=2,
      kind='next_hit', merge_into='mech_thruster', params={'per_level': True}, values=R['推进级']),
]
CONS = {
 '链锯刃': dict(key='slashblade/dlc3_edge/chain_edge', desc='加强链锯。'),
 '推进器': dict(key='slashblade/dlc3_core/thruster', desc='闪避成功后不久的下一次近战直击消耗 1 格动力，伤害提高；空中闪避时向上推进。'),
 '电驱': dict(key='slashblade/dlc3_fuller/electric_drive', desc='SA 命中时消耗 1 格动力，追加一段物理伤害。'),
 '机械支架': dict(key='armor/dlc3_plate/mech_frame', desc='有动力时受到的敌对伤害降低。'),
 '透析器': dict(key='armor/dlc3_armor_socket/dialyzer', desc='受到伤害时消耗 1 格动力，清除一种有害状态。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/rpm', name='转速', desc='链锯的伤害提高。'),
 dict(key='slashblade/dlc3_hone/thrust', name='推进打磨', desc='推进器的增伤提高。'),
]
HONE_LEVELS = {1: ('钢齿轮', 1), 2: ('墨丘利耐火结构组件', 1), 3: ('压缩铁齿轮', 1), 4: ('陨铁锭', 1), 5: ('泰坦二型复合锭', 1)}
ITEMS = {'青铜锭': '#forge:ingots/bronze', '熔炉': 'minecraft:furnace', '水桶': 'minecraft:water_bucket',
         '马达': 'nuclearcraft:motor', '裂变反应堆燃料单元': 'nuclearcraft:fission_reactor_solid_fuel_cell'}
# 动力核心（锻核位的模块化饰品）：外壳定档，动力源只改外观；电机另扣 FE
ACCESSORY = dict(item=CORE, name='动力核心', curios_slot='forge_heart',
 desc='锻核饰品。动力上限 +1，加强链锯；每格剩余动力降低受到的物理伤害。',
 modules=[
  dict(slot='power_core/shell', name='外壳', x=3, y=-1, variants=[
      dict(key='copper', name='铜', items=[('铜锭', 2)], tier=1),
      dict(key='bronze', name='青铜', items=[('青铜锭', 2)], tier=2),
      dict(key='steel', name='钢', items=[('钢锭', 2)], tier=3),
      dict(key='compressed_iron', name='压缩铁', items=[('压缩铁锭', 2)], tier=4)]),
  dict(slot='power_core/source', name='动力源', x=3, y=19, variants=[
      dict(key='boiler', name='锅炉', items=[('熔炉', 1), ('水桶', 1)], stage=1),
      dict(key='motor', name='电机', items=[('马达', 1)], stage=2),
      dict(key='fission', name='裂变引擎', items=[('裂变反应堆燃料单元', 1)], stage=3)]),
 ])
EN = {
 'slashblade/dlc3_edge/chain_edge': ('Chain Edge', 'Strengthens Chainsaw.'),
 'slashblade/dlc3_core/thruster': ('Thruster', 'The next melee hit shortly after a successful dodge spends 1 Power to deal more damage; dodging in midair also lifts you.'),
 'slashblade/dlc3_fuller/electric_drive': ('Electric Drive', 'Slash Art hits spend 1 Power to add a physical hit.'),
 'armor/dlc3_plate/mech_frame': ('Mechanical Frame', 'Reduces hostile damage taken while you have Power.'),
 'armor/dlc3_armor_socket/dialyzer': ('Dialyzer', 'When hit, spends 1 Power to remove one harmful effect.'),
 'slashblade/dlc3_hone/rpm': ('RPM', 'Raises Chainsaw damage.'),
 'slashblade/dlc3_hone/thrust': ('Thrust Honing', 'Raises the Thruster bonus.'),
 CORE: ('Power Core', 'Forge-heart accessory. +1 Power capacity and a stronger Chainsaw; each remaining Power reduces physical damage taken.'),
 'power_core/shell': ('Shell', ''), 'power_core/source': ('Power Source', ''),
}

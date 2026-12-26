import os
from tpl import *
R={}; F=fq(120,0.15)
R['风之力']=per_proc(10,F,1.20); R['回风']=buff(8,1.20,0.6); R['回风级']=buff(2,1.20,0.6); R['风控']=per_proc(10,F,1.20)
R['合28']=per_proc(20,F,1.20)
R['浮空4']=buff(4,0.95,0.35); R['浮空3']=buff(3,0.95,0.35); R['浮空2']=buff(2,0.95,0.35)
R['凝风']=per_proc(10,fq(80,0.25),0.95); R['风眼']=only(per_proc(10,0.1,1.35),'34')
R['反推']=per_proc(3,fq(40,0.3),1.0); R['反推防']={g:x/0.4 for g,x in defense(2).items()}
R['风之力级']=per_proc(2,F,1.20); R['凝风级']=per_proc(2,0.25,0.95)
d=Doc(); w=d.w
w('# DLC3 风之力体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。上挑给目标挂风标，空中连段收尾放出凝风刃；地面 B 系中段补小凝风刃。刀柄、刀鞘、刀镡给浮空，对空中目标增伤。主包的天境轻金属和云母钢等 Tetra 材料按材料词条表直接带风系词条，DLC 只补少量单品材料和施工改造。'); w()
w('**与修订前的主要变化**'); w()
for t in ['风标的入口只保留上挑（`upperslash`、`upperslash_jump`），兑现只保留空中连段收尾（`aerial_rave_a3`、`aerial_rave_b4`）。地面 A3→B3 的入门路线改由血槽的**凝风**承担，入口是 B 系中段。',
 '全部伤害改为按配装位份额计算；风伤为**元素**结算。',
 '原回风（缩短冷却）改为镶嵌的**回风**：凝风刃命中后 4 秒全伤害提高。原浮空 I–III 改为刀柄、刀鞘、刀镡和缠带的**浮空**词条，按份额相加。',
 '风眼保留为 SSS 评分条件的鞘芯，按评分门槛提高难度系数。',
 '新增缠带的**疾风**：移动速度 +3%，计入功能类上限，不加伤害。',
 '原包的风系物品多数来自主包没有安装的模组，改为归并到主包的风锻板、云母钢锭、幽光紫水晶、怒涛海皇锭，或者换成天境、土星环、泰坦的单品。']: w('- '+t)
w()
w('## 1. 循环'); w()
for t in ['1. **风标。** 刀条材料带风之力时，上挑的首个有效直击给目标挂风标 4 秒。上挑本身照常消耗主包的行动力。',
 '2. **凝风刃。** 空中连段收尾的首个有效直击打在风标目标上时，消耗风标，放出凝风刃。玩家冷却 6 秒。刀条风之力、鞘芯风控和风之力打磨的份额相加。镶嵌装回风时，凝风刃命中后 4 秒内全伤害提高。',
 '3. **小凝风刃。** 血槽装凝风时，凝风刃触发后 10 秒内，B 系中段的首个有效直击放出小凝风刃，冷却 4 秒。不需要风标，地面也能打（2026-12-09 作者定：原为凝风刃冷却中，放宽到 10 秒）。',
 '4. **浮空。** 刀柄、刀鞘、刀镡和缠带带浮空时，对真实在空中、或带本玩家风标的目标，全伤害提高。',
 '5. **鞘芯（二选一）。** 风控：凝风刃 +10 份，命中时把普通怪浮空 0.6 秒（同一目标 6 秒一次）。风眼（3.x 起）：评分达到 SSS 期间，上挑可以无视冷却再挂一次风标，额外的凝风刃按风眼份额结算。']: w(t)
w()
w('风伤的结算方式为**元素**：DLC 风伤类型，无视护甲。派生伤害不发攻击事件，不触发命中类 SE。'); w()
w('## 2. 效果与数值'); w()
w('数值按平衡模型第 5 节计算。凝风刃入口稀少（约 0.15 次／秒），刀条加风控时 2.x 起会触到单次上限，多出的部分转为 3 秒全伤害加成。浮空按对空中目标的输出占 35% 计算。'); w()
effects(d,[
('风之力：凝风刃','刀条材料','10','E08 上挑挂标，E09 空中收尾兑现，6 秒','元素','1.20',v(R['风之力'])),
('回风','镶嵌','8','凝风刃命中后 4 秒','增益窗口：全伤害 +x%','1.20',v(R['回风'],'pct')),
('风控','鞘芯','10','并入凝风刃；普通怪浮空 0.6 秒','元素','1.20',v(R['风控'])),
('凝风刃合计','—','20','刀条＋风控','元素','—',v(R['合28'])),
('风眼','鞘芯（二选一）','10','SSS 评分期间额外风标','元素','1.35',v(R['风眼'])),
('小凝风刃','血槽','10','E06 B 系中段，凝风刃触发后 10 秒内，4 秒','元素','0.95',v(R['凝风'])),
('浮空（每件）','刀柄、刀鞘材料；缠带','各 4','E20 目标在空中或带风标','增益：全伤害 +x%','0.95',v(R['浮空4'],'pct')),
('浮空（每件）','刀镡材料','3','同上','同上','0.95',v(R['浮空3'],'pct')),
('凝风反推','护甲镶嵌（一枚生效）','3','E17 受到近战伤害，2 秒','元素；推开 3 格内最近 3 个敌人','1.00',v(R['反推'])),
])
w()
w('**打磨**（三条风系线选一；I 级 1.x、II 级 2.x、III 级 3.x、IV–V 级 4.x 开放，每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['风之力 I–V','凝风刃伤害 +（每级，并入）',v(R['风之力级'])],
 ['凝风 I–V','小凝风刃伤害 +（每级）',v(R['凝风级'])],
 ['回风 I–V','回风窗口 +（每级）',v(R['回风级'],'pct')]],['---','---','---:','---:','---:','---:'])
w()
w('**防御与功能**：凝风反推另给防御 2 份（受击后 2 秒内受到的直接伤害 −'+v(R['反推防'],'pct').replace(' | ','／')+'）。疾风（缠带）移动速度 +3%，全身常驻移速上限 +8%。'); w()
w('## 3. 材料词条表'); w()
w('部件的风系词条按材料查表。主包材料不改属性和配方，只在装了 DLC 后多出词条，档位按主包材料阶段。DLC 材料是单个物品，新定义为 Tetra 材料。'); w()
M=[
('天根木棍 `aether:skyroot_stick`','DLC 刀柄材料','1.2','rod','—','浮空 1 档（柄）','—',1,1),
('天根木板 `aether:skyroot_planks`','DLC 刀柄、刀鞘材料','1.2','wood','—','浮空 1 档（柄、鞘）','—',1,1),
('寒风境云 `aether:cold_aercloud`','DLC 镶嵌材料','1.2','dlc3_socket','—','—','回风 1 档',1,1),
('渡鸦羽毛','主包 `raven_feather`','1.2.1','fibre','—','浮空 1 档（鞘、镡）','疾风（缠带）',1,0),
('风锻板','主包 `squall_plate`','1.2.6','metal','风之力 1 档','浮空 1 档','—',1,0),
('重力晶锭','主包 `gravitite`','1.2.6','metal','风之力 1 档','浮空 1 档','—',1,0),
('云母钢锭','主包 `stratus_ingot`','1.2.9','metal','风之力 1 档','浮空 1 档','—',1,0),
('黯铁','主包 `ebonite`','2.2.0','fibre','—','浮空 2 档（鞘、镡）','疾风（缠带）',2,0),
('幽光紫水晶','主包异格 `alter_amethyst`','2.2','gem','风之力 2 档','浮空 2 档（镡）','回风 2 档',2,0),
('怒涛海皇锭','主包异格 `alter_neptune`','3.1','metal','风之力 3 档','浮空 3 档','—',3,0),
('土星风化砂 `kubejs:saturn_regolith`','DLC 镶嵌材料','3.3','dlc3_socket','—','—','回风 3 档',3,1),
('浮游薄膜 `titan_moon:aero_membrane`','DLC 刀鞘、刀镡与缠带材料','4.1','fibre','—','浮空 4 档（鞘、镡）','浮空 4 档（缠带）',4,1),
('氢气瓶 `titan_moon:hydrogen_capsule`','DLC 镶嵌材料','4.1','dlc3_socket','—','—','回风 4 档',4,1),
('风暴氢晶','主包 `storm_hydrogen_crystal`（刀镡、镶嵌词条见雷霆）','4.1.4','gem','风之力 4 档','—','—',4,0),
]
d.table(['材料','来源','阶段','类别','刀条','刀柄、刀鞘、刀镡','镶嵌、缠带'],[list(m[:7]) for m in M])
w()
w('2.x 的风系材料只有黯铁和幽光紫水晶，2.x 的风系配装主要靠施工改造 II 档。表中的材料都可升格：DLC 材料按目标阶段重算硬度、密度，主包与 Tetra 自带材料只提高词条档（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('凝风','血槽','瓶装云 ＋ 渡鸦羽毛 ＋ 纸 ×2','银青境云 ＋ 水星石 ＋ 寒风境云 ×2','土星风化砂 ＋ 怒涛海皇锭','氢气瓶 ＋ 浮游薄膜',[1,2,3,4]),
('风控','鞘芯','风锻板 ×4 ＋ 天蓝境云 ＋ 神能晶片','幽光紫水晶 ＋ 荧石粉 ＋ 风锻板 ×2','怒涛海皇锭 ＋ 飞翔之魂 ×2','风暴氢晶 ＋ 浮游薄膜',[1,2,3,4]),
('风眼','鞘芯','—','—','土星风化砂 ＋ 虚空核心 ＋ 末影珍珠','风暴氢晶 ＋ 氢气瓶',[3,4]),
('凝风反推','护甲镶嵌','风锻板 ＋ 天蓝境云','幽光紫水晶 ＋ 风锻板','怒涛海皇锭 ＋ 土星风化砂','浮游薄膜 ＋ 氢气瓶',[1,2,3,4]),
]
d.table(['改造','配装位','I（1.x）','II（2.x）','III（3.x）','IV（4.x）'],[list(c[:6]) for c in C]+[['打磨（三条线共用用料）','打磨','I：云母钢锭','II：风锻板 ＋ 虚空核心','III：怒涛海皇锭','IV：风暴氢晶；V：浮游薄膜']])
w()
w('## 5. 规则与上限'); w()
for t in ['**风标。** 每名玩家同一时刻只有一个风标目标，风眼的额外风标除外。换刀、死亡、跨维度或到期清除。',
 '**凝风刃。** 每次空中收尾最多一次，同一动作的多段命中共用。小凝风刃与凝风刃各自冷却。',
 '**浮空。** 「在空中」按目标实际离地判断；带本玩家风标的地面目标也算。抗浮空的首领可以吃到风标那一半。',
 '**风控。** 只对允许击飞的普通敌对生物生效，首领照常吃伤害、不受控制。',
 '**单次上限。** 单次风伤超过上限（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）时，超出部分转为 3 秒全伤害加成。',
 '**评分。** 风眼读取拔刀剑的连击评分，评分掉出 SSS 后已挂的额外风标保留到期。']: w('- '+t)
w()
w('## 6. 原材料定义的去向'); w()
w('原包 24 项风系材料定义按下表落地。'); w()
X=[(107,'gem/malachite','2.2','归并主包幽光紫水晶（刀条：风之力）'),(146,'heavy_core/wind_iron_block','1.2.6','风控 I'),
(249,'metal/wind_iron_block','1.2.6','归并主包风锻板'),(250,'metal/wind_iron_ingot','1.2.6','凝风反推 I'),
(269,'metal/stratosilver','1.2.9','归并主包云母钢锭'),(270,'metal/stratus_alloy','3.1','归并主包怒涛海皇锭'),
(311,'paper/paper_plane','1.2','归并凝风 I'),(339,'reagent/shulker_orb','3.3','风眼 III 施工料'),
(342,'minecraft:bedrock（隐藏旧血槽覆盖）','—','原包隐藏定义，不进入生存'),(345,'quark:bottled_cloud','1.2','凝风 I'),
(346,'pasterdream:thick_cloud','2.1','归并凝风 II'),(347,'pasterdream:cloud','1.2','归并凝风 I'),
(348,'reinforced_fuller/congeal_wind','1.2.6','归并风控 I'),(360,'echovoids:levitation_cloud','2.1','凝风 II'),
(361,'echovoids:sparkling_levitation_cloud','2.2','风控 II'),(370,'rod/cloud_rod','1.2','DLC 刀柄材料：天根木棍'),
(384,'radiation_zone_reborn:dust_rod','4.x','归并天根木棍的四阶升格'),(463,'skin/booflo_hide','4.1','归并浮游薄膜'),
(575,'socket/windrunner_crystal','1.2','DLC 镶嵌材料：寒风境云'),(581,'radiation_zone_reborn:dust_star','3.3','DLC 镶嵌材料：土星风化砂'),
(582,'radiation_zone_reborn:dustorm_eye','3.3','风眼 III'),(595,'socket/levitation_core','4.1','DLC 镶嵌材料：氢气瓶'),
(706,'radiation_zone_reborn:dustorm_head','2.2.4','打磨 II 用料（风锻板 ＋ 虚空核心）'),(759,'pasterdream:windmoor_planks','1.2','DLC 刀柄、刀鞘材料：天根木板')]
d.table(['编号','原定义或原物品','新阶段','落点'],[[str(a),f'`{b}`' if '（' not in b else b,c,e] for a,b,c,e in X],['---:','---','---','---'])
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1,1,1])
w(f"风之力体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
for t in ['2.x、3.x、4.x 各配一套风系成套配装（风之力刀条、浮空柄鞘镡、回风、凝风、风控或风眼、对应打磨），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '只用地面动作（B 系中段的小凝风刃＋浮空的风标部分）测一轮，确认不会上挑的玩家也能拿到大部分收益。',
 '测抗浮空首领：风控不生效，凝风刃和浮空照常。',
 '测风眼：评分进出 SSS 时额外风标的开启与保留。']: w('- '+t)
p=os.path.join(DOCS,'DLC3-风之力体系设计.md'); print(d.save(p), cnt)
for k in ['风之力','合28','风眼','凝风','反推']: print(k, v(R[k]))
for k in ['浮空4','反推防']: print(k, v(R[k],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 风标：上挑挂在目标上 4 秒，同一玩家只标一个目标（风眼的额外风标另记），换刀、死亡、跨维度清除。
# 凝风刃：空中连段收尾打在风标目标上时消耗风标。小凝风刃要求刀上有风之力且凝风刃在 10 秒内触发过
# （2026-12-02 作者定为凝风刃冷却中，2026-12-09 放宽为触发后 10 秒内，条件 recent_effect）。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
MARK = {'id': 'wind_mark', 'stacks': 1, 'max': 1, 'duration': 4, 'exclusive': 1, 'clear': ['blade', 'death', 'dimension']}
EYE_MARK = dict(MARK, id='wind_mark_eye')
EFFECTS = [
 dict(id='wind_mark', name='风标', source=('trait', 'wind_force'), slots=['blade_material'], share=0, entry='E08',
      kind='mark', params={'apply_mark': MARK}, values=ONE),
 dict(id='wind_blade', name='凝风刃', source=('trait', 'wind_force'), slots=['blade_material'], share=10, entry='E09',
      cooldown=6, kind='derived_damage', conditions=[{'type': 'target_mark', 'id': 'wind_mark'}],
      params={'damage_type': 'wind', 'consume_mark': 'wind_mark', 'mark_max': 1}, values=R['风之力']),
 dict(id='wind_control', name='风控', source=('improvement', 'slashblade/dlc3_core/wind_control'), share=10,
      kind='derived_damage', merge_into='wind_blade',
      params={'merge_params': {'levitate': {'ticks': 12, 'interval': 6}}}, values=R['风控']),
 dict(id='wind_eye_mark', name='风眼：额外风标', source=('improvement', 'slashblade/dlc3_core/wind_eye'), share=0,
      entry='E08', kind='mark', conditions=[{'type': 'rank', 'min': 'SSS'}], params={'apply_mark': EYE_MARK},
      values=only(ONE, '34')),
 dict(id='wind_eye_blade', name='风眼：凝风刃', source=('improvement', 'slashblade/dlc3_core/wind_eye'), share=10,
      entry='E09', kind='derived_damage', conditions=[{'type': 'target_mark', 'id': 'wind_mark_eye'}],
      params={'damage_type': 'wind', 'consume_mark': 'wind_mark_eye', 'mark_max': 1}, values=R['风眼']),
 dict(id='wind_return', name='回风', source=('trait', 'return_wind'), slots=['socket'], share=8, kind='buff_window',
      params={'duration': 4, 'after': ['wind_blade', 'wind_eye_blade']}, values=R['回风']),
 dict(id='wind_breeze', name='小凝风刃', source=('improvement', 'slashblade/dlc3_fuller/breeze'), share=10, entry='E06',
      cooldown=4, kind='derived_damage', conditions=[{'type': 'recent_effect', 'id': 'wind_blade', 'seconds': 10}],
      params={'damage_type': 'wind'}, values=R['凝风']),
 dict(id='wind_float', name='浮空', source=('trait', 'airborne'),
      slots=['handle_material', 'scabbard_material', 'tsuba_material', 'wrap'], share=4, kind='conditional_bonus',
      conditions=[{'type': 'any', 'conditions': [{'type': 'target_airborne'}, {'type': 'target_mark', 'id': 'wind_mark'}]}],
      values=R['浮空4']),
 dict(id='wind_gale', name='疾风', source=('trait', 'gale'), slots=['wrap'], share=0, kind='attribute',
      params={'attribute': 'minecraft:generic.movement_speed', 'operation': 'multiply_base'}, values={g: 0.03 for g in ONE}),
 dict(id='wind_push', name='凝风反推', source=('improvement', 'armor/dlc3_armor_socket/wind_push'), share=3, entry='E17',
      cooldown=2, kind='derived_damage', conditions=[{'type': 'source_melee'}],
      params={'damage_type': 'wind', 'single_per_body': True, 'knockback': {'radius': 3, 'max': 3, 'strength': 1.0}},
      values=R['反推']),
 dict(id='wind_push_guard', name='凝风反推：防御', source=('improvement', 'armor/dlc3_armor_socket/wind_push'), share=2,
      defensive=True, kind='defense', params={'categories': ['hostile'], 'after_hit_seconds': 2, 'single_per_body': True},
      values=R['反推防']),
 dict(id='wind_hone_force', name='风之力打磨', source=('improvement', 'slashblade/dlc3_hone/wind_force'), share=2,
      kind='derived_damage', merge_into='wind_blade', params={'per_level': True}, values=R['风之力级']),
 dict(id='wind_hone_breeze', name='凝风打磨', source=('improvement', 'slashblade/dlc3_hone/breeze'), share=2,
      kind='derived_damage', merge_into='wind_breeze', params={'per_level': True}, values=R['凝风级']),
 dict(id='wind_hone_return', name='回风打磨', source=('improvement', 'slashblade/dlc3_hone/return_wind'), share=2,
      kind='buff_window', merge_into='wind_return', params={'per_level': True}, values=R['回风级']),
]
CONS = {
 '凝风': dict(key='slashblade/dlc3_fuller/breeze', desc='凝风刃触发后不久，B 系中段的首个命中放出小凝风刃，造成风属性伤害。'),
 '风控': dict(key='slashblade/dlc3_core/wind_control', desc='加强凝风刃，命中时使普通敌人浮空。'),
 '风眼': dict(key='slashblade/dlc3_core/wind_eye', desc='评分达到 SSS 时，上斩可额外施加一个风标，由它放出的凝风刃不受冷却限制。'),
 '凝风反推': dict(key='armor/dlc3_armor_socket/wind_push', desc='受到近战伤害时造成风属性伤害并推开周围敌人；受击后短时间内受到的伤害降低。护甲镶嵌的输出效果全身仅一枚生效。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/wind_force', name='风之力打磨', desc='凝风刃的伤害提高。'),
 dict(key='slashblade/dlc3_hone/breeze', name='凝风打磨', desc='小凝风刃的伤害提高。'),
 dict(key='slashblade/dlc3_hone/return_wind', name='回风打磨', desc='回风的增伤提高。'),
]
HONE_LEVELS = {1: ('云母钢锭', 1), 2: [[('风锻板', 1)], [('虚空核心', 1)]], 3: ('怒涛海皇锭', 1), 4: ('风暴氢晶', 1),
               5: ('浮游薄膜', 1)}
EN = {
 'slashblade/dlc3_fuller/breeze': ('Breeze', 'Shortly after Gale Blade triggers, the first hit of the B-combo middle releases a small gale blade for wind damage.'),
 'slashblade/dlc3_core/wind_control': ('Wind Control', 'Strengthens Gale Blade; hits lift normal enemies into the air.'),
 'slashblade/dlc3_core/wind_eye': ('Wind Eye', 'At SSS rank, Upper Slash can place one more Wind Mark, whose Gale Blade ignores the cooldown.'),
 'armor/dlc3_armor_socket/wind_push': ('Gale Repulse', 'Deals wind damage and pushes nearby enemies away when hit in melee; briefly reduces damage taken after being hit. Only one armor socket offense effect takes effect at a time.'),
 'slashblade/dlc3_hone/wind_force': ('Wind Force Honing', 'Raises Gale Blade damage.'),
 'slashblade/dlc3_hone/breeze': ('Breeze Honing', 'Raises small gale blade damage.'),
 'slashblade/dlc3_hone/return_wind': ('Return Wind Honing', 'Raises the Return Wind bonus.'),
}

import os
from tpl import *
R={}; F=fq(55,0.5)
inc=lambda s,k=1.0,f=F: per_proc(s,f,k,'elem')
R['剑气']=per_proc(10,F,1.0,'phys'); R['剑势4']=inc(4); R['剑势3']=inc(3); R['多重']=inc(8,1.10)
R['大地']=inc(10); R['裂隙']=inc(6)
R['合']={g:inc(10)[g]+inc(15)[g]+inc(8,1.10)[g]+inc(10)[g]+G[g]['r'] for g in '1234'}
R['空中']=per_proc(10,0.15,1.15,'phys'); R['剑匣']=per_proc(10,0.2,1.05,'phys'); R['反刃']=per_proc(3,fq(40,0.3),1.0,'phys')
R['剑气级']=inc(2); R['空中级']=per_proc(2,0.15,1.15,'elem')
d=Doc(); w=d.w
w('# DLC3 幻影刃与剑气体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。A 系收尾向前发出一记剑气，空中连段收尾补一记空中剑气；SS 评分时剑气分出副刃。剑气是独立物理伤害，吃护甲，配护甲穿透收益最高。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['剑气的入口从 A3 改为 A 系收尾（`combo_a4`）；空中剑气独立为血槽词条，入口是空中连段收尾。',
 '剑气 I–III 的固定预算改为份额：刀条给**剑气**，刀柄、刀鞘、刀镡和缠带给**剑势**，都并入剑气。',
 '多重改为 SS 评分条件的镶嵌词条：剑气加份额并分出两记副刃。裂隙改为刃形，与大地之刃二选一。',
 '新增鞘芯**剑匣**：一轮幻影剑的首个命中追加一记剑气。原护甲鳞片改为护甲镶嵌的**反刃**。',
 '骑士、裂隙两种头盔证印见[荣耀之证头盔](DLC3-荣耀之证头盔设计.md)。',
 '原包的剑气物品多数来自主包没有安装的模组，改为归并到主包的骑士金属、穹玉、夜冥、幻境石水晶，或者换成主包里的单品。'])
w()
w('## 1. 循环'); w()
for t in ['1. **剑气。** 装有任一剑气词条部件时，A 系收尾的首个有效直击后，朝视线发出一记剑气，最多穿过 2 个敌人（第二个敌人按范围规则取 50%，不计预算）。玩家冷却 55 刻。全身剑气、剑势、多重、刃形和剑气打磨的份额相加。',
 '2. **多重（镶嵌）。** 评分达到 SS 时，剑气额外加份额，并分出两记斜向副刃，各取主刃的 30%。',
 '3. **空中剑气（血槽）。** 空中连段收尾的首个有效直击后，朝下方斜前方发出一记剑气。',
 '4. **刃形（二选一）。** 大地之刃：剑气 +10 份，只发主刃。裂隙刃：剑气 +6 份，两侧各加一道平行刃，各取主刃的 30%。',
 '5. **剑匣（鞘芯）。** 一轮幻影剑的首个命中后，从刀鞘再发一记剑气，打这轮幻影剑的目标。',
 '6. **反刃（护甲镶嵌）。** 受到敌对直接伤害后，向攻击者发出一记剑气。']: w(t)
w()
w('所有剑气为**独立物理段**：扣一次护甲，护甲穿透、撕裂照常生效。剑气是派生伤害，不发攻击事件，不能再触发其他剑气。'); w()
w('## 2. 效果与数值'); w()
w('剑气、空中剑气、剑匣、反刃列完整数值（含补给均衡怪护甲的部分）；剑势、多重、刃形是加在剑气上的部分。'); w()
effects(d,[
('剑气','刀条材料','10','E03 A 系收尾，55 刻','独立物理段，穿透 2 个','1.00',v(R['剑气'],'Bp')),
('剑势（每件）','刀柄、刀鞘材料；缠带','各 4','并入剑气','—','1.00',v(R['剑势4'])),
('剑势（每件）','刀镡材料','3','并入剑气','—','1.00',v(R['剑势3'])),
('多重','镶嵌','8','SS 评分时并入剑气；两记副刃各 30%','—','1.10',v(R['多重'])),
('大地之刃','刃形','10','并入剑气','—','1.00',v(R['大地'])),
('裂隙刃','刃形（二选一）','6','并入剑气；两道平行刃各 30%','—','1.00',v(R['裂隙'])),
('剑气合计（SS 评分时）','—','43','剑气＋剑势 4 件＋多重＋大地之刃','独立物理段','—',v(R['合'],'Bp')),
('空中剑气','血槽','10','E09 空中连段收尾，55 刻','独立物理段','1.15',v(R['空中'],'Bp')),
('剑匣','鞘芯','10','E15 一轮幻影剑首个命中，4 秒','独立物理段','1.05',v(R['剑匣'],'Bp')),
('反刃','护甲镶嵌（一枚生效）','3','E17 受到敌对直接伤害，2 秒','独立物理段，对攻击者','1.00',v(R['反刃'],'Bp')),
])
w()
w('剑气合计在 4.x 刚好到单次上限（按扣护甲后的伤害判断），打磨再往上加的部分转为 3 秒全伤害加成。不在 SS 评分时少多重的 8 份。'); w()
w('**打磨**（两条线选一；每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['剑气 I–V','剑气伤害 +（每级，并入）',v(R['剑气级'])],
 ['空中 I–V','空中剑气伤害 +（每级）',v(R['空中级'])]],['---','---','---:','---:','---:','---:'])
w()
w('## 3. 材料词条表'); w()
M=[
('骨块 `minecraft:bone_block`','DLC 刀条材料','1.1','bone','剑气 1 档','—','—',1,1),
('幻翼膜','Tetra `fibre/phantom_membrane`','1.1','fibre','—','剑势 1 档（鞘、镡）','剑势 1 档（缠带）',1,0),
('暮色橡木木板 `twilightforest:twilight_oak_planks`','DLC 刀柄、刀鞘材料','1.2','wood','—','剑势 1 档（柄、鞘）','—',1,1),
('骑士金属','主包 `knightmetal`','1.2.5','metal','剑气 1 档','剑势 1 档','—',1,0),
('穹玉','主包 `skyjade`','1.2.5','metal','—','剑势 1 档','—',1,0),
('夜冥','主包 `nagrilite`','2.2.0','metal','剑气 2 档','剑势 2 档','—',2,0),
('幻境石水晶','主包 `myalite_crystal`','2.3.0','gem','剑气 2 档','剑势 2 档（镡）','多重 2 档',2,0),
('黑色刚玉簇 `quark:black_corundum_cluster`','DLC 刀条材料（主世界 3.3 解锁后可采）','3.3','gem','剑气 3 档','剑势 3 档（镡）','—',3,1),
('绿色刚玉簇 `quark:green_corundum_cluster`','DLC 镶嵌材料（刀条词条见瘟疫）','3.3','gem','—','—','多重 3 档',3,1),
('硬化托林 `titan_moon:hardened_tholin`','DLC 刀条材料','4.1','stone','剑气 4 档（易碎）','—','—',4,1),
('神门残片','主包 `gate_fragment`','4.1.4','gem','—','剑势 4 档（镡）','—',4,0),
('卢恩残片 `elder_bosses:rune_fragment`','DLC 镶嵌材料','4.2','dlc3_socket','—','—','多重 4 档',4,1),
]
mats_table(d,M)
w()
w('幻翼膜在暴击体系的原定义（缠带，暴伤）一并归到这里。表中的材料都可升格：DLC 材料按目标阶段重算硬度、密度，主包与 Tetra 自带材料只提高词条档（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('空中剑气','血槽','骨块 ＋ 渡鸦羽毛 ＋ 铁锭','夜冥锭 ＋ 幻境石水晶','黑色刚玉簇 ＋ 末影珍珠','硬化托林 ＋ 卢恩残片',[1,2,3,4]),
('大地之刃','刃形','骨块 ×2 ＋ 骑士金属锭','末地钢 ＋ 虚空核心','黑色刚玉簇 ×2 ＋ 末地钢','硬化托林 ×2 ＋ 神门残片',[1,2,3,4]),
('裂隙刃','刃形','—','腐化晶莲 ＋ 末影珍珠','绿色刚玉簇 ＋ 末影珍珠 ×2','卢恩残片 ＋ 末影珍珠 ×2',[2,3,4]),
('剑匣','鞘芯','娜迦鳞片 ＋ 紫晶石 ＋ 骨块','中子锭 ＋ 末影珍珠','黑色刚玉簇 ＋ 绿色刚玉簇','卢恩残片 ＋ 硬化托林',[1,2,3,4]),
('反刃','护甲镶嵌','—','霜钢娜迦鳞 ＋ 骨块','黑色刚玉簇 ＋ 霜钢娜迦鳞','硬化托林 ＋ 霜钢娜迦鳞',[2,3,4]),
]
cons_table(d,C,['打磨（两条线共用用料）','打磨','I：骑士金属锭','II：幻境石水晶','III：黑色刚玉簇','IV：硬化托林；V：卢恩残片'])
w()
w('## 5. 规则与上限'); w()
bullets(d,['**剑气。** 每次 A 系收尾最多一次。穿透、副刃、平行刃对同一敌人只结算一次。',
 '**评分。** 多重读取拔刀剑的连击评分，SS 以下只发主刃，份额也不计入。',
 '**单次上限。** 剑气按对均衡怪扣护甲后的伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B），超出部分转为 3 秒全伤害加成。',
 '**与风之力。** 同一次空中收尾可以同时放出凝风刃和空中剑气，各自冷却、各自结算。',
 '**首领。** 首领的硬免、护盾、相位和锁血照常；骑士证印的穿帧见荣耀之证头盔。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 22 项剑气材料定义按下表落地。'); w()
X=[(17,'eeeabsmobs:immortal_bone','1.1','归并 DLC 刀条材料骨块'),(61,'fibre/end_vine','1.1','归并 Tetra 幻翼膜（缠带：剑势）'),
(85,'gem/flawless_black_corundum_cluster','4.x','归并黑色刚玉簇的四阶升格'),(111,'socket/green_corundum_cluster','3.3','DLC 镶嵌材料：绿色刚玉簇（多重）'),
(182,'eeeabsmobs:immortal_ingot','1.2.5','归并主包骑士金属'),(200,'metal/enderite_ingot','3.3','归并黑色刚玉簇'),
(248,'metal/underworld_ingot','1.2.5','归并主包骑士金属'),(259,'radiation_zone_reborn:sedisilver_ingot','2.2.2','剑匣 II'),
(363,'reinforced_fuller/primordial_blood','2.2','裂隙刃 II'),(394,'rong_yao_zhi_zheng/knight','3.x','头盔剑气证印（骑士），见荣耀之证头盔'),
(405,'rong_yao_zhi_zheng/portal_shard','4.x','头盔剑气证印（裂隙），见荣耀之证头盔'),(411,'radiation_zone_reborn:tortoise_shell','2.2','反刃 II'),
(492,'socket/corrupted_soul','1.2.4','剑匣 I'),(508,'socket/essence_of_eventide','3.3','归并绿色刚玉簇（镶嵌）'),
(554,'socket/essence_of_luminescence','2.3','归并主包幻境石水晶（镶嵌：多重）'),(564,'socket/occult_gem','3.3','归并绿色刚玉簇'),
(597,'socket/pylon_core','4.2','归并卢恩残片'),(599,'socket/bloodstone','4.2','归并卢恩残片'),
(632,'stone/moonstone','1.2.5','归并大地之刃 I'),(647,'stone/ancient_stone','4.1','DLC 刀条材料：硬化托林'),
(758,'echovoids:nillow_planks','1.2','DLC 刀柄、刀鞘材料：暮色橡木木板'),(773,'wood/ochre_planks','4.x','归并暮色橡木木板的四阶升格')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1,1])
w(f"幻影刃与剑气体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['2.x、3.x、4.x 各配一套剑气成套配装（剑气刀条、剑势柄鞘镡与缠带、多重、大地之刃或裂隙刃、空中剑气、剑匣、对应打磨），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '分别测均衡怪、重甲怪，再加护甲穿透各测一轮。',
 '测评分进出 SS 时多重的开关，以及副刃、平行刃对同一敌人只结算一次。'])
p=os.path.join(DOCS,'DLC3-幻影刃与剑气体系设计.md'); print(d.save(p), cnt)
for k in ['剑气','合','空中','剑匣','反刃']: print(k, v(R[k],'Bp'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 剑气：沿视线的直线（line），主目标之后再穿 1 个敌人，第二个取 50%；多重（SS 评分时并入）加两记副刃，
# 裂隙刃加两道平行刃，各取主刃的 30%（side_blades、parallel_blades：前方主目标以外的敌人，同一敌人只结算一次）。
# 装有任一剑气词条部件（剑气、剑势、多重）即发剑气。剑气是派生伤害，不发攻击事件，不会再触发剑气。
LINE = {'length': 8, 'max': 2, 'falloff': 0.5}
EFFECTS = [
 dict(id='phantom_sword_qi', name='剑气', source=('trait', 'sword_qi'), slots=['blade_material'], share=10, entry='E03',
      cooldown=2.75, kind='derived_damage', params={'damage_type': 'physical', 'line': LINE}, values=R['剑气']),
 dict(id='phantom_sword_force', name='剑势', source=('trait', 'sword_force'),
      slots=['handle_material', 'scabbard_material', 'tsuba_material', 'wrap'], share=4, kind='derived_damage',
      merge_into='phantom_sword_qi', params={'host_if_absent': True}, values=R['剑势4']),
 dict(id='phantom_multi', name='多重', source=('trait', 'multi'), slots=['socket'], share=8, kind='derived_damage',
      merge_into='phantom_sword_qi', conditions=[{'type': 'rank', 'min': 'SS'}],
      params={'host_if_absent': True, 'merge_params': {'side_blades': 2, 'side_ratio': 0.3}}, values=R['多重']),
 dict(id='phantom_earth_blade', name='大地之刃', source=('improvement', 'slashblade/dlc3_edge/earth_blade'), share=10,
      kind='derived_damage', merge_into='phantom_sword_qi', values=R['大地']),
 dict(id='phantom_rift_blade', name='裂隙刃', source=('improvement', 'slashblade/dlc3_edge/rift_blade'), share=6,
      kind='derived_damage', merge_into='phantom_sword_qi',
      params={'merge_params': {'parallel_blades': 2, 'side_ratio': 0.3}}, values=R['裂隙']),
 dict(id='phantom_aerial_qi', name='空中剑气', source=('improvement', 'slashblade/dlc3_fuller/aerial_qi'), share=10,
      entry='E09', cooldown=2.75, kind='derived_damage', params={'damage_type': 'physical'}, values=R['空中']),
 dict(id='phantom_sword_case', name='剑匣', source=('improvement', 'slashblade/dlc3_core/sword_case'), share=10,
      entry='E15', cooldown=4, kind='derived_damage', params={'damage_type': 'physical'}, values=R['剑匣']),
 dict(id='phantom_counter', name='反刃', source=('improvement', 'armor/dlc3_armor_socket/counter_blade'), share=3,
      entry='E17', cooldown=2, kind='derived_damage', params={'damage_type': 'physical', 'single_per_body': True},
      values=R['反刃']),
 dict(id='phantom_hone_qi', name='剑气打磨', source=('improvement', 'slashblade/dlc3_hone/sword_qi'), share=2,
      kind='derived_damage', merge_into='phantom_sword_qi', params={'per_level': True}, values=R['剑气级']),
 dict(id='phantom_hone_aerial', name='空中打磨', source=('improvement', 'slashblade/dlc3_hone/aerial_qi'), share=2,
      kind='derived_damage', merge_into='phantom_aerial_qi', params={'per_level': True}, values=R['空中级']),
]
CONS = {
 '空中剑气': dict(key='slashblade/dlc3_fuller/aerial_qi', desc='空中连段收尾命中后，朝斜下方发出一记剑气。'),
 '大地之刃': dict(key='slashblade/dlc3_edge/earth_blade', desc='加强剑气。'),
 '裂隙刃': dict(key='slashblade/dlc3_edge/rift_blade', desc='加强剑气；剑气两侧各多一道平行刃。'),
 '剑匣': dict(key='slashblade/dlc3_core/sword_case', desc='一轮幻影剑的首个命中后，从刀鞘再发一记剑气。'),
 '反刃': dict(key='armor/dlc3_armor_socket/counter_blade', desc='受到敌对直接伤害后，向攻击者发出一记剑气。护甲镶嵌的输出效果全身仅一枚生效。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/sword_qi', name='剑气打磨', desc='剑气的伤害提高。'),
 dict(key='slashblade/dlc3_hone/aerial_qi', name='空中打磨', desc='空中剑气的伤害提高。'),
]
HONE_LEVELS = {1: ('骑士金属锭', 1), 2: ('幻境石水晶', 1), 3: ('黑色刚玉簇', 1), 4: ('硬化托林', 1), 5: ('卢恩残片', 1)}
EN = {
 'slashblade/dlc3_fuller/aerial_qi': ('Aerial Sword Qi', 'Aerial combo finishers send a sword qi slanting downward.'),
 'slashblade/dlc3_edge/earth_blade': ('Earth Blade', 'Strengthens Sword Qi.'),
 'slashblade/dlc3_edge/rift_blade': ('Rift Blade', 'Strengthens Sword Qi; adds a parallel blade on each side.'),
 'slashblade/dlc3_core/sword_case': ('Sword Case', 'After the first hit of a phantom sword volley, the scabbard sends another sword qi.'),
 'armor/dlc3_armor_socket/counter_blade': ('Counter Blade', 'Sends a sword qi at attackers after taking hostile direct damage. Only one armor socket offense effect takes effect at a time.'),
 'slashblade/dlc3_hone/sword_qi': ('Sword Qi Honing', 'Raises Sword Qi damage.'),
 'slashblade/dlc3_hone/aerial_qi': ('Aerial Honing', 'Raises Aerial Sword Qi damage.'),
}

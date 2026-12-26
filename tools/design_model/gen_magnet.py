import os
from tpl import *
T='34'; R={}
inc=lambda s: only(per_proc(s,0.2,1.10,'elem'),T)          # increment of 放电 per extra 份（不再加护甲补偿）
R['磁吸10']=only(buff(10,1.05,0.6),T); R['磁吸4']=only(buff(4,1.05,0.6),T); R['磁吸3']=only(buff(3,1.05,0.6),T)
R['放电10']=only(per_proc(10,0.2,1.10,'phys'),T); R['放电4']=inc(4); R['放电3']=inc(3); R['磁流核']=inc(8); R['南芯']=inc(10)
R['放电合']=only(per_proc(10+4+4+3+8+10+4,0.2,1.10,'phys'),T)
R['激活器']=only(buff(10,1.10,0.6),T); R['纹样']=inc(4); R['磁化级']=inc(2)
R['阻尼']=only(per_proc(3,fq(60,0.3),1.0,'phys'),T)
R['阻尼防']=only({g:x/0.4 for g,x in defense(2).items()},T); R['纹样防']=only(defense(6),T)
d=Doc(); w=d.w
w('# DLC3 磁场体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。北极部件让 C 系给目标挂北极标记，标记期间目标受到的近战直击伤害提高；南极部件让 SA 或一轮幻影剑引爆标记，打出一段独立物理伤害。放电吃护甲，配护甲穿透、撕裂收益最高。'); w()
w('**与修订前的主要变化**'); w()
for t in ['原包的磁极物品（磁钕锭、磁钕块、节点、磁流核、磁力激活器、极性纹饰模板）全部来自 Alex\'s Caves，主包没有安装。改为 DLC 注册**绯赤磁钕锭**、**蔚蓝磁钕锭**两种部件材料，其余写进多格原理图。',
 '磁场的起点改到 **3.1**：两种磁钕锭用小行星带的铌钛合金电磁铁合成。4.x 加入主包陨铁锭（北极）和黑钢锭（南极）。',
 '北极标记的入口从 B3 改为 C 系（`combo_c`）；南极放电保留「SA 或一轮幻影剑首个命中已标记目标」。',
 '放电不再借用雷霆的唤雷预算，改为**独立物理段**，与雷霆的魔法路线分开。',
 '磁化 I–V 改为打磨线；配对护甲极座、四件磁场护甲合并为极性纹样；阻尼反击改为护甲镶嵌。']: w('- '+t)
w()
w('## 1. 循环'); w()
for t in ['1. **北极标记。** 装有北极部件时，C 系的首个有效直击给目标挂北极标记 6 秒。一名玩家同时只标记一个目标，新标记替换旧标记。',
 '2. **磁吸。** 标记期间，目标受到本玩家的近战直击伤害提高。全身北极部件的份额相加。',
 '3. **南极放电。** 装有南极部件时，SA 或一轮幻影剑的首个命中若打在已标记目标上，消耗标记，打出一段独立物理伤害，并按范围规则波及 3 格内最近 1 个敌人（取主目标的 30%）。玩家冷却 3 秒。全身南极部件、磁流核、南极重芯、极性纹样和磁化打磨的份额相加。',
 '4. **磁力激活器（血槽）。** 放电成功后 3 秒内全伤害提高。',
 '5. **磁流核（镶嵌）。** 北极、南极部件都至少有一件时，放电额外加份额；只有一极时无效。']: w(t)
w()
w('放电的结算方式为**独立物理段**：扣一次护甲，护甲穿透和撕裂照常生效。基础值里包含补给均衡怪护甲的部分（平衡模型第 5 节的 r），对重甲怪不足，堆穿透后多出。派生伤害不发攻击事件，不触发命中类 SE。'); w()
w('## 2. 效果与数值'); w()
w('磁场只有 3 档、4 档。磁吸按标记目标承受 60% 输出计算；放电的「每件」「镶嵌」等行是在基础放电上增加的部分，不再重复加护甲补偿。'); w()
effects(d,[
('磁吸（北极刀条）','刀条材料','10','E05 C 系挂标记，标记 6 秒','减益：标记目标受到的近战直击伤害 +x%','1.05',v(R['磁吸10'],'pct')),
('磁吸（北极，每件）','刀柄、刀鞘材料','各 4','同上','同上','1.05',v(R['磁吸4'],'pct')),
('磁吸（北极，每件）','刀镡材料','3','同上','同上','1.05',v(R['磁吸3'],'pct')),
('放电（南极刀条）','刀条材料','10','E13 SA 或 E15 一轮幻影剑命中标记目标，3 秒','独立物理段，范围','1.10',v(R['放电10'],'Bp')),
('放电（南极，每件）','刀柄、刀鞘材料','各 4','并入放电','—','1.10',v(R['放电4'])),
('放电（南极，每件）','刀镡材料','3','并入放电','—','1.10',v(R['放电3'])),
('磁流核','镶嵌','8','并入放电，需双极','—','1.10',v(R['磁流核'])),
('北极重芯','鞘芯','10','并入磁吸','减益','1.05',v(R['磁吸10'],'pct')),
('南极重芯','鞘芯（二选一）','10','并入放电','—','1.10',v(R['南芯'])),
('磁力激活器','血槽','10','放电成功后 3 秒','增益窗口：全伤害 +x%','1.10',v(R['激活器'],'pct')),
('极性纹样 4 件','纹饰与套装','4','并入放电','—','1.10',v(R['纹样'])),
('阻尼','护甲镶嵌（一枚生效）','3','E17 受到敌对直接伤害，3 秒','独立物理段，对攻击者','1.00',v(R['阻尼'],'Bp')),
('放电合计（南极刀条＋柄鞘镡＋磁流核＋南极重芯＋纹样）','—','43','—','独立物理段','1.10',v(R['放电合'],'Bp')),
])
w()
w('一把刀上北极、南极的分配由玩家决定：北极多则常驻增伤高，南极多则放电爆发高。两极至少各一件才能完整循环。'); w()
w('**打磨**（磁化 I–V，I 级 1.x、II 级 2.x、III 级 3.x、IV–V 级 4.x 开放，每级 2 份；磁场只有 3、4 档，I、II 级只为逐级施工，没有数值）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[['磁化 I–V','放电伤害 +（每级，并入）',v(R['磁化级'])]],['---','---','---:','---:','---:','---:'])
w()
w('**防御**：'); w()
d.table(['效果','配装位','份额','效果','1 档','2 档','3 档','4 档'],[
 ['极性纹样 2 件','纹饰与套装','防御 6','两极都有时，受到的敌对直接伤害 −',v(R['纹样防'],'pct')],
 ['阻尼','护甲镶嵌（一枚生效）','防御 2','受击后 2 秒内受到的直接伤害 −',v(R['阻尼防'],'pct')]],['---','---','---:','---','---:','---:','---:','---:'])
w()
w('## 3. 材料词条表'); w()
w('磁极部件按材料固定一极。主包材料不改属性和配方，只在装了 DLC 后多出词条。'); w()
M=[
('绯赤磁钕锭 `sdbf_dlc3_tetra:scarlet_neodymium_ingot`','DLC 注册物品：铌钛合金电磁铁 ＋ 猩红矿锭 ×2 ＋ 红石块 → 4','3.1','metal','磁吸 3 档（北极）','磁吸 3 档（北极）','—',3,1),
('蔚蓝磁钕锭 `sdbf_dlc3_tetra:azure_neodymium_ingot`','DLC 注册物品：铌钛合金电磁铁 ＋ 魔矿锭 ×2 ＋ 紫晶石 ×2 → 4','3.1','metal','放电 3 档（南极）','放电 3 档（南极）','—',3,1),
('铌钛合金电磁铁 `nuclearcraft:niobium_titanium_electromagnet`','DLC 镶嵌材料','3.1','dlc3_socket','—','—','磁流核 3 档',3,1),
('压缩铁锭','主包 `ingot_iron_compressed`','3.1.3','metal','—','放电 3 档（南极）','—',3,0),
('陨铁锭','主包 `meteoric_iron_ingot`','4.1.1','metal','磁吸 4 档（北极）','磁吸 4 档（北极）','—',4,0),
('黑钢锭 `cataclysm:black_steel_ingot`','DLC 部件材料（霜原星）','4.1','metal','放电 4 档（南极）','放电 4 档（南极）','—',4,1),
('精密电子元件 `titan_moon:precision_components`','DLC 镶嵌材料','4.1','dlc3_socket','—','—','磁流核 4 档',4,1),
]
d.table(['材料','来源','阶段','类别','刀条','刀柄、刀鞘、刀镡','镶嵌'],[list(m[:7]) for m in M])
w()
w('表中 3.x 的材料都可做四阶升格（催化取陨铁锭或黑钢锭），主包压缩铁锭只提高词条档。两种磁钕锭用 16×16 原生贴图，红、蓝两色区分北极、南极。'); w()
w('## 4. 施工改造'); w()
C=[
('北极重芯、南极重芯','鞘芯','—','—','对应磁钕锭 ×4 ＋ 压缩铁锭','陨铁锭 ×2（北）或黑钢锭 ×2（南）＋ 对应磁钕锭 ×2',[3,4]),
('磁力激活器','血槽','—','—','铌钛合金电磁铁 ＋ 绯赤磁钕锭 ＋ 蔚蓝磁钕锭','精密电子元件 ＋ 陨铁锭 ＋ 黑钢锭',[3,4]),
('极性纹样','纹饰与套装','—','—','绯赤磁钕锭 ＋ 蔚蓝磁钕锭','同 III ＋ 陨铁锭着色',[3,4]),
('阻尼','护甲镶嵌','—','—','铌钛合金电磁铁 ＋ 压缩铁锭','精密电子元件 ＋ 泰坦二型复合锭',[3,4]),
]
d.table(['改造','配装位','I（1.x）','II（2.x）','III（3.x）','IV（4.x）'],[list(c[:6]) for c in C]+[['磁化（打磨）','打磨','I：钢锭','II：磁铁 `dustandash:magnet`','III：铌钛合金电磁铁','IV：陨铁锭；V：黑钢锭']])
w()
w('## 5. 规则与上限'); w()
for t in ['**标记。** 记录玩家、所持刀和目标。换刀、死亡、跨维度或到期清除。多名玩家各自标记，互不消耗。',
 '**放电。** 每次 SA 或每轮幻影剑最多一次，同一动作的多段命中、投射物共用。公共冷却未结束时标记保留到原到期时间。',
 '**单次上限。** 放电按对均衡怪扣护甲后的伤害判断（3.x 1.6 B、4.x 2.4 B），超出部分转为 3 秒全伤害加成。',
 '**首领。** 首领可被标记，磁吸、放电正常生效；范围部分对首领无额外效果。',
 '**与雷霆。** 磁场与雷霆不再共用冷却，两边各自结算。']: w('- '+t)
w()
w('## 6. 原材料定义的去向'); w()
w('原包 12 项磁场材料定义按下表落地。原物品全部来自 Alex\'s Caves，主包没有，阶段按 DLC 替代物品的取得时间。'); w()
X=[(12,'armor_socket_special/telecore_armor','3.1','阻尼 III'),(116,'heavy_core/azure_neodymium_block','3.1','南极重芯 III'),
(137,'heavy_core/scarlet_neodymium_block','3.1','北极重芯 III'),(231,'metal/azure_neodymium_ingot','3.1','DLC 注册部件材料：蔚蓝磁钕锭（南极）'),
(243,'metal/scarlet_neodymium_ingot','3.1','DLC 注册部件材料：绯赤磁钕锭（北极）'),(352,'reinforced_fuller/magnetic_activator','3.1','磁力激活器 III'),
(550,'socket/azure_neodymium_node','3.1','归并磁流核（铌钛合金电磁铁）'),(569,'socket/scarlet_neodymium_node','3.1','归并磁流核（铌钛合金电磁铁）'),
(570,'socket/telecore','3.1','DLC 镶嵌材料：铌钛合金电磁铁（磁流核）'),(639,'stone/azure_neodymium_pillar','3.1','归并蔚蓝磁钕锭（刀条）'),
(643,'stone/scarlet_neodymium_pillar','3.1','归并绯赤磁钕锭（刀条）'),(729,'trim_smithing_template/polarity_armor_trim_smithing_template','3.x','极性纹样')]
d.table(['编号','原定义','新阶段','落点'],[[str(a),f'`{b}`',c,e] for a,b,c,e in X],['---:','---','---','---'])
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[3])
w(f"磁场体系的配装选项：3.x {cnt['3']} 项、4.x {cnt['4']} 项。磁场是后期体系，1.x、2.x 没有选项。"); w()
w('## 7. 验收'); w()
for t in ['3.x、4.x 各配一套磁场成套配装（北极刀条或重芯、南极柄鞘镡、磁流核、磁力激活器、磁化打磨），对照主包同档配装，输出提升应在 65%、100% ±5 个百分点内。',
 '分别测均衡怪、重甲怪和首领，再加护甲穿透各测一轮：放电在重甲怪上偏低，堆穿透后回升。',
 '测单极配装：只有北极时磁吸照常，只有南极时不能放电，磁流核在单极时无效。',
 '测多人各自标记同一目标，放电只消耗自己的标记。']: w('- '+t)
p=os.path.join(DOCS,'DLC3-磁场体系设计.md'); print(d.save(p), cnt)
for k in ['磁吸10','放电10','放电4','磁流核','放电合','激活器','阻尼','阻尼防','纹样防']: print(k, v(R[k],'pct' if k in('磁吸10','激活器','阻尼防','纹样防') else 'Bp' if k in ('放电10','放电合','阻尼') else 'B'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 北极标记：C 系挂在目标上，同一玩家只标一个目标，换刀、死亡、跨维度清除。磁吸只加近战直击。
# 放电：SA（上膛 2 秒）或一轮幻影剑首中打在北极标记目标上时消耗标记；刀条以外的南极部件按增量并入。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
NORTH = {'id': 'magnet_north', 'stacks': 1, 'max': 1, 'duration': 6, 'exclusive': 1, 'clear': ['blade', 'death', 'dimension']}
BOTH = ['magnetism', 'discharge']
EFFECTS = [
 dict(id='magnet_north_mark', name='北极标记', source=('trait', 'magnetism'), share=0, entry='E05', kind='mark',
      params={'apply_mark': NORTH}, values=only(ONE, T)),
 dict(id='magnet_attract', name='磁吸', source=('trait', 'magnetism'),
      slots=['blade_material', 'handle_material', 'scabbard_material', 'tsuba_material'], share=10, kind='conditional_bonus',
      conditions=[{'type': 'target_mark', 'id': 'magnet_north'}], params={'direct_only': True}, values=R['磁吸10']),
 dict(id='magnet_north_core', name='北极重芯', source=('improvement', 'slashblade/dlc3_core/north_core'), share=10,
      kind='conditional_bonus', merge_into='magnet_attract', values=R['磁吸10']),
 dict(id='magnet_discharge', name='放电', source=('trait', 'discharge'), slots=['blade_material'], share=10, entry='E13',
      cooldown=3, kind='derived_damage', conditions=[{'type': 'target_mark', 'id': 'magnet_north'}],
      params={'damage_type': 'physical', 'arm_seconds': 2, 'also_entries': ['E15'], 'consume_mark': 'magnet_north',
              'mark_max': 1, 'aoe_radius': 3, 'aoe_max': 1, 'aoe_ratio': 0.3}, values=R['放电10']),
 dict(id='magnet_discharge_part', name='放电（部件）', source=('trait', 'discharge'),
      slots=['handle_material', 'scabbard_material', 'tsuba_material'], share=4, kind='derived_damage',
      merge_into='magnet_discharge', params={'host_if_absent': True}, values=R['放电4']),
 dict(id='magnet_flux', name='磁流核', source=('trait', 'flux_core'), slots=['socket'], share=8, kind='derived_damage',
      merge_into='magnet_discharge', params={'requires_traits': BOTH}, values=R['磁流核']),
 dict(id='magnet_south_core', name='南极重芯', source=('improvement', 'slashblade/dlc3_core/south_core'), share=10,
      kind='derived_damage', merge_into='magnet_discharge', values=R['南芯']),
 dict(id='magnet_trim_4', name='极性纹样 4 件', source=('set', 'polarity', 4), share=4, kind='derived_damage',
      merge_into='magnet_discharge', values=R['纹样']),
 dict(id='magnet_trim_2', name='极性纹样 2 件', source=('set', 'polarity', 2), share=6, defensive=True, kind='defense',
      params={'categories': ['hostile'], 'requires_traits': BOTH}, values=R['纹样防']),
 dict(id='magnet_activator', name='磁力激活器', source=('improvement', 'slashblade/dlc3_fuller/activator'), share=10,
      kind='buff_window', params={'duration': 3, 'after': ['magnet_discharge']}, values=R['激活器']),
 dict(id='magnet_damper', name='阻尼', source=('improvement', 'armor/dlc3_armor_socket/damper'), share=3, entry='E17',
      cooldown=3, kind='derived_damage', params={'damage_type': 'physical', 'single_per_body': True}, values=R['阻尼']),
 dict(id='magnet_damper_guard', name='阻尼：防御', source=('improvement', 'armor/dlc3_armor_socket/damper'), share=2,
      defensive=True, kind='defense', params={'categories': ['hostile'], 'after_hit_seconds': 2, 'single_per_body': True},
      values=R['阻尼防']),
 dict(id='magnet_hone', name='磁化', source=('improvement', 'slashblade/dlc3_hone/magnetize'), share=2,
      kind='derived_damage', merge_into='magnet_discharge', params={'per_level': True}, values=R['磁化级']),
]
CONS = {
 '磁力激活器': dict(key='slashblade/dlc3_fuller/activator', desc='放电成功后短时间内伤害提高。'),
 '极性纹样': dict(key='armor/dlc3_trim/polarity', desc='极性纹样的纹饰。同时装备北极与南极部件时，2 件降低受到的敌对伤害；4 件加强放电。'),
 '阻尼': dict(key='armor/dlc3_armor_socket/damper', desc='受到敌对伤害时对攻击者造成物理伤害；受击后短时间内受到的伤害降低。护甲镶嵌的输出效果全身仅一枚生效。'),
}
# 「北极重芯、南极重芯」一行写了两种改造，单独列出
CONSTRUCTIONS = [
 dict(key='slashblade/dlc3_core/north_core', name='北极重芯', slot='core', desc='加强磁吸。',
      tiers={3: [[('绯赤磁钕锭', 4)], [('压缩铁锭', 1)]], 4: [[('陨铁锭', 2)], [('绯赤磁钕锭', 2)]]}),
 dict(key='slashblade/dlc3_core/south_core', name='南极重芯', slot='core', desc='加强放电。',
      tiers={3: [[('蔚蓝磁钕锭', 4)], [('压缩铁锭', 1)]], 4: [[('黑钢锭', 2)], [('蔚蓝磁钕锭', 2)]]}),
]
HONES = [dict(key='slashblade/dlc3_hone/magnetize', name='磁化', desc='放电的伤害提高。')]
HONE_LEVELS = {1: ('钢锭', 1), 2: ('dustandash:magnet', 1), 3: ('铌钛合金电磁铁', 1), 4: ('陨铁锭', 1), 5: ('黑钢锭', 1)}
EN = {
 'slashblade/dlc3_fuller/activator': ('Magnetic Activator', 'Raises damage briefly after a successful Discharge.'),
 'armor/dlc3_trim/polarity': ('Polarity Trim', 'Polarity trim. With both north and south parts, two pieces reduce hostile damage taken; four pieces strengthen Discharge.'),
 'armor/dlc3_armor_socket/damper': ('Damper', 'Deals physical damage to attackers when hit; briefly reduces damage taken after being hit. Only one armor socket offense effect takes effect at a time.'),
 'slashblade/dlc3_core/north_core': ('North Core', 'Strengthens Attraction.'),
 'slashblade/dlc3_core/south_core': ('South Core', 'Strengthens Discharge.'),
 'slashblade/dlc3_hone/magnetize': ('Magnetize', 'Raises Discharge damage.'),
}

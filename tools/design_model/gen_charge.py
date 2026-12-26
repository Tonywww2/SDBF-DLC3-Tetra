import os
from tpl import *
R={}; COV=0.3*0.85*0.7; C2=0.7
R['贯虹10']=buff(10,1.10,COV); R['贯虹4']=buff(4,1.10,COV); R['贯虹级']=buff(2,1.10,COV)
R['蓄势4']=buff(4,0.85,1.0); R['蓄势3']=buff(3,0.85,1.0)
R['稳蓄']=buff(8,1.20,0.4); R['稳蓄级']=buff(2,1.20,0.4)
R['虹刃']={g:x/C2+G[g]['r'] for g,x in per_proc(10,0.2,1.05,'elem').items()}
R['忆念']=scale(per_proc(10,0.2,1.10,'magic'),1/C2)
R['合']=only(buff(10+10+4+4,1.10,COV),'34')
d=Doc(); w=d.w
w('# DLC3 贯虹蓄力体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。蓄力越满，SA 首击之后的命中增伤越高；超 SA 开启稳蓄窗口；刃形和鞘芯另给贯虹斩或忆念幻影剑。刀柄、刀鞘、刀镡给主包属性拔刀剑伤害系数。主包的行动力、特殊行动类 Tetra 材料按材料词条表直接带贯虹词条。'); w()
w('**与修订前的主要变化**'); w()
for t in ['贯虹按份额计算增伤，同名相加。首次有效命中开启 8 tick 窗口，只加成同一次 SA 的后续有效命中。',
 '刀柄、刀鞘、刀镡改给**蓄势**：主包属性 `slashblade:slashblade_damage`（拔刀剑伤害系数），常驻生效。',
 '稳蓄的入口改为超 SA：超 SA 命中后 8 秒全伤害提高，并给下一次 SA 蓄力保底。回蓄改为缠带词条。',
 '新增刃形**虹刃**（SA 首击追加一段独立物理伤害）。原贯虹幻影剑改为鞘芯**忆念**，伤害按魔法结算。',
 '原包的蓄力物品来自主包没有安装的模组，改为归并到 Tetra 自带的下界合金、绯红木板和主包的末地钢等，或者写进多格原理图。']: w('- '+t)
w()
w('## 1. 循环'); w()
for t in ['1. **蓄力。** 原生达到 SA 释放门槛时，有效蓄力 p 为 0.5，继续蓄力 12 刻线性升到 1。结算用 c = min(1, max(p, 稳蓄保底) + 回蓄储量)，增伤按 c² 计。普通 SA 和超 SA 都在通过行动力校验后记一次。',
 '2. **贯虹。** 刀条材料带贯虹时，SA 首个有效命中开启 8 tick 窗口，期间同一次 SA 的后续命中伤害提高 x × c²。SA 招式生成的幻影武器计入这次 SA。全身贯虹、贯虹鞘、天顶纹样、回蓄和打磨的份额相加。',
 '3. **回蓄。** 缠带带回蓄时，每次 SA 把本次 p 的 16% 留给下一次 SA，储量最多 0.28，8 秒过期；回蓄的份额同时并入贯虹。',
 '4. **稳蓄。** 镶嵌带稳蓄时，超 SA 命中后 8 秒内全伤害提高；窗口内下一次 SA 的蓄力下限为 0.8。',
 '5. **刃形与鞘芯。** 虹刃：SA 首个有效命中追加一段贯虹斩。鞘芯二选一：贯虹鞘（贯虹 +10 份），或忆念（SA 后 5 秒内，下一轮幻影剑的首个命中造成魔法伤害，按那次 SA 的 c² 计）。',
 '6. **蓄势。** 刀柄、刀鞘、刀镡带蓄势时，拔刀剑伤害系数常驻提高。']: w(t)
w()
w('虹刃是**独立物理段**（吃护甲），忆念是**魔法**（吃魔抗），贯虹和稳蓄是增伤。派生伤害不发攻击事件，不触发命中类 SE。'); w()
w('## 2. 效果与数值'); w()
w(f'贯虹按「SA 约占输出三成、首击之后的命中占这次 SA 的 85%、平均 c² 为 0.7」折算，表中为满蓄（c = 1）的数值；虹刃、忆念同样列满蓄值，平均按 0.7 倍计。'); w()
effects(d,[
('贯虹','刀条材料','10','E13 同次 SA 首击后 8 tick','增伤：+x × c²','1.10',v(R['贯虹10'],'pct')),
('贯虹鞘','鞘芯','10','并入贯虹','同上','1.10',v(R['贯虹10'],'pct')),
('回蓄','缠带','4','并入贯虹；转存 16% 蓄力','同上','1.10',v(R['贯虹4'],'pct')),
('天顶纹样 4 件','纹饰与套装','4','并入贯虹','同上','1.10',v(only(R['贯虹4'],'234'),'pct')),
('贯虹合计（刀条＋贯虹鞘＋回蓄＋纹样）','—','28','3.x 起','同上','—',v(R['合'],'pct')),
('蓄势（每件）','刀柄、刀鞘材料','各 4','E20 常驻','`slashblade_damage` +x%','0.85',v(R['蓄势4'],'pct')),
('蓄势（每件）','刀镡材料','3','E20 常驻','同上','0.85',v(R['蓄势3'],'pct')),
('稳蓄','镶嵌','8','E14 超 SA 命中，8 秒','增益窗口：全伤害 +x%','1.20',v(R['稳蓄'],'pct')),
('虹刃：贯虹斩','刃形','10','E13 SA 首个有效命中，4 秒','独立物理段','1.05',v(R['虹刃'],'Bp')),
('忆念','鞘芯（二选一）','10','SA 后 5 秒内的 E15 一轮幻影剑','魔法','1.10',v(R['忆念'],'Bm')),
])
w()
w('贯虹在 4.x 成套时可以让同一次 SA 的后续命中翻倍以上，这是把预算集中到 SA 的结果：不蓄满、SA 打空时收益很低。蓄势与主包材料自带的拔刀剑伤害系数相加。'); w()
w('**打磨**（两条线选一；I 级 1.x、II 级 2.x、III 级 3.x、IV–V 级 4.x 开放，每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['贯虹 I–V','贯虹 +（每级，满蓄）',v(R['贯虹级'],'pct')],
 ['回蓄 I–V','稳蓄窗口 +（每级）',v(R['稳蓄级'],'pct')]],['---','---','---:','---:','---:','---:'])
w()
w('**功能类**：天顶纹样 2 件给特殊行动冷却 −5%（`slashblade_sendims:sprint_cd`），全身上限 −15%。'); w()
w('## 3. 材料词条表'); w()
w('部件的贯虹词条按材料查表。Tetra 自带材料和主包材料都不改属性和配方，只在装了 DLC 后多出词条，档位按主包材料阶段。'); w()
M=[
('钻石','Tetra 与主包 `diamond`','1.1.4','gem','贯虹 1 档','蓄势 1 档（镡）','—',1,0),
('砷铅铁矿石','主包 `carminite`','1.2.6','metal','贯虹 1 档','蓄势 1 档','—',1,0),
('绯红木板','Tetra `wood/crimson`','1.3','wood','—','蓄势 1 档（柄、鞘）','—',1,0),
('下界合金','Tetra 与主包 `netherite`','1.3.2','metal','贯虹 1 档','蓄势 1 档','—',1,0),
('逻辑导向零件','主包 `logic_director`','2.1.2','metal','—','蓄势 2 档','—',2,0),
('钛金','主包 `titanium`','2.1.2','metal','贯虹 2 档','—','—',2,0),
('紫颂玻璃','主包 `chorus_glass`','2.2.1','gem','贯虹 2 档','蓄势 2 档（镡）','稳蓄 2 档',2,0),
('末地钢','主包 `end_steel`','2.3.1','metal','贯虹 2 档','蓄势 2 档','—',2,0),
('富硅小行星岩','主包 `silica_rich_asteroid_rock`','3.1.1','stone','贯虹 3 档（易碎）','—','稳蓄 3 档',3,0),
('α 尘','主包 `alpha_dust`','3.3.1','scale','—','蓄势 3 档（鞘、镡）','稳蓄 3 档',3,0),
('塑料片','主包 `plastic`','3.3.3','fabric','—','蓄势 3 档（鞘、镡）','回蓄 3 档（缠带）',3,0),
('凯金锭','主包 `trinium_ingot`','3.3.5','metal','贯虹 3 档','蓄势 3 档','—',3,0),
('高级控制水晶','主包 `advanced_control_crystal`','3.3.6','gem','贯虹 3 档','蓄势 3 档（镡）','稳蓄 3 档',3,0),
('强韧神经腺','主包 `tough_neural_gland`','4.1.1','skin','—','蓄势 4 档（鞘、镡）','回蓄 4 档（缠带）；稳蓄 4 档',4,0),
('大卢恩弯弧 `elder_bosses:great_rune_arc`','DLC 刀条材料','4.2','gem','贯虹 4 档','蓄势 4 档（镡）','—',4,1),
]
d.table(['材料','来源','阶段','类别','刀条','刀柄、刀鞘、刀镡','镶嵌、缠带'],[list(m[:7]) for m in M])
w()
w('贯虹体系几乎全部用主包和 Tetra 已有材料，只补一种 4.2 的刀条材料。表中的材料都可升格：DLC 材料按目标阶段重算硬度、密度，主包与 Tetra 自带材料只提高词条档（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。回蓄在 1.x、2.x 没有缠带材料，1.x–2.x 的贯虹配装以刀条、蓄势和贯虹鞘为主。'); w()
w('## 4. 施工改造'); w()
C=[
('虹刃','刃形','骨头 ×2 ＋ 紫晶石 ＋ 钢锭','末地钢 ×2 ＋ 紫颂玻璃','凯金锭 ＋ 富硅小行星岩','大卢恩弯弧 ＋ 强韧神经腺',[1,2,3,4]),
('贯虹鞘','鞘芯','天根木板 ×2 ＋ 雪怪首领毛皮 ＋ 钢锭','天根木板 ＋ 水星石 ＋ 末地钢','凯金锭 ＋ α 尘','大卢恩弯弧 ＋ 凯金锭',[1,2,3,4]),
('忆念','鞘芯','铁木锭 ×2 ＋ 紫晶石 ＋ 书与笔','末地钢 ＋ 幻境石水晶','高级控制水晶 ＋ 古代灵魂','氮质体膜片 ＋ 大卢恩弯弧',[1,2,3,4]),
('天顶纹样','纹饰与套装','—','熔核炽铁 ＋ 书与笔','同 II ＋ 凯金锭','同 II ＋ 强韧神经腺着色',[2,3,4]),
]
d.table(['改造','配装位','I（1.x）','II（2.x）','III（3.x）','IV（4.x）'],[list(c[:6]) for c in C]+[['打磨（两条线共用用料）','打磨','I：砷铅铁矿石','II：末地钢','III：凯金锭','IV：强韧神经腺；V：大卢恩弯弧']])
w()
w('## 5. 规则与上限'); w()
for t in ['**记录。** 玩家、刀和这次原生释放共同确定一条记录。取消、换刀、退出、死亡或跨维度清除待用的回蓄、稳蓄和忆念。',
 '**贯虹。** 每次 SA 一份，窗口从首次有效命中起算。投射物随出招归属到当次 SA。玩家冷却 2 秒，冷却内的 SA 照常出招。',
 '**回蓄与稳蓄。** 回蓄储量和稳蓄保底都不超过 c = 1；回蓄加出来的部分不再转存。',
 '**单次上限。** 虹刃、忆念按对均衡怪扣护甲或魔抗后的伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B），超出部分转为 3 秒全伤害加成。贯虹是增伤，不受单次上限约束。',
 '**首领。** 首领破防窗内的 SA 照常吃贯虹；稳蓄窗口与主包破防易伤相乘。']: w('- '+t)
w()
w('## 6. 原材料定义的去向'); w()
w('原包 7 项蓄力材料定义按下表落地。'); w()
X=[(40,'bone/beetle_claw','1.2.1','虹刃 I 施工料（骨头 ＋ 紫晶石）'),(214,'metal/netherwartite_ingot','1.3.2','归并 Tetra 下界合金（刀条：贯虹）'),
(264,'metal/mythril_ingot','2.3.1','归并主包末地钢（刀条：贯虹）'),(744,'upgrade_templates/zenith_smithing_template','2.1.2','天顶纹样'),
(761,'wood/crimson','1.3','归并 Tetra 绯红木板（刀柄、刀鞘：蓄势）'),(774,'wood/shiverglitter_planks','1.2.8','贯虹鞘 I'),(775,'wood/kyaneos_planks','2.3.1','贯虹鞘 II')]
d.table(['编号','原定义','新阶段','落点'],[[str(a),f'`{b}`',c,e] for a,b,c,e in X],['---:','---','---','---'])
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1,1])
w(f"贯虹蓄力体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
for t in ['2.x、3.x、4.x 各配一套贯虹成套配装（贯虹刀条、蓄势柄鞘镡、稳蓄、虹刃、贯虹鞘或忆念、对应打磨），满蓄打法对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内；快蓄打法明显低于目标。',
 '测快蓄、满蓄、行动力不足、取消释放、普通 SA 与超 SA；单段、多段、范围 SA 的首击与后续命中。',
 '测回蓄储量上限、稳蓄保底和忆念在换刀、跨维度时的清理。',
 '用无名 `slashblade:nameless_faded` 作 2.x 测试刀。']: w('- '+t)
p=os.path.join(DOCS,'DLC3-贯虹蓄力体系设计.md'); print(d.save(p), cnt)
for k in ['贯虹10','合','蓄势4','稳蓄']: print(k, v(R[k],'pct'))
print('虹刃',v(R['虹刃'],'Bp')); print('忆念',v(R['忆念'],'Bm'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# SA 蓄力记录见模组的 ChargeTracker：贯虹（kind = sa_followup）加成同次 SA 首次有效命中后 8 tick 内的后续命中，× c²。
# 回蓄的 charge_storage 把本次 p 的 16% 留给下一次（最多 0.28，8 秒）；稳蓄的 charge_floor 给下一次 SA 蓄力下限 0.8。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
EFFECTS = [
 dict(id='charge_pierce', name='贯虹', source=('trait', 'rainbow_pierce'), slots=['blade_material'], share=10, cooldown=2,
      kind='sa_followup', values=R['贯虹10']),
 dict(id='charge_sheath', name='贯虹鞘', source=('improvement', 'slashblade/dlc3_core/rainbow_sheath'), share=10,
      kind='sa_followup', merge_into='charge_pierce', values=R['贯虹10']),
 dict(id='charge_recharge', name='回蓄', source=('trait', 'recharge'), slots=['wrap'], share=4, kind='sa_followup',
      merge_into='charge_pierce', params={'charge_storage': {'ratio': 0.16, 'max': 0.28, 'duration': 8}}, values=R['贯虹4']),
 dict(id='charge_trim_4', name='天顶纹样 4 件', source=('set', 'zenith', 4), share=4, kind='sa_followup',
      merge_into='charge_pierce', values=only(R['贯虹4'], '234')),
 dict(id='charge_trim_2', name='天顶纹样 2 件', source=('set', 'zenith', 2), share=0, kind='attribute',
      params={'attribute': 'slashblade_sendims:sprint_cd', 'operation': 'addition', 'cap_group': 'sprint_cd',
              'group_cap': 0.15}, values=only({g: 0.05 for g in ONE}, '234')),
 dict(id='charge_momentum', name='蓄势', source=('trait', 'momentum'), slots=['handle_material', 'scabbard_material', 'tsuba_material'],
      share=4, kind='attribute', params={'attribute': 'slashblade:slashblade_damage', 'operation': 'addition'}, values=R['蓄势4']),
 dict(id='charge_steady', name='稳蓄', source=('trait', 'steady_charge'), slots=['socket'], share=8, entry='E14',
      kind='buff_window', params={'duration': 8, 'charge_floor': {'value': 0.8, 'duration': 8}}, values=R['稳蓄']),
 dict(id='charge_edge', name='虹刃：贯虹斩', source=('improvement', 'slashblade/dlc3_edge/rainbow_edge'), share=10,
      entry='E13', cooldown=4, kind='derived_damage',
      params={'damage_type': 'physical', 'arm_seconds': 2, 'scale_by_charge': True}, values=R['虹刃']),
 dict(id='charge_memory', name='忆念', source=('improvement', 'slashblade/dlc3_core/memory'), share=10, entry='E15',
      kind='derived_damage', conditions=[{'type': 'sa_recent', 'seconds': 5}],
      params={'damage_type': 'magic', 'scale_by_charge': True, 'once_per_sa': True}, values=R['忆念']),
 dict(id='charge_hone_pierce', name='贯虹打磨', source=('improvement', 'slashblade/dlc3_hone/rainbow_pierce'), share=2,
      kind='sa_followup', merge_into='charge_pierce', params={'per_level': True}, values=R['贯虹级']),
 dict(id='charge_hone_recharge', name='回蓄打磨', source=('improvement', 'slashblade/dlc3_hone/recharge'), share=2,
      kind='buff_window', merge_into='charge_steady', params={'per_level': True}, values=R['稳蓄级']),
]
CONS = {
 '虹刃': dict(key='slashblade/dlc3_edge/rainbow_edge', desc='SA 的首个命中追加一段贯虹斩，伤害随蓄力提高。'),
 '贯虹鞘': dict(key='slashblade/dlc3_core/rainbow_sheath', desc='加强贯虹。'),
 '忆念': dict(key='slashblade/dlc3_core/memory', desc='SA 后不久的下一轮幻影剑首个命中造成魔法伤害，伤害随那次 SA 的蓄力提高。'),
 '天顶纹样': dict(key='armor/dlc3_trim/zenith', desc='天顶纹样的纹饰。2 件时特殊行动冷却缩短，4 件时加强贯虹。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/rainbow_pierce', name='贯虹打磨', desc='贯虹的增伤提高。'),
 dict(key='slashblade/dlc3_hone/recharge', name='回蓄打磨', desc='稳蓄的增伤提高。'),
]
HONE_LEVELS = {1: ('砷铅铁矿石', 1), 2: ('末地钢', 1), 3: ('凯金锭', 1), 4: ('强韧神经腺', 1), 5: ('大卢恩弯弧', 1)}
EN = {
 'slashblade/dlc3_edge/rainbow_edge': ('Rainbow Edge', 'The first hit of a Slash Art adds a Rainbow Slash; damage rises with charge.'),
 'slashblade/dlc3_core/rainbow_sheath': ('Rainbow Sheath', 'Strengthens Rainbow Pierce.'),
 'slashblade/dlc3_core/memory': ('Remembrance', 'The first hit of the next phantom sword volley shortly after a Slash Art deals magic damage, rising with that Slash Art\'s charge.'),
 'armor/dlc3_trim/zenith': ('Zenith Trim', 'Zenith trim. Two pieces shorten special action cooldowns; four pieces strengthen Rainbow Pierce.'),
 'slashblade/dlc3_hone/rainbow_pierce': ('Rainbow Pierce Honing', 'Raises the Rainbow Pierce bonus.'),
 'slashblade/dlc3_hone/recharge': ('Recharge Honing', 'Raises the Steady Charge bonus.'),
}

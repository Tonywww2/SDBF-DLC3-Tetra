import os
from tpl import *
R={}
R['凝霜']=per_proc(10,fq(80,0.2),1.05)
R['霜势4']=per_hit_attr(4); R['霜势3']=per_hit_attr(3); R['霜势2']=per_hit_attr(2); R['证印']=only(per_hit_attr(6),'234')
R['碎冰']=per_proc(10,0.25,1.15); R['寒核']=per_proc(8,0.25,1.15); R['纹样']=only(per_proc(4,0.25,1.15),'34')
R['碎冰合']={'1':per_proc(18,0.25,1.15)['1'],'2':per_proc(18,0.25,1.15)['2'],'3':per_proc(22,0.25,1.15)['3'],'4':per_proc(22,0.25,1.15)['4']}
R['冰棱']=per_proc(10,0.2,1.10)
R['凝滞']=only(buff(10,1.0,0.35),'234')
R['嚣张']=only(buff(4,1.30,0.15),'234')
R['法术石']=only(per_proc(3,fq(100,0.3),1.0),'1234')
R['碎冰级']=per_proc(2,0.25,1.15)
R['内衬']=scale(defense(6.25),3); R['法术石防']=scale(defense(2),3); R['证印防']=only(scale(defense(20),3),'234')
d=Doc(); w=d.w
w('# DLC3 冰霜体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。普攻和幻影剑给目标叠寒意，叠满成冻态；A 系 EX 收尾以碎冰兑现，或者在鞘芯装冰棱，用下一轮幻影剑引爆。主包已有的冰系 Tetra 材料按材料词条表直接带冰霜词条，DLC 只补少量单品材料和施工改造。'); w()
w('**与修订前的主要变化**'); w()
for t in ['碎冰的入口从 A3 改为 A 系 EX 收尾（`combo_a4_ex`、`combo_a5ex`）。一轮幻影剑既能叠寒意，也能在鞘芯装冰棱时兑现冻态。',
 '全部伤害改为按配装位份额计算，同名效果按份额相加；数值分 1–4 档，对应 1.x–4.x。',
 '原寒意 I–III、碎冰 I–III 和固定冰伤词条合并：刀条给**凝霜**，刀柄、刀鞘、刀镡和缠带给**霜势**（主包属性 `attributeslib:cold_damage`），刃形给**碎冰**。',
 '原融化（冰火）、超导（冰雷）两种反应取消。派生伤害不能互相触发，反应会绕开预算；冰与火、雷同时装备时各自结算。',
 '原包的冰系物品多数来自主包没有安装的模组，改为归并到主包的海神织网、水星石、霜钢、铼碎片、铼霜雪鬃等，或者换成主包里的单品。',
 '嚣张保留为首领向的招架词条，改成增益窗口。']: w('- '+t)
w()
w('## 1. 循环'); w()
for t in ['1. **寒意。** 装有任一冰霜词条的部件时，普攻有效直击给目标叠 1 层寒意（同一目标每 10 刻至多 1 层），一轮幻影剑的首个命中叠 2 层。上限 5 层，5 秒内没有新层就清空。寒意只计数，不造成伤害。',
 '2. **凝霜。** 刀条材料带凝霜时，一轮幻影剑的首个命中追加一次冰伤。',
 '3. **冻态。** 叠满 5 层转为冻态，持续 3 秒。普通怪定身 8 刻（同一目标 6 秒内一次），首领只记冻态，不受控制。',
 '4. **兑现。** 刃形装碎冰时，A 系 EX 收尾的首个有效直击消耗冻态，造成冰伤。镶嵌的寒核、霜冻纹样 4 件的加成并入这次兑现。',
 '5. **鞘芯（二选一）。** 冰棱：一轮幻影剑的首个命中若打在冻态目标上，消耗冻态引爆，并按范围规则波及 3 格内最多 2 个敌人。凝滞（霜钢重芯，2.x 起）：冻态延长到 4 秒，期间目标受到本玩家的全部伤害提高，碎冰兑现后冻态保留到期。']: w(t)
w()
w('所有冰霜派生伤害的结算方式为**元素**：DLC 冰霜伤害类型，无视护甲，与主包 Apothic 冰霜伤害同一规则。派生伤害不发攻击事件，不触发主包冰霜伤害属性和命中类 SE，也不叠寒意。'); w()
w('## 2. 效果与数值'); w()
w('数值按平衡模型第 5 节计算。「× B」为单次伤害相对本体刀具攻击面板的倍数，超出单次上限的部分转为 3 秒全伤害加成（第 5 节）。霜势为每次普攻附带的冰霜伤害点数（主包属性），按各阶段组的平均玩家攻击换算。'); w()
effects(d,[
('凝霜','刀条材料','10','E15 一轮幻影剑首个命中，4 秒','元素','1.05',v(R['凝霜'])),
('霜势（每件）','刀柄、刀鞘材料；缠带','各 4','E01 每击','`cold_damage` 点数','0.85',v(R['霜势4'],'attr')),
('霜势（每件）','刀镡材料','3','E01 每击','`cold_damage` 点数','0.85',v(R['霜势3'],'attr')),
('碎冰','刃形','10','E04 A 系 EX 收尾，消耗冻态，4 秒','元素','1.15',v(R['碎冰'])),
('寒核','镶嵌','8','并入碎冰','元素','1.15',v(R['寒核'])),
('霜冻纹样 4 件','纹饰与套装','4','并入碎冰','元素','1.15',v(R['纹样'])),
('碎冰合计','—','18／22','1.x–2.x 为碎冰＋寒核，3.x 起加纹样','—','—',v(R['碎冰合'])),
('冰棱','鞘芯','10','E15 一轮幻影剑首个命中冻态目标','元素，范围','1.10',v(R['冰棱'])),
('凝滞（霜钢重芯）','鞘芯（二选一）','10','冻态期间','减益窗口：目标受到的全伤害 +x%','1.00',v(R['凝滞'],'pct')),
('嚣张','缠带（铼霜雪鬃）','4','E18 招架破防，5 秒','增益窗口：全伤害 +x%；返还 3% 行动力上限','1.30',v(R['嚣张'],'pct')),
('冰系法术石','护甲镶嵌（一枚生效）','3','E17 受击，5 秒','元素，对攻击者；叠 1 层寒意','1.00',v(R['法术石'])),
('冰霜证印','证印（头盔）','6','E01 每击','`cold_damage` 点数','0.85',v(R['证印'],'attr')),
])
w()
w('凝滞按冻态覆盖 35% 的输出时间计算，嚣张按每秒 0.03 次招架破防计算，都是首测参考，实测后修正。'); w()
w('**打磨**（每把刀一条 DLC 打磨线，两条冰系线选一；I 级 1.x、II 级 2.x、III 级 3.x、IV–V 级 4.x 开放，每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['冰伤 I–V','霜势 +（每级，冰霜伤害点数）',v(R['霜势2'],'attr')],
 ['碎冰 I–V','碎冰伤害 +（每级）',v(R['碎冰级'])]],['---','---','---:','---:','---:','---:'])
w()
w('**防御**（只对冰霜伤害生效的减免按 3 倍折算，见平衡模型第 6 节）：'); w()
d.table(['效果','配装位','份额','效果','1 档','2 档','3 档','4 档'],[
 ['耐寒内衬','甲片强化（每件）','防御 6.25','受到的冰霜伤害 −',v(R['内衬'],'pct')],
 ['冰系法术石','护甲镶嵌（一枚生效）','防御 2','受到的冰霜伤害 −',v(R['法术石防'],'pct')],
 ['冰霜证印','证印（头盔）','防御 20','受到的冰霜伤害 −',v(R['证印防'],'pct')]],
 ['---','---','---:','---','---:','---:','---:','---:'])
w()
w('冰霜证印用极光方块和水星石施工，2.1 起可用，完整规则见[荣耀之证头盔](DLC3-荣耀之证头盔设计.md)。'); w()
w('## 3. 材料词条表'); w()
w('部件的冰霜词条按材料查表。主包材料不改属性和配方，只在装了 DLC 后多出词条，档位按主包材料阶段。DLC 材料是单个物品，新定义为 Tetra 材料。'); w()
M=[
('冰 `minecraft:ice`','DLC 刀条材料（暮色森林冰原）','1.2','gem','凝霜 1 档（易碎）','—','—',1,1),
('蓝冰 `minecraft:blue_ice`','DLC 刀条、刀镡材料（9 浮冰合成）','1.2','gem','凝霜 1 档','霜势 1 档（镡）','—',1,1),
('极光方块 `twilightforest:aurora_block`','DLC 镶嵌材料（极光宫殿）','1.2','dlc3_socket','—','—','寒核 1 档',1,1),
('戴斯','主包 `desh`','1.2.4','metal','—','霜势 1 档','—',1,0),
('海神织网','主包 `neptune`','1.2.7','metal','凝霜 1 档','霜势 1 档','—',1,0),
('极地毛皮','主包 `arctic_fur`','1.2.7','fibre','—','霜势 1 档（鞘、镡）','霜势 1 档（缠带）',1,0),
('雪怪首领毛皮','主包 `alpha_yeti_fur`','1.2.8','skin','—','霜势 1 档（鞘、镡）','寒核 1 档',1,0),
('幻之泡','主包特殊材料 `fantasy_bubble`','1.3.2','metal','凝霜 1 档','霜势 1 档','—',1,0),
('紫金','主包 `ostrum`','1.4.0','metal','—','霜势 1 档','—',1,0),
('水星石','主包 `mercury_stone`','2.1.1','stone','凝霜 2 档','—','寒核 2 档',2,0),
('霜钢','主包 `frost_steel`（`forge:ingots/froststeel`）','2.2.1','metal','凝霜 2 档','霜势 2 档','—',2,0),
('紫颂果结晶','主包 `crystalized_chorus`','2.2.1','gem','凝霜 2 档','霜势 2 档（镡）','寒核 2 档',2,0),
('霜钢粒 `undergarden:froststeel_nugget`','DLC 镶嵌材料','2.2','dlc3_socket','—','—','寒核 2 档',2,1),
('铼碎片','主包 `rendium`','2.2.2','bone','凝霜 2 档','霜势 2 档（柄、镡）','寒核 2 档',2,0),
('铼霜雪鬃','主包异格 `alter_yeti_fur`','2.2','skin','—','霜势 2 档（鞘、镡）','嚣张 2 档（缠带）',2,0),
('紫颂逻辑线圈','主包 `chorus_logic_composite_coil`','2.3.1','metal','凝霜 2 档','霜势 2 档','—',2,0),
('风暴精华','主包 `essence_of_the_storm`','3.1.3','fibre','—','霜势 3 档（鞘、镡）','霜势 3 档（缠带）',3,0),
('平静精华 `the_bumblezone:essence_calming`','DLC 镶嵌材料','3.2','dlc3_socket','—','—','寒核 3 档',3,1),
('蜂王浆','主包 `royal_jelly`','3.2.2','gem','凝霜 3 档','霜势 3 档（镡）','寒核 3 档',3,0),
('锚之碎片','主包 `anchor_shard`','3.3.3','metal','凝霜 3 档','霜势 3 档','—',3,0),
('冻土 `ad_astra:permafrost`','DLC 刀条材料（霜原星）','4.1','stone','凝霜 4 档（易碎）','—','—',4,1),
('冰晶甲壳 `titan_moon:cryo_carapace`','DLC 镶嵌材料','4.1','dlc3_socket','—','—','寒核 4 档',4,1),
('星浆晶体','主包 `star_slurry_crystal`','4.1.2','gem','凝霜 4 档','霜势 4 档（镡）','寒核 4 档',4,0),
('冰晶合金锭','主包 `cryo_alloy_ingot`','4.1.3','metal','凝霜 4 档','霜势 4 档','—',4,0),
('虹移之熵','主包 `rainbowshift_entropy`（刀条、缠带见火焰）','4.1.3','fabric','—','霜势 4 档（鞘、镡）','—',4,0),
('不融冰','主包 `unmelting_ice`','4.1.4','gem','凝霜 4 档','霜势 4 档（镡）','寒核 4 档',4,0),
]
d.table(['材料','来源','阶段','类别','刀条','刀柄、刀鞘、刀镡','镶嵌、缠带'],[list(m[:7]) for m in M])
w()
w('风暴精华在冰霜体系给霜势（与其自带的冰霜伤害一致），雷霆、风之力不再从它取词条。DLC 材料的硬度、密度按主包材料规则取该子档的攻击参考，冰霜伤害等常规属性按主包同档取值。表中的材料都可升格：DLC 材料按目标阶段重算硬度、密度，主包与 Tetra 自带材料只提高词条档（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
w('改造用多格原理图直接消耗原料。同一改造按施工所用材料分 I–IV 档，档位即强度档；重新施工可以换到更高档。'); w()
C=[
('碎冰','刃形','蓝冰 ×2 ＋ 冰霜炸弹','水星石 ×2 ＋ 铼碎片','蜂王浆 ＋ 风暴精华','不融冰 ＋ 冰晶甲壳',[1,2,3,4]),
('冰棱','鞘芯','冰 ×4 ＋ 雪怪首领毛皮','紫颂果结晶 ×2 ＋ 霜钢粒 ×4','锚之碎片 ＋ 平静精华','星浆晶体 ＋ 冻土 ×4',[1,2,3,4]),
('凝滞（霜钢重芯）','鞘芯','—','霜钢锭 ×4 ＋ 铼碎片','锚之碎片 ×2 ＋ 霜钢锭 ×2','冰晶合金锭 ×2 ＋ 霜钢锭 ×2',[2,3,4]),
('霜冻纹样','纹饰与套装','—','—','霜钢锭 ×2 ＋ 平静精华','同 III ＋ 冰晶合金锭着色',[3,4]),
('冰系法术石','护甲镶嵌','冰霜炸弹 ＋ 极光方块','水星石 ＋ 冰霜炸弹','平静精华 ＋ 蓝冰','冰晶甲壳 ＋ 蓝冰',[1,2,3,4]),
('耐寒内衬','甲片强化','极地毛皮 ＋ 白色羊毛','铼霜雪鬃','风暴精华 ＋ 白色羊毛','冰晶甲壳 ＋ 托林纤维',[1,2,3,4]),
]
d.table(['改造','配装位','I（1.x）','II（2.x）','III（3.x）','IV（4.x）'],[list(c[:6]) for c in C]+[['打磨（两条线共用用料）','打磨','I：海神织网','II：铼碎片','III：风暴精华','IV：冰晶合金锭；V：不融冰']])
w()
w('## 5. 规则与上限'); w()
for t in ['**寒意与冻态。** 每个目标按玩家分别记录，多人各叠各的。同一冻态只兑现一次，碎冰和冰棱谁先命中谁消耗。冻态的定身对同一目标 6 秒一次，免疫控制的敌人只记冻态。',
 '**凝滞。** 与冰棱同在鞘芯，二选一。凝滞的增伤只对装备者自己的伤害生效。',
 '**嚣张。** 招架使首领进入破防时触发，同一次破防只触发一次；行动力返还每 10 秒一次。',
 '**单次上限。** 单次冰伤超过上限（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）时，超出部分转为 3 秒全伤害加成。',
 '**首领。** 首领保留本体护盾、锁血和免控。冰棱的范围部分对首领无额外效果。',
 '**与火焰、雷霆。** 超载不消耗冻态，唤雷也不消耗；同时装备时各自结算（见[火焰体系](DLC3-火焰体系设计.md)、[雷霆体系](DLC3-雷霆体系设计.md)）。']: w('- '+t)
w()
w('## 6. 原材料定义的去向'); w()
w('原包 17 项冰系材料定义按下表落地。「归并」表示落到主包已有材料或同效果条目，不再单独定义。阶段按实际取得来源，与[阶段分布明细](DLC3-阶段分布明细.md)的初分不同时以本表为准。'); w()
X=[(16,'kubejs:frost_eehemothhorn（雪人角）','1.2','归并碎冰 I（冰霜炸弹）；原物品主包没有'),
(69,'gem/blue_ice','1.2','DLC 刀条、刀镡材料：蓝冰'),(76,'gem/ice','1.2','DLC 刀条材料：冰'),
(96,'gem/bitter_cold_firm_ice','2.2','碎冰 II（水星石 ×2 ＋ 铼碎片）'),(127,'heavy_core/froststeel_block','2.2','凝滞（霜钢重芯）II'),
(205,'metal/frostite_ingot','1.2.7','归并主包海神织网'),(247,'metal/undergarden_froststeel','2.2.1','归并主包霜钢（主包已用标签定义）'),
(271,'metal/cryonic_alloy','2.3.1','归并主包紫颂逻辑线圈'),(391,'rong_yao_zhi_zheng/primal_ice_shard','2.1','头盔冰霜证印，见荣耀之证头盔'),
(464,'skin/frost_yeti_hair','2.2','归并主包铼霜雪鬃（缠带：嚣张）'),(465,'skin/giant_monster_hair','1.2.8','归并主包雪怪首领毛皮'),
(481,'smithing_template_materials/froststeel_ingot','3.x','霜冻纹样'),(513,'socket/frozen_rune','1.2','DLC 镶嵌材料：极光方块'),
(540,'socket/socket_undergarden_froststeel','2.2','DLC 镶嵌材料：霜钢粒'),(607,'socket/cryonic_energy','2.1.1','归并主包水星石（镶嵌：寒核）'),
(617,'spellstone/forgotten_ice','1.2','冰系法术石 I–IV'),(652,'stone/permafrost','4.1','DLC 刀条材料：冻土')]
d.table(['编号','原定义','新阶段','落点'],[[str(a),f'`{b}`',c,e] for a,b,c,e in X],['---:','---','---','---'])
w()
cnt=count_options([(m[7],m[8] if m[3]!='—' else 0) for m in M],[c[6] for c in C],[1,1])
w(f"冰霜体系的配装选项（材料词条表的材料、材料的升格、施工改造的各档、打磨线）：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。原冰伤打磨、丝柯克武装（蛇印）和止水融冰并入碎冰与凝滞，不再单列。"); w()
w('## 7. 验收'); w()
for t in ['2.x、3.x、4.x 各配一套冰霜成套配装（凝霜刀条、霜势柄鞘镡、寒核、碎冰、冰棱或凝滞、对应打磨），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '分别测均衡怪、重甲怪和首领：冰伤无视护甲，重甲怪上的提升应高于均衡怪。',
 '测寒意的叠层节奏：普攻每 10 刻一层、幻影剑两层，记录从开打到首次冻态的平均时间，与 3–4 秒的参考值对照。',
 '测多人：各自的寒意、冻态互不消耗；定身对同一目标 6 秒一次。',
 '测嚣张只在招架破防时触发，日常清怪不触发。']: w('- '+t)
p=os.path.join(DOCS,'DLC3-冰霜体系设计.md'); print(d.save(p), cnt)
for k in ['凝霜','碎冰','碎冰合','冰棱','凝滞','嚣张','法术石']: print(k, v(R[k],'pct' if k in('凝滞','嚣张') else 'B'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 寒意：普攻每 10 刻至多 1 层、一轮幻影剑首中 2 层，上限 5 层、5 秒；叠满转为冻态 3 秒（凝滞 +1 秒），
# 普通怪定身 8 刻（同一目标 6 秒一次）。装有任一冰霜词条的部件（凝霜、霜势、寒核、嚣张）即生效。
CHILL = {'id': 'frost_chill', 'stacks': 1, 'max': 5, 'duration': 5,
         'on_full': {'convert': 'frost_frozen', 'duration': 3, 'root_ticks': 8, 'root_interval': 6}}
FROST_TRAITS = ['rime', 'frost_edge', 'frost_core', 'arrogance']
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
EFFECTS = [
 dict(id='frost_chill_hit', name='寒意（普攻）', source=('trait', FROST_TRAITS), share=0, entry='E01', first_hit_only=False,
      kind='mark', params={'apply_mark': dict(CHILL, interval=10)}, values=ONE),
 dict(id='frost_chill_volley', name='寒意（幻影剑）', source=('trait', FROST_TRAITS), share=0, entry='E15',
      kind='mark', params={'apply_mark': dict(CHILL, stacks=2)}, values=ONE),
 dict(id='frost_rime', name='凝霜', source=('trait', 'rime'), slots=['blade_material'], share=10, entry='E15', cooldown=4,
      kind='derived_damage', params={'damage_type': 'cold'}, values=R['凝霜']),
 dict(id='frost_edge', name='霜势', source=('trait', 'frost_edge'), slots=['handle_material', 'scabbard_material', 'tsuba_material', 'wrap'],
      share=4, kind='attribute', params={'attribute': 'attributeslib:cold_damage', 'operation': 'addition'}, values=R['霜势4']),
 dict(id='frost_shatter', name='碎冰', source=('improvement', 'slashblade/dlc3_edge/shatter'), share=10, entry='E04', cooldown=4,
      kind='derived_damage', params={'damage_type': 'cold', 'consume_mark': 'frost_frozen', 'mark_max': 1}, values=R['碎冰']),
 dict(id='frost_core', name='寒核', source=('trait', 'frost_core'), slots=['socket'], share=8, kind='derived_damage',
      merge_into='frost_shatter', values=R['寒核']),
 dict(id='frost_trim_4', name='霜冻纹样 4 件', source=('set', 'frost', 4), share=4, kind='derived_damage',
      merge_into='frost_shatter', values=R['纹样']),
 dict(id='frost_spike', name='冰棱', source=('improvement', 'slashblade/dlc3_core/ice_spike'), share=10, entry='E15',
      kind='derived_damage', conditions=[{'type': 'target_mark', 'id': 'frost_frozen'}],
      params={'damage_type': 'cold', 'consume_mark': 'frost_frozen', 'mark_max': 1, 'aoe_radius': 3, 'aoe_max': 2},
      values=R['冰棱']),
 dict(id='frost_stasis', name='凝滞', source=('improvement', 'slashblade/dlc3_core/stasis'), share=10, kind='conditional_bonus',
      conditions=[{'type': 'target_mark', 'id': 'frost_frozen'}], values=R['凝滞']),
 dict(id='frost_stasis_duration', name='凝滞：冻态延长', source=('improvement', 'slashblade/dlc3_core/stasis'), share=0,
      kind='modifier', params={'target': 'frost_frozen', 'param': 'duration', 'add': 1}, values=only(ONE, '234')),
 dict(id='frost_stasis_keep', name='凝滞：冻态保留', source=('improvement', 'slashblade/dlc3_core/stasis'), share=0,
      kind='modifier', params={'target': 'frost_frozen', 'param': 'keep_on_consume', 'add': 1}, values=only(ONE, '234')),
 dict(id='frost_arrogance', name='嚣张', source=('trait', 'arrogance'), slots=['wrap'], share=4, entry='E18', cooldown=0,
      kind='buff_window', params={'duration': 5, 'gain_action_power': {'percent_max': 0.03, 'interval': 10}}, values=R['嚣张']),
 dict(id='frost_spellstone', name='冰系法术石', source=('improvement', 'armor/dlc3_armor_socket/frost_spellstone'), share=3,
      entry='E17', cooldown=5, kind='derived_damage',
      params={'damage_type': 'cold', 'single_per_body': True, 'apply_mark': dict(CHILL, interval=10)}, values=R['法术石']),
 dict(id='frost_spellstone_guard', name='冰系法术石：防御', source=('improvement', 'armor/dlc3_armor_socket/frost_spellstone'),
      share=2, defensive=True, kind='defense', params={'categories': ['cold'], 'single_per_body': True}, values=R['法术石防']),
 dict(id='frost_lining', name='耐寒内衬', source=('improvement', 'armor/dlc3_plate/cold_lining'), share=6.25, defensive=True,
      kind='defense', params={'categories': ['cold']}, values=R['内衬']),
 dict(id='frost_hone_cold', name='冰霜打磨', source=('improvement', 'slashblade/dlc3_hone/frost_amp'), share=2, kind='attribute',
      params={'attribute': 'attributeslib:cold_damage', 'operation': 'addition', 'per_level': True}, values=R['霜势2']),
 dict(id='frost_hone_shatter', name='碎冰打磨', source=('improvement', 'slashblade/dlc3_hone/shatter'), share=2,
      kind='derived_damage', merge_into='frost_shatter', params={'per_level': True}, values=R['碎冰级']),
]
# 施工表 C 的每一行：改造 key 与说明（只写机制）
CONS = {
 '碎冰': dict(key='slashblade/dlc3_edge/shatter', desc='A 系 EX 收尾消耗目标的冻态，造成冰霜伤害。'),
 '冰棱': dict(key='slashblade/dlc3_core/ice_spike', desc='一轮幻影剑的首个命中打在冻态目标上时引爆，波及周围敌人。'),
 '凝滞（霜钢重芯）': dict(key='slashblade/dlc3_core/stasis', name='凝滞', desc='冻态延长；冻态期间目标受到持刀者的伤害提高，碎冰兑现后冻态保留到期。'),
 '霜冻纹样': dict(key='armor/dlc3_trim/frost', desc='霜冻纹样的纹饰。4 件时加强碎冰。'),
 '冰系法术石': dict(key='armor/dlc3_armor_socket/frost_spellstone', desc='受到伤害时对攻击者造成冰霜伤害并叠加寒意；受到的冰霜伤害降低。护甲镶嵌的输出效果全身仅一枚生效。'),
 '耐寒内衬': dict(key='armor/dlc3_plate/cold_lining', desc='受到的冰霜伤害降低。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/frost_amp', name='冰霜打磨', desc='霜势的冰霜伤害提高。'),
 dict(key='slashblade/dlc3_hone/shatter', name='碎冰打磨', desc='碎冰的伤害提高。'),
]
HONE_LEVELS = {1: ('海神织网', 1), 2: ('铼碎片', 1), 3: ('风暴精华', 1), 4: ('冰晶合金锭', 1), 5: ('不融冰', 1)}
EN = {
 'slashblade/dlc3_edge/shatter': ('Shatter', 'A-combo EX finishers consume the target\'s Frozen state to deal frost damage.'),
 'slashblade/dlc3_core/ice_spike': ('Ice Spike', 'The first hit of a phantom sword volley detonates Frozen targets, hitting nearby enemies.'),
 'slashblade/dlc3_core/stasis': ('Stasis', 'Frozen lasts longer; frozen targets take more damage from the wielder, and Frozen remains after Shatter.'),
 'armor/dlc3_trim/frost': ('Frost Trim', 'Frost trim. Four pieces strengthen Shatter.'),
 'armor/dlc3_armor_socket/frost_spellstone': ('Frost Spellstone', 'Deals frost damage to attackers and adds Chill when hit; reduces frost damage taken. Only one armor socket offense effect takes effect at a time.'),
 'armor/dlc3_plate/cold_lining': ('Coldproof Lining', 'Reduces frost damage taken.'),
 'slashblade/dlc3_hone/frost_amp': ('Frost Honing', 'Raises the frost damage of Frost Edge.'),
 'slashblade/dlc3_hone/shatter': ('Shatter Honing', 'Raises Shatter damage.'),
}
# 冰霜证印（P5）：头盔证印位，独占输出 6 份、防御 20 份；规则见荣耀之证头盔（gen_seal）
EFFECTS += [
 dict(id='frost_seal', name='冰霜证印', source=('improvement', 'armor/dlc3_seal/frost'), share=6, kind='attribute',
      params={'attribute': 'attributeslib:cold_damage', 'operation': 'addition'}, values=R['证印']),
 dict(id='frost_seal_guard', name='冰霜证印：防御', source=('improvement', 'armor/dlc3_seal/frost'), share=20, defensive=True,
      kind='defense', params={'categories': ['cold']}, values=R['证印防']),
]
_FS = [[('极光方块', 1)], [('水星石', 1)]]
CONSTRUCTIONS = [dict(key='armor/dlc3_seal/frost', name='冰霜证印', slot='seal', desc='冰霜伤害提高；受到的冰霜伤害降低。',
                      tiers={2: _FS, 3: _FS + [[('泪宝石', 1)]], 4: _FS + [[('陨铁锭', 1)]]})]
EN['armor/dlc3_seal/frost'] = ('Frost Seal', 'Raises frost damage; reduces frost damage taken.')

import os
from tpl import *
R={}
ap=lambda s: {g:x/0.3 for g,x in frac(s,0.85).items()}
R['轻锋10']=ap(10); R['轻锋4']=ap(4); R['轻锋3']=ap(3); R['轻锋级']=ap(2); R['护绒']=defense(2)
d=Doc(); w=d.w
w('# DLC3 木柄刀鞘与织带体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。木材、杆材与织物给**轻锋**：主包属性刀剑行动力恢复（`slashblade_sendims:ap_gain_percentage`），让 SA 更勤；另有牵步、进身、轻身等功能类词条。木柄体系是最便宜的填位选项，适合在任何体系里补刀柄、刀鞘、缠带。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['原包的木材、杆材、织物多数只是「耐久 ±x%、完整度 ±1」的侧向替换，归并为 Tetra 与主包材料属性，不另设词条。',
 '有特效的收拢为轻锋（行动力恢复）与护绒（刀鞘减伤），其余改为功能类：牵步（幻影剑首个目标减速）、进身（触及）、轻身（闪避后短时移速）、冲刺省力（特殊行动冷却）。',
 '汲养、横扫半径、幻影剑落空返还行动力分别转给通用镶嵌、金属体系的功能类或并入轻锋。',
 '原包的木材多来自 Pasterdream、Jerotes Village、Alex\'s Caves、Nether Expansion 等主包没有安装的模组。'])
w()
w('## 1. 词条'); w()
for t in ['- **轻锋（刀条、刀柄、刀鞘、缠带）。** 刀剑行动力恢复 +x%，常驻。按平衡模型「每 1% 行动力折合约 0.3% 输出」换算。',
 '- **护绒（刀鞘的防御份额）。** 受到的敌对直接伤害 −x%，常驻。',
 '- **功能类（不占份额，计入平衡模型第 6 节的全身上限）。** 牵步：一轮幻影剑的首个目标移速 −10%，2 秒；进身：触及 +0.05；轻身：闪避成功后 1 秒内移速 +5%；冲刺省力：特殊行动冷却 −2%。']: w(t)
w()
w('## 2. 效果与数值'); w()
effects(d,[
('轻锋','刀条材料（木）','10','E20 常驻','`ap_gain_percentage` +x%','0.85',v(R['轻锋10'],'pct')),
('轻锋（每件）','刀柄、刀鞘材料；缠带','各 4','E20 常驻','同上','0.85',v(R['轻锋4'],'pct')),
('轻锋','刀镡材料','3','E20 常驻','同上','0.85',v(R['轻锋3'],'pct')),
])
w()
w('**打磨**（轻锋 I–V，每级 2 份）：每级行动力恢复 +'+v(R['轻锋级'],'pct').replace(' | ','／')+'。用料 I 橡木木板、II 烟梗木板、III 苍白木板、IV 托林纤维、V 托林纤维 ×2（2026-12-03 实装时拟定）。'); w()
w('**防御**：护绒（刀鞘材料，防御 2 份）受到的敌对直接伤害 −'+v(R['护绒'],'pct').replace(' | ','／')+'。'); w()
w('## 3. 材料词条表'); w()
M=[
('木棍','Tetra `rod/stick`','1.1','rod','—','轻锋 1 档（柄）','—',1,0),
('橡木、白桦、云杉、丛林、金合欢、深色橡木、樱花木板','Tetra `wood/*`','1.1','wood','轻锋 1 档','轻锋 1 档（柄、鞘）；护绒 1 档（鞘）','—',1,0),
('线','Tetra `fibre/string`','1.1','fibre','—','轻锋 1 档（鞘）','轻锋 1 档（缠带）',1,0),
('诡异木板','Tetra `wood/warped`','1.3','wood','轻锋 1 档','轻锋 1 档（柄、鞘）；牵步（功能）','—',1,0),
('烟梗木板 `undergarden:smogstem_planks`','DLC 刀柄、刀鞘材料（地下花园）','2.2','wood','—','轻锋 2 档（柄、鞘）；护绒 2 档（鞘）','—',2,1),
('龙筋','Tetra `fibre/dragon_sinew`','2.3','fibre','—','轻锋 2 档（鞘）','轻锋 2 档（缠带）',2,0),
('古蜡砖','主包 `full_blocks`（远古蜂蜡）','3.2.1','wood','轻锋 3 档','轻锋 3 档；护绒 3 档（鞘）','—',3,0),
('苍白木板 `quark:ancient_planks`','DLC 刀柄、刀鞘材料（主世界 3.3）','3.3','wood','—','轻锋 3 档（柄、鞘）；进身（功能）','—',3,1),
('托林纤维','主包 `tholin_fibre`','4.1.1','fibre','—','轻锋 4 档（鞘、镡）；护绒 4 档（鞘）','轻锋 4 档（缠带）',4,0),
]
mats_table(d,M)
w()
w('原版木材在空岛上就有，按 1.1 给 1 档；龙筋按末地（2.3）。表中的材料都可升格（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 规则与上限'); w()
bullets(d,['**轻锋。** 与主包材料自带的行动力恢复相加；行动力上限不变。',
 '**功能类。** 牵步、进身、轻身、冲刺省力按平衡模型第 6 节的全身上限截断（触及 +0.3、短时移速 +15%、特殊行动冷却 −15%），同一上限的来源合计超出时按比例压回。牵步的减速用 DLC 状态效果「移速降低」（每级移速 −1%），对首领无效。'])
w()
w('## 5. 原材料定义的去向'); w()
w('原包 37 项木柄、刀鞘与织带材料定义按下表落地。'); w()
X=[(43,'fabric/dark_tatters','3.2.1','归并轻锋（原幻影剑落空返还行动力）'),(44,'fabric/shadow_silk','1.3','归并诡异木板（牵步）'),
(45,'fabric/spectral_cloth','—','取消：被盯上时加速不另设'),(46,'tetra:dragon_sinew','2.3','归并 Tetra 龙筋（缠带：轻锋）'),
(49,'minecraft:vine','1.2','转给物理体系：Tetra 藤蔓（缠带：锐势）'),(50,'fibre/warped_muscle','1.3','归并诡异木板'),
(51,'fibre/life_fiber','—','取消：汲养见通用镶嵌'),(62,'fibre/filalux_wings','—','取消：空中后加速并入轻身'),
(64,'fibre/high_strength_string','2.3','归并龙筋'),(294,'tetra:forged_beam','—','归并 Tetra 锻造梁（侧向替换，不加词条）'),
(295,'rod/reedrod','1.1','归并冲刺省力（功能类，木棍）'),(296,'minecraft:stick','1.1','归并 Tetra 木棍（刀柄：轻锋）'),
(375,'rod/long_stick_half','1.1','归并 Tetra 木棍'),(376,'rod/obsidianite_stick','—','转给金属体系：护持'),
(378,'rod/blackstick','—','改为功能类：横扫半径（见金属体系）'),(383,'rod/propelplant_cane','1.3','归并冲刺省力（功能类）'),
(385,'rod/botanize_rod','3.2.1','归并冲刺省力（功能类）'),(388,'rod/ender_rod','—','取消：闪避后减伤见轻重护甲'),
(745,'wood/oak（隐藏）','—','原包隐藏定义'),(746,'minecraft:acacia_planks','1.1','归并 Tetra 金合欢木'),
(747,'quark:ancient_planks','3.3','DLC 刀柄、刀鞘材料：苍白木板'),(749,'minecraft:birch_planks','1.1','归并 Tetra 白桦木'),
(751,'minecraft:cherry_planks','1.1','归并 Tetra 樱花木'),(752,'minecraft:dark_oak_planks','1.1','归并 Tetra 深色橡木'),
(754,'minecraft:jungle_planks','1.1','归并 Tetra 丛林木'),(756,'minecraft:spruce_planks','1.1','归并 Tetra 云杉木'),
(757,'undergarden:smogstem_planks','2.2','DLC 刀柄、刀鞘材料：烟梗木板'),(760,'wood/claret_planks','3.3','归并苍白木板（进身）'),
(763,'wood/shadowwood','1.3','归并诡异木板（牵步）'),(767,'minecraft:warped_planks','1.3','归并 Tetra 诡异木板（牵步）'),
(769,'wood/bitter_cold_planks','3.3','归并苍白木板（进身）'),(770,'wood/black_yellow_planks','—','改为功能类：横扫半径'),
(771,'wood/chorus_nest_planks','1.3','归并诡异木板（牵步）'),(776,'wood/pewen_planks','1.1','归并 Tetra 云杉木（侧向替换）'),
(778,'wood/rambler_leather_planks','1.1','归并轻身（功能类）'),(779,'wood/wonderland_planks','1.3','归并诡异木板（牵步）'),
(780,'wood/anemony_stalk','—','转给渊海体系的功能类（游速）')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[],[1])
w(f"木柄体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 6. 验收'); w()
bullets(d,['用轻锋填满刀柄、刀鞘、缠带测一轮，记录 SA 频率的提升，按「1% 行动力 ≈ 0.3% 输出」核对。',
 '测功能类的全身上限截断。'])
p=os.path.join(DOCS,'DLC3-木柄刀鞘与织带体系设计.md'); print(d.save(p), cnt)
print('轻锋10',v(R['轻锋10'],'pct'),'轻锋4',v(R['轻锋4'],'pct'),'护绒',v(R['护绒'],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 轻锋加 SenDims 的刀剑行动力恢复（百分比属性，基础 1）；功能类按全身上限分组（cap_group），同组合计超出时按比例压回。
# 牵步的减速用 DLC 状态效果「移速降低」（每级 −1%，首领不吃）。轻身、冲刺省力目前没有材料承载，不导出。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
EFFECTS = [
 dict(id='wood_light_edge', name='轻锋', source=('trait', 'light_edge'), share=10, kind='attribute',
      params={'attribute': 'slashblade_sendims:ap_gain_percentage', 'operation': 'addition'}, values=R['轻锋10']),
 dict(id='wood_padding', name='护绒', source=('trait', 'padding'), slots=['scabbard_material'], share=2, defensive=True,
      kind='defense', params={'categories': ['hostile']}, values=R['护绒']),
 dict(id='wood_tether_step', name='牵步', source=('trait', 'tether_step'), share=0, entry='E15', kind='mark',
      params={'slow': {'percent': 10, 'seconds': 2}}, values=ONE),
 dict(id='wood_close_in', name='进身', source=('trait', 'close_in'), share=0, kind='attribute',
      params={'attribute': 'forge:entity_reach', 'operation': 'addition', 'cap_group': 'reach', 'group_cap': 0.3},
      values={g: 0.05 for g in ONE}),
 dict(id='wood_hone_light', name='轻锋打磨', source=('improvement', 'slashblade/dlc3_hone/light_edge'), share=2,
      kind='attribute', params={'attribute': 'slashblade_sendims:ap_gain_percentage', 'operation': 'addition',
                                'per_level': True}, values=R['轻锋级']),
]
HONES = [dict(key='slashblade/dlc3_hone/light_edge', name='轻锋打磨', desc='刀剑行动力恢复提高。')]
HONE_LEVELS = {1: ('橡木木板', 1), 2: ('烟梗木板', 1), 3: ('苍白木板', 1), 4: ('托林纤维', 1), 5: ('托林纤维', 2)}
ITEMS = {'橡木木板': 'minecraft:oak_planks'}
EN = {'slashblade/dlc3_hone/light_edge': ('Light Edge Honing', 'Raises sword action point recovery.')}

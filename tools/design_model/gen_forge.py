import os
from tpl import *
R={}
R['精锻']=frac(10,0.90); R['调质']=ashred(10,0.90,1.0); R['外层板']={g:3*x for g,x in defense(6.25).items()}
d=Doc(); w=d.w
w('# DLC3 模块化锻锤与装甲板体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。锻锤是工作台设备，只决定施工门槛，不直接给战斗数值。本文档定义锻锤能做的三种改造：刃形**精锻**（拔刀剑伤害系数）、刃形**调质**（护甲撕裂），以及甲片强化**外层板**（魔法抗性）。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['锻锤沿用 Tetra 原有的锤头、燃烧室、润滑剂发射器、平面稳定器等模块与锤等级，DLC 不再给锻锤加强化座、维护余量和故障规则。',
 '原「元素精锻」（火锻、雷锻、风锻、冰锻等）与各元素体系的刃形重复，取消；精锻统一为主包属性拔刀剑伤害系数 `slashblade:slashblade_damage`。',
 '原精密传承、原初气息等工序取消；调质改为主包属性护甲撕裂 `attributeslib:armor_shred`。',
 '原包的装甲板来自 Create、Rainbow Compound、Pasterdream、Alex\'s Caves 等主包没有安装的模组，外层板改用 Thermal 的金属板和主包合金施工。'])
w()
w('## 1. 锻锤'); w()
bullets(d,['DLC 改造按施工档要求 Tetra 锤等级：档越高要求越高，具体等级在实装时对齐主包已有 Tetra 改造的要求。',
 '锻锤本身不占配装位，不给数值，也不与刀具绑定。'])
w()
w('## 2. 效果与数值'); w()
effects(d,[
('精锻','刃形','10','E20 常驻','`slashblade:slashblade_damage` +x%（全伤害）','0.90',v(R['精锻'],'pct')),
('调质','刃形（二选一）','10','E20 常驻','`attributeslib:armor_shred` +x%','0.90',v(R['调质'],'pct')),
])
w()
w('精锻、调质的 k 含「多工序材料」+0.05。调质按均衡怪护甲折算，对重甲怪收益更高，对无甲目标没有收益。'); w()
w('**防御**：'); w()
d.table(['效果','配装位','份额','效果','1 档','2 档','3 档','4 档'],[
 ['外层板','甲片强化（每件）','防御 6.25','`slashblade_sendims:magic_resistance` +x%（只减魔法伤害，按三倍换算）',v(R['外层板'],'pct')]],['---','---','---:','---','---:','---:','---:','---:'])
w()
w('## 3. 施工改造'); w()
C=[
('精锻','刃形','铁块 ＋ 钢锭 ×2 ＋ 煤炭块','远古金属锭 ＋ 熔核炽铁','压缩铁锭 ×2 ＋ 星空循环组件','泰坦二型复合锭 ＋ 陨铁锭',[1,2,3,4]),
('调质','刃形','铁锭 ×2 ＋ 燧石 ＋ 水桶','扼塞锭 ＋ 霜钢粒','硅岩铁合金 ＋ 压缩铁锭','泰坦二型复合锭 ＋ 冰晶合金锭',[1,2,3,4]),
('外层板','甲片强化','钢板 ＋ 青铜板 ＋ 铁锭','殷钢板 ×2 ＋ 震动合金','铅板 ＋ 压缩铁锭 ×2','泰坦二型复合锭 ＋ 钢板',[1,2,3,4]),
]
cons_table(d,C,None)
w()
w('钢板、青铜板、殷钢板、铅板是 Thermal 的金属板，主包里要到月球（1.2）才能获得，所以外层板 I 从 1.2 开始。'); w()
w('## 4. 规则与上限'); w()
bullets(d,['**精锻**与主包材料自带的拔刀剑伤害系数相加，对 SA、幻影剑和 DLC 派生伤害都生效（派生伤害按 B 计算，B 已含系数时不重复）。',
 '**调质**与主包材料的护甲撕裂相加，总撕裂按主包的上限截断。',
 '**外层板**与主包材料的魔法抗性相加。'])
w()
w('## 5. 原材料定义的去向'); w()
w('原包 11 项装甲板定义按下表落地。'); w()
X=[(433,'born_in_chaos_v1:armor_plate_from_dark_metal','—','归并外层板 I'),(434,'create:copper_sheet','—','归并外层板 I'),
(435,'create:golden_sheet','—','归并外层板 I'),(436,'create:iron_sheet','—','归并外层板 I'),(437,'create:brass_sheet','—','归并外层板 II'),
(438,'rainbowcompound:lapis_sheet','—','归并外层板 II（原魔法减伤）'),(440,'rainbowcompound:shadow_steel_sheet','—','转给轻重护甲：轻甲衬'),
(441,'rainbowcompound:refined_radiance_sheet','—','归并外层板 III'),(442,'create:sturdy_sheet','—','归并外层板 III'),
(443,'pasterdream:protect_deck','—','转给荣耀之证头盔：恶鳞证印（投射物减伤）'),(444,'alexscaves:polymer_plate','—','取消：中毒时长缩短见工坊部件的祛魔衬')]
disp_table(d,X)
w()
cnt=count_options([],[c[6] for c in C],[])
w(f"本文档的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 6. 验收'); w()
bullets(d,['精锻、调质各做一把刀，与同档其他刃形对照，输出提升应接近同份额的其他体系（调质对重甲怪更高、对无甲目标为零）。',
 '四件外层板在魔法伤害为主的首领战中核对承伤。'])
p=os.path.join(DOCS,'DLC3-模块化锻锤与装甲板体系设计.md'); print(d.save(p), cnt)
for k in R: print(k, v(R[k],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 精锻加拔刀剑伤害系数（基础 1，加法）；调质加神话属性的护甲撕裂（比例）；外层板加 SenDims 魔法抗性（点数即百分比）。
EFFECTS = [
 dict(id='forge_refined', name='精锻', source=('improvement', 'slashblade/dlc3_edge/refined_forging'), share=10,
      kind='attribute', params={'attribute': 'slashblade:slashblade_damage', 'operation': 'addition'}, values=R['精锻']),
 dict(id='forge_tempered', name='调质', source=('improvement', 'slashblade/dlc3_edge/tempering'), share=10, kind='attribute',
      params={'attribute': 'attributeslib:armor_shred', 'operation': 'addition'}, values=R['调质']),
 dict(id='forge_outer_plate', name='外层板', source=('improvement', 'armor/dlc3_plate/outer_plate'), share=6.25, defensive=True,
      kind='attribute', params={'attribute': 'slashblade_sendims:magic_resistance', 'operation': 'addition'},
      values={g: x * 100 for g, x in R['外层板'].items()}),
]
CONS = {
 '精锻': dict(key='slashblade/dlc3_edge/refined_forging', desc='拔刀剑伤害系数提高。'),
 '调质': dict(key='slashblade/dlc3_edge/tempering', desc='护甲撕裂提高。'),
 '外层板': dict(key='armor/dlc3_plate/outer_plate', desc='魔法抗性提高。'),
}
EN = {
 'slashblade/dlc3_edge/refined_forging': ('Refined Forging', 'Raises SlashBlade damage.'),
 'slashblade/dlc3_edge/tempering': ('Tempering', 'Raises armor shred.'),
 'armor/dlc3_plate/outer_plate': ('Outer Plate', 'Raises magic resistance.'),
}

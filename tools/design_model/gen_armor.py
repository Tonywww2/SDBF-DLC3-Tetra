import os
from tpl import *
R={}
F=0.3
R['反震']=per_proc(10,F,1.0,'phys'); R['反震4']=per_proc(4,F,1.0,'elem'); R['反震3']=per_proc(3,F,1.0,'elem')
R['反震级']=per_proc(2,F,1.0,'elem')
TOT=10+4+4+3+3+4+10
R['反震合计']=per_proc(TOT,F,1.0,'phys')
R['坚壁2']=defense(2); R['坚壁4']=defense(4); R['重甲']=defense(6.25); R['轻甲']={g:x/0.3 for g,x in defense(6.25).items()}
R['结晶']=defense(2); R['骸骨2']=defense(6)
d=Doc(); w=d.w
w('# DLC3 轻重护甲与反击体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。本体系是护甲侧的通用防御，加一条受击回攻的输出线**反震**：受到敌对伤害后对攻击者打一段物理伤害。甲片强化给重甲片或轻甲衬，护甲镶嵌给生命结晶或反震镶件，纹饰给骸骨纹样。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['原包十几种护甲镶件、鳞片、内衬各有一条小效果（缩壳、折壳、振翅、骸骨、冒险者、猎怪、耐劳等），改为四种施工改造：重甲片、轻甲衬（甲片强化）、生命结晶、反震镶件（护甲镶嵌）。',
 '固定点数（生命 +2／+3、护甲 +0.5、韧性 +0.5）一律改为百分比；「同一次敌伤取本章最高减伤、上限 12%」的规定取消，改为按防御份额相加。',
 '反震从「返还实际生命损失的一部分」改为按平衡模型计算的独立物理段，刀条、刀柄、刀鞘、刀镡、护甲镶嵌、纹样和打磨的份额相加。',
 '原包的鳞片、木材和镶件多来自 Born in Chaos、Pasterdream、Jerotes Village、Legendary Monsters、Alex\'s Caves 等主包没有安装的模组，归并到主包材料与 Tetra 的潜影壳。'])
w()
w('## 1. 词条'); w()
for t in ['1. **反震（刀条、刀柄、刀鞘、刀镡、护甲镶嵌）。** 受到敌对直接伤害后，对攻击者造成一段独立物理伤害，3 秒一次。攻击者不在 6 格内时不触发。',
 '2. **坚壁（刀鞘、刀镡、镶嵌的防御份额）。** 受到的敌对直接伤害降低，常驻。',
 '3. **重甲片（甲片强化）。** 受到的敌对直接伤害降低，常驻；每件地面移速 −1%（功能类代价）。',
 '4. **轻甲衬（甲片强化）。** 闪避成功后 3 秒内受到的伤害降低，同时地面移速 +5%（功能类）。闪避成功由 SenDims 的 `SprintDodgeSuccessEvent` 发出（入口 E16，见[触发入口分配表](DLC3-触发入口分配表.md)）。',
 '5. **生命结晶（护甲镶嵌）。** 最大生命 +x%。',
 '6. **骸骨纹样（纹饰与套装）。** 2 件：受到的敌对直接伤害降低；4 件：反震 +4 份。']: w(t)
w()
w('## 2. 效果与数值'); w()
w('反震按入口 E17（受到敌对伤害，参考 0.3 次/秒）计算，k = 1.00。'); w()
effects(d,[
('反震','刀条材料','10','E17 受击，3 秒','独立物理段，对攻击者','1.00',v(R['反震'],'Bp')),
('反震（每件）','刀柄、刀鞘材料','各 4','并入反震','—','1.00',v(R['反震4'],'Bnc')),
('反震','刀镡材料','3','并入反震','—','1.00',v(R['反震3'],'Bnc')),
('反震镶件','护甲镶嵌（一枚生效）','3','并入反震；IV 档另打 4 格内 2 个敌人各 30%','—','1.00',v(R['反震3'],'Bnc')),
('骸骨纹样 4 件','纹饰与套装','4','并入反震','—','1.00',v(R['反震4'],'Bnc')),
(f'反震合计','—',str(TOT),'刀条＋柄鞘镡＋镶件＋纹样＋打磨 V','独立物理段','—',v(R['反震合计'],'Bp')),
])
w()
w('**打磨**（反震 I–V，每级 2 份）：每级反震 +'+v(R['反震级'],'Bnc').replace(' | ','／')+'。'); w()
w('**防御**：'); w()
d.table(['效果','配装位','份额','效果','1 档','2 档','3 档','4 档'],[
 ['坚壁','刀鞘、刀镡材料（每件）','防御 2','受到的敌对直接伤害 −',v(R['坚壁2'],'pct')],
 ['坚壁','镶嵌','防御 4','同上',v(R['坚壁4'],'pct')],
 ['重甲片','甲片强化（每件）','防御 6.25','受到的敌对直接伤害 −（常驻）',v(R['重甲'],'pct')],
 ['轻甲衬','甲片强化（每件）','防御 6.25','闪避后 3 秒内受到的伤害 −（按生效 30% 折算）',v(R['轻甲'],'pct')],
 ['生命结晶','护甲镶嵌（每件）','防御 2','最大生命 +',v(R['结晶'],'pct')],
 ['骸骨纹样 2 件','纹饰与套装','防御 6','受到的敌对直接伤害 −',v(R['骸骨2'],'pct')]],['---','---','---:','---','---:','---:','---:','---:'])
w()
w('四件甲片强化全用重甲片时，4.x 常驻减伤约 '+f"{4*R['重甲']['4']:.1%}"+'，与平衡模型第 6 节「25 份约等于常驻减伤 7%」一致。'); w()
w('## 3. 材料词条表'); w()
M=[
('黑曜石','Tetra `stone/obsidian`','1.1','stone','反震 1 档','—','—',1,0),
('岩石裂骸','主包 `basalz_rod`','1.3.0','stone','反震 1 档（易碎）','—','坚壁 1 档',1,0),
('鳞甲','Tetra `scale/turtle_scute`（深境一层）','1.1','scale','—','反震 1 档；坚壁 1 档（鞘）','—',1,0),
('垂悬耳灯果','主包 `hanging_earlight_fruit`','1.3.1','fibre','—','反震 1 档；坚壁 1 档（鞘、镡）','—',1,0),
('虚空核心','主包 `void_core`（镡、镶嵌见召唤）','2.2.4','gem','反震 2 档','—','—',2,0),
('潜影壳','Tetra `scale/shulker_shell`','2.3','scale','—','反震 2 档；坚壁 2 档（鞘）','—',2,0),
('龙鳞 `quark:dragon_scale`','DLC 刀鞘材料（末地）','2.3','scale','—','反震 2 档；坚壁 2 档（鞘）','—',2,1),
('压实耀魂滤饼','主包 `compressed_proudsoul_cake`','3.3.4','scale','—','反震 3 档；坚壁 3 档（鞘、镡）','—',3,0),
('合一碎片','主包 `unity_shard`（镶嵌见通用刀镡）','3.3.5','gem','反震 3 档','坚壁 3 档（镡）','—',3,0),
('氮质体膜片','主包 `azotosome_sheet`','4.1.2','fabric','—','反震 4 档；坚壁 4 档（鞘、镡）','—',4,0),
]
mats_table(d,M)
w()
w('表中的材料都可升格（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('重甲片','甲片强化','铁块 ＋ 下界合金锭','远古金属锭 ×2 ＋ 铁块','奇点合金 ＋ 压缩铁锭','泰坦二型复合锭 ×2',[1,2,3,4]),
('轻甲衬','甲片强化','皮革 ×2 ＋ 幻翼膜','黯铁 ＋ 皮革','塑料片 ＋ 红石蜜蜂网','托林纤维 ＋ 强韧神经腺',[1,2,3,4]),
('生命结晶','护甲镶嵌','紫晶石 ＋ 金苹果','幽光紫水晶 ＋ 金苹果','合一碎片 ＋ 金苹果','神门残片 ＋ 附魔金苹果',[1,2,3,4]),
('反震镶件','护甲镶嵌','黑曜石 ＋ 仙人掌 ＋ 铁锭','虚空核心 ＋ 滴水石块','压实耀魂滤饼 ＋ 泪宝石','氮质体膜片 ＋ 陨铁锭（超新星）',[1,2,3,4]),
('骸骨纹样','纹饰与套装','肋骨纹饰模板 ＋ I 档着色（1.3）','同 I，II 档着色','同 I，III 档着色','同 I，IV 档着色',[1,2,3,4]),
]
cons_table(d,C,['打磨（反震）','打磨','I：黑曜石','II：潜影壳','III：压实耀魂滤饼','IV：氮质体膜片；V：陨铁锭'])
w()
w('骸骨纹样的档由着色决定（见[护甲纹饰与升格](DLC3-护甲纹饰与升格体系设计.md)第 2 节），1.3 起可做，换高档着色即升档。'); w()
w('## 5. 规则与上限'); w()
bullets(d,['**反震。** 只对造成这次伤害的攻击者生效；投射物伤害按射手结算，射手超出 6 格时不触发。派生伤害不再触发反震，两名反震玩家互不连锁。',
 '**单次上限。** 反震按扣护甲后的伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B），超出部分转为 3 秒全伤害窗口。',
 '**减伤。** 坚壁、重甲片、轻甲衬、骸骨纹样与其他体系的减伤按份额相加，乘算到主包护甲之后；不再设「本章最高 12%」。',
 '**重甲片的移速代价**计入平衡模型第 6 节的全身移速（可为负）；轻甲衬的 +5% 属短时窗口。',
 '**首领。** 首领的硬免、护盾、相位和锁血照常，反震对首领照常结算。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 34 项定义按下表落地。'); w()
X=[(1,'armor_socket/dark_atrium_armor','—','归并生命结晶（低血护层取消）'),(2,'armor_socket/bone_heart_armor','1.3','归并骸骨纹样'),
(3,'armor_socket/phantom_powder_armor','1.x','归并轻甲衬'),(5,'armor_socket/life_crystal_armor','1.2','生命结晶 I（改用紫晶石施工）'),
(7,'armor_socket/heart_crystal_armor','2.2','生命结晶 II（改用幽光紫水晶施工）'),(10,'armor_socket_special/adventure_charm_armor','—','取消：冲刺后增伤与物理体系的猛刺重复'),
(13,'armor_socket_special/monster_charm_armor','—','取消：只对不死生物，覆盖面太窄'),(14,'armor_socket_special/bloodstone_armor','2.2','转给荣耀之证头盔：恶鳞证印（投射物减伤）'),
(15,'armor_socket_special/bismuth_armor','4.x','归并反震镶件 IV（超新星：副目标各 30%）'),(117,'heavy_core/black_steel_block','—','转给金属体系：重护（施工料）'),
(187,'metal/black_steel_ingot','4.1','转给磁场体系：黑钢锭（放电）'),(254,'metal/stridite','1.3','归并垂悬耳灯果（刀鞘：反震）'),
(407,'scale/spiny_shell','1.3','归并垂悬耳灯果（刀鞘：反震）'),(408,'minecraft:scute','1.1','Tetra 鳞甲（刀鞘：反震）'),
(409,'scale/black_beetle_carapace','1.x','归并轻甲衬'),(410,'scale/snailshell','1.x','归并重甲片（原缩壳）'),
(413,'quark:dragon_scale','2.3','DLC 刀鞘材料：龙鳞'),(415,'scale/large_shulker_shell','2.3','归并 Tetra 潜影壳（原折壳 II）'),
(417,'scale/scaly_bear_scale','2.x','归并重甲片'),(418,'minecraft:shulker_shell','2.3','Tetra 潜影壳（刀鞘：反震；原折壳 I）'),
(452,'shi_wu/pasta_with_witherite','—','取消：进食窗口与活体体系的血清重复'),(466,'skin/rambler_leather','1.x','归并轻甲衬'),
(467,'skin/rambler_skin','1.x','归并轻甲衬'),(468,'skin/scaly_bear_hair','2.2','转给冰霜体系：耐寒内衬'),
(483,'smithing_template_materials/netherite','1.3','通用着色 I 档，见护甲纹饰与升格'),(490,'smithing_template_materials/serpon_alloy_ingot','—','取消：原料不在主包，着色改用主包材料'),
(547,'socket/earth_heart','1.3','归并岩石裂骸（镶嵌：坚壁；原屏障）'),(622,'misc/chiseled_ancient_dripstone_shard','1.1','归并黑曜石（刀条：反震）'),
(623,'stone/ancient_spike','2.2','归并反震镶件 II（滴水石块施工）'),(714,'trim_smithing_template/rift_armor_trim_smithing_template','—','归并哨兵纹样，见护甲纹饰与升格'),
(723,'trim_smithing_template/rib_armor_trim_smithing_template','1.3','骸骨纹样（模板）'),(764,'wood/thornwood_planks','1.3','归并垂悬耳灯果（反震）'),
(772,'wood/lucernia_planks','3.x','归并压实耀魂滤饼（反震）'),(777,'wood/poise_planks','4.x','归并氮质体膜片（反震）')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1])
w(f"轻重护甲体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['四件重甲片与四件轻甲衬各测一轮，按「玩家每秒承受 5% 最大生命」的参考承伤，核对有效生命提升与第 2 节一致。',
 '反震成套配装（刀条、柄鞘镡、镶件、骸骨纹样、打磨）在被围攻时测输出，确认 4.x 触到单次上限后转为窗口。',
 '测反震对投射物射手的距离判定，以及两名反震玩家互相攻击时不连锁。'])
p=os.path.join(DOCS,'DLC3-轻重护甲与反击体系设计.md'); print(d.save(p), cnt)
for k in R: print(k, v(R[k],'pct' if k in ('坚壁2','坚壁4','重甲','轻甲','结晶','骸骨2') else 'Bp'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 反震：受到敌对直接伤害后打攻击者（6 格内），派生伤害不再触发反震；骸骨、监守纹样 4 件与反震镶件并入。
# 反震镶件 IV 档另打 4 格内 2 个敌人各 30%（只在 IV 档并入范围参数）。骸骨纹样 2 件即通用防御，不另导出。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
REC = 'armor_recoil'
EFFECTS = [
 dict(id=REC, name='反震', source=('trait', 'recoil'), slots=['blade_material'], share=10, entry='E17', cooldown=3,
      kind='derived_damage', conditions=[{'type': 'target_within', 'radius': 6}], params={'damage_type': 'physical'},
      values=R['反震']),
 dict(id='armor_recoil_part', name='反震（柄、鞘）', source=('trait', 'recoil'), slots=['handle_material', 'scabbard_material'],
      share=4, kind='derived_damage', merge_into=REC, values=R['反震4']),
 dict(id='armor_recoil_tsuba', name='反震（镡）', source=('trait', 'recoil'), slots=['tsuba_material'], share=3,
      kind='derived_damage', merge_into=REC, values=R['反震3']),
 dict(id='armor_recoil_stud', name='反震镶件', source=('improvement', 'armor/dlc3_armor_socket/recoil_stud'), share=3,
      kind='derived_damage', merge_into=REC, params={'single_per_body': True}, values=R['反震3']),
 dict(id='armor_recoil_stud_iv', name='反震镶件 IV：波及', source=('improvement', 'armor/dlc3_armor_socket/recoil_stud'),
      share=0, kind='derived_damage', merge_into=REC,
      params={'single_per_body': True, 'merge_params': {'aoe_radius': 4, 'aoe_max': 2, 'aoe_ratio': 0.3}}, values={'4': 0}),
 dict(id='armor_rib_4', name='骸骨纹样 4 件', source=('set', 'rib', 4), share=4, kind='derived_damage', merge_into=REC,
      values=R['反震4']),
 dict(id='armor_hone_recoil', name='反震打磨', source=('improvement', 'slashblade/dlc3_hone/recoil'), share=2,
      kind='derived_damage', merge_into=REC, params={'per_level': True}, values=R['反震级']),
 dict(id='armor_bulwark', name='坚壁', source=('trait', 'bulwark'), slots=['scabbard_material', 'tsuba_material'], share=2,
      defensive=True, kind='defense', params={'categories': ['hostile']}, values=R['坚壁2']),
 dict(id='armor_bulwark_socket', name='坚壁（镶嵌）', source=('trait', 'bulwark'), slots=['socket'], share=4, defensive=True,
      kind='defense', params={'categories': ['hostile']}, values=R['坚壁4']),
 dict(id='armor_heavy_plate', name='重甲片', source=('improvement', 'armor/dlc3_plate/heavy_plate'), share=6.25, defensive=True,
      kind='defense', params={'categories': ['hostile']}, values=R['重甲']),
 dict(id='armor_heavy_plate_speed', name='重甲片：移速代价', source=('improvement', 'armor/dlc3_plate/heavy_plate'), share=0,
      kind='attribute', params={'attribute': 'minecraft:generic.movement_speed', 'operation': 'multiply_base'},
      values={g: -0.01 for g in ONE}),
 dict(id='armor_light_lining', name='轻甲衬', source=('improvement', 'armor/dlc3_plate/light_lining'), share=6.25,
      defensive=True, kind='defense', conditions=[{'type': 'recent_dodge', 'seconds': 3}], params={'categories': ['all']},
      values=R['轻甲']),
 dict(id='armor_light_lining_speed', name='轻甲衬：移速', source=('improvement', 'armor/dlc3_plate/light_lining'),
      share=0, entry='E16', kind='attribute_window',
      params={'attribute': 'minecraft:generic.movement_speed', 'operation': 'multiply_base', 'duration': 3,
              'cap_group': 'move_speed', 'group_cap': 0.15}, values={g: 0.05 for g in ONE}),
 dict(id='armor_life_crystal', name='生命结晶', source=('improvement', 'armor/dlc3_armor_socket/life_crystal'), share=2,
      defensive=True, kind='attribute', params={'attribute': 'minecraft:generic.max_health', 'operation': 'multiply_base'},
      values=R['结晶']),
]
CONS = {
 '重甲片': dict(key='armor/dlc3_plate/heavy_plate', desc='受到的敌对伤害降低；地面移动速度略微降低。'),
 '轻甲衬': dict(key='armor/dlc3_plate/light_lining', desc='闪避成功后短时间内受到的伤害降低，移动速度提高。'),
 '生命结晶': dict(key='armor/dlc3_armor_socket/life_crystal', desc='最大生命值提高。'),
 '反震镶件': dict(key='armor/dlc3_armor_socket/recoil_stud', desc='加强反震；IV 档时反震另波及附近两个敌人。护甲镶嵌的输出效果全身仅一枚生效。'),
 '骸骨纹样': dict(key='armor/dlc3_trim/rib', desc='骸骨纹样的纹饰。4 件时加强反震。'),
}
HONES = [dict(key='slashblade/dlc3_hone/recoil', name='反震打磨', desc='反震的伤害提高。')]
HONE_LEVELS = {1: ('黑曜石', 1), 2: ('潜影壳', 1), 3: ('压实耀魂滤饼', 1), 4: ('氮质体膜片', 1), 5: ('陨铁锭', 1)}
ITEMS = {'肋骨纹饰模板': 'minecraft:rib_armor_trim_smithing_template'}
EN = {
 'armor/dlc3_plate/heavy_plate': ('Heavy Plate', 'Reduces hostile damage taken; slightly lowers ground speed.'),
 'armor/dlc3_plate/light_lining': ('Light Lining', 'Briefly reduces damage taken and raises speed after a successful dodge.'),
 'armor/dlc3_armor_socket/life_crystal': ('Life Crystal', 'Raises max health.'),
 'armor/dlc3_armor_socket/recoil_stud': ('Recoil Stud', 'Strengthens Recoil; at tier IV Recoil also hits two nearby enemies. Only one armor socket offense effect takes effect at a time.'),
 'armor/dlc3_trim/rib': ('Rib Trim', 'Rib trim. Four pieces strengthen Recoil.'),
 'slashblade/dlc3_hone/recoil': ('Recoil Honing', 'Raises Recoil damage.'),
}

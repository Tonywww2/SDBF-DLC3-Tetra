import os
from tpl import *
R={}
R['回响']=per_proc(5,0.2,1.15,'phys'); R['末影']={g:x/0.3 for g,x in frac(5,0.85).items()}
R['祛魔']={g:3*x for g,x in defense(4).items()}; R['护心镜']={g:1.5*x for g,x in defense(6.25).items()}
R['嗜血']=per_proc(3,0.2,1.20,'phys',tiers='234'); R['堕落']=frac(3,0.95,tiers='234'); R['白垩']=per_proc(3,0.5,1.15,'merge',0.69,tiers='234')
d=Doc(); w=d.w
w('# DLC3 工坊部件与护心行装体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。本体系提供三类杂项部件：刀鞘的**衬件**（鞘符位，与战术卷轴、书页、诅咒纸符四选一），胸甲的**护心镜**（甲片强化），以及三种以代价换输出的**胸针**（护甲镶嵌，一枚生效）。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['衬件收拢为四种：回响、末影、祛魔三种占份额，翼衬是功能类。功能衬件不给份额。轮廓衬、勘探衬 2026-12-03 移除。',
 '原护心镜的镜心、缓冲边、铁木镜心合并为一种护心镜；嗜血荆棘、堕落者之印、白垩花胸针从护心镜移到护甲镶嵌，改称胸针，代价计入 k。',
 '散热片、石灰岩、辐射刻印、伸缩护手、重型剑刃、坚韧兽皮、末影团蜕皮分别转给机械、石骨、瘟疫（原辐射）、木柄、金属、轻重护甲体系。',
 '原包的部件多来自 Create、Alex\'s Caves、Unusual End 等主包没有安装的模组，改用主包材料施工。'])
w()
w('## 1. 部件'); w()
for t in ['1. **回响衬（鞘符）。** A 系 EX 收尾的首个有效直击消耗 2 点经验，追加一段独立物理伤害，5 秒一次。经验不足 2 点时不触发。',
 '2. **末影衬（鞘符）。** 刀剑行动力恢复 `slashblade_sendims:ap_gain_percentage` +x%，常驻。',
 '3. **祛魔衬（鞘符的防御份额）。** 受到的持续伤害（中毒、凋零、燃烧、辐射）降低；另可按主动技能键清除自身一个有害状态（等级最高的），20 秒冷却（2026-12-03 作者定：不区分来源，统一清除）。',
 '4. **功能衬件（鞘符，不占份额）。** 翼衬：摔落伤害 −30%。',
 '5. **护心镜（胸甲的甲片强化）。** 受到的近战伤害降低。只能装在胸甲上。',
 '6. **胸针（护甲镶嵌，一枚生效）。** 嗜血：A 系 EX 收尾消耗当前生命 3%，追加独立物理段；堕落：最大生命 −5%，近战直击伤害提高；白垩：受到的治疗 −10%，A 系起手后 2 秒内的 A 系收尾伤害提高。']: w(t)
w()
w('## 2. 效果与数值'); w()
effects(d,[
('回响衬','鞘符','5','E04 A 系 EX 收尾，耗 2 点经验，5 秒','独立物理段','1.15',v(R['回响'],'Bp')),
('末影衬','鞘符','5','E20 常驻','`ap_gain_percentage` +x%','0.85',v(R['末影'],'pct')),
('嗜血胸针','护甲镶嵌（一枚生效）','3','E04 A 系 EX 收尾，耗 3% 当前生命，5 秒','独立物理段','1.20',v(R['嗜血'],'Bp')),
('堕落胸针','护甲镶嵌（一枚生效）','3','E20 常驻，最大生命 −5%','近战直击 +x%','0.95',v(R['堕落'],'pct')),
('白垩胸针','护甲镶嵌（一枚生效）','3','E02 A 系起手挂标，2 秒内 E03 A 系收尾兑现；受到的治疗 −10%','并入命中','1.15',v(R['白垩'],'pct')),
])
w()
w('回响衬的 k 含代价 +0.05；嗜血含自伤 +0.10；堕落含代价 +0.10；白垩含两步配合 +0.10 与代价 +0.05。末影衬按「每 1% 行动力折合约 0.3% 输出」换算。'); w()
w('**防御**：'); w()
d.table(['效果','配装位','份额','效果','1 档','2 档','3 档','4 档'],[
 ['祛魔衬','鞘符','防御 4','受到的持续伤害 −（只算持续伤害，按三倍换算）',v(R['祛魔'],'pct')],
 ['护心镜','甲片强化（胸甲）','防御 6.25','受到的近战伤害 −（近战约占承伤三分之二，按 1.5 倍换算）',v(R['护心镜'],'pct')]],['---','---','---:','---','---:','---:','---:','---:'])
w()
w('## 3. 施工改造'); w()
C=[
('回响衬','鞘符','紫水晶块 ＋ 感应砖 ＋ 皮革','幽光紫水晶 ＋ 感应砖','回响碎片 ×2 ＋ 古代灵魂','回响碎片 ＋ 神门残片',[1,2,3,4]),
('末影衬','鞘符','末影珍珠 ×2 ＋ 皮革','末地钢 ＋ 末影珍珠','高级控制水晶 ＋ 末影珍珠','强韧神经腺 ＋ 末影珍珠',[1,2,3,4]),
('祛魔衬','鞘符','书 ＋ 感应砖 ＋ 发酵蛛眼','腐化晶莲 ＋ 书','合一碎片 ＋ 书','托林纤维 ＋ 书',[1,2,3,4]),
('翼衬','鞘符','幻翼膜 ×2 ＋ 羽毛 ＋ 皮革','—','—','—',[1]),
('护心镜','甲片强化（胸甲）','铜锭 ×4 ＋ 铁锭 ＋ 玻璃','远古金属锭 ＋ 铁块 ＋ 玻璃','遗弃青铜锭 ＋ 玻璃','泰坦二型复合锭 ＋ 玻璃',[1,2,3,4]),
('嗜血胸针','护甲镶嵌','—','腐化晶莲 ＋ 幽光紫水晶 ＋ 金苹果','同 II ＋ 泪宝石','同 II ＋ 毒性腺体',[2,3,4]),
('堕落胸针','护甲镶嵌','—','扼塞锭 ＋ 远古金属锭 ＋ 黑曜石','同 II ＋ 泪宝石','同 II ＋ 陨铁锭',[2,3,4]),
('白垩胸针','护甲镶嵌','—','幽光紫水晶 ＋ 方解石 ＋ 铁木锭','同 II ＋ 合一碎片','同 II ＋ 托林纤维',[2,3,4]),
]
cons_table(d,C,None)
w()
w('回响碎片在主包里 3.2 起可得（黄蜂领域考古与结构，见材料获取与阶段分布第 3 节）；I、II 档改用紫水晶施工。'); w()
w('## 4. 规则与上限'); w()
bullets(d,['**鞘符位。** 一把刀只有一项鞘符：衬件、战术卷轴、书页、诅咒纸符四选一。',
 '**胸针。** 与其他体系的护甲镶嵌输出项（反震镶件、王魂、反刃、幸运护符、法术石等）共用「一枚生效」，取头盔、胸甲、护腿、靴子顺序的第一枚。',
 '**嗜血的自伤**不会把生命扣到 1 点以下，生命不足时不触发；**堕落的生命代价**只在装备时生效，换下后不扣当前生命。',
 '**单次上限。** 回响衬、嗜血胸针按扣护甲后的伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）。'])
w()
w('## 5. 原材料定义的去向'); w()
w('原包 15 项定义按下表落地。'); w()
X=[(110,'minecraft:glass','—','取消：轮廓衬 2026-12-03 移除'),(172,'create:extendo_grip','—','转给木柄体系：进身（功能类）'),
(280,'tetra:chthonic_extractor','—','取消：勘探衬 2026-12-03 移除'),(281,'minecraft:echo_shard','3.2','回响衬 III、IV 施工料'),
(282,'minecraft:ender_pearl','1.1','末影衬'),(283,'kubejs:qu_mo_shu','1.2','祛魔衬（原物品不在主包，改用书施工）'),
(284,'create:sturdy_sheet','—','转给模块化锻锤：外层板'),(285,'tetra:vent_plate','—','转给机械体系（机械驱动施工料）'),
(286,'kubejs:zhong_xing_jian_ren','—','转给金属体系：横扫半径（功能类）'),(287,'kubejs:zhou_yi','1.1','翼衬'),
(288,'misc/limestone','1.1','转给石骨体系：归并 Tetra 石材（碎岩）'),(291,'alexscaves:nuclear_bomb','—','取消：原转给辐射体系，主包没有 Alex\'s Caves'),
(293,'alexscavesenriched:black_hole_bomb','—','取消：原转给辐射体系，主包没有 Alex\'s Caves'),(414,'unusualend:enderblob_moult','—','转给木柄体系：进身（功能类）'),
(469,'alexscaves:tough_hide','—','转给轻重护甲：轻甲衬')]
disp_table(d,X)
w()
cnt=count_options([],[c[6] for c in C],[])
w(f"工坊部件体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 6. 验收'); w()
bullets(d,['回响衬在经验不足时不触发，扣经验与伤害同步。',
 '三种胸针与其他体系的一枚生效护甲镶嵌同时装备，确认只取第一枚。',
 '护心镜与祛魔衬按参考承伤核对有效生命。'])
p=os.path.join(DOCS,'DLC3-工坊部件与护心行装体系设计.md'); print(d.save(p), cnt)
for k in R: print(k, v(R[k],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 回响衬扣 2 点经验；祛魔衬的主动清除用主动技能键（清除等级最高的有害状态，不区分来源，2026-12-03 作者定）；
# 护心镜只能装在胸甲；胸针与其他护甲镶嵌输出项共用「一枚生效」；白垩胸针受到的治疗 −10%。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
CHALK = {'id': 'shop_chalk', 'max': 1, 'duration': 2, 'clear': ['death', 'dimension']}
EFFECTS = [
 dict(id='shop_echo', name='回响衬', source=('improvement', 'slashblade/dlc3_charm/echo_lining'), share=5, entry='E04', cooldown=5,
      kind='derived_damage', params={'damage_type': 'physical', 'xp_cost': 2}, values=R['回响']),
 dict(id='shop_ender', name='末影衬', source=('improvement', 'slashblade/dlc3_charm/ender_lining'), share=5, kind='attribute',
      params={'attribute': 'slashblade_sendims:ap_gain_percentage', 'operation': 'addition'}, values=R['末影']),
 dict(id='shop_exorcise', name='祛魔衬', source=('improvement', 'slashblade/dlc3_charm/exorcise_lining'), share=4,
      defensive=True, kind='defense', params={'categories': ['dot']}, values=R['祛魔']),
 dict(id='shop_exorcise_active', name='祛魔衬：清除', source=('improvement', 'slashblade/dlc3_charm/exorcise_lining'), share=0,
      cooldown=20, active=True, kind='active', params={'action': 'cleanse'}, values=ONE),
 dict(id='shop_wing', name='翼衬', source=('improvement', 'slashblade/dlc3_charm/wing_lining'), share=0, kind='defense',
      params={'categories': ['fall']}, values={g: 0.3 for g in ONE}),
 dict(id='shop_heart_mirror', name='护心镜', source=('improvement', 'armor/dlc3_plate/heart_mirror'), share=6.25,
      defensive=True, kind='defense', params={'categories': ['melee']}, values=R['护心镜']),
 dict(id='shop_bloodthirst', name='嗜血胸针', source=('improvement', 'armor/dlc3_armor_socket/bloodthirst_brooch'), share=3,
      entry='E04', cooldown=5, kind='derived_damage',
      params={'damage_type': 'physical', 'single_per_body': True,
              'self_damage': {'percent': 0.03, 'of': 'current', 'floor': 0}}, values=R['嗜血']),
 dict(id='shop_fallen', name='堕落胸针', source=('improvement', 'armor/dlc3_armor_socket/fallen_brooch'), share=3,
      kind='conditional_bonus', params={'direct_only': True, 'single_per_body': True}, values=R['堕落']),
 dict(id='shop_fallen_cost', name='堕落胸针：最大生命值', source=('improvement', 'armor/dlc3_armor_socket/fallen_brooch'), share=0,
      kind='attribute', params={'attribute': 'minecraft:generic.max_health', 'operation': 'multiply_base', 'single_per_body': True},
      values=only({g: -0.05 for g in ONE}, '234')),
 dict(id='shop_chalk_mark', name='白垩胸针：标记', source=('improvement', 'armor/dlc3_armor_socket/chalk_brooch'), share=0,
      entry='E02', kind='mark', params={'apply_mark': CHALK, 'single_per_body': True}, values=only(ONE, '234')),
 dict(id='shop_chalk', name='白垩胸针', source=('improvement', 'armor/dlc3_armor_socket/chalk_brooch'), share=3, entry='E03',
      kind='merge_hit', conditions=[{'type': 'target_mark', 'id': 'shop_chalk'}],
      params={'consume_mark': 'shop_chalk', 'capped': True, 'single_per_body': True}, values=R['白垩']),
 dict(id='shop_chalk_cost', name='白垩胸针：治疗降低', source=('improvement', 'armor/dlc3_armor_socket/chalk_brooch'), share=0,
      kind='heal_penalty', params={'single_per_body': True}, values=only({g: 0.1 for g in ONE}, '234')),
]
CONS = {
 '回响衬': dict(key='slashblade/dlc3_charm/echo_lining', desc='A 系 EX 收尾消耗 2 点经验值，追加一段物理伤害。'),
 '末影衬': dict(key='slashblade/dlc3_charm/ender_lining', desc='刀剑行动力恢复提高。'),
 '祛魔衬': dict(key='slashblade/dlc3_charm/exorcise_lining', desc='受到的持续伤害降低；按主动技能键清除自身一个有害状态。'),
 '翼衬': dict(key='slashblade/dlc3_charm/wing_lining', desc='摔落伤害降低。'),
 '护心镜': dict(key='armor/dlc3_plate/heart_mirror', desc='受到的近战伤害降低。只能装在胸甲上。', schematic_slots=['chest/base']),
 '嗜血胸针': dict(key='armor/dlc3_armor_socket/bloodthirst_brooch', desc='A 系 EX 收尾消耗少量当前生命值，追加一段物理伤害。护甲镶嵌的输出效果全身仅一枚生效。'),
 '堕落胸针': dict(key='armor/dlc3_armor_socket/fallen_brooch', desc='最大生命值降低，近战直击伤害提高。护甲镶嵌的输出效果全身仅一枚生效。'),
 '白垩胸针': dict(key='armor/dlc3_armor_socket/chalk_brooch', desc='A 系起手后不久的 A 系收尾伤害提高；受到的治疗降低。护甲镶嵌的输出效果全身仅一枚生效。'),
}
ITEMS = {'书': 'minecraft:book', '玻璃': 'minecraft:glass', '羽毛': 'minecraft:feather', '方解石': 'minecraft:calcite',
         '黑曜石': 'minecraft:obsidian'}
EN = {
 'slashblade/dlc3_charm/echo_lining': ('Echo Lining', 'A-combo EX finishers spend 2 experience points to add a physical hit.'),
 'slashblade/dlc3_charm/ender_lining': ('Ender Lining', 'Raises sword action point recovery.'),
 'slashblade/dlc3_charm/exorcise_lining': ('Exorcism Lining', 'Reduces damage over time taken; the active skill key removes one harmful effect.'),
 'slashblade/dlc3_charm/wing_lining': ('Wing Lining', 'Reduces fall damage.'),
 'armor/dlc3_plate/heart_mirror': ('Heart Mirror', 'Reduces melee damage taken. Chestplate only.'),
 'armor/dlc3_armor_socket/bloodthirst_brooch': ('Bloodthirst Brooch', 'A-combo EX finishers cost a little current health to add a physical hit. Only one armor socket offense effect takes effect at a time.'),
 'armor/dlc3_armor_socket/fallen_brooch': ('Fallen Brooch', 'Lowers max health; raises melee hit damage. Only one armor socket offense effect takes effect at a time.'),
 'armor/dlc3_armor_socket/chalk_brooch': ('Chalk Brooch', 'A-combo finishers shortly after an opener deal more damage; healing received is reduced. Only one armor socket offense effect takes effect at a time.'),
}

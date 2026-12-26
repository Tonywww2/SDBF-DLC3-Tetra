import os
from tpl import *
R={}
def pen(s,k=0.85): return {g:3*x*(100-G[g]['mr']) for g,x in frac(s,k).items()}
R['咒蚀']=per_proc(10,0.25,1.05,'magic'); R['咒刻4']=pen(4); R['咒刻3']=pen(3); R['咒刻8']=pen(8)
R['暴怒']=per_proc(8,0.2,1.10,'merge',0.69); R['咒影']=per_proc(10,0.2,1.15,'magic')
R['玉璋盾']={g:x*0.05*20 for g,x in defense(6).items()}; R['玉璋']=buff(10,0.90,0.5)
R['咒纹']=only(per_proc(4,0.25,1.05,'magic'),'234'); R['咒蚀级']=per_proc(2,0.25,1.05,'magic'); R['咒蚀合计']=per_proc(24,0.25,1.05,'magic')
d=Doc(); w=d.w
w('# DLC3 咒印与特殊部件体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。原文档是一组散件的对照表，修订后整理为以魔法伤害为主的**咒印**体系：刀条给咒蚀（C 系触发的魔法伤害并附凋零），刀柄、刀鞘、刀镡和镶嵌给主包属性魔法穿透，刃形给咒影，鞘芯给玉璋护盾。其余散件按主题转给对应体系。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['原散件里的末影牵引、反相、宿敌、千变万化、龙印引导、信物与血契取消：前几项是控制或工艺性的微调，龙印与血契绕开主包的进度和生命规则。',
 '凋零续时并入咒蚀，咒影改为两步配合的刃形，玉璋、金璋合并为一种鞘芯，嗜血与暴怒合并为暴怒镶嵌。',
 '刀柄、刀鞘、刀镡的词条改用主包属性魔法穿透 `slashblade_sendims:magic_penetration`，对所有魔法伤害（咒蚀、咒影、唤雷、恼鬼等）生效。主包的魔力钢在此前的文档里没有归属，现作为本体系 2.x 的核心材料。',
 '原散件多来自 Sodom Expansion、Legendary Monsters、Souls Weapons、Create、Alex\'s Caves、Born in Chaos 等主包没有安装的模组。'])
w()
w('## 1. 词条'); w()
for t in ['1. **咒蚀（刀条）。** C 系的首个有效直击造成一段魔法伤害，并使目标凋零 I 3 秒（凋零的伤害计入咒蚀数值），4 秒一次。咒纹纹样 4 件与咒蚀打磨并入。',
 '2. **咒刻（刀柄、刀鞘、刀镡、镶嵌）。** 魔法穿透 +x 点，常驻。按「魔法伤害约占成套输出三分之一」折算：每点穿透使魔法伤害提高 1 ÷ (100 − 怪物魔抗)。',
 '3. **暴怒（镶嵌，与咒刻二选一）。** 受到敌对直接伤害后 3 秒内，A 系收尾的首个有效直击若命中那名攻击者，伤害提高（并入命中），5 秒一次。',
 '4. **咒影（刃形）。** C 系命中给目标挂咒影 6 秒；B 系收尾命中带咒影的目标时兑现一段魔法伤害，5 秒一次。',
 '5. **玉璋（鞘芯）。** A 系起手命中时获得吸收护盾，20 秒一次；护盾存在期间全伤害提高。']: w(t)
w()
w('## 2. 效果与数值'); w()
w('魔法伤害受怪物魔抗削减，表中为名义值（单次上限按扣魔抗后的有效值判断）。'); w()
effects(d,[
('咒蚀','刀条材料','10','E05 C 系，4 秒','魔法，附凋零 I','1.05',v(R['咒蚀'],'Bm')),
('咒纹纹样 4 件','纹饰与套装','4','并入咒蚀','魔法','1.05',v(R['咒纹'],'Bm')),
('咒蚀合计','—','24','刀条＋纹样＋打磨 V','魔法','—',v(R['咒蚀合计'],'Bm')),
('咒刻（每件）','刀柄、刀鞘材料','各 4','E20 常驻','`magic_penetration` +x 点','0.85',v(R['咒刻4'],'attr')),
('咒刻','刀镡材料','3','E20 常驻','同上','0.85',v(R['咒刻3'],'attr')),
('咒刻','镶嵌','8','E20 常驻','同上','0.85',v(R['咒刻8'],'attr')),
('暴怒','镶嵌（二选一）','8','E17 受击后 3 秒内 E03 A 系收尾命中攻击者，5 秒','并入命中','1.10',v(R['暴怒'],'pct')),
('咒影','刃形','10','E05 挂标，E07 B 系收尾兑现，5 秒','魔法','1.15',v(R['咒影'],'Bm')),
('玉璋','鞘芯','10','护盾存在期间（按一半时间折算）','增益：全伤害 +x%','0.90',v(R['玉璋'],'pct')),
])
w()
w('**打磨**（咒蚀 I–V，每级 2 份）：每级咒蚀 +'+v(R['咒蚀级'],'Bm').replace(' | ','／')+'。'); w()
w('**防御**：玉璋（鞘芯，防御 6 份）每 20 秒一次的吸收护盾为最大生命的 '+v(R['玉璋盾'],'pct').replace(' | ','／')+'。'); w()
w('## 3. 材料词条表'); w()
M=[
('生物晶','主包 `bio_crystal`','1.2.0','gem','咒蚀 1 档','咒刻 1 档（镡）','咒刻 1 档',1,0),
('爆裂紫颂果','主包 `popped_chorus_fruit`','2.1.1','misc','—','咒刻 2 档（鞘、镡）','暴怒 2 档',2,0),
('魔力钢','主包 `manasteel`','2.1.2','metal','咒蚀 2 档','咒刻 2 档','—',2,0),
('黑暗珍珠 `midnight:dark_pearl`','DLC 镶嵌材料（深境三层）','2.2','gem','—','—','咒刻 2 档',2,1),
('红石蜜蜂网','主包 `redstone_honey_web`','3.1.2','fibre','—','咒刻 3 档（鞘、镡）','—',3,0),
('盖亚魂锭 `botania:gaia_ingot`','DLC 刀条、刀柄材料（土星环）','3.3','metal','咒蚀 3 档','咒刻 3 档（柄）','—',3,1),
]
mats_table(d,M)
w()
w('表中的材料都可升格（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('咒影','刃形','哭泣的黑曜石 ＋ 凋零骷髅头骨（1.3）','黑暗珍珠 ＋ 魔力钢 ＋ 墨囊','盖亚魂锭 ＋ 黑色刚玉簇','神门残片 ＋ 盖亚魂锭',[1,2,3,4]),
('玉璋','鞘芯','骑士金属锭 ＋ 感应砖 ＋ 紫晶石','遗忆锭 ＋ 魔力钢','合一碎片 ＋ 古代灵魂','神门残片 ＋ 泰坦二型复合锭',[1,2,3,4]),
('咒纹纹样','纹饰与套装','—','魔力钢 ＋ 青金石（2.1.2）','同左','同左',[2,3,4]),
]
cons_table(d,C,['打磨（咒蚀）','打磨','I：生物晶','II：魔力钢','III：盖亚魂锭','IV：神门残片；V：卢恩残片'])
w()
w('咒纹纹样的档随着色升高，见[护甲纹饰与升格](DLC3-护甲纹饰与升格体系设计.md)。'); w()
w('## 5. 规则与上限'); w()
bullets(d,['**咒刻**与主包材料自带的魔法穿透相加；穿透可以把怪物魔抗压到负值。',
 '**单次上限。** 咒蚀、咒影按扣魔抗后的有效伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B），超出部分转为 3 秒全伤害窗口。',
 '**凋零。** 咒蚀施加的凋零来自 DLC，计入咒蚀数值，不与原版凋零叠加时长；首领的状态免疫照常。',
 '**玉璋护盾**与其他 DLC 吸收护盾相加，由 DLC 统一写入吸收值。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 35 项定义按下表落地。'); w()
X=[(8,'sodom_expansion:envy_gem（护甲）','—','转给瘟疫体系：传染'),(31,'legendary_monsters:withered_horn','1.3','归并咒蚀（凋零）'),
(75,'minecraft:emerald','1.1','转给暴击体系（Tetra 绿宝石）'),(94,'undergarden:utherium_crystal','1.2','转给瘟疫体系（御腐水晶）'),
(183,'cataclysm:ancient_metal_ingot','2.2.2','转给召唤体系（远古金属）'),(234,'soulsweapons:crimson_ingot','—','取消：汲养见通用刀镡镶嵌'),
(241,'minecraft:netherite_ingot','1.3','转给贯虹体系（下界合金）'),(244,'create:shadow_steel','—','归并魔力钢'),
(251,'cataclysm:witherite_ingot','1.1','转给召唤体系（凋灵合金锭）；凋零续时并入咒蚀'),(262,'cataclysm:enderite_block','—','取消：末影牵引'),
(268,'jerotesvillage:serpon_alloy_ingot','—','取消：宿敌'),(325,'minecraft:emerald（试剂）','1.1','转给炼金戒指：绿宝石试剂'),
(341,'thermal_shock:heart_crystal（试剂）','—','转给炼金戒指：生命试剂'),(462,'radiation_zone_reborn:giant_rat_fur','—','取消：原料不在主包'),
(476,'minecraft:lapis_lazuli（着色）','1.1','通用着色 I 档'),(484,'undergarden:regalium_crystal（着色）','2.2','通用着色 II 档'),
(485,'undergarden:utherium_crystal（着色）','2.2','通用着色 II 档'),(486,'jerotesvillage:fire_secretor_adhesive','—','取消：原料不在主包'),
(496,'born_in_chaos_v1:bone_heart','—','转给轻重护甲：坚壁'),(501,'born_in_chaos_v1:dark_atrium','—','转给轻重护甲：生命结晶'),
(512,'born_in_chaos_v1:fel_lamp','—','归并暴怒'),(525,'born_in_chaos_v1:phantom_powder','—','转给轻重护甲：轻甲衬'),
(534,'pasterdream:sculk_heart','—','转给工坊部件：回响衬'),(546,'sodom_expansion:wrath_gem','2.1','暴怒（爆裂紫颂果镶嵌）'),
(566,'alexscaves:pure_darkness','—','归并咒影'),(587,'legendary_monsters:chorus_crystal','—','取消：只加完整度与耐久'),
(590,'minecraft:dragon_egg','—','取消：龙印工序辅助'),(603,'cataclysm:void_core','2.2.4','转给召唤体系（虚空核心：增幅）'),
(606,'thermal_shock:bismuth','—','转给轻重护甲：反震镶件 IV'),(654,'alexscaves:tectonic_shard','—','取消：反相'),
(765,'undergarden:grongle_planks','2.2','转给瘟疫体系（油绿木板）'),(820,'sodom_expansion:envy_gem','—','转给瘟疫体系'),
(824,'minecraft:prismarine_crystals','2.1','转给渊海体系（海晶砂粒）'),(825,'sodom_expansion:wrath_gem','2.1','归并暴怒'),
(826,'sodom_expansion:wrath_gem_ex','2.1','归并暴怒')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1])
w(f"咒印体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['2.x、3.x、4.x 各配一套咒印成套配装（咒蚀刀条、咒刻柄鞘镡、咒刻镶嵌、咒影、玉璋、咒纹纹样、咒蚀打磨），对高魔抗与低魔抗怪各测一轮，对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '测咒刻对雷霆唤雷、恼鬼纹样等其他体系魔法伤害的加成。'])
p=os.path.join(DOCS,'DLC3-咒印与特殊部件体系设计.md'); print(d.save(p), cnt)
for k in R: print(k, {g:round(x,3) for g,x in R[k].items()})

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 咒蚀顺带凋零 I 3 秒（同一目标限速 3 秒）；暴怒要求目标是 3 秒内最近一次打过本玩家的敌人；
# 玉璋的护盾写进原版吸收值，护盾还在时全伤害提高（2026-12-03 作者定）。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
SHADOW = {'id': 'hex_shadow', 'max': 1, 'duration': 6, 'clear': ['death', 'dimension']}
EFFECTS = [
 dict(id='hex_corrode', name='咒蚀', source=('trait', 'hex_corrode'), slots=['blade_material'], share=10, entry='E05',
      cooldown=4, kind='derived_damage',
      params={'damage_type': 'magic', 'apply_effects': [{'effect': 'minecraft:wither', 'amplifier': 0, 'seconds': 3, 'interval': 3}]},
      values=R['咒蚀']),
 dict(id='hex_trim_4', name='咒纹纹样 4 件', source=('set', 'hex', 4), share=4, kind='derived_damage', merge_into='hex_corrode',
      values=R['咒纹']),
 dict(id='hex_hone_corrode', name='咒蚀打磨', source=('improvement', 'slashblade/dlc3_hone/hex_corrode'), share=2,
      kind='derived_damage', merge_into='hex_corrode', params={'per_level': True}, values=R['咒蚀级']),
 dict(id='hex_carve', name='咒刻', source=('trait', 'hex_carve'), share=4, kind='attribute',
      params={'attribute': 'slashblade_sendims:magic_penetration', 'operation': 'addition'}, values=R['咒刻4']),
 dict(id='hex_rage', name='暴怒', source=('trait', 'rage'), slots=['socket'], share=8, entry='E03', cooldown=5,
      kind='merge_hit', conditions=[{'type': 'target_last_attacker', 'seconds': 3}], params={'capped': True}, values=R['暴怒']),
 dict(id='hex_shadow_mark', name='咒影：标记', source=('improvement', 'slashblade/dlc3_edge/hex_shadow'), share=0, entry='E05',
      kind='mark', params={'apply_mark': SHADOW}, values=ONE),
 dict(id='hex_shadow', name='咒影', source=('improvement', 'slashblade/dlc3_edge/hex_shadow'), share=10, entry='E07',
      cooldown=5, kind='derived_damage', params={'damage_type': 'magic', 'consume_mark': 'hex_shadow', 'mark_max': 1},
      values=R['咒影']),
 dict(id='hex_jade_shield', name='玉璋：护盾', source=('improvement', 'slashblade/dlc3_core/jade_seal'), share=6, defensive=True,
      entry='E02', cooldown=20, kind='shield', params={'duration': 20}, values=R['玉璋盾']),
 dict(id='hex_jade', name='玉璋', source=('improvement', 'slashblade/dlc3_core/jade_seal'), share=10, kind='conditional_bonus',
      conditions=[{'type': 'has_shield'}], values=R['玉璋']),
]
CONS = {
 '咒影': dict(key='slashblade/dlc3_edge/hex_shadow', desc='C 系命中为目标施加咒影标记，B 系收尾命中带咒影的目标时造成魔法伤害。'),
 '玉璋': dict(key='slashblade/dlc3_core/jade_seal', desc='A 系起手命中时获得吸收护盾；护盾存在期间伤害提高。'),
 '咒纹纹样': dict(key='armor/dlc3_trim/hex', desc='咒纹纹样的纹饰。4 件时加强咒蚀。'),
}
HONES = [dict(key='slashblade/dlc3_hone/hex_corrode', name='咒蚀打磨', desc='咒蚀的伤害提高。')]
HONE_LEVELS = {1: ('生物晶', 1), 2: ('魔力钢', 1), 3: ('盖亚魂锭', 1), 4: ('神门残片', 1), 5: ('卢恩残片', 1)}
EN = {
 'slashblade/dlc3_edge/hex_shadow': ('Hex Shadow', 'C-combo hits mark targets; B-combo finishers on marked targets deal magic damage.'),
 'slashblade/dlc3_core/jade_seal': ('Jade Seal', 'A-combo openers grant an absorption shield; while it lasts, damage rises.'),
 'armor/dlc3_trim/hex': ('Hex Trim', 'Hex trim. Four pieces strengthen Hex Corrosion.'),
 'slashblade/dlc3_hone/hex_corrode': ('Hex Corrosion Honing', 'Raises Hex Corrosion damage.'),
}

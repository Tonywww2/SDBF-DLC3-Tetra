import os
from tpl import *
R={}
ST={'强斩':('E03 A 系收尾，3 秒',fq(60,0.5),1.00),'连斩':('E07 B 系收尾',0.2,1.05),'破势':('E05 C 系',0.25,1.05),'扩散':('E04 A 系 EX 收尾；副目标 2 个各 30%',0.25,1.10)}
R['猎首']=per_proc(10,0.2,1.05,'merge',0.69); R['猎首级']=per_proc(2,0.2,1.05,'merge',0.69)
R['刺击']=per_proc(10,0.1,1.15,'phys'); R['龙血']=only(per_proc(10,0.15,1.15,'phys'),'234')
R['战意']=buff(8,1.0,0.6); R['狂战']=buff(3,0.85,0.25)
R['架势']={g:x/0.4 for g,x in defense(6).items()}
d=Doc(); w=d.w
w('# DLC3 猎首与战斗姿态体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。刀条的凶器刀式按选定的刀式挂在 A 系收尾、A 系 EX 收尾、C 系或 B 系收尾上；击杀后血槽的猎首让下一次 A 系收尾增伤；闪避后的刺击、击杀后的战意、低血时的狂战符组成「打一个杀一个」的节奏。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['猎首力量的入口从 A3 改为 A 系收尾（`combo_a4`），按并入命中计算。凶器刀式保留四种刀式，按份额计算；刀柄、刀鞘、刀镡与缠带给**凶势**并入刀式。',
 '原包十余种金属与首级分支（导电接力、赤诚、破晓、猩红、泰坦与偏斜、冷静、星穹除魔、余烬、厄兆、经验钢、生命回收、治愈光辉、凋零印、龙息追击）大多与其他体系重复或覆盖面太窄，取消或并入狂战符、架势与龙血旋斩，见第 6 节。',
 '原包的这些物品多来自 Sodom Expansion、Born in Chaos，主包没有安装；首级改用原版与 L_Ender\'s Cataclysm 的头颅（凋灵骷髅头、骸龙斗士头颅、遗魂头骨、龙首），金属改用钢叶、光之根簇与骸龙之骨等。'])
w()
w('## 1. 循环'); w()
for t in ['1. **凶器刀式（刀条）。** 在工作台选定刀式（刀式原理图，换刀式就重新做一次，没有切换冷却）：强斩挂 A 系收尾，扩散挂 A 系 EX 收尾，破势挂 C 系，连斩挂 B 系收尾。对应动作的首个有效直击追加一段物理伤害。全身凶器、凶势、战斗姿态纹样与凶器打磨的份额相加。',
 '2. **猎首（血槽）。** 直击击杀敌对生物后 3 秒内，A 系收尾的首个有效直击伤害提高（并入命中），2 秒一次。',
 '3. **刺击（鞘芯）。** 闪避成功后 1.5 秒内，A 系起手的首个有效直击追加一段物理伤害。冷却 4 秒。',
 '4. **龙血旋斩（刃形，2.x 起）。** 空中连段收尾的首个有效直击分出一轮扫刃，主目标全额、附近最多 2 个敌人各 30%。',
 '5. **战意（镶嵌）。** 击杀后 5 秒内全伤害提高，再次击杀刷新。',
 '6. **狂战符（护甲镶嵌）。** 生命低于 50% 时全伤害提高。']: w(t)
w()
w('凶器刀式、刺击、龙血旋斩都是**独立物理段**；猎首并入命中。'); w()
w('## 2. 效果与数值'); w()
w('四种刀式按入口频率与冷却分别定价，同样 10 份时频率越低的刀式单次越高。凶势每件加在当前刀式上的数值按刀式不同，表中给强斩的数值，其他刀式按同一比例换算。'); w()
rows=[]
for k,(e,f,kk) in ST.items():
    rows.append((f'凶器刀式：{k}','刀条材料','10',e,'独立物理段',f'{kk:.2f}',v(per_proc(10,f,kk,'phys'),'Bp')))
f0,k0=ST['强斩'][1],ST['强斩'][2]
rows+=[
('凶势（每件，强斩）','刀柄、刀鞘材料；缠带','各 4','并入刀式','—','1.00',v(per_proc(4,f0,k0,'elem'))),
('凶势（强斩）','刀镡材料','3','并入刀式','—','1.00',v(per_proc(3,f0,k0,'elem'))),
('强斩合计（刀条＋凶势 4 件＋纹样）','—','29','—','独立物理段','1.00',v(per_proc(29,f0,k0,'phys'),'Bp')),
('猎首','血槽','10','E19 击杀后 3 秒内的 E03 A 系收尾，2 秒','并入命中','1.05',v(R['猎首'],'pct')),
('刺击','鞘芯','10','E16 闪避成功后的 A 系起手，4 秒','独立物理段','1.15',v(R['刺击'],'Bp')),
('龙血旋斩','刃形','10','E09 空中连段收尾；副目标 2 个各 30%','独立物理段','1.15',v(R['龙血'],'Bp')),
('战意','镶嵌','8','E19 击杀后 5 秒','增益窗口：全伤害 +x%','1.00',v(R['战意'],'pct')),
('狂战符','护甲镶嵌（一枚生效）','3','E20 生命低于 50%','增益：全伤害 +x%','0.85',v(R['狂战'],'pct')),
]
effects(d,rows)
w()
w('战意按战斗中 60% 的时间处于击杀窗口计算，狂战符按 25% 的时间低于半血计算。'); w()
w('**打磨**（两条线选一；每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['凶器 I–V','刀式伤害 +（每级，并入；表为强斩）',v(per_proc(2,f0,k0,'elem'))],
 ['猎首 I–V','猎首增伤 +（每级）',v(R['猎首级'],'pct')]],['---','---','---:','---:','---:','---:'])
w()
w('**防御**：战斗姿态纹样 2 件给架势，B 系中段命中后 2 秒内受到的近战伤害 −'+v(R['架势'],'pct').replace(' | ','／')+'（防御 6 份）。'); w()
w('## 3. 材料词条表'); w()
M=[
('钢叶','主包 `steeleaf`','1.2.3','metal','凶器 1 档','凶势 1 档','—',1,0),
('光之根簇','主包 `lightroot_clump`','1.2.3','metal','—','凶势 1 档','—',1,0),
('恶兽犄角 `cataclysm:monstrous_horn`','DLC 镶嵌材料（主包下界章）','1.3','dlc3_socket','—','—','战意 1 档',1,1),
('骸龙之骨 `cataclysm:koboleton_bone`','DLC 刀条、刀柄、刀镡材料（金星章节）','2.1','bone','凶器 2 档','凶势 2 档（柄、镡）','—',2,1),
('腐败女神的追忆 `elder_bosses:rot_goddess_remembrance`','DLC 镶嵌材料','2.2','dlc3_socket','—','—','战意 2 档',2,1),
('遗弃青铜碎屑 `darkerdepths:forsaken_bronze_scrap`','DLC 部件材料（主世界 3.3）','3.3','metal','凶器 3 档','凶势 3 档','—',3,1),
('神与王的追忆 `elder_bosses:god_and_lord_remembrance`','DLC 镶嵌材料','4.2','dlc3_socket','—','—','战意 4 档',4,1),
]
mats_table(d,M,'镶嵌')
w()
w('猎首没有缠带材料。表中的材料都可升格（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('猎首','血槽','凋灵骷髅头 ＋ 骨块','骸龙斗士头颅 ＋ 骨块，或飞龙头颅 ＋ 骨块','龙首 ＋ 古代灵魂','咒魂锭 ＋ 龙首',[1,2,3,4]),
('龙血旋斩','刃形','—','骸龙之骨 ＋ 骸龙斗士头颅 ＋ 炽热的血液','龙首 ＋ 遗弃青铜碎屑','咒魂锭 ＋ 神与王的追忆',[2,3,4]),
('刺击','鞘芯','钢叶 ×2 ＋ 幻翼膜','骸龙之骨 ＋ 末影珍珠','遗弃青铜碎屑 ＋ 末影珍珠 ×2','神与王的追忆 ＋ 末影珍珠',[1,2,3,4]),
('战斗姿态纹样','纹饰与套装','皮革 ＋ 恶兽犄角','同 I ＋ 骸龙之骨','同 I ＋ 遗弃青铜碎屑','同 I ＋ 神与王的追忆',[1,2,3,4]),
('狂战符','护甲镶嵌','铁锭 ＋ 皮革 ＋ 恶兽犄角','腐败女神的追忆 ＋ 皮革','遗弃青铜锭 ＋ 恶兽犄角','神与王的追忆 ＋ 恶兽犄角',[1,2,3,4]),
]
cons_table(d,C,['打磨（两条线共用用料）','打磨','I：钢叶','II：骸龙之骨','III：遗弃青铜碎屑','IV：咒魂锭；V：神与王的追忆'])
w()
w('头颅的阶段：凋灵骷髅头按下界（1.3），骸龙斗士头颅、遗魂头骨按金星章节的沙漠之眼（2.1），飞龙头颅按深境三层（2.2），龙首按末地（2.3，施工档由古代灵魂定为 III）。'); w()
w('## 5. 规则与上限'); w()
bullets(d,['**刀式。** 一把刀同时只有一种刀式，没选时按强斩；刀式原理图不耗材料（只放 1 根骨头），只在刀条带凶器词条时出现，换刀式在工作台重新做一次，没有切换冷却（2026-12-02 作者定）。',
 '**击杀。** 只认直击和本体系派生伤害的击杀；练习靶、自己的召唤物与复制体不算。',
 '**单次上限。** 刀式、刺击、龙血旋斩按对均衡怪扣护甲后的伤害判断，猎首按加成部分判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B），超出部分转为 3 秒全伤害加成。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 50 项猎首材料定义按下表落地。「取消」的效果与其他体系重复、绕开预算或覆盖面太窄。'); w()
X=[(11,'armor_socket_special/berserk_charm_armor','1.3','狂战符 I'),(185,'metal/anthony_ingot','1.3','归并战斗姿态纹样 I（沉重与架势）'),
(189,'metal/boed_ingot','—','取消：导电接力与雷霆重复'),(190,'metal/bokuka_ingot','1.3','归并战斗姿态纹样 I（赤诚并入架势）'),
(191,'metal/bokushuu_ingot','2.2','归并狂战符 II（破晓）'),(203,'metal/experience_steel','—','取消：经验修刀不另设'),
(216,'metal/senn_ingot','—','取消：出血走主包已有属性，不另设'),(226,'metal/zap_ingot','—','取消：治愈光辉'),
(229,'metal/saizuki_ingot','—','取消：泰坦与偏斜改写元素段，绕开预算'),(253,'metal/murderer_bokushuu_ingot','2.1','归并骸龙之骨（刀条：凶器）'),
(257,'metal/bmc_ingot','3.3','归并狂战符 III（痛楚回响）'),(277,'metal/stardome_ingot','—','取消：星穹除魔只对不死生物'),
(278,'metal/boogeyman_ingot','—','取消：余烬与厄兆与火焰、瘟疫重复'),(679,'toulu/anthony_ingot','1.3','归并战斗姿态纹样 I'),
(680,'toulu/aptrgangr_head','2.1','归并猎首 II（外观）'),(681,'toulu/boed_ingot','—','取消'),
(682,'toulu/bokuka_ingot','—','取消'),(683,'toulu/bokushuu_ingot1','2.2','归并狂战符 II'),
(685,'toulu/kobolediator_skull','2.1','猎首 II；龙血旋斩 II'),(686,'toulu/lifestealer_skull','—','取消：生命回收'),
(687,'toulu/nightmare_stalker_skull','1.2.3','刺击 I（原烟隐刺击）'),(688,'toulu/pile_of_skulls','1.3','归并猎首 I'),
(689,'toulu/senn_ingot','—','取消'),(690,'toulu/shattered_skull','1.3','归并猎首 I'),
(691,'toulu/zap_ingot','—','取消'),(692,'minecraft:zombie_head','—','取消：瘟疫护面不再单设'),
(693,'toulu/bokushuu_head','2.2','归并狂战符 II'),(695,'toulu/saizuki_head','—','取消'),
(696,'toulu/remnant_skull','2.1','归并龙血旋斩 II（遗魂横扫）'),(697,'minecraft:wither_skeleton_skull','1.3','猎首 I'),
(698,'toulu/anthony_head','2.1','归并战斗姿态纹样 II'),(699,'toulu/boed_head','—','取消'),
(700,'toulu/bokuka_head','3.3','归并战斗姿态纹样 III'),(701,'toulu/senn_head','—','取消'),
(702,'toulu/zap_head','—','取消'),(704,'toulu/murderer_bokushuu_head','2.1','归并骸龙之骨'),
(705,'toulu/bmc_head','3.3','归并狂战符 III'),(707,'minecraft:dragon_head','3.3','猎首 III'),
(708,'toulu/stardome_head','—','取消'),(709,'toulu/boogeyman_head','—','取消'),
(726,'trim_smithing_template/valor_armor_trim_smithing_template','1.3','战斗姿态纹样'),(750,'wood/cactus','—','取消：出血不另设'),
(805,'sodom_expansion:anthony_ingot（重复定义）','1.3','同 185'),(806,'sodom_expansion:boed_ingot（重复定义）','—','同 189'),
(807,'sodom_expansion:bokuka_ingot（重复定义）','1.3','同 190'),(808,'sodom_expansion:bokushuu_ingot（重复定义）','2.2','同 191'),
(809,'sodom_expansion:experience_steel_ingot（重复定义）','—','同 203'),(813,'sodom_expansion:kleve_ingot（重复定义）','1.2.4','转给暴击体系：归并会心 I'),
(814,'sodom_expansion:senn_ingot（重复定义）','—','同 216'),(816,'sodom_expansion:zap_ingot（重复定义）','—','同 226')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1,1])
w(f"猎首与战斗姿态体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['2.x、3.x、4.x 各用两种刀式配一套猎首配装（凶器刀条、凶势柄鞘镡、战意、猎首、刺击、龙血旋斩、战斗姿态纹样、狂战符、凶器打磨），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '测刀式切换的冷却与菜单入口；四种刀式在均衡怪与重甲怪上的差别。',
 '测击杀判定：派生伤害击杀算，召唤物击杀不算。'])
p=os.path.join(DOCS,'DLC3-猎首与战斗姿态体系设计.md'); print(d.save(p), cnt)
for k,(e,f,kk) in ST.items(): print(k, v(per_proc(10,f,kk,'phys'),'Bp'))
print('合',v(per_proc(29,f0,k0,'phys'),'Bp'),'猎首',v(R['猎首'],'pct'),'刺击',v(R['刺击'],'Bp'),'龙血',v(R['龙血'],'Bp'),'战意',v(R['战意'],'pct'),'狂战',v(R['狂战'],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 凶器刀式：刀条上的一组改造（改造组 dlc3_form），四选一，没选时按强斩（default_form）。效果按 params.form 只认选定的刀式。
# 凶势、战斗姿态纹样 4 件、凶器打磨按刀式的频率分别定价（表中为强斩），每种刀式一条并入项。
# 猎首、刺击按「击杀后 3 秒」「闪避成功后 1.5 秒」的时间窗口条件；战斗姿态纹样 2 件按「本玩家 B 系中段命中后 2 秒」。
FORM_KEYS = {'强斩': ('strike', 'E03', 3, {}), '连斩': ('chain', 'E07', 0, {}), '破势': ('break', 'E05', 0, {}),
             '扩散': ('spread', 'E04', 0, {'aoe_radius': 3, 'aoe_max': 2, 'aoe_ratio': 0.3})}
FORM_TRAIT = 'weapon_form'
FORM_ITEM = ('骨头', 1)
FORMS = [
 dict(key='slashblade/dlc3_form/strike', name='强斩', desc='凶器刀式：A 系收尾命中时追加一段物理伤害。'),
 dict(key='slashblade/dlc3_form/spread', name='扩散', desc='凶器刀式：A 系 EX 收尾命中时追加一段物理伤害，波及附近两个敌人。'),
 dict(key='slashblade/dlc3_form/break', name='破势', desc='凶器刀式：C 系命中时追加一段物理伤害。'),
 dict(key='slashblade/dlc3_form/chain', name='连斩', desc='凶器刀式：B 系收尾命中时追加一段物理伤害。'),
]
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
EFFECTS = []
for n, (key, entry, cd, extra) in FORM_KEYS.items():
    _, f, k = ST[n]
    form = {'form': key, 'default_form': key == 'strike'}
    EFFECTS += [
     dict(id=f'head_form_{key}', name=f'凶器刀式：{n}', source=('trait', FORM_TRAIT), slots=['blade_material'], share=10,
          entry=entry, cooldown=cd, kind='derived_damage', params=dict(form, damage_type='physical', **extra),
          values=per_proc(10, f, k, 'phys')),
     dict(id=f'head_ferocity_{key}', name=f'凶势（{n}）', source=('trait', 'ferocity'),
          slots=['handle_material', 'scabbard_material', 'tsuba_material', 'wrap'], share=4, kind='derived_damage',
          merge_into=f'head_form_{key}', params=dict(form), values=per_proc(4, f, k, 'elem')),
     dict(id=f'head_trim_{key}', name=f'战斗姿态纹样 4 件（{n}）', source=('set', 'stance', 4), share=4, kind='derived_damage',
          merge_into=f'head_form_{key}', params=dict(form), values=per_proc(4, f, k, 'elem')),
     dict(id=f'head_hone_{key}', name=f'凶器打磨（{n}）', source=('improvement', 'slashblade/dlc3_hone/weapon'), share=2,
          kind='derived_damage', merge_into=f'head_form_{key}', params=dict(form, per_level=True),
          values=per_proc(2, f, k, 'elem')),
    ]
EFFECTS += [
 dict(id='head_hunt', name='猎首', source=('improvement', 'slashblade/dlc3_fuller/headhunt'), share=10, entry='E03', cooldown=2,
      kind='merge_hit', conditions=[{'type': 'recent_kill', 'seconds': 3}], params={'capped': True}, values=R['猎首']),
 dict(id='head_hone_hunt', name='猎首打磨', source=('improvement', 'slashblade/dlc3_hone/headhunt'), share=2, kind='merge_hit',
      merge_into='head_hunt', params={'per_level': True}, values=R['猎首级']),
 dict(id='head_thrust', name='刺击', source=('improvement', 'slashblade/dlc3_core/dodge_thrust'), share=10, entry='E02',
      cooldown=4, kind='derived_damage', conditions=[{'type': 'recent_dodge', 'seconds': 1.5}],
      params={'damage_type': 'physical'}, values=R['刺击']),
 dict(id='head_dragon_spin', name='龙血旋斩', source=('improvement', 'slashblade/dlc3_edge/dragon_spin'), share=10,
      entry='E09', kind='derived_damage',
      params={'damage_type': 'physical', 'aoe_radius': 3, 'aoe_max': 2, 'aoe_ratio': 0.3}, values=R['龙血']),
 dict(id='head_battle_will', name='战意', source=('trait', 'battle_will'), slots=['socket'], share=8, entry='E19',
      kind='buff_window', params={'duration': 5}, values=R['战意']),
 dict(id='head_berserk', name='狂战符', source=('improvement', 'armor/dlc3_armor_socket/berserk'), share=3,
      kind='conditional_bonus', conditions=[{'type': 'low_health', 'below': 0.5}], params={'single_per_body': True},
      values=R['狂战']),
 dict(id='head_stance_2', name='战斗姿态纹样 2 件：架势', source=('set', 'stance', 2), share=6, defensive=True, kind='defense',
      conditions=[{'type': 'recent_entry', 'entry': 'E06', 'seconds': 2}], params={'categories': ['melee']},
      values=R['架势']),
]
CONS = {
 '猎首': dict(key='slashblade/dlc3_fuller/headhunt', desc='击杀后不久，A 系收尾命中的伤害提高。'),
 '龙血旋斩': dict(key='slashblade/dlc3_edge/dragon_spin', desc='空中连段收尾命中时分出一轮扫刃，波及附近两个敌人。'),
 '刺击': dict(key='slashblade/dlc3_core/dodge_thrust', desc='闪避成功后不久，A 系起手命中时追加一段物理伤害。'),
 '战斗姿态纹样': dict(key='armor/dlc3_trim/stance', desc='战斗姿态纹样的纹饰。2 件时 B 系中段命中后受到的近战伤害降低，4 件时加强刀式。'),
 '狂战符': dict(key='armor/dlc3_armor_socket/berserk', desc='生命值低于一半时伤害提高。护甲镶嵌的输出效果全身仅一枚生效。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/weapon', name='凶器打磨', desc='凶器刀式的伤害提高。'),
 dict(key='slashblade/dlc3_hone/headhunt', name='猎首打磨', desc='猎首的增伤提高。'),
]
HONE_LEVELS = {1: ('钢叶', 1), 2: ('骸龙之骨', 1), 3: ('遗弃青铜碎屑', 1), 4: ('咒魂锭', 1), 5: ('神与王的追忆', 1)}
EN = {
 'slashblade/dlc3_form/strike': ('Strike Form', 'Weapon form: A-combo finishers add a physical hit.'),
 'slashblade/dlc3_form/spread': ('Spread Form', 'Weapon form: A-combo EX finishers add a physical hit that also strikes two nearby enemies.'),
 'slashblade/dlc3_form/break': ('Break Form', 'Weapon form: C-combo hits add a physical hit.'),
 'slashblade/dlc3_form/chain': ('Chain Form', 'Weapon form: B-combo finishers add a physical hit.'),
 'slashblade/dlc3_fuller/headhunt': ('Headhunt', 'Shortly after a kill, A-combo finishers deal more damage.'),
 'slashblade/dlc3_edge/dragon_spin': ('Dragonblood Spin', 'Aerial combo finishers release a sweeping slash that also strikes two nearby enemies.'),
 'slashblade/dlc3_core/dodge_thrust': ('Dodge Thrust', 'Shortly after a successful dodge, A-combo openers add a physical hit.'),
 'armor/dlc3_trim/stance': ('Stance Trim', 'Stance trim. Two pieces reduce melee damage taken after B-combo middle hits; four pieces strengthen weapon forms.'),
 'armor/dlc3_armor_socket/berserk': ('Berserker Charm', 'Deals more damage below half health. Only one armor socket offense effect takes effect at a time.'),
 'slashblade/dlc3_hone/weapon': ('Weapon Honing', 'Raises weapon form damage.'),
 'slashblade/dlc3_hone/headhunt': ('Headhunt Honing', 'Raises the Headhunt bonus.'),
}

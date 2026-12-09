import os
from tpl import *
R={}; M_=0.69
R['刃缘']=per_proc(8,0.25*0.4,1.05,'merge',M_); R['晶态']=per_proc(8,0.15*0.7,1.05,'merge',0.85); R['混沌']=per_proc(8,0.25,0.90,'merge',M_)
R['晶态级']=per_proc(2,0.15*0.7,1.05,'merge',0.85)
R['护心']={g:x/0.3 for g,x in defense(4).items()}; R['汲养']={g:x*0.05*20 for g,x in defense(4).items()}; R['时之沙']=only({g:x*0.05*60 for g,x in defense(4).items()},'234')
d=Doc(); w=d.w
w('# DLC3 通用刀镡镶嵌体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。通用镶嵌占刀镡的镶嵌位，给 A 系收尾或升龙斩附条件的增伤（刃缘、混沌；晶态）或一项防御（护心、汲养、时之沙），其余是拾遗、故地指引等功能类效果。用来补没有体系镶嵌的空位。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['入口从 A3 改为 A 系收尾（`combo_a4`），按并入命中计算；条件越难满足，满足时的增伤越高。',
 '原包 53 项镶嵌里，大部分是给其他体系补效果（机械齿轮、裂变核心、塔尖导流、盐晶导流、灵魂震荡、贪婪之刺等），按体系转出或改为功能类；只有耐久、完整度的条目归并为材料属性。',
 '扭曲命运（对首领增伤并自伤）、纯净附加、地灵之诺、淬火与回火取消：前者绕开首领设计，后几项是工艺性的微调，收益不足以单列。',
 '原包的镶嵌物品多来自 Pasterdream、Soul Weapons、Born in Chaos、Art of Forging 等主包没有安装的模组。'])
w()
w('## 1. 词条'); w()
for t in ['- **刃缘。** A 系收尾的首个有效直击若打在攻击距离外侧三分之一，这一击伤害提高，4 秒一次。',
 '- **晶态。** 刀具耐久不低于 70% 时，升龙斩的首个有效直击伤害提高，6 秒一次。',
 '- **混沌。** A 系收尾的首个有效直击伤害提高，但每次在 50%–150% 之间随机，4 秒一次。',
 '- **护心（防御）。** B 系中段命中后 2 秒内，受到的下一次敌对直接伤害降低，5 秒一次。',
 '- **汲养（防御）。** A 系收尾的首个有效直击回复最大生命的 x%，20 秒一次。',
 '- **时之沙（防御，2.x 起）。** 按主动技能键开始记录；之后 4 秒内受到的敌对伤害，在记录结束时回复一半，最多最大生命的 x%。冷却 60 秒。',
 '- **功能类（不占份额）。** 拾遗：本人直击击杀的普通掉落吸入背包（末影珍珠）。故地指引（末影之眼）2026-12-03 移除。']: w(t)
w()
w('## 2. 效果与数值'); w()
w('三种增伤按条件满足的比例折算：刃缘 40%、晶态 70%、混沌 100%。表中是满足条件时那一击的增伤（A 系收尾招式倍率 0.69，升龙斩 0.85）。原星息（收刀后再拔刀）满足率太低，单次会远超上限，并入刃缘。'); w()
effects(d,[
('刃缘','镶嵌','8','E03 A 系收尾，外侧三分之一，4 秒','并入命中','1.05',v(R['刃缘'],'pct')),
('晶态','镶嵌','8','E12 升龙斩，耐久 ≥70%，6 秒','并入命中','1.05',v(R['晶态'],'pct')),
('混沌','镶嵌','8','E03 A 系收尾，4 秒','并入命中（50%–150% 随机）','0.90',v(R['混沌'],'pct')),
])
w()
w('**打磨**（晶态 I–V，每级 2 份）：每级晶态增伤 +'+v(R['晶态级'],'pct').replace(' | ','／')+'。用料 I 钻石、II 遗忆粒、III 大型控制水晶、IV 神门残片、V 宝石除杂剂（2026-12-03 实装时拟定）。'); w()
w('**防御**（镶嵌的防御份额 4）：'); w()
d.table(['效果','份额','效果','1 档','2 档','3 档','4 档'],[
 ['护心','防御 4','B 系中段命中后 2 秒内下一次敌对直接伤害 −',v(R['护心'],'pct')],
 ['汲养','防御 4','A 系收尾回复最大生命的 x%（20 秒一次）',v(R['汲养'],'pct')],
 ['时之沙','防御 4','回复记录期间伤害的一半，最多最大生命的 x%',v(R['时之沙'],'pct')]],['---','---:','---','---:','---:','---:','---:'])
w()
w('## 3. 材料词条表'); w()
M=[
('火药 `minecraft:gunpowder`','DLC 镶嵌材料','1.1','dlc3_socket','—','—','混沌 1 档',1,1),
('钻石','Tetra 与主包 `diamond`（刀条、刀镡见贯虹）','1.1.4','gem','—','—','晶态 1 档',1,0),
('下界石英 `minecraft:quartz`','DLC 镶嵌材料','1.3','dlc3_socket','—','—','刃缘 1 档',1,1),
('恶魂之泪 `minecraft:ghast_tear`','DLC 镶嵌材料','1.3','dlc3_socket','—','—','汲养 1 档',1,1),
('末影珍珠','Tetra `socket/ender_pearl`','1.1','socket','—','—','拾遗（功能类）',1,0),
('遗忆粒 `undergarden:forgotten_nugget`','DLC 镶嵌材料','2.2','dlc3_socket','—','—','刃缘 2 档；时之沙 2 档',2,1),
('御腐破片 `undergarden:utheric_shard`','DLC 镶嵌材料（御腐水晶在主包 1.2 的月球配方已出现，按 1.2 计）','1.2','dlc3_socket','—','—','混沌 1 档',1,1),
('闪耀蜜蜂结晶','主包 `glistering_honey_crystal`','3.1.2','gem','—','—','混沌 3 档',3,0),
('多面仙馔密酒','主包 `multifaceted_ambrosia`','3.2.3','gem','—','—','刃缘 3 档',3,0),
('合一碎片','主包 `unity_shard`','3.3.5','gem','—','—','汲养 3 档',3,0),
('大型控制水晶','主包 `large_control_crystal`','3.3.7','gem','—','—','晶态 3 档',3,0),
('神门残片','主包 `gate_fragment`（刀镡见幻影刃）','4.1.4','gem','—','—','刃缘 4 档',4,0),
('宝石除杂剂 `kubejs:astral_gem_cleanser`','DLC 镶嵌材料','4.2','dlc3_socket','—','—','晶态 4 档；时之沙 4 档',4,1),
]
mats_table(d,M,'镶嵌')
w()
w('一种镶嵌材料可以同时带一个输出词条和一个防御词条（如遗忆粒：刃缘与时之沙），两者都计入镶嵌位的份额。功能类词条不占份额。表中的材料都可升格（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 规则与上限'); w()
bullets(d,['**一个镶嵌位。** 每把刀只有一个镶嵌位，体系镶嵌（寒核、雷鸣、迷失等）与通用镶嵌互斥。',
 '**条件判定。** 刃缘按这一招实际碰撞距离判定；晶态读命中时的刀具耐久；星息的收刀按拔刀剑的收刀状态。',
 '**拾遗。** 只吸入本人直击击杀时新生成的普通掉落，背包满时留在原地，不改物品归属；首领掉落与任务奖励不吸。',
 '**单次上限。** 加成部分按单次上限判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）。'])
w()
w('## 5. 原材料定义的去向'); w()
w('原包 53 项镶嵌材料定义按下表落地。'); w()
X=[(112,'socket/memory_gem_0','3.2.3','归并刃缘（多面仙馔密酒）'),(495,'minecraft:amethyst_shard','1.1.3','转给雷霆体系：Tetra 紫水晶（镶嵌：雷鸣）'),
(498,'create:cogwheel','—','转给机械体系：归并青铜齿轮（镶嵌：机械之星）'),(499,'cataclysm:crystallized_coral_fragments','—','取消：晶化珊瑚取得阶段未核实，晶态由其他材料承担'),
(500,'cataclysm:crystallized_coral','—','取消（同上）'),(502,'quark:diamond_heart','1.1.4','归并护心（钻石）'),
(503,'minecraft:diamond','1.1.4','归并 Tetra 与主包钻石（镶嵌：晶态）'),(505,'minecraft:ender_eye','—','取消：故地指引 2026-12-03 移除'),
(506,'minecraft:ender_pearl','1.1','归并 Tetra 末影珍珠（拾遗）'),(509,'socket/ethereal_spirit','—','取消：灵魂震荡并入金属体系的护持'),
(510,'create:experience_nugget','—','取消：经验修复不另设'),(511,'socket/fang_charm','—','转给召唤援击体系：归并追击核心 I'),
(514,'socket/greed_gem_ex','—','取消：贪婪之刺增加掉落，影响主包经济'),(515,'socket/greed_gem','—','取消（同上）'),
(517,'minecraft:gunpowder','1.1','DLC 镶嵌材料：火药（混沌）'),(518,'socket/heart_of_ender','2.3','归并拾遗'),
(519,'cataclysm:lacrima','3.1.2','转给物理体系：主包泪宝石（镶嵌：重击）'),(523,'minecraft:nautilus_shell','3.3','转给渊海体系：鹦鹉螺壳（镶嵌：海之子）'),
(527,'create:polished_rose_quartz','1.3','归并下界石英（镶嵌）'),(529,'tetra:pristine_amethyst','1.1.3','归并刃缘 I'),
(530,'tetra:pristine_diamond','1.1.4','归并 Tetra 钻石（镶嵌）'),(533,'minecraft:redstone','—','转给机械体系（动力），不另设'),
(535,'socket/seedof_chaos','1.1','归并火药（混沌）'),(539,'undergarden:forgotten_nugget','2.2','DLC 镶嵌材料：遗忆粒（刃缘）'),
(541,'undergarden:utheric_shard','1.2','DLC 镶嵌材料：御腐破片（混沌）'),(542,'socket/transformative_flower','1.2','归并御腐破片'),
(549,'kubejs:ancient_star','3.2.3','归并主包多面仙馔密酒（刃缘；原星息并入）'),(552,'socket/demon_heart','1.3','归并恶魂之泪（汲养）'),
(553,'socket/dyedreamquartz','—','取消：击杀经验 +1 不另设'),(555,'alexscaves:fissile_core','—','转给瘟疫体系：归并辐照土星砂（迷失）'),
(556,'socket/fragment_of_eden','—','转给木柄体系：进身（功能类）'),(557,'minecraft:ghast_tear','1.3','DLC 镶嵌材料：恶魂之泪（汲养）'),
(562,'minecraft:nether_star','—','取消：回火是工艺性微调'),(565,'socket/protect_deck','2.2','归并护心'),
(567,'minecraft:quartz','1.3','DLC 镶嵌材料：下界石英（刃缘）'),(571,'socket/time_hourglass','2.2','归并遗忆粒（时之沙）'),
(576,'socket/withered_demon_heart','—','取消：凋零追加与瘟疫重复'),(577,'socket/twisted_heart','—','取消：扭曲命运'),
(578,'socket/pure_heart','—','取消：纯净附加与地灵之诺'),(579,'cloudy:flame_star','—','取消：淬火'),
(586,'socket/ancient_shard','—','转给石骨与矿晶体系：掠夺（原矿脉辨识，功能类）'),(591,'kubejs:eye_gem','3.3.7','归并大型控制水晶（晶态）'),
(593,'socket/halite_crystal','—','改为功能类：超载范围 +0.25 格（火焰体系）'),(596,'alexscaves:pearl','—','改为功能类：延锋（原横扫半径，见石骨与矿晶体系）'),
(598,'socket/pyrogenic_pylon_core','—','改为功能类：超载范围 +0.5 格（火焰体系，两者取高）'),(600,'socket/ruby','4.1.4','归并神门残片（刃缘）'),
(604,'socket/volcanic_core','—','取消：点燃延时与火焰体系重复'),(608,'socket/cosmic_heart','4.2','归并宝石除杂剂'),
(818,'cataclysm:crystallized_coral（重复定义）','—','同 500'),(819,'cataclysm:crystallized_coral_fragments（重复定义）','—','同 499'),
(821,'sodom_expansion:greed_gem（重复定义）','—','同 515'),(822,'sodom_expansion:greed_gem_ex（重复定义）','—','同 514'),
(823,'create:polished_rose_quartz（重复定义）','1.3','同 527')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[],[1])
w(f"通用镶嵌的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项（含功能类镶嵌与升格）。"); w()
w('## 6. 验收'); w()
bullets(d,['三种增伤镶嵌各在单体与群战中测一轮，按条件满足率核对平均收益与同份额的体系镶嵌相当。',
 '测拾遗不吸首领掉落、背包满时留地。',
 '测时之沙的记录、回复上限与冷却。'])
p=os.path.join(DOCS,'DLC3-通用刀镡镶嵌体系设计.md'); print(d.save(p), cnt)
for k in ['刃缘','晶态','混沌']: print(k,v(R[k],'pct'))
print(v(R['护心'],'pct'),v(R['汲养'],'pct'),v(R['时之沙'],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 刃缘：命中距离不小于触及的 2/3；晶态：主手刀耐久不低于 70%；混沌：增伤乘 50%–150% 的随机数（2026-12-03 作者定）。
# 护心没有材料承载（钻石只给晶态），不导出。时之沙用主动技能键（action = sands_of_time）。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
EFFECTS = [
 dict(id='socket_edge_rim', name='刃缘', source=('trait', 'edge_rim'), slots=['socket'], share=8, entry='E03', cooldown=4,
      kind='merge_hit', conditions=[{'type': 'target_far', 'fraction': 2 / 3}], params={'capped': True}, values=R['刃缘']),
 dict(id='socket_crystal_state', name='晶态', source=('trait', 'crystal_state'), slots=['socket'], share=8, entry='E12',
      cooldown=6, kind='merge_hit', conditions=[{'type': 'durability_above', 'min': 0.7}], params={'capped': True},
      values=R['晶态']),
 dict(id='socket_chaos', name='混沌', source=('trait', 'chaos'), slots=['socket'], share=8, entry='E03', cooldown=4,
      kind='merge_hit', params={'random_range': [0.5, 1.5], 'capped': True}, values=R['混沌']),
 dict(id='socket_nourish', name='汲养', source=('trait', 'nourish_draw'), slots=['socket'], share=4, defensive=True,
      entry='E03', cooldown=20, kind='heal', values=R['汲养']),
 dict(id='socket_sands', name='时之沙', source=('trait', 'sands_of_time'), slots=['socket'], share=4, defensive=True,
      cooldown=60, active=True, kind='active', params={'action': 'sands_of_time', 'window': 4}, values=R['时之沙']),
 dict(id='socket_scavenge', name='拾遗', source=('trait', 'scavenge'), share=0, kind='scavenge', values=ONE),
 dict(id='socket_hone_crystal', name='晶态打磨', source=('improvement', 'slashblade/dlc3_hone/crystal_state'), share=2,
      kind='merge_hit', merge_into='socket_crystal_state', params={'per_level': True}, values=R['晶态级']),
]
HONES = [dict(key='slashblade/dlc3_hone/crystal_state', name='晶态打磨', desc='晶态的增伤提高。')]
EN = {'slashblade/dlc3_hone/crystal_state': ('Crystal State Honing', 'Raises the Crystal State bonus.')}
HONE_LEVELS = {1: ('钻石', 1), 2: ('遗忆粒', 1), 3: ('大型控制水晶', 1), 4: ('神门残片', 1), 5: ('宝石除杂剂', 1)}

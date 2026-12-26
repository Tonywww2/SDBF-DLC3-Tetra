import os
from tpl import *
R={}
CORE={'追击':(0.2,1.10,'phys'),'掠空':(0.15,1.20,'elem'),'突袭':(0.2,1.05,'phys'),'咒术':(0.2,1.10,'magic')}
KIND={'phys':'Bp','elem':'B','magic':'Bm'}
R['招魂']=per_proc(10,0.2,1.05,'phys'); R['驱役4']=buff(4,1.0,0.6); R['驱役3']=buff(3,1.0,0.6); R['王魂']=buff(3,1.0,0.6)
R['翼龙']=only(per_proc(10,0.15,1.20,'phys'),'234'); R['翼龙级']=per_proc(2,0.15,1.20,'elem'); R['援击级']=per_proc(2,0.2,1.10,'elem')
R['守护']={g:x/0.15 for g,x in defense(6).items()}
d=Doc(); w=d.w
w('# DLC3 召唤援击体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。A 系起手储备一格援击，刀鞘装的援击核心在指定动作上放出援击；援击命中后，刀柄、刀鞘、刀镡上的驱役给一段全伤害加成。击杀还能攒招魂凭证，用 A 系收尾换一次单体援击。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['储备入口从 A2／B2 改为 A 系起手（`combo_a1`、`combo_a2`）。19 种召唤核心归为五组：追击（B 系收尾）、掠空（空中收尾）、突袭（迅冲斩）、咒术（SA）、守护（闪避成功），每组按施工料分 I–IV 档，原核心名保留为该组各档的外观与名称。',
 '原单轮 0.24 × B 的公共预算与增幅器上限取消，按份额计算；援击的结算方式随核心组（物理、元素、魔法）。',
 '驱役（王魂、刀柄刀鞘刀镡词条）改为援击命中后 3 秒的全伤害加成，不再加在援击本身上，避免一次援击过大。',
 '招魂球改为刀条词条**招魂**；翼龙灵魂改为血槽。',
 '原包的王魂、召唤核心多来自 Souls Weapons、Legendary Monsters 等主包没有安装的模组；改用 L_Ender\'s Cataclysm 的首领掉落（凋灵合金锭、恶兽犄角、腾炎锭、瓶中沙暴、末影合金块、咒魂锭）与古代灵魂、虚空核心。'])
w()
w('## 1. 循环'); w()
for t in ['1. **储备。** 鞘芯装援击核心时，A 系起手的首个有效直击储备 1 格援击，持续 8 秒，一把刀同时只留 1 格。',
 '2. **援击。** 核心指定的动作命中时消耗这一格，放出援击。玩家冷却 5 秒。核心、镶嵌的增幅、统御纹样和援击打磨的份额相加。',
 '3. **驱役。** 援击命中后 3 秒内全伤害提高；刀柄、刀鞘、刀镡与王魂（护甲镶嵌）的份额相加。',
 '4. **招魂（刀条）。** 直击击杀敌对生物时存 1 枚凭证（最多 2 枚），A 系收尾的首个有效直击消耗 1 枚，追加一次单体援击。',
 '5. **翼龙灵魂（血槽，2.x 起）。** 空中连段收尾时若有储备，消耗它放出一次定向掠击。',
 '6. **守护核心。** 闪避成功后 2.5 秒内，下一次受到的敌对直接伤害降低；不造成伤害。']: w(t)
w()
w('## 2. 效果与数值'); w()
w('援击核心每组列单装核心（10 份）和加满增幅、统御纹样（22 份）两种数值。驱役按援击后 3 秒窗口覆盖 60% 的输出时间计算。'); w()
rows=[]
names={'追击':'E07 B 系收尾','掠空':'E09 空中连段收尾','突袭':'E11 迅冲斩','咒术':'E13 SA 首个命中'}
st={'phys':'独立物理段','elem':'元素（风、冰）','magic':'魔法'}
for c,(f,k,t) in CORE.items():
    rows.append((f'{c}核心','鞘芯','10',names[c]+'，消耗储备，5 秒',st[t],f'{k:.2f}',v(per_proc(10,f,k,t),KIND[t])))
    rows.append((f'{c}核心＋增幅＋纹样','—','22','同上',st[t],f'{k:.2f}',v(only(per_proc(22,f,k,t),'234'),KIND[t])))
rows+=[
('招魂','刀条材料','10','E19 击杀存凭证，E03 A 系收尾消耗，5 秒','独立物理段','1.05',v(R['招魂'],'Bp')),
('驱役（每件）','刀柄、刀鞘材料','各 4','援击命中后 3 秒','增益窗口：全伤害 +x%','1.00',v(R['驱役4'],'pct')),
('驱役（每件）','刀镡材料','3','同上','同上','1.00',v(R['驱役3'],'pct')),
('王魂','护甲镶嵌（一枚生效）','3','并入驱役','同上','1.00',v(R['王魂'],'pct')),
('翼龙灵魂','血槽','10','E09 空中连段收尾，消耗储备','独立物理段','1.20',v(R['翼龙'],'Bp')),
]
effects(d,rows)
w()
w('增幅（镶嵌 8 份）与统御纹样 4 件（4 份）都并入当前核心。掠空、追击在 4.x 加满时触到单次上限，多出的部分转为 3 秒全伤害加成。'); w()
w('**打磨**（两条线选一；每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['援击 I–V','援击 +（每级，并入；表为追击核心）',v(R['援击级'])],
 ['翼龙 I–V','翼龙掠击 +（每级）',v(R['翼龙级'])]],['---','---','---:','---:','---:','---:'])
w()
w('**防御**：守护核心（鞘芯，防御 6 份），闪避成功后 2.5 秒内下一次敌对直接伤害 −'+v(R['守护'],'pct').replace(' | ','／')+'。'); w()
w('## 3. 材料词条表'); w()
M=[
('凋灵合金锭','主包 `witherite_ingot`（首领掉落）','1.1','metal','招魂 1 档','驱役 1 档','—',1,0),
('感应砖','主包 `refined_sentrite`','1.2.3','stone','—','—','增幅 1 档',1,0),
('远古金属','主包 `ancient_metal_ingot`','2.2.2','metal','招魂 2 档','驱役 2 档','—',2,0),
('虚空核心','主包 `void_core`','2.2.4','gem','—','驱役 2 档（镡）','增幅 2 档',2,0),
('古代灵魂','主包 `ancient_soul`','3.3.2','gem','招魂 3 档','驱役 3 档（镡）','增幅 3 档',3,0),
('咒魂锭 `cataclysm:cursium_ingot`','DLC 部件材料（诅咒之眼所在的霜原星章节）','4.1','metal','招魂 4 档','驱役 4 档','—',4,1),
('星界卢恩 `kubejs:astral_rune`','DLC 镶嵌材料','4.2','dlc3_socket','—','—','增幅 4 档',4,1),
]
mats_table(d,M,'镶嵌')
w()
w('镶嵌的增幅并入当前援击核心。表中的材料都可升格（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
w('五组核心都装在鞘芯，同一时刻只能装一组；各档的施工料决定档位，括号里是原召唤核心的名称，作为该档的外观。'); w()
C=[
('追击核心','鞘芯','凋灵合金锭 ＋ 骨块（凋零恶煞）','骸龙之骨 ＋ 遗魂头骨（魄攫圣骑）','古代灵魂 ＋ 回响碎片（坚守者）','咒魂锭 ＋ 古代灵魂',[1,2,3,4]),
('掠空核心','鞘芯','风锻板 ＋ 极光方块（沙丘哨兵、霜冻傀儡）','瓶中沙暴 ＋ 风锻板（远古遗魂、雪人）','风暴精华 ＋ 古代灵魂（斯库拉）','风暴氢晶 ＋ 咒魂锭',[1,2,3,4]),
('突袭核心','鞘芯','—','虚空核心 ＋ 末影珍珠（末影傀儡）','末影合金块 ＋ 古代灵魂（二轮傀儡）','咒魂锭 ＋ 末影合金块',[2,3,4]),
('咒术核心','鞘芯','凋灵合金锭 ＋ 紫晶石 ＋ 骨头（先驱者、凋零）','腾炎锭 ＋ 烈焰粉（焰魔）','古代灵魂 ＋ 腾炎锭（湮灭构造体）','咒魂锭 ×2（咒翼灵骸）',[1,2,3,4]),
('守护核心','鞘芯','感应砖 ＋ 紫晶石（界域戍卫）','恶兽犄角 ＋ 远古金属（下界合金巨兽）','末影合金块 ＋ 末地石（末影守卫）','咒魂锭 ＋ 泰坦二型复合锭',[1,2,3,4]),
('翼龙灵魂','血槽','—','虚空核心 ＋ 骸龙之骨','古代灵魂 ＋ 风暴精华','咒魂锭 ＋ 风暴氢晶',[2,3,4]),
('统御纹样','纹饰与套装','—','感应砖 ＋ 虚空核心','同 II ＋ 古代灵魂','同 II ＋ 咒魂锭着色',[2,3,4]),
('王魂','护甲镶嵌','骨头 ＋ 紫晶石','熔核炽铁 ＋ 凋灵合金锭','古代灵魂 ＋ 骑士金属锭','咒魂锭 ＋ 神门残片',[1,2,3,4]),
]
cons_table(d,C,['打磨（两条线共用用料）','打磨','I：凋灵合金锭','II：虚空核心','III：古代灵魂','IV：咒魂锭；V：星界卢恩'])
w()
w('首领掉落的阶段按主包任务里对应「之眼」所在的章节：恶兽犄角 1.3（巨兽之眼）、瓶中沙暴与遗魂头骨 2.1（沙漠之眼）、末影合金块 2.3（虚空之眼）、咒魂锭 4.1（诅咒之眼）。回响碎片按材料获取表为 3.2。'); w()
w('## 5. 规则与上限'); w()
bullets(d,['**储备。** 绑定玩家与刀；换刀、死亡、跨维度清除。派生伤害不能储备。',
 '**援击。** 只打有效命中点 5 格内的敌对生物，经过主包的目标、视线、护盾与免疫检查；表现为短时剑影或幻影刃，不生成实体召唤物。',
 '**招魂。** 练习靶、自己的召唤物和复制体的击杀不存凭证；凭证 30 秒过期。',
 '**单次上限。** 援击、招魂、翼龙按对均衡怪的有效伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B），超出部分转为 3 秒全伤害加成。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 32 项召唤材料定义按下表落地。'); w()
X=[(173,'lord_soul/lord_soul_dark','1.2','王魂 I'),(174,'lord_soul/lord_soul_purple','1.2','归并王魂 I'),
(175,'lord_soul/lord_soul_red','2.1.2','王魂 II'),(176,'lord_soul/lord_soul_rose','2.2','归并王魂 II'),
(177,'lord_soul/lord_soul_void','2.2.4','归并王魂 II'),(178,'lord_soul/lord_soul_white','3.3','王魂 III'),
(179,'lord_soul/lord_soul_day_stalker','4.1','王魂 IV'),(180,'lord_soul/lord_soul_night_prowler','4.1','归并王魂 IV'),
(338,'reagent/golem_orb','2.2.4','归并主包虚空核心（镶嵌：增幅）'),(524,'socket/orbofthe_summoner','1.1','归并主包凋灵合金锭（刀条：招魂）'),
(585,'socket/amber_curiosity','2.2','翼龙灵魂 II'),(657,'summoner_core/summoner_crystal_of_sandstorm','1.2.6','掠空核心 I（沙丘哨兵）'),
(658,'summoner_core/summoner_nature_crystal','2.2','归并追击核心 II（蔓生巨像）'),(659,'summoner_core/summoner_frozen_rune','1.2.6','归并掠空核心 I（霜冻傀儡）'),
(660,'summoner_core/summoner_corrupted_soul','2.1','归并追击核心 II（魄攫圣骑）'),(661,'summoner_core/summoner_sculk_heart','3.2','追击核心 III（坚守者）'),
(662,'summoner_core/summoner_ice_gauntlet','2.1','归并掠空核心 II（雪人）'),(663,'summoner_core/summoner_cursium_ingot','4.1','咒术核心 IV（咒翼灵骸）'),
(664,'summoner_core/summoner_withered_horn','1.1','追击核心 I（凋零恶煞）'),(665,'summoner_core/summoner_monochrome','1.2','归并咒术核心 I（凋零）'),
(666,'summoner_core/summoner_witherite_ingot','1.2','咒术核心 I（先驱者）'),(667,'summoner_core/summoner_monstrous_horn','2.2.2','守护核心 II（下界合金巨兽）'),
(668,'summoner_core/summoner_essence_of_the_storm','3.1.3','掠空核心 III（斯库拉）'),(669,'summoner_core/summoner_sandstorm_in_a_bottle','2.1','掠空核心 II（远古遗魂）'),
(670,'summoner_core/summoner_guardian_cube','1.2.3','守护核心 I（界域戍卫）'),(671,'summoner_core/summoner_ignitium_ingot','2.2.3','咒术核心 II（焰魔）'),
(672,'summoner_core/summoner_void_core','2.2.4','突袭核心 II（末影傀儡）'),(673,'summoner_core/summoner_enderite_block','2.3','守护核心 III（末影守卫）'),
(674,'summoner_core/summoner_portal_shard','3.3','咒术核心 III（湮灭构造体）'),(675,'summoner_core/summoner_refine_meror_metal_ingot','2.3','突袭核心 III（二轮傀儡）'),
(725,'trim_smithing_template/spirit_armor_trim_smithing_template','2.2.4','归并统御纹样 II'),(743,'upgrade_templates/slavery_supervisor_upgrade_smithing_template','2.2.4','统御纹样')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1,1])
w(f"召唤援击体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['2.x、3.x、4.x 各用追击、掠空、咒术三组核心各配一套援击配装（招魂刀条、驱役柄鞘镡、增幅、核心、翼龙灵魂、统御纹样、王魂、援击打磨），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '测储备的取得与消耗：一把刀只留一格，换刀清除。',
 '测咒术核心对高魔抗怪、追击与突袭核心对重甲怪的表现。',
 '测首领伤害免疫期间援击不结算、也不消耗储备。'])
p=os.path.join(DOCS,'DLC3-召唤援击体系设计.md'); print(d.save(p), cnt)
for c,(f,k,t) in CORE.items(): print(c, v(per_proc(10,f,k,t),KIND[t]), '|22|', v(per_proc(22,f,k,t),KIND[t]))
print('招魂',v(R['招魂'],'Bp'),'驱役4',v(R['驱役4'],'pct'),'翼龙',v(R['翼龙'],'Bp'),'守护',v(R['守护'],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 储备：鞘芯装四种援击核心之一时，A 系起手首中储备 1 格，8 秒，换刀、死亡、跨维度清除；援击、翼龙灵魂消耗它。
# 增幅、统御纹样 4 件、援击打磨按当前核心的频率与结算分别定价（表为追击核心），每种核心一条并入项，只有装着的那组生效。
# 掠空核心的伤害风、冰各一半（2026-12-02 作者定）。援击的表现是目标处的剑影粒子，不生成实体。
RESERVE = {'id': 'summon_reserve', 'amount': 1, 'max': 1, 'duration': 8, 'clear': ['death', 'dimension', 'blade'],
           'display': 'sdbf_dlc3_tetra:assist_reserve'}
TOKEN = {'id': 'summon_token', 'amount': 1, 'max': 2, 'duration': 30, 'clear': ['death', 'dimension'],
         'display': 'sdbf_dlc3_tetra:soul_token'}
CORES = {'追击': ('pursuit', 'E07', {'damage_type': 'physical'}),
         '掠空': ('skim', 'E09', {'damage_type': 'wind', 'split': {'damage_type': 'cold', 'ratio': 0.5}}),
         '突袭': ('raid', 'E11', {'damage_type': 'physical'}),
         '咒术': ('hex', 'E13', {'damage_type': 'magic', 'arm_seconds': 2})}
CORE_KEYS = [f'slashblade/dlc3_core/{CORES[c][0]}_core' for c in CORES]
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
def _inc(c, s):
    f, k, t = CORE[c]
    return per_proc(s, f, k, 'magic' if t == 'magic' else 'elem')
STRIKES = [f'summon_{CORES[c][0]}' for c in CORES] + ['summon_soul_call', 'summon_wyvern']
EFFECTS = [
 dict(id='summon_reserve', name='援击储备', source=('improvement', CORE_KEYS), share=0, entry='E02', kind='resource',
      params={'gain_resource': RESERVE}, values=ONE),
] + [
 dict(id=f'summon_{key}', name=f'{c}核心', source=('improvement', f'slashblade/dlc3_core/{key}_core'), share=10, entry=entry,
      cooldown=5, kind='derived_damage',
      params=dict(p, consume_resource='summon_reserve', resource_max=1, visual='sword'),
      values=per_proc(10, *CORE[c])) for c, (key, entry, p) in CORES.items()
] + [
 dict(id=f'summon_amplify_{key}', name=f'增幅（{c}）', source=('trait', 'amplify'), slots=['socket'], share=8,
      kind='derived_damage', merge_into=f'summon_{key}', values=_inc(c, 8)) for c, (key, _, _) in CORES.items()
] + [
 dict(id=f'summon_trim_{key}', name=f'统御纹样 4 件（{c}）', source=('set', 'dominion', 4), share=4, kind='derived_damage',
      merge_into=f'summon_{key}', values=only(_inc(c, 4), '234')) for c, (key, _, _) in CORES.items()
] + [
 dict(id=f'summon_hone_{key}', name=f'援击打磨（{c}）', source=('improvement', 'slashblade/dlc3_hone/assist'), share=2,
      kind='derived_damage', merge_into=f'summon_{key}', params={'per_level': True}, values=_inc(c, 2))
 for c, (key, _, _) in CORES.items()
] + [
 dict(id='summon_command', name='驱役', source=('trait', 'command'), slots=['handle_material', 'scabbard_material', 'tsuba_material'],
      share=4, kind='buff_window', params={'after': STRIKES, 'duration': 3}, values=R['驱役4']),
 dict(id='summon_king_soul', name='王魂', source=('improvement', 'armor/dlc3_armor_socket/king_soul'), share=3,
      kind='buff_window', merge_into='summon_command', params={'host_if_absent': True, 'single_per_body': True},
      values=R['王魂']),
 dict(id='summon_soul_token', name='招魂凭证', source=('trait', 'soul_call'), slots=['blade_material'], share=0, entry='E19',
      kind='resource', conditions=[{'type': 'source_melee'}], params={'gain_resource': TOKEN}, values=ONE),
 dict(id='summon_soul_call', name='招魂', source=('trait', 'soul_call'), slots=['blade_material'], share=10, entry='E03',
      cooldown=5, kind='derived_damage',
      params={'damage_type': 'physical', 'visual': 'sword', 'cost': {'id': 'summon_token', 'amount': 1}}, values=R['招魂']),
 dict(id='summon_wyvern', name='翼龙灵魂', source=('improvement', 'slashblade/dlc3_fuller/wyvern_soul'), share=10, entry='E09',
      kind='derived_damage',
      params={'damage_type': 'physical', 'visual': 'sword', 'consume_resource': 'summon_reserve', 'resource_max': 1},
      values=R['翼龙']),
 dict(id='summon_hone_wyvern', name='翼龙打磨', source=('improvement', 'slashblade/dlc3_hone/wyvern'), share=2,
      kind='derived_damage', merge_into='summon_wyvern', params={'per_level': True}, values=R['翼龙级']),
 dict(id='summon_guard_core', name='守护核心', source=('improvement', 'slashblade/dlc3_core/guard_core'), share=6,
      defensive=True, entry='E16', kind='guard', params={'window': 2.5}, values=R['守护']),
]
CONS = {
 '追击核心': dict(key='slashblade/dlc3_core/pursuit_core', desc='A 系起手储备 1 点援击储备，B 系收尾时放出追击。'),
 '掠空核心': dict(key='slashblade/dlc3_core/skim_core', desc='A 系起手储备 1 点援击储备，空中连段收尾时放出风与冰霜的掠击。'),
 '突袭核心': dict(key='slashblade/dlc3_core/raid_core', desc='A 系起手储备 1 点援击储备，迅冲斩时放出突袭。'),
 '咒术核心': dict(key='slashblade/dlc3_core/hex_core', desc='A 系起手储备 1 点援击储备，SA 命中时放出魔法援击。'),
 '守护核心': dict(key='slashblade/dlc3_core/guard_core', desc='闪避成功后不久，下一次受到的敌对伤害降低。'),
 '翼龙灵魂': dict(key='slashblade/dlc3_fuller/wyvern_soul', desc='有援击储备时，空中连段收尾消耗它放出一次掠击。'),
 '统御纹样': dict(key='armor/dlc3_trim/dominion', desc='统御纹样的纹饰。4 件时加强援击。'),
 '王魂': dict(key='armor/dlc3_armor_socket/king_soul', desc='加强驱役。护甲镶嵌的输出效果全身仅一枚生效。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/assist', name='援击打磨', desc='援击的伤害提高。'),
 dict(key='slashblade/dlc3_hone/wyvern', name='翼龙打磨', desc='翼龙灵魂的伤害提高。'),
]
HONE_LEVELS = {1: ('凋灵合金锭', 1), 2: ('虚空核心', 1), 3: ('古代灵魂', 1), 4: ('咒魂锭', 1), 5: ('星界卢恩', 1)}
EN = {
 'slashblade/dlc3_core/pursuit_core': ('Pursuit Core', 'A-combo openers store one Assist; B-combo finishers release a pursuit strike.'),
 'slashblade/dlc3_core/skim_core': ('Skimming Core', 'A-combo openers store one Assist; aerial combo finishers release a wind and frost sweep.'),
 'slashblade/dlc3_core/raid_core': ('Raid Core', 'A-combo openers store one Assist; Rapid Slash releases a raid.'),
 'slashblade/dlc3_core/hex_core': ('Hex Core', 'A-combo openers store one Assist; Slash Art hits release a magic assist.'),
 'slashblade/dlc3_core/guard_core': ('Guardian Core', 'Shortly after a successful dodge, the next hostile hit taken is reduced.'),
 'slashblade/dlc3_fuller/wyvern_soul': ('Wyvern Soul', 'With an Assist stored, aerial combo finishers spend it on a sweeping strike.'),
 'armor/dlc3_trim/dominion': ('Dominion Trim', 'Dominion trim. Four pieces strengthen Assists.'),
 'armor/dlc3_armor_socket/king_soul': ('King\'s Soul', 'Strengthens Command. Only one armor socket offense effect takes effect at a time.'),
 'slashblade/dlc3_hone/assist': ('Assist Honing', 'Raises Assist damage.'),
 'slashblade/dlc3_hone/wyvern': ('Wyvern Honing', 'Raises Wyvern Soul damage.'),
}

import os
from tpl import *
R={}; F=1/3
R['癫狂']=per_proc(10,F,0.95); R['狂热4']=per_proc(4,F,0.95); R['狂热3']=per_proc(3,F,0.95); R['蔓延']=per_proc(8,F,0.95)
R['合']=per_proc(10+15+8,F,0.95)
R['燃心']=per_proc(10,F,1.05,'true'); R['狂击']=per_proc(10,0.2,1.10); R['狂焰']=per_proc(10,0.2,1.05)
R['狂热级']=per_proc(2,F,0.95); R['燃心级']=per_proc(2,F,1.05,'true')
R={n:only(x,'234') for n,x in R.items()}   # 癫火从 2.x 开始，没有 1 档
d=Doc(); w=d.w
w('# DLC3 癫火体系设计'); w()
w('2026-12-02 由辐射体系改造。每次有效普攻给目标叠狂痕，叠满引发癫火爆发；刃形以自身生命为薪追加真实伤害，血槽按狂痕层数追击，鞘芯让 SA 命中的目标立刻叠满。主包带癫火伤害属性（`slashblade_sendims:frenzy_damage`）的材料按材料词条表直接带癫火词条；爆发同时给目标叠 SenDims 发狂值，与主包的癫火 SE、SA 配合。'); w()
w('**与原辐射体系的主要变化**'); w()
bullets(d,['辐射（C 系施加、三秒三跳）改为**狂痕**：每次有效普攻叠 1 层，满 6 层引发一次癫火爆发。入口从 C 系（`combo_c`）改为每击（E01），迅冲斩不再是兑现入口。',
 '辐照、辐射强度、续时改为**癫狂**（刀条）、**狂热**（刀柄、刀鞘、刀镡）、**蔓延**（镶嵌），份额都并入癫火爆发。',
 '熔炉改为刃形**燃心**（爆发时以玩家当前生命为代价追加真实伤害），撼地改为血槽**狂击**，射线改为鞘芯**狂焰**。',
 'DLC 伤害类型「辐射」改为「癫火」，结算方式仍为**元素**；燃心为**真实**。',
 '火焰体系的焚心材料（耐热金属、悲哀线圈、Xenorium 298、奇异物质尘、混沌核心）做刀柄、刀鞘或刀镡时的词条转到本体系。原辐射材料（荒原土、中子、钍锭、辐照土星砂、辐射零件组）与原包铀系条目并回[瘟疫体系](DLC3-瘟疫体系设计.md)。',
 '升格催化按升格表的「癫火」一行（奇异物质尘、混沌核心；四阶神门残片）。'])
w()
w('## 1. 循环'); w()
for t in ['1. **狂痕。** 装有任一癫火词条部件时，每次有效普攻给目标叠 1 层狂痕，最多 6 层；4 秒内没有新的叠层时清空。',
 '2. **癫火爆发。** 狂痕叠满 6 层时清空狂痕，对该目标造成一次癫火伤害。玩家冷却 3 秒；冷却中叠满的狂痕保留，冷却结束后的下一次有效普攻立即爆发。全身癫狂、狂热、蔓延和狂热打磨的份额相加。',
 '3. **蔓延（镶嵌）。** 份额并入爆发；爆发时把 3 层狂痕传给 4 格内最多 2 个敌人。爆发冷却按玩家计，传出的狂痕只让下一次爆发来得更早，不增加爆发次数。',
 '4. **燃心（刃形）。** 癫火爆发时扣除玩家当前生命的 3%，对同一目标追加一次真实伤害。玩家生命低于 30% 时不扣除，也不追加。',
 '5. **狂击（血槽）。** A 系收尾的首个有效直击打在带狂痕的目标上时，按层数追加癫火伤害（每层 1/6，满 6 层为全额），不清除狂痕。冷却 5 秒。',
 '6. **狂焰（鞘芯）。** SA 首个命中的目标受一次癫火伤害，狂痕立即叠满（下一次有效普攻按冷却规则爆发）。',
 '7. **发狂值联动。** 癫火爆发同时给目标叠 SenDims 发狂值，数值等于这次爆发的伤害。发狂值在 5 刻内不续就快速消退，所以只对装有主包癫火 SE 的刀有意义（SE 每击叠发狂，叠到目标最大生命时由 SenDims 引发发狂爆发）；这部分不计份额，约让发狂爆发提早 5%–10%。']: w(t)
w()
w('## 2. 效果与数值'); w()
w('爆发约每 3 秒一次（狂痕 6 次普攻约 1.5 秒叠满，受 3 秒冷却限制），频率按 1/3 次/秒计；叠层只需持续命中同一目标，k 取 0.95。燃心以自伤为代价，k 加 0.10。'); w()
effects(d,[
('癫狂','刀条材料','10','E01 每击叠狂痕，满 6 层爆发，3 秒','元素','0.95',v(R['癫狂'])),
('狂热（每件）','刀柄、刀鞘材料；缠带','各 4','并入爆发','元素','0.95',v(R['狂热4'])),
('狂热（每件）','刀镡材料','3','并入爆发','元素','0.95',v(R['狂热3'])),
('蔓延','镶嵌','8','并入爆发；传 3 层狂痕给 2 个敌人','元素','0.95',v(R['蔓延'])),
('爆发合计','—','33','癫狂＋狂热 4 件＋蔓延','元素','—',v(R['合'])),
('燃心','刃形','10','随爆发；扣 3% 当前生命','真实','1.05',v(R['燃心'])),
('狂击','血槽','10','E03 A 系收尾命中带狂痕目标，5 秒','元素，按层数','1.10',v(R['狂击'])),
('狂焰','鞘芯','10','E13 SA 首个命中','元素；目标狂痕叠满','1.05',v(R['狂焰'])),
])
w()
w('爆发合计低于单次上限；4.x 加满狂热打磨（V 级）后会触到上限，超出部分转为 3 秒全伤害加成。燃心与爆发是两次伤害，各自受单次上限约束。'); w()
w('**打磨**（两条线选一；I 级 1.x、II 级 2.x、III 级 3.x、IV–V 级 4.x 开放，每级 2 份；癫火从 2.x 开始，I 级只为逐级施工，没有数值）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['狂热 I–V','爆发伤害 +（每级，并入）',v(R['狂热级'])],
 ['燃心 I–V','燃心伤害 +（每级）',v(R['燃心级'])]],['---','---','---:','---:','---:','---:'])
w()
w('## 3. 材料词条表'); w()
w('部件的癫火词条按材料查表。主包材料不改属性和配方，材料自带的癫火伤害属性照常生效（只对主包癫火 SA、SE 起作用），DLC 词条另算。'); w()
M=[
('耐热金属','主包 `calorite`（刀条见金属）','2.1.2','metal','—','狂热 2 档','—',2,0),
('悲哀线圈','主包 `coil_of_sorrow`','2.2.3','metal','癫狂 2 档','狂热 2 档','—',2,0),
('Xenorium 298','主包 `xenorium_298`（刀条见火焰）','2.2.3','metal','—','狂热 2 档','—',2,0),
('奇异物质尘','主包 `bizarre_matter_dust`（镶嵌见火焰）','3.1.2','scale','癫狂 3 档（易碎）','狂热 3 档（鞘、镡）','—',3,0),
('混沌碎片 `draconicevolution:chaos_shard`','DLC 镶嵌材料','3.3','dlc3_socket','—','—','蔓延 3 档',3,1),
('混沌紫颂','主包异格 `alter_chorus`','3.3.9','misc','癫狂 3 档（易碎）','狂热 3 档（鞘、镡）','—',3,0),
('混沌核心','主包 `chaotic_core`（刀条、镶嵌见火焰）','3.3.9','gem','—','狂热 3 档（镡）','—',3,0),
]
mats_table(d,M)
w()
w('癫火从 2.x 开始，1.x 没有癫火材料。混沌碎片来自混沌守卫，主包里最早何时能稳定取得没有核实，按混沌核心的前置算 3.3：取得更晚只会推迟，不会让词条超出阶段。缠带位没有癫火材料。4.x 没有主包癫火材料，4.x 靠表中材料的升格（四阶催化为神门残片）和改造 IV 档。表中的材料都可升格（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('燃心','刃形','—','悲哀线圈 ×2 ＋ Xenorium 298','奇异物质尘 ×2 ＋ 悲哀线圈','神门残片 ＋ 奇异物质尘 ×2',[2,3,4]),
('狂击','血槽','—','耐热金属锭 ×2 ＋ 悲哀线圈','混沌紫颂 ＋ 耐热金属锭','神门残片 ＋ 混沌紫颂',[2,3,4]),
('狂焰','鞘芯','—','Xenorium 298 ×2 ＋ 烈焰粉','混沌碎片 ＋ 奇异物质尘','神门残片 ＋ 混沌核心',[2,3,4]),
]
cons_table(d,C,['打磨（两条线共用用料）','打磨','I：戴斯锭','II：悲哀线圈','III：奇异物质尘','IV：混沌核心；V：神门残片'])
w()
w('## 5. 规则与上限'); w()
bullets(d,['**狂痕。** 每个目标按玩家分别记录，多人各叠各的；爆发只清空自己的狂痕。派生伤害不叠狂痕。',
 '**燃心的自伤。** 直接扣生命，不走伤害结算，不受难度倍率、护甲和保护影响；生命低于 30% 时整段不触发。',
 '**单次上限。** 爆发、燃心、狂击、狂焰各自超过上限（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）时，超出部分转为 3 秒全伤害加成。',
 '**发狂值。** 只给目标叠，不给玩家自己叠；用 SenDims 的发狂值接口，由 SenDims 结算发狂爆发（眩晕、真实伤害、癫火伤害与癫火抗性属性）。',
 '**首领。** 首领保留本体护盾、锁血和免控；狂痕与爆发照常。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原辐射体系的定义与瘟疫转来的铀系条目已并回[瘟疫体系](DLC3-瘟疫体系设计.md)（见其第 6 节），下面两项落在本体系。'); w()
X=[(108,'gem/phobotite','2.2.4','归并狂焰 II（Xenorium 298）'),(583,'radiation_zone_reborn:radioactive_flame','2.2.3','归并狂焰 II（Xenorium 298）')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[2,2])
w(f"癫火体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['2.x、3.x、4.x 各配一套癫火成套配装（癫狂刀条、狂热柄鞘镡、蔓延、燃心、狂击、狂焰、对应打磨），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '测爆发冷却：冷却中叠满时保留狂痕，冷却结束后的下一击爆发；蔓延传出的狂痕不增加爆发次数。',
 '测燃心的自伤线（30%）在高难度下不会因难度倍率放大。',
 '装主包癫火 SE 时，记录有无本体系配装时发狂爆发的间隔，核对「提早 5%–10%」。'])
p=os.path.join(DOCS,'DLC3-癫火体系设计.md'); print(d.save(p), cnt)
for k in ['癫狂','合','燃心','狂击','狂焰']: print(k, v(R[k]))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 狂痕：每次有效普攻叠 1 层（每个目标按玩家），上限 6 层、4 秒不续则清空；装有任一癫火词条部件即生效。
# 爆发（after 狂痕叠层）：叠满时消耗狂痕，冷却中叠满的狂痕保留，冷却结束后的下一击再爆发；同时给目标叠 SenDims 发狂值（madness）。
FRENZY_TRAITS = ['frenzy', 'fervor', 'spread']
MARK = {'id': 'frenzy_mark', 'max': 6, 'duration': 4, 'clear': ['death', 'dimension']}
ONE = {'2': 1, '3': 1, '4': 1}
EFFECTS = [
 dict(id='frenzy_mark_hit', name='狂痕', source=('trait', FRENZY_TRAITS), share=0, entry='E01', first_hit_only=False,
      kind='mark', params={'apply_mark': MARK}, values=ONE),
 dict(id='frenzy_burst', name='癫狂：癫火爆发', source=('trait', 'frenzy'), slots=['blade_material'], share=10, cooldown=3,
      kind='derived_damage', conditions=[{'type': 'target_mark', 'id': 'frenzy_mark', 'min': 6}],
      params={'damage_type': 'frenzy', 'after': ['frenzy_mark_hit'], 'consume_mark': 'frenzy_mark', 'mark_max': 6,
              'madness': True}, values=R['癫狂']),
 dict(id='frenzy_fervor', name='狂热', source=('trait', 'fervor'),
      slots=['handle_material', 'scabbard_material', 'tsuba_material', 'wrap'], share=4, kind='derived_damage',
      merge_into='frenzy_burst', params={'host_if_absent': True}, values=R['狂热4']),
 dict(id='frenzy_spread', name='蔓延', source=('trait', 'spread'), slots=['socket'], share=8, kind='derived_damage',
      merge_into='frenzy_burst',
      params={'host_if_absent': True, 'merge_params': {'spread_mark': dict(MARK, stacks=3, radius=4, count=2)}},
      values=R['蔓延']),
 dict(id='frenzy_burning_heart', name='燃心', source=('improvement', 'slashblade/dlc3_edge/burning_heart'), share=10,
      kind='derived_damage', conditions=[{'type': 'health_above', 'min': 0.3}],
      params={'damage_type': 'true', 'after': ['frenzy_burst'],
              'self_damage': {'percent': 0.03, 'of': 'current', 'floor': 0.3}}, values=R['燃心']),
 dict(id='frenzy_strike', name='狂击', source=('improvement', 'slashblade/dlc3_fuller/frenzy_strike'), share=10, entry='E03',
      cooldown=5, kind='derived_damage', conditions=[{'type': 'target_mark', 'id': 'frenzy_mark', 'min': 1}],
      params={'damage_type': 'frenzy', 'scale_by_mark': {'id': 'frenzy_mark', 'max': 6}}, values=R['狂击']),
 dict(id='frenzy_flame', name='狂焰', source=('improvement', 'slashblade/dlc3_core/frenzy_flame'), share=10, entry='E13',
      kind='derived_damage', params={'damage_type': 'frenzy', 'arm_seconds': 2, 'apply_mark': dict(MARK, stacks=6)},
      values=R['狂焰']),
 dict(id='frenzy_hone_fervor', name='狂热打磨', source=('improvement', 'slashblade/dlc3_hone/fervor'), share=2,
      kind='derived_damage', merge_into='frenzy_burst', params={'per_level': True}, values=R['狂热级']),
 dict(id='frenzy_hone_heart', name='燃心打磨', source=('improvement', 'slashblade/dlc3_hone/burning_heart'), share=2,
      kind='derived_damage', merge_into='frenzy_burning_heart', params={'per_level': True}, values=R['燃心级']),
]
CONS = {
 '燃心': dict(key='slashblade/dlc3_edge/burning_heart', desc='癫火爆发时消耗少量当前生命值，对同一目标追加真实伤害；生命值过低时不触发。'),
 '狂击': dict(key='slashblade/dlc3_fuller/frenzy_strike', desc='A 系收尾命中带狂痕的目标时，按狂痕层数追加癫火伤害。'),
 '狂焰': dict(key='slashblade/dlc3_core/frenzy_flame', desc='SA 命中的目标受到癫火伤害，狂痕立即叠满。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/fervor', name='狂热打磨', desc='癫火爆发的伤害提高。'),
 dict(key='slashblade/dlc3_hone/burning_heart', name='燃心打磨', desc='燃心的伤害提高。'),
]
HONE_LEVELS = {1: ('戴斯锭', 1), 2: ('悲哀线圈', 1), 3: ('奇异物质尘', 1), 4: ('混沌核心', 1), 5: ('神门残片', 1)}
EN = {
 'slashblade/dlc3_edge/burning_heart': ('Burning Heart', 'Frenzy bursts cost a little current health to add true damage to the same target; does not trigger at low health.'),
 'slashblade/dlc3_fuller/frenzy_strike': ('Frenzied Strike', 'A-combo finishers on a target with Frenzy Marks add frenzy damage by mark count.'),
 'slashblade/dlc3_core/frenzy_flame': ('Frenzied Flame', 'Targets hit by a Slash Art take frenzy damage and their Frenzy Marks fill at once.'),
 'slashblade/dlc3_hone/fervor': ('Fervor Honing', 'Raises Frenzy Burst damage.'),
 'slashblade/dlc3_hone/burning_heart': ('Burning Heart Honing', 'Raises Burning Heart damage.'),
}

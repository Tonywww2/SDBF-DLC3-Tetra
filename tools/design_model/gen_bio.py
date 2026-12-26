import os
from tpl import *
R={}; F=0.25
inc=lambda s: per_proc(s,F,1.15,'elem')
R['活体刃']=per_proc(10,F,1.15,'phys'); R['恶性刃']=only(per_proc(10,F,1.25,'phys'),'234'); R['血肉4']=inc(4); R['血肉3']=inc(3)
R['合']=per_proc(21,F,1.15,'phys')
R['孔腔']=buff(10,1.10,0.8); R['活化']=only(buff(10,1.25,0.2),'234'); R['原初']=buff(8,1.25,0.2); R['狂乱']=only(buff(7,1.15,0.8),'234')
R['活体级']=inc(2); R['祭炼级']=buff(2,1.25,0.2)
R['活化生命']=only({g:x/0.2 for g,x in defense(6).items()},'234')
R['支架']={g:x*0.05*5 for g,x in defense(6.25).items()}
R['以太']=only({g:x/0.15 for g,x in defense(2).items()},'234')
R['吸收']=only({g:x*0.05*30 for g,x in defense(10).items()},'234')
d=Doc(); w=d.w
w('# DLC3 活体与血肉重铸体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。击杀和进食积攒营养，A 系 EX 收尾付营养用活体刃撕咬；刀鞘的原初温床付营养进入活化，短时间全伤害提高、最大生命提高。活体护甲用营养回血。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['营养的来源从「工作台喂食」改为**击杀**（每次 +8）与**进食**（每恢复 1 点饥饿值 +1），工作台喂食取消；营养上限 100，原初核心 +20。',
 '活体刃的兑现从 A3 改为 A 系 EX 收尾（`combo_a4_ex`、`combo_a5ex`），每次付 8 营养，独立物理段。',
 '原每次 0.35 × B 的公共上限取消，按份额计算；原初气息、修格斯、深渊利刃、糖果支线并入活体刃、恶性刃与活化，不再单列。',
 '血清精简为四种（狂乱、吸收、治愈、净化），装在锻核位的活体核心；配种兴奋剂、巨化、缩小血清取消。',
 '原包的活体物品来自 Biomancy、Lender\'s Delight、Sodom Expansion，主包都没有安装；改用暮色森林、深境、黄蜂领域、泰坦的肉类与生物材料。'])
w()
w('## 1. 循环'); w()
for t in ['1. **营养。** 装有任一活体部件、活体护甲或活体核心时，击杀 +8 营养，进食每恢复 1 点饥饿值 +1 营养，上限 100。换装截断到新上限。',
 '2. **活体刃（刃形）。** A 系 EX 收尾的首个有效直击付 8 营养，撕咬目标一次（独立物理段）。营养不足时不触发，原招照常。全身血肉的份额并入撕咬。',
 '3. **恶性刃（刃形二选一，2.x 起）。** 同活体刃，每次另扣 1 点饱食度，伤害更高；饱食度低于 6 时不触发。',
 '4. **孔腔（血槽）。** 撕咬时另付 4 营养，目标 4 秒内受到的全部伤害提高。',
 '5. **活化（鞘芯原初温床，2.x 起）。** 蹲下释放 SA 时付 24 营养进入活化 12 秒：全伤害提高，最大生命提高。冷却 60 秒。镶嵌的原初核心与祭炼打磨的份额并入活化。']: w(t)
w()
w('## 2. 效果与数值'); w()
w('血肉、活体刃打磨是加在撕咬上的部分；活化按 12 秒÷60 秒的覆盖率折算。'); w()
effects(d,[
('活体刃：撕咬','刃形','10','E04 A 系 EX 收尾，付 8 营养','独立物理段','1.15',v(R['活体刃'],'Bp')),
('恶性刃','刃形（二选一）','10','同上，另扣 1 饱食度','独立物理段','1.25',v(R['恶性刃'],'Bp')),
('血肉（每件）','刀鞘材料；缠带','各 4','并入撕咬','—','1.15',v(R['血肉4'])),
('血肉','刀镡材料','3','并入撕咬','—','1.15',v(R['血肉3'])),
('撕咬合计','—','21','活体刃＋血肉 3 件','独立物理段','—',v(R['合'],'Bp')),
('孔腔','血槽','10','撕咬时另付 4 营养，4 秒','减益：目标受到的全伤害 +x%','1.10',v(R['孔腔'],'pct')),
('活化','鞘芯','10','蹲下 SA，付 24 营养，12 秒，60 秒冷却','增益窗口：全伤害 +x%','1.25',v(R['活化'],'pct')),
('原初核心','镶嵌','8','并入活化；营养上限 +20','同上','1.25',v(R['原初'],'pct')),
('狂乱血清','锻核：活体核心','7','撕咬后 4 秒','增益窗口：全伤害 +x%','1.15',v(R['狂乱'],'pct')),
])
w()
w('原初核心在 1.x 没有温床可并入，1 档只提供营养上限。'); w()
w('**打磨**（两条线选一；每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['活体 I–V','撕咬 +（每级，并入）',v(R['活体级'])],
 ['祭炼 I–V','活化 +（每级）',v(R['祭炼级'],'pct')]],['---','---','---:','---:','---:','---:'])
w()
w('**防御**：'); w()
d.table(['效果','配装位','份额','效果','1 档','2 档','3 档','4 档'],[
 ['活化','鞘芯','防御 6','活化期间最大生命 +',v(R['活化生命'],'pct')],
 ['活体支架','甲片强化（每件）','防御 6.25','营养不少于 20 时每 5 秒回复最大生命的 x%（耗 1 营养）',v(R['支架'],'pct')],
 ['以太防护','护甲镶嵌（一枚生效）','防御 2','生命低于 30% 时受到的近战伤害 −（每次付 2 营养）',v(R['以太'],'pct')],
 ['吸收或治愈血清','锻核：活体核心（与狂乱三选一）','防御 10','每 30 秒的首次撕咬获得最大生命 x% 的吸收护盾，或回复 x%',v(R['吸收'],'pct')]],['---','---','---:','---','---:','---:','---:','---:'])
w()
w('**活体核心**（锻核位的模块化饰品，用随包的 Tetra JS 注册）：外壳、血清槽、消化器三个模块，外壳定档：受祝福的紫水晶蟹肉（II）、生命精华（III）、多磷腈辅酶（IV）。血清槽四选一——狂乱（裂隙使者肉）、吸收（金苹果）、治愈（闪烁的西瓜片）、净化（牛奶桶；撕咬时清除一种有害状态，功能类）；吸收与治愈每 30 秒的首次撕咬生效。消化器（生牛头人肉与发酵蛛眼）使进食回营养 +50%。成品配方给 II 档外壳与狂乱血清。模块用料为 2026-12-02 实装时拟定。'); w()
w('## 3. 材料词条表'); w()
w('活体材料多为 skin 类别，只能做刀鞘、刀镡、镶嵌与缠带；没有刀柄和刀条材料。'); w()
M=[
('生牛头人肉 `twilightforest:raw_meef`','DLC 刀鞘、刀镡与缠带材料（暮色森林）','1.2','skin','—','血肉 1 档（鞘、镡）','血肉 1 档（缠带）',1,1),
('九头蛇肉排 `twilightforest:hydra_chop`','DLC 镶嵌材料（暮色森林九头蛇）','1.2.4','dlc3_socket','—','—','原初核心 1 档',1,1),
('受祝福的紫水晶蟹肉 `cataclysm:blessed_amethyst_crab_meat`','DLC 刀鞘、刀镡与缠带材料','2.1','skin','—','血肉 2 档（鞘、镡）','血肉 2 档（缠带）',2,1),
('裂隙使者肉 `midnight:rifter_flesh`','DLC 镶嵌材料（深境三层）','2.2','dlc3_socket','—','—','原初核心 2 档',2,1),
('生命精华 `the_bumblezone:essence_life`','DLC 镶嵌材料','3.2','dlc3_socket','—','—','原初核心 3 档',3,1),
('宇宙蠕虫 `dog:cosmic_worm`','DLC 刀鞘、刀镡与缠带材料（泰坦）','4.1','skin','—','血肉 4 档（鞘、镡）','血肉 4 档（缠带）',4,1),
('多磷腈辅酶 `titan_moon:polyphosphazene_coenzyme`','DLC 镶嵌材料','4.1','dlc3_socket','—','—','原初核心 4 档',4,1),
]
mats_table(d,M)
w()
w('3.x 没有血肉材料，3.x 的血肉靠 1.x、2.x 材料的升格。表中的材料都可升格（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('活体刃','刃形','生牛头人肉 ×2 ＋ 组织样本 ＋ 线','受祝福的紫水晶蟹肉 ＋ 腐化晶莲','生命精华 ＋ 裂隙使者肉 ×2','宇宙蠕虫 ＋ 多磷腈辅酶',[1,2,3,4]),
('恶性刃','刃形','—','裂隙使者肉 ＋ 腐化晶莲 ＋ 蜘蛛眼','生命精华 ＋ 腐化晶莲','宇宙蠕虫 ＋ 咒魂锭',[2,3,4]),
('孔腔','血槽','九头蛇肉排 ＋ 骨块','裂隙使者肉 ＋ 遗忆粒 ×4','生命精华 ＋ 骨块','多磷腈辅酶 ＋ 宇宙蠕虫',[1,2,3,4]),
('原初温床（活化）','鞘芯','—','腐化晶莲 ＋ 晶核莲 ＋ 裂隙使者肉','生命精华 ×2 ＋ 腐化晶莲','多磷腈辅酶 ＋ 生命精华',[2,3,4]),
('活体支架','甲片强化','生牛头人肉 ＋ 皮革','受祝福的紫水晶蟹肉 ＋ 皮革','生命精华 ＋ 皮革','宇宙蠕虫 ＋ 托林纤维',[1,2,3,4]),
('以太防护','护甲镶嵌','—','遗忆锭 ＋ 神能晶片','古代灵魂 ＋ 生命精华','氮质体膜片 ＋ 宇宙蠕虫',[2,3,4]),
]
cons_table(d,C,['打磨（两条线共用用料）','打磨','I：生牛头人肉','II：裂隙使者肉','III：生命精华','IV：宇宙蠕虫；V：多磷腈辅酶'])
w()
w('## 5. 规则与上限'); w()
bullets(d,['**营养。** 每名玩家一份，由服务器管理；死亡清零，跨维度保留。营养只能从击杀与进食取得，不能用物品直接兑换。',
 '**撕咬。** 每次 EX 收尾最多一次；与孔腔同次付费。营养不足 8 时整个兑现取消，不扣营养。',
 '**活化。** 结束时最大生命恢复原值，当前生命按比例截断，不会因此致死。',
 '**单次上限。** 撕咬按对均衡怪扣护甲后的伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B），超出部分转为 3 秒全伤害加成。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 31 项活体材料定义按下表落地。'); w()
X=[(47,'fibre/malignant_flesh_veins','1.2','归并生牛头人肉（缠带：血肉）'),(228,'metal/adam_ingot','2.2','归并祭炼打磨 II 用料'),
(276,'metal/etherium_ingot','2.2','以太防护 II'),(439,'sheet/etherium_sheet','3.x','归并以太防护 III'),
(445,'shi_wu/amethyst_crab_sandwich','2.1','取消：进食直接回营养，不再单设食物'),(447,'shi_wu/maledictus_heart_stew','4.1','归并恶性刃 IV（咒魂锭）'),
(448,'easy_villagers:villager','—','原包隐藏或测试定义，不进入生存'),(449,'shi_wu/cooked_netherite_monstrosity_meat','—','取消：熔壳护持与火焰体系的耐热内衬重复'),
(450,'shi_wu/glazed_remnant_skull','2.1','归并活体支架 II'),(451,'shi_wu/ignis','—','取消：烈焰烙印与火焰体系重复'),
(453,'shi_wu/shi_wu','—','原包测试定义，不进入生存'),(528,'socket/primordial_core','2.2','DLC 镶嵌材料：裂隙使者肉（原初核心）'),
(694,'toulu/adam_head','2.2','归并祭炼打磨 II 用料'),(781,'biomancy:bio_lab','1.1','活体核心的血清槽'),
(782,'biomancy:digester','1.1','归并活体核心（消化器：进食回营养 +50%）'),(783,'biomancy:primordial_cradle','2.2','原初温床 II'),
(784,'xuerou/flesh_ingot','2.1','归并活体刃 II'),(785,'biomancy:living_flesh','1.2','活体刃 I'),
(786,'biomancy:malignant_flesh','2.2','恶性刃 II'),(787,'biomancy:primal_flesh','2.1','归并活体刃 II'),
(788,'biomancy:primal_orifice','2.2','孔腔 II'),(789,'biomancy:etherium_fresh','4.1','归并以太防护 IV'),
(790,'biomancy:absorption_boost','2.1','吸收血清'),(791,'biomancy:breeding_stimulant','—','取消'),
(792,'biomancy:cleansing_serum','2.1','净化血清'),(793,'biomancy:enlargement_serum','—','取消：不做体型改变'),
(794,'biomancy:frenzy_serum','2.2','狂乱血清'),(795,'biomancy:healing_additive','2.1','治愈血清'),
(796,'biomancy:shrinking_serum','—','取消：不做体型改变'),(797,'biomancy:unstable_compound','2.2','归并狂乱血清'),
(798,'biomancy:potion_serum（殊死之心）','4.x','归并吸收血清')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1,1])
w(f"活体与血肉重铸体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['2.x、3.x、4.x 各配一套活体成套配装（活体刃或恶性刃、血肉鞘镡缠带、原初核心、孔腔、原初温床、活体支架、活体核心），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '测营养收支：连续清怪时击杀与进食能否维持每 4 秒一次撕咬；首领战中营养耗尽后的表现。',
 '测活化结束时的最大生命回落不会致死。'])
p=os.path.join(DOCS,'DLC3-活体与血肉重铸体系设计.md'); print(d.save(p), cnt)
print('撕咬',v(R['活体刃'],'Bp'),'合',v(R['合'],'Bp')); print('孔腔',v(R['孔腔'],'pct'),'活化',v(R['活化'],'pct'),'狂乱',v(R['狂乱'],'pct')); print(v(R['活化生命'],'pct'),v(R['支架'],'pct'),v(R['以太'],'pct'),v(R['吸收'],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 营养：击杀 +8、进食每点饥饿值 +1（消化器 +50%），上限 100（原初核心 +20），死亡清零、跨维度保留、不衰减。
# 各效果按固定数付营养（cost），不够就不触发；营养 8–11 时撕咬照常、孔腔不触发（2026-12-02 作者定）。
# 同一 tick 的几个营养来源只加一次（gain_resource.interval = 1）。
NUTRIENT = {'id': 'bio_nutrient', 'amount': 8, 'max': 100, 'interval': 1, 'persistent': True, 'clear': ['death'],
            'display': 'sdbf_dlc3_tetra:nutrient'}
CORE = 'sdbf_dlc3_tetra:living_core'
LIVING_IMPS = ['slashblade/dlc3_edge/living_blade', 'slashblade/dlc3_edge/malignant_blade', 'slashblade/dlc3_fuller/orifice',
               'slashblade/dlc3_core/primal_cradle', 'armor/dlc3_plate/living_frame', 'armor/dlc3_armor_socket/ether_guard']
BITES = ['bio_bite', 'bio_malignant']
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
SOURCES = [('trait', ['flesh', 'primal_core']), ('improvement', LIVING_IMPS), ('item', CORE)]
EFFECTS = [
 dict(id=f'bio_nutrient_kill_{i}', name='营养（击杀）', source=src, share=0, entry='E19', kind='resource',
      params={'gain_resource': NUTRIENT}, values=ONE) for i, src in enumerate(SOURCES)
] + [
 dict(id=f'bio_nutrient_eat_{i}', name='营养（进食）', source=src, share=0, kind='gain_on_eat',
      params={'gain_resource': dict(NUTRIENT, amount=1)}, values=ONE) for i, src in enumerate(SOURCES)
] + [
 dict(id='bio_bite', name='活体刃：撕咬', source=('improvement', 'slashblade/dlc3_edge/living_blade'), share=10, entry='E04',
      kind='derived_damage', params={'damage_type': 'physical', 'cost': {'id': 'bio_nutrient', 'amount': 8}},
      values=R['活体刃']),
 dict(id='bio_malignant', name='恶性刃', source=('improvement', 'slashblade/dlc3_edge/malignant_blade'), share=10,
      entry='E04', kind='derived_damage', conditions=[{'type': 'food_level', 'min': 6}],
      params={'damage_type': 'physical', 'cost': {'id': 'bio_nutrient', 'amount': 8}, 'food_cost': 1}, values=R['恶性刃']),
 dict(id='bio_flesh', name='血肉', source=('trait', 'flesh'), slots=['scabbard_material', 'tsuba_material', 'wrap'], share=4,
      kind='derived_damage', merge_into=','.join(BITES), values=R['血肉4']),
 dict(id='bio_orifice', name='孔腔', source=('improvement', 'slashblade/dlc3_fuller/orifice'), share=10, kind='vulnerable',
      params={'after': BITES, 'duration': 4, 'cost': {'id': 'bio_nutrient', 'amount': 4}}, values=R['孔腔']),
 dict(id='bio_activation', name='原初温床：活化', source=('improvement', 'slashblade/dlc3_core/primal_cradle'), share=10,
      entry='E13', cooldown=60, kind='buff_window', conditions=[{'type': 'crouching'}],
      params={'duration': 12, 'display': 'sdbf_dlc3_tetra:vitalize', 'cost': {'id': 'bio_nutrient', 'amount': 24}},
      values=R['活化']),
 dict(id='bio_activation_health', name='活化：最大生命值', source=('improvement', 'slashblade/dlc3_core/primal_cradle'), share=6,
      defensive=True, kind='attribute_window',
      params={'after': ['bio_activation'], 'attribute': 'minecraft:generic.max_health', 'operation': 'multiply_base',
              'duration': 12}, values=R['活化生命']),
 dict(id='bio_primal_core', name='原初核心', source=('trait', 'primal_core'), slots=['socket'], share=8, kind='buff_window',
      merge_into='bio_activation', values=R['原初']),
 dict(id='bio_primal_core_capacity', name='原初核心：营养上限', source=('trait', 'primal_core'), slots=['socket'], share=0,
      kind='modifier', params={'target': 'bio_nutrient', 'param': 'resource_max', 'add': 20}, values=ONE),
 dict(id='bio_frame', name='活体支架', source=('improvement', 'armor/dlc3_plate/living_frame'), share=6.25, defensive=True,
      kind='periodic_heal', params={'interval': 5, 'min_resource': {'id': 'bio_nutrient', 'min': 20},
                                    'cost': {'id': 'bio_nutrient', 'amount': 1}}, values=R['支架']),
 dict(id='bio_ether_guard', name='以太防护', source=('improvement', 'armor/dlc3_armor_socket/ether_guard'), share=2,
      defensive=True, kind='defense', conditions=[{'type': 'low_health', 'below': 0.3}],
      params={'categories': ['melee'], 'cost': {'id': 'bio_nutrient', 'amount': 2}, 'single_per_body': True},
      values=R['以太']),
 dict(id='bio_serum_frenzy', name='狂乱血清', source=('item', CORE + '#living_serum/frenzy'), share=7, kind='buff_window',
      params={'after': BITES, 'duration': 4}, values=R['狂乱']),
 dict(id='bio_serum_absorption', name='吸收血清', source=('item', CORE + '#living_serum/absorption'), share=10,
      defensive=True, cooldown=30, kind='shield', params={'after': BITES, 'duration': 10}, values=R['吸收']),
 dict(id='bio_serum_healing', name='治愈血清', source=('item', CORE + '#living_serum/healing'), share=10, defensive=True,
      cooldown=30, kind='heal', params={'after': BITES}, values=R['吸收']),
 dict(id='bio_serum_cleansing', name='净化血清', source=('item', CORE + '#living_serum/cleansing'), share=0, kind='cleanse',
      params={'after': BITES}, values=ONE),
 dict(id='bio_digester', name='消化器', source=('item', CORE), share=0, kind='modifier',
      params={'target': 'bio_nutrient', 'param': 'eat_bonus', 'add': 0.5}, values=ONE),
 dict(id='bio_hone_living', name='活体打磨', source=('improvement', 'slashblade/dlc3_hone/living'), share=2,
      kind='derived_damage', merge_into=','.join(BITES), params={'per_level': True}, values=R['活体级']),
 dict(id='bio_hone_sacrifice', name='祭炼', source=('improvement', 'slashblade/dlc3_hone/sacrifice'), share=2,
      kind='buff_window', merge_into='bio_activation', params={'per_level': True}, values=R['祭炼级']),
]
CONS = {
 '活体刃': dict(key='slashblade/dlc3_edge/living_blade', desc='A 系 EX 收尾消耗 8 点营养撕咬目标；营养不足时不触发。'),
 '恶性刃': dict(key='slashblade/dlc3_edge/malignant_blade', desc='A 系 EX 收尾消耗 8 点营养与 1 点饱食度撕咬目标；饱食度低于 6 时不触发。'),
 '孔腔': dict(key='slashblade/dlc3_fuller/orifice', desc='撕咬时额外消耗 4 点营养，使目标短时间内受到的伤害提高。'),
 '原初温床（活化）': dict(key='slashblade/dlc3_core/primal_cradle', name='原初温床',
                    desc='潜行释放 SA 时消耗 24 点营养进入活化：伤害与最大生命值提高。'),
 '活体支架': dict(key='armor/dlc3_plate/living_frame', desc='营养充足时每 5 秒消耗 1 点营养回复生命值。'),
 '以太防护': dict(key='armor/dlc3_armor_socket/ether_guard', desc='生命值较低时，每次受到近战伤害消耗 2 点营养降低所受伤害。同名护甲镶嵌全身仅一枚生效。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/living', name='活体打磨', desc='撕咬的伤害提高。'),
 dict(key='slashblade/dlc3_hone/sacrifice', name='祭炼', desc='活化的增伤提高。'),
]
HONE_LEVELS = {1: ('生牛头人肉', 1), 2: ('裂隙使者肉', 1), 3: ('生命精华', 1), 4: ('宇宙蠕虫', 1), 5: ('多磷腈辅酶', 1)}
ITEMS = {'金苹果': 'minecraft:golden_apple', '闪烁的西瓜片': 'minecraft:glistering_melon_slice', '牛奶桶': 'minecraft:milk_bucket',
         '发酵蛛眼': 'minecraft:fermented_spider_eye'}
# 活体核心（锻核位的模块化饰品）：外壳定档，血清槽四选一，消化器加进食营养
ACCESSORY = dict(item=CORE, name='活体核心', curios_slot='forge_heart',
 desc='锻核饰品。撕咬时按血清提供增益、护盾、回复或净化；进食回复更多营养。',
 modules=[
  dict(slot='living_core/shell', name='外壳', x=3, y=-1, variants=[
      dict(key='crab_meat', name='受祝福的紫水晶蟹肉', items=[('受祝福的紫水晶蟹肉', 1)], tier=2),
      dict(key='essence_life', name='生命精华', items=[('生命精华', 1)], tier=3),
      dict(key='coenzyme', name='多磷腈辅酶', items=[('多磷腈辅酶', 1)], tier=4)]),
  dict(slot='living_core/serum', name='血清槽', x=-13, y=-1, variants=[
      dict(key='frenzy', name='狂乱血清', items=[('裂隙使者肉', 1)], stage=2),
      dict(key='absorption', name='吸收血清', items=[('金苹果', 1)], stage=2),
      dict(key='healing', name='治愈血清', items=[('闪烁的西瓜片', 1)], stage=2),
      dict(key='cleansing', name='净化血清', items=[('牛奶桶', 1)], stage=2)]),
  dict(slot='living_core/digester', name='消化器', x=3, y=19, variants=[
      dict(key='meef', name='消化器', items=[('生牛头人肉', 1), ('发酵蛛眼', 1)], stage=1)]),
 ])
EN = {
 'slashblade/dlc3_edge/living_blade': ('Living Blade', 'A-combo EX finishers spend 8 Nutrients to bite the target; does nothing without enough Nutrients.'),
 'slashblade/dlc3_edge/malignant_blade': ('Malignant Blade', 'A-combo EX finishers spend 8 Nutrients and 1 hunger to bite the target; does nothing below 6 hunger.'),
 'slashblade/dlc3_fuller/orifice': ('Orifice', 'Bites spend 4 more Nutrients to make the target take more damage for a short time.'),
 'slashblade/dlc3_core/primal_cradle': ('Primal Cradle', 'Sneak and use a Slash Art to spend 24 Nutrients and become Vitalized: raises damage and max health.'),
 'armor/dlc3_plate/living_frame': ('Living Frame', 'With enough Nutrients, spends 1 every 5 seconds to heal.'),
 'armor/dlc3_armor_socket/ether_guard': ('Ether Guard', 'At low health, each melee hit taken spends 2 Nutrients to reduce damage. Only one Ether Guard takes effect at a time.'),
 'slashblade/dlc3_hone/living': ('Living Honing', 'Raises bite damage.'),
 'slashblade/dlc3_hone/sacrifice': ('Sacrifice', 'Raises the Vitalized bonus.'),
 CORE: ('Living Core', 'Forge-heart accessory. Bites trigger the installed serum; eating restores more Nutrients.'),
 'living_core/shell': ('Shell', ''), 'living_core/serum': ('Serum Slot', ''), 'living_core/digester': ('Digester', ''),
}

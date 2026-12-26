import os
from tpl import *
S=6; T='234'
R={}
R['风锻']=per_proc(S,0.15,1.20,'elem',tiers=T); R['自然']=per_proc(S,0.25,1.15,'elem',tiers=T); R['龙首']=per_proc(S,0.2,1.15,'elem',tiers=T)
R['火焰']=per_hit_attr(S,0.85,tiers=T); R['风行']=per_proc(S,0.4,1.0,'magic',tiers='34'); R['骑士']=per_proc(S,20/55,1.0,'elem',tiers='34')
R['传染']=per_proc(S,0.25,1.15,'elem',tiers='4'); R['裂隙']=per_proc(S,20/55,1.10,'elem',tiers='4')
D=defense(20,tiers=T)
R['减伤']=D; R['三倍']={g:3*x for g,x in D.items()}; R['回复']={g:x*0.05 for g,x in D.items()}
R['护盾']=only({g:x*0.05*30 for g,x in defense(20).items()},'4'); R['低血']={g:x/0.3 for g,x in D.items()}
R['格挡']={g:1/x for g,x in D.items()}
def p3(d): return ' | '.join((f'{d[g]*100:.3f}%' if g in d else '—') for g in '1234')
def secs(d): return ' | '.join((f'{d[g]:.0f} 秒' if g in d else '—') for g in '1234')
d=Doc(); w=d.w
w('# DLC3 荣耀之证头盔设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。荣耀之证的 17 种材料效果改为头盔上的**证印**（2026-12-03 作者改为一枚）：体系证印把份额并入某个体系的主效果，护佑证印只给防御。证印用首领战利品或主包同主题材料施工。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['一顶头盔只装一枚证印，独占证印位的输出 6 份、防御 20 份（见[槽位与饰品总表](DLC3-槽位与饰品总表.md)；2026-12-03 由四枚改为一枚，证印位份额不变）。原「头盔 15% 常驻减伤上限」「首测 4% 减伤」等写法取消，按份额计算。',
 '原效果里的创造飞行（脉冲风行者水晶）、村庄英雄 V（灾厄旗帜投影）、催熟作物（繁兴使者花朵）会绕开主包的关卡通行、交易和农业进度，取消，只保留战斗部分。',
 '原 25% 概率格挡、10% 减伤等高额固定值改为按防御份额换算。',
 '原材料多来自 Legendary Monsters、Jerotes Village、Pasterdream 等主包没有安装的模组，改用主包的同主题材料施工。'])
w()
w('## 1. 规则'); w()
bullets(d,['**位置。** 主包 GeoTetraArmor 头盔 `head/base` 模块的改造组 `dlc3_seal`，装一枚证印；换证印在工作台重新施工。',
 '**完整度。** 证印占 1 点完整度。GeoTetraArmor 头盔的完整度来源待进游戏核对。',
 '**开放时间。** 证印从 2.1 起可做：所有证印的 II 档用料都含一份 2.1 以后的主包材料。2.x 能做的体系证印不多，平衡模型按 2.x 证印位输出 3 份计。',
 '**档与升档。** 证印的档取用料的最高阶段组。升档在原证印上加料：III 档加泪宝石，IV 档加陨铁锭。',
 '**生效。** 常驻属性走装备属性；受击、战斗类效果从头部槽读取证印。脱下头盔即撤销。'])
w()
w('## 2. 体系证印'); w()
w('体系证印的输出 6 份并入所列体系的主效果（同名效果按份额相加），表中为证印给那个效果加上的数值；防御 20 份按表中形式结算。'); w()
d.table(['证印','并入','结算','1 档','2 档','3 档','4 档','防御 20 份'],[
 ['冰霜证印','冰霜：`cold_damage` 点数','见[冰霜体系](DLC3-冰霜体系设计.md)','—','—','—','—','受到的冰霜伤害 −（见冰霜体系）'],
 ['火焰证印','火焰：`fire_damage` 点数（E01 每击）','属性点数',v(R['火焰'],'attr'),'受到的火焰伤害 −'+v(R['三倍'],'pct').replace(' | ','／')],
 ['龙首证印','火焰：熔火兑现','元素',v(R['龙首'],'Bnc'),'同上'],
 ['风锻证印','风之力：凝风刃','元素',v(R['风锻'],'Bnc'),'受到的敌对直接伤害 −'+v(R['减伤'],'pct').replace(' | ','／')],
 ['自然证印','瘟疫：疫爆','元素',v(R['自然'],'Bnc'),'同上'],
 ['传染证印','瘟疫：疫爆；疫爆时疫痕传给 4 格内 2 个敌人','元素',v(R['传染'],'Bnc'),'同上'],
 ['风行证印','雷霆：唤雷','魔法',v(R['风行'],'Bnc'),'同上'],
 ['骑士证印','幻影刃：剑气；剑气不受受击无敌时间限制（首领除外）','独立物理段的加成',v(R['骑士'],'Bnc'),'同上'],
 ['裂隙证印','幻影刃：多重（SS 评分）','同上',v(R['裂隙'],'Bnc'),'同上']],
 ['---','---','---','---:','---:','---:','---:','---'])
w()
w('火焰证印与冰霜证印用属性点数（同[火焰体系](DLC3-火焰体系设计.md)的焰势），其余按所并入效果的入口、冷却和 k 计算。受到的火焰伤害只算火焰，按三倍换算（平衡模型第 6 节）。'); w()
w('## 3. 护佑证印'); w()
w('护佑证印只用防御 20 份，不给输出。'); w()
d.table(['证印','效果','1 档','2 档','3 档','4 档'],[
 ['断角证印','受到的敌对直接伤害 −（常驻）',v(R['减伤'],'pct')],
 ['鬼婆证印','同上；另得夜视（功能类）',v(R['减伤'],'pct')],
 ['恶鳞证印','受到的投射物伤害 −（只算投射物，按三倍换算）',v(R['三倍'],'pct')],
 ['旗影证印','受到的魔法伤害 −（只算魔法，按三倍换算）',v(R['三倍'],'pct')],
 ['明路证印','每秒回复最大生命 x%',p3(R['回复'])],
 ['袍服证印','生命低于 50% 时受到的伤害 −（按生效 30% 折算）',v(R['低血'],'pct')],
 ['繁花证印','每 30 秒获得最大生命 x% 的吸收护盾',v(R['护盾'],'pct')],
 ['勋章证印','每隔下列秒数，完全格挡一次敌对直接伤害',secs(R['格挡'])]],['---','---','---:','---:','---:','---:'])
w()
w('明路证印 4.x 每分钟回复约 '+f"{R['回复']['4']*60:.1%}"+' 最大生命。勋章证印的格挡不计伤害来源大小，对首领的技能伤害同样有效，但不能格挡主包阶段规则造成的强制伤害。'); w()
w('## 4. 施工'); w()
P=[('冰霜证印','2.1','见冰霜体系（极光方块 ＋ 水星石）',[2,3,4],0),
('火焰证印','2.1','阿撒泻勒面具 `netherman:azazel_trophy` ＋ 熔核炽铁',[2,3,4],1),
('龙首证印','2.2','飞龙头颅 `block_factorys_bosses:dragon_skull` ＋ 熔核炽铁',[2,3,4],1),
('风锻证印','2.1','风锻板 ×2 ＋ 水星石',[2,3,4],1),
('自然证印','2.2','腐化晶莲 ＋ 晶核莲',[2,3,4],1),
('传染证印','4.1','腐化晶莲 ＋ 毒性腺体 ×2',[4],1),
('风行证印','3.2','鞘翅 ＋ 星空循环组件',[3,4],1),
('骑士证印','3.3','骑士金属块 ＋ 黑色刚玉簇',[3,4],1),
('裂隙证印','4.2','卢恩残片 ＋ 混沌紫颂',[4],1),
('断角证印','2.2','御腐水晶 ×2 ＋ 远古金属锭',[2,3,4],1),
('鬼婆证印','2.2','幽光紫水晶 ×2 ＋ 发光墨囊',[2,3,4],1),
('恶鳞证印','2.2','霜钢娜迦鳞 ＋ 娜迦鳞片',[2,3,4],1),
('旗影证印','3.3','不死图腾 ＋ 绿宝石块',[3,4],1),
('明路证印','2.2','御腐锭 ＋ 铼霜雪鬃',[2,3,4],1),
('袍服证印','2.2','远古金属锭 ×2 ＋ 皮革',[2,3,4],1),
('繁花证印','4.1','盖亚之魂 ＋ 任意花 ×4',[4],1),
('勋章证印','2.2','虚空核心 ＋ 金锭 ×2',[2,3,4],1)]
d.table(['证印','起始阶段','首档用料'],[[a,b,c] for a,b,c,_,_ in P])
w()
w('## 5. 原材料定义的去向'); w()
X=[(389,'legendary_monsters:crystal_of_sandstorm','2.1','风锻证印'),(390,'legendary_monsters:nature_crystal','2.2','自然证印（瘟疫）'),
(391,'legendary_monsters:primal_ice_shard','2.1','冰霜证印，见冰霜体系'),(392,'block_factorys_bosses:dragon_skull','2.2','龙首证印（火焰）'),
(393,'pasterdream:pulse_windrunner_crystal','3.2','风行证印（雷霆）；创造飞行取消'),(394,'block_factorys_bosses:knight_sword','3.3','骑士证印（幻影刃）；原物品不在主包，改用骑士金属块施工'),
(395,'netherman:azazel_trophy','2.1','火焰证印（物品 1.3 可得，证印 2.1 起）'),(396,'jerotesvillage:bright_land_beast_fluff','2.2','明路证印'),
(397,'jerotesvillage:corrosiver_broken_horn','2.2','断角证印'),(398,'jerotesvillage:gemstone_malignasaur_scale','2.2','恶鳞证印'),
(399,'jerotesvillage:ominous_banner_projection_emerald_fragment','3.3','旗影证印；村庄英雄取消'),(400,'jerotesvillage:prosperous_envoy_flower','4.1','繁花证印；催熟作物取消'),
(401,'jerotesvillage:purple_sand_hag_hair','2.2','鬼婆证印'),(402,'jerotesvillage:sediment_lord_robe_pieces','2.2','袍服证印'),
(403,'jerotesvillage:serpon_combat_executer_medal','2.2','勋章证印'),(404,'jerotesvillage:celestial_coilvine_broken_vine','4.1','传染证印（瘟疫）'),
(405,'legendary_monsters:portal_shard','4.2','裂隙证印（幻影刃）')]
disp_table(d,X)
w()
cnt=count_options([],[p[3] for p in P if p[4]],[])
w(f"本文档的配装选项（不含冰霜证印，它计入冰霜体系）：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 6. 验收'); w()
bullets(d,['装上证印后核对头盔完整度、换基座、修复与重载后的保留情况。',
 '体系证印与对应体系成套配装同时装备，确认份额相加后的数值与本页一致。',
 '勋章证印的格挡间隔、明路证印的回复量按 5% 最大生命／秒的参考承伤核对。'])
p=os.path.join(DOCS,'DLC3-荣耀之证头盔设计.md'); print(d.save(p), cnt)
for k in R: print(k, R[k])

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 头盔 head/base 的改造组 dlc3_seal；裂隙证印按多重的写法并入剑气（SS 评分时两侧各一道 30% 的剑气）。
# 头盔 head/base 的改造组 dlc3_seal，只装一枚（2026-12-03 作者定），占 1 点完整度；证印独占证印位的 6／20 份。
# 档：首档用料定档，升档在原用料上加 III 泪宝石、IV 陨铁锭。冰霜证印见冰霜体系（gen_frost）。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
SK = 'armor/dlc3_seal/'
BLIGHT = {'id': 'plague_blight', 'max': 1, 'duration': 6, 'clear': ['death', 'dimension'],
          'apply_effects': [{'effect': 'minecraft:poison', 'amplifier': 0, 'seconds': 2, 'interval': 2}]}
def _guard(key, name, cats, values, extra=None):
    return dict(id=f'seal_{key}_guard', name=f'{name}：防御', source=('improvement', SK + key), share=20, defensive=True,
                kind='defense', params=dict({'categories': cats}, **(extra or {})), values=values)
EFFECTS = [
 dict(id='seal_fire', name='火焰证印', source=('improvement', SK + 'fire'), share=6, kind='attribute',
      params={'attribute': 'attributeslib:fire_damage', 'operation': 'addition'}, values=R['火焰']),
 _guard('fire', '火焰证印', ['fire'], R['三倍']),
 dict(id='seal_dragon', name='龙首证印', source=('improvement', SK + 'dragon'), share=6, kind='derived_damage',
      merge_into='fire_flame_edge,fire_bone_melt', values=R['龙首']),
 _guard('dragon', '龙首证印', ['fire'], R['三倍']),
 dict(id='seal_wind_forge', name='风锻证印', source=('improvement', SK + 'wind_forge'), share=6, kind='derived_damage',
      merge_into='wind_blade', values=R['风锻']),
 _guard('wind_forge', '风锻证印', ['hostile'], R['减伤']),
 dict(id='seal_nature', name='自然证印', source=('improvement', SK + 'nature'), share=6, kind='derived_damage',
      merge_into='plague_burst', values=R['自然']),
 _guard('nature', '自然证印', ['hostile'], R['减伤']),
 dict(id='seal_contagion', name='传染证印', source=('improvement', SK + 'contagion'), share=6, kind='derived_damage',
      merge_into='plague_burst', params={'merge_params': {'spread_mark': dict(BLIGHT, radius=4, count=2)}}, values=R['传染']),
 _guard('contagion', '传染证印', ['hostile'], only(R['减伤'], '4')),
 dict(id='seal_wind_runner', name='风行证印', source=('improvement', SK + 'wind_runner'), share=6, kind='derived_damage',
      merge_into='thunder_call', values=R['风行']),
 _guard('wind_runner', '风行证印', ['hostile'], only(R['减伤'], '34')),
 dict(id='seal_knight', name='骑士证印', source=('improvement', SK + 'knight'), share=6, kind='derived_damage',
      merge_into='phantom_sword_qi', params={'merge_params': {'ignore_iframes': True}}, values=R['骑士']),
 _guard('knight', '骑士证印', ['hostile'], only(R['减伤'], '34')),
 dict(id='seal_rift', name='裂隙证印', source=('improvement', SK + 'rift'), share=6, kind='derived_damage',
      merge_into='phantom_sword_qi', conditions=[{'type': 'rank', 'min': 'SS'}],
      params={'merge_params': {'side_blades': 2, 'side_ratio': 0.3}}, values=R['裂隙']),
 _guard('rift', '裂隙证印', ['hostile'], only(R['减伤'], '4')),
 _guard('horn', '断角证印', ['hostile'], R['减伤']),
 _guard('hag', '鬼婆证印', ['hostile'], R['减伤']),
 dict(id='seal_hag_vision', name='鬼婆证印：夜视', source=('improvement', SK + 'hag'), share=0, kind='night_vision', values=only(ONE, '234')),
 _guard('scale', '恶鳞证印', ['projectile'], R['三倍']),
 _guard('banner', '旗影证印', ['magic'], only(R['三倍'], '34')),
 dict(id='seal_bright', name='明路证印', source=('improvement', SK + 'bright'), share=20, defensive=True, kind='periodic_heal',
      params={'interval': 1}, values=R['回复']),
 dict(id='seal_robe', name='袍服证印', source=('improvement', SK + 'robe'), share=20, defensive=True, kind='defense',
      conditions=[{'type': 'low_health', 'below': 0.5}], params={'categories': ['all']}, values=R['低血']),
 dict(id='seal_bloom', name='繁花证印', source=('improvement', SK + 'bloom'), share=20, defensive=True, kind='periodic_shield',
      params={'interval': 30}, values=R['护盾']),
 dict(id='seal_medal', name='勋章证印', source=('improvement', SK + 'medal'), share=20, defensive=True, kind='periodic_block',
      values=R['格挡']),
]
UP = {3: ('泪宝石', 1), 4: ('陨铁锭', 1)}
def _seal(key, name, base, first, desc):
    cells = [[(n, c)] for n, c in base]
    tiers = {t: cells + ([[UP[t]]] if t > first and t in UP else []) for t in range(first, 5)}
    return dict(key=SK + key, name=name, slot='seal', desc=desc, tiers=tiers)
CONSTRUCTIONS = [
 _seal('fire', '火焰证印', [('阿撒泻勒面具', 1), ('熔核炽铁', 1)], 2, '火焰伤害提高；受到的火焰伤害降低。'),
 _seal('dragon', '龙首证印', [('飞龙头颅', 1), ('熔核炽铁', 1)], 2, '加强熔火兑现；受到的火焰伤害降低。'),
 _seal('wind_forge', '风锻证印', [('风锻板', 2), ('水星石', 1)], 2, '加强凝风刃；受到的敌对伤害降低。'),
 _seal('nature', '自然证印', [('腐化晶莲', 1), ('晶核莲', 1)], 2, '加强疫爆；受到的敌对伤害降低。'),
 _seal('contagion', '传染证印', [('腐化晶莲', 1), ('毒性腺体', 2)], 4, '加强疫爆，疫爆时将疫痕扩散至附近两个敌人；受到的敌对伤害降低。'),
 _seal('wind_runner', '风行证印', [('鞘翅', 1), ('星空循环组件', 1)], 3, '加强唤雷；受到的敌对伤害降低。'),
 _seal('knight', '骑士证印', [('骑士金属块', 1), ('黑色刚玉簇', 1)], 3, '加强剑气，剑气不受受击无敌时间限制；受到的敌对伤害降低。'),
 _seal('rift', '裂隙证印', [('卢恩残片', 1), ('混沌紫颂', 1)], 4, 'SS 评分时加强剑气；受到的敌对伤害降低。'),
 _seal('horn', '断角证印', [('御腐水晶', 2), ('远古金属锭', 1)], 2, '受到的敌对伤害降低。'),
 _seal('hag', '鬼婆证印', [('幽光紫水晶', 2), ('发光墨囊', 1)], 2, '受到的敌对伤害降低；获得夜视。'),
 _seal('scale', '恶鳞证印', [('霜钢娜迦鳞', 1), ('娜迦鳞片', 1)], 2, '受到的投射物伤害降低。'),
 _seal('banner', '旗影证印', [('不死图腾', 1), ('绿宝石块', 1)], 3, '受到的魔法伤害降低。'),
 _seal('bright', '明路证印', [('御腐锭', 1), ('铼霜雪鬃', 1)], 2, '每秒回复少量生命值。'),
 _seal('robe', '袍服证印', [('远古金属锭', 2), ('皮革', 1)], 2, '生命值低于一半时受到的伤害降低。'),
 _seal('bloom', '繁花证印', [('盖亚之魂', 1), ('#minecraft:flowers', 4)], 4, '每 30 秒获得一次吸收护盾。'),
 _seal('medal', '勋章证印', [('虚空核心', 1), ('金锭', 2)], 2, '每隔一段时间完全格挡一次敌对伤害。'),
]
ITEMS = {'阿撒泻勒面具': 'netherman:azazel_trophy', '飞龙头颅': 'block_factorys_bosses:dragon_skull', '鞘翅': 'minecraft:elytra',
         '不死图腾': 'minecraft:totem_of_undying', '绿宝石块': 'minecraft:emerald_block', '发光墨囊': 'minecraft:glow_ink_sac'}
EN = {SK + k: (n, d) for k, n, d in [
 ('fire', 'Fire Seal', 'Raises fire damage; reduces fire damage taken.'),
 ('dragon', 'Dragon Head Seal', 'Strengthens Molten cash-outs; reduces fire damage taken.'),
 ('wind_forge', 'Windforge Seal', 'Strengthens Gale Blade; reduces hostile damage taken.'),
 ('nature', 'Nature Seal', 'Strengthens Plague Burst; reduces hostile damage taken.'),
 ('contagion', 'Contagion Seal', 'Strengthens Plague Burst and spreads Blight to two nearby enemies; reduces hostile damage taken.'),
 ('wind_runner', 'Windrunner Seal', 'Strengthens Call Lightning; reduces hostile damage taken.'),
 ('knight', 'Knight Seal', 'Strengthens Sword Qi, which ignores hit invulnerability; reduces hostile damage taken.'),
 ('rift', 'Rift Seal', 'Strengthens Sword Qi at rank SS; reduces hostile damage taken.'),
 ('horn', 'Broken Horn Seal', 'Reduces hostile damage taken.'),
 ('hag', 'Hag Seal', 'Reduces hostile damage taken; grants night vision.'),
 ('scale', 'Malign Scale Seal', 'Reduces projectile damage taken.'),
 ('banner', 'Banner Shade Seal', 'Reduces magic damage taken.'),
 ('bright', 'Bright Path Seal', 'Slowly regenerates health.'),
 ('robe', 'Robe Seal', 'Reduces damage taken below half health.'),
 ('bloom', 'Bloom Seal', 'Grants an absorption shield every 30 seconds.'),
 ('medal', 'Medal Seal', 'Fully blocks one hostile hit every so often.')]}

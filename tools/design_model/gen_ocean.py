import os
from tpl import *
R={}; T='234'
F=0.2; K=1.05
inc=lambda s: only(per_proc(s,F,K,'elem'),T)
R['水柱']=inc(10); R['潮涌4']=inc(4); R['潮涌3']=inc(3); R['水刃']=inc(10); R['合']=only(per_proc(10+15+10,F,K),T)
R['潮汐']=only(per_proc(10,0.1,1.20),T); R['纹样']=only(per_proc(4,0.1,1.20,'elem'),'34')
R['海之子']=only(buff(8,0.85,0.3),T); R['仪式']=only(per_proc(10,0.2,1.10),T)
R['回流']=only({g:x/0.5 for g,x in defense(6).items()},T)
R['水柱级']=inc(2); R['潮汐级']=only(per_proc(2,0.1,1.20,'elem'),T)
d=Doc(); w=d.w
w('# DLC3 渊海与潮汐体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。上挑掀起水柱，打出水伤并让目标湿身；下劈落地对湿身目标掀起潮汐；SA 可用深海仪式引爆湿身目标。自己在水中或雨中时，镶嵌的海之子提高全伤害。陆地上也能完整打出循环。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['水势的入口从 B3 改为上挑（`upperslash`）直接掀起水柱，兑现从 A3／幻影剑改为下劈落地（`aerial_cleave_landing`）的潮汐。水中、雨中不再缩短冷却，改由海之子按环境给增伤。',
 '海洋之心 I–III、潮汐 I–III、海之子 I–II 改为份额：刀条给**海洋之心**（水柱），刀柄、刀鞘、刀镡与缠带给**潮涌**，都并入水柱；原每次 0.36 × B 的公共上限取消。',
 '渊海是 **2.x 起**的体系：海晶在主包里最早 2.1（深境二层箱子），海洋之心与鹦鹉螺壳要 3.3。原「沙砾＋铜粒＋发光浆果」的 1.x 海晶加工件取消。',
 '唤雨、水影、海晶爆裂并入深海仪式与水刃；潜水、游速改为功能类。',
 '原包的渊海物品多来自 Jerotes Village、Unusual End、Born in Chaos 等主包没有安装的模组；改用原版海晶、海洋之心、鹦鹉螺壳与 L_Ender\'s Cataclysm、方块工厂首领的海洋掉落。'])
w()
w('## 1. 循环'); w()
for t in ['1. **水柱。** 装有任一渊海词条部件时，上挑的首个有效直击掀起水柱，造成水伤并让目标湿身 4 秒。玩家冷却 4 秒。全身海洋之心、潮涌、水刃和海洋之心打磨的份额相加。',
 '2. **潮汐（血槽）。** 下劈落地的首个有效直击打在湿身目标上时掀起潮汐。渊海纹样 4 件与潮汐打磨并入。',
 '3. **深海仪式（鞘芯）。** SA 的首个命中打在湿身目标上时引爆，主目标全额，附近最多 2 个敌人各 30%。鞘芯也可改装蔚蓝回流（防御）。',
 '4. **海之子（镶嵌）。** 玩家自己在水中或雨中时全伤害提高。']: w(t)
w()
w('水伤为**元素**结算（DLC 水伤类型，无视护甲）。湿身只是 DLC 的局部标记，不改变原版天气，也不与冰霜体系的冻态联动。'); w()
w('## 2. 效果与数值'); w()
effects(d,[
('海洋之心：水柱','刀条材料','10','E08 上挑，4 秒','元素','1.05',v(R['水柱'])),
('潮涌（每件）','刀柄、刀鞘材料；缠带','各 4','并入水柱','元素','1.05',v(R['潮涌4'])),
('潮涌（每件）','刀镡材料','3','并入水柱','元素','1.05',v(R['潮涌3'])),
('水刃','刃形','10','并入水柱','元素','1.05',v(R['水刃'])),
('水柱合计','—','35','刀条＋潮涌 4 件＋水刃','元素','—',v(R['合'])),
('潮汐','血槽','10','E10 下劈落地命中湿身目标，5 秒','元素','1.20',v(R['潮汐'])),
('渊海纹样 4 件','纹饰与套装','4','并入潮汐','元素','1.20',v(R['纹样'])),
('深海仪式','鞘芯','10','E13 SA 首个命中湿身目标；副目标 2 个各 30%','元素，范围','1.10',v(R['仪式'])),
('海之子','镶嵌','8','E20 玩家在水中或雨中','增益：全伤害 +x%','0.85',v(R['海之子'],'pct')),
])
w()
w('海之子按 30% 的战斗时间在水中或雨中计算。水柱合计在 3.x、4.x 触到单次上限，多出的部分转为 3 秒全伤害加成。'); w()
w('**打磨**（两条线选一；II 级 2.x、III 级 3.x、IV–V 级 4.x 开放，每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['海洋之心 I–V','水柱 +（每级，并入）',v(R['水柱级'])],
 ['潮汐 I–V','潮汐 +（每级）',v(R['潮汐级'])]],['---','---','---:','---:','---:','---:'])
w()
w('**防御与功能**：蔚蓝回流（鞘芯，与深海仪式二选一，防御 6 份）——受到敌对近战伤害后 3 秒内用 A 系收尾命中攻击者，回复那次伤害的 '+v(R['回流'],'pct').replace(' | ','／')+'。渊海纹样 2 件、水息（护甲镶嵌）给水下呼吸、水中夜视与游速 +8%，属功能类。'); w()
w('## 3. 材料词条表'); w()
M=[
('海晶碎片 `minecraft:prismarine_shard`','DLC 刀条材料（深境二层箱子）','2.1','gem','海洋之心 2 档（易碎）','—','—',2,1),
('海晶砂粒 `minecraft:prismarine_crystals`','DLC 镶嵌材料','2.1','dlc3_socket','—','—','海之子 2 档',2,1),
('海妖牙 `block_factorys_bosses:kraken_tooth`','DLC 刀柄、刀镡材料（深境二层）','2.1','bone','—','潮涌 2 档（柄、镡）','—',2,1),
('紫水晶蟹壳 `cataclysm:amethyst_crab_shell`','DLC 刀鞘、刀镡材料','2.1','scale','—','潮涌 2 档（鞘、镡）','—',2,1),
('海洋之心 `minecraft:heart_of_the_sea`','DLC 刀条材料（主世界 3.3）','3.3','gem','海洋之心 3 档','—','—',3,1),
('鹦鹉螺壳 `minecraft:nautilus_shell`','DLC 镶嵌材料（主世界 3.3）','3.3','dlc3_socket','—','—','海之子 3 档',3,1),
('拟态星浆 `deeprealm_4th:mimetic_star_slurry`','DLC 镶嵌材料','4.1','dlc3_socket','—','—','海之子 4 档',4,1),
]
mats_table(d,M)
w()
w('紫水晶蟹壳与蟹肉同出深境二层的紫水晶蟹（2.1）。渊海没有缠带材料。表中的材料都可升格（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('潮汐','血槽','—','海晶碎片 ×2 ＋ 潮汐利爪','海洋之心 ＋ 海晶砂粒','拟态星浆 ＋ 海洋之心',[2,3,4]),
('深海仪式','鞘芯','—','深渊祭品 ＋ 海晶砂粒','深渊之卵 ＋ 海洋之心','拟态星浆 ＋ 深渊之卵',[2,3,4]),
('蔚蓝回流','鞘芯','—','海晶碎片 ＋ 海神织网','鹦鹉螺壳 ＋ 海神织网','拟态星浆 ＋ 怒涛海皇锭',[2,3,4]),
('水刃','刃形','—','海晶碎片 ×2 ＋ 潮汐利爪','海洋之心 ＋ 紫水晶蟹壳','拟态星浆 ＋ 海晶碎片 ×4',[2,3,4]),
('渊海纹样','纹饰与套装','—','—','海岸或潮汐纹饰模板 ＋ 鹦鹉螺壳（3.3）','同 III ＋ 拟态星浆着色',[3,4]),
('水息','护甲镶嵌','—','海晶砂粒 ＋ 皮革','鹦鹉螺壳 ＋ 皮革','拟态星浆 ＋ 皮革',[2,3,4]),
]
cons_table(d,C,['打磨（两条线共用用料）','打磨','—','II：海晶碎片','III：海洋之心','IV：拟态星浆；V：怒涛海皇锭'])
w()
w('## 5. 规则与上限'); w()
bullets(d,['**湿身。** 绑定施加者；首领可以湿身，但不受水柱的上推。',
 '**海之子。** 只看玩家自己是否在水中或淋雨，不看目标。',
 '**单次上限。** 水柱、潮汐、深海仪式按单次判断（2.x 1.0 B、3.x 1.6 B、4.x 2.4 B），超出部分转为 3 秒全伤害加成。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 19 项渊海材料定义按下表落地。'); w()
X=[(4,'armor_socket/sea_terror_eye_armor','2.1','水息 II'),(18,'block_factorys_bosses:kraken_tooth','2.1','DLC 刀柄、刀镡材料：海妖牙'),
(25,'bone/sea_terror_eye','2.1','归并水息 II'),(37,'bone/lurker_spine','4.1','归并水刃 IV'),
(102,'gem/ocean_gemstone','2.1','归并海晶砂粒（镶嵌）'),(297,'stone/ocean_heart','3.3','DLC 刀条材料：海洋之心'),
(316,'paper/sediment_catacombs_map','2.1','归并海晶砂粒（海之子）'),(406,'scale/guardianscale','2.1','归并紫水晶蟹壳'),
(412,'scale/bolok_scale','4.x','归并紫水晶蟹壳的四阶升格'),(446,'shi_wu/leviathan_and_abyssal_egg','3.3','归并深海仪式 III（深渊之卵）'),
(493,'socket/abyssal_sacrifice','2.1','深海仪式 II'),(551,'socket/blue_heart_of_the_sea','3.3','归并鹦鹉螺壳（镶嵌）'),
(627,'stone/dirt','—','取消：泥土不加词条'),(633,'stone/prismarine_shard','2.1','DLC 刀条材料：海晶碎片'),
(645,'stone/abyssmarine','4.x','归并海晶碎片的四阶升格'),(650,'stone/gneiss','4.x','归并海洋之心的四阶升格'),
(710,'trim_smithing_template/coast_armor_trim_smithing_template','3.3','渊海纹样（模板）'),(718,'trim_smithing_template/tide_armor_trim_smithing_template','3.3','渊海纹样（潮汐模板也可）'),
(817,'pasterdream:elder_guardian_scale（重复定义）','2.1','归并紫水晶蟹壳')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[2,2])
w(f"渊海与潮汐体系的配装选项：2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。渊海是 2.x 起的体系，1.x 没有选项。"); w()
w('## 7. 验收'); w()
bullets(d,['2.x、3.x、4.x 各配一套渊海成套配装（海洋之心刀条、潮涌柄鞘镡、海之子、水刃、潮汐、深海仪式、渊海纹样（3.x 起）、对应打磨），在干燥地面与雨中各测一轮，对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内（干燥地面按无海之子的部分计）。',
 '测湿身的施加、到期与多人分别记录。',
 '测不能击飞的首领：水柱不上推，伤害照常。'])
p=os.path.join(DOCS,'DLC3-渊海与潮汐体系设计.md'); print(d.save(p), cnt)
for k in ['水柱','合','潮汐','仪式']: print(k, v(R[k]))
print('海之子',v(R['海之子'],'pct'),'回流',v(R['回流'],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 湿身：水柱命中给目标挂 4 秒（按施加者），潮汐、深海仪式要求目标湿身；水柱的上推（漂浮）首领不吃。
# 装有任一渊海词条部件（海洋之心、潮涌）或水刃时都能掀水柱。蔚蓝回流只记最近一次敌对近战伤害（2026-12-02 作者定）。
# 水息与渊海纹样 2 件：玩家在水中时续水下呼吸与夜视，游速 +8%；两者同装不叠加（cap_value）。
WET = {'id': 'ocean_wet', 'max': 1, 'duration': 4, 'clear': ['death', 'dimension']}
COL = 'ocean_column'
ONE = {'2': 1, '3': 1, '4': 1}
SWIM = {'2': 0.08, '3': 0.08, '4': 0.08}
EFFECTS = [
 dict(id=COL, name='海洋之心：水柱', source=('trait', 'heart_of_sea'), slots=['blade_material'], share=10, entry='E08',
      cooldown=4, kind='derived_damage',
      params={'damage_type': 'water', 'apply_mark': WET, 'levitate': {'ticks': 8, 'interval': 4}}, values=R['水柱']),
 dict(id='ocean_surge', name='潮涌', source=('trait', 'surge'),
      slots=['handle_material', 'scabbard_material', 'tsuba_material', 'wrap'], share=4, kind='derived_damage',
      merge_into=COL, params={'host_if_absent': True}, values=R['潮涌4']),
 dict(id='ocean_water_blade', name='水刃', source=('improvement', 'slashblade/dlc3_edge/water_blade'), share=10,
      kind='derived_damage', merge_into=COL, params={'host_if_absent': True}, values=R['水刃']),
 dict(id='ocean_tide', name='潮汐', source=('improvement', 'slashblade/dlc3_fuller/tide'), share=10, entry='E10', cooldown=5,
      kind='derived_damage', conditions=[{'type': 'target_mark', 'id': 'ocean_wet'}], params={'damage_type': 'water'},
      values=R['潮汐']),
 dict(id='ocean_trim_4', name='渊海纹样 4 件', source=('set', 'abyss', 4), share=4, kind='derived_damage',
      merge_into='ocean_tide', values=R['纹样']),
 dict(id='ocean_rite', name='深海仪式', source=('improvement', 'slashblade/dlc3_core/deep_rite'), share=10, entry='E13',
      kind='derived_damage', conditions=[{'type': 'target_mark', 'id': 'ocean_wet'}],
      params={'damage_type': 'water', 'arm_seconds': 2, 'aoe_radius': 3, 'aoe_max': 2, 'aoe_ratio': 0.3}, values=R['仪式']),
 dict(id='ocean_backflow', name='蔚蓝回流', source=('improvement', 'slashblade/dlc3_core/azure_backflow'), share=6,
      defensive=True, entry='E03', kind='retaliate_heal', params={'window': 3}, values=R['回流']),
 dict(id='ocean_child', name='海之子', source=('trait', 'child_of_sea'), slots=['socket'], share=8, kind='conditional_bonus',
      conditions=[{'type': 'in_water_or_rain'}], values=R['海之子']),
 dict(id='ocean_breath', name='水息', source=('improvement', 'armor/dlc3_armor_socket/water_breath'), share=0,
      kind='water_affinity', values=ONE),
 dict(id='ocean_trim_2', name='渊海纹样 2 件：水息', source=('set', 'abyss', 2), share=0, kind='water_affinity',
      merge_into='ocean_breath', params={'host_if_absent': True}, values=ONE),
 dict(id='ocean_swim', name='水息：游速', source=('improvement', 'armor/dlc3_armor_socket/water_breath'), share=0,
      kind='attribute', params={'attribute': 'forge:swim_speed', 'operation': 'multiply_base',
                                'cap_value': 0.08}, values=SWIM),
 dict(id='ocean_trim_2_swim', name='渊海纹样 2 件：游速', source=('set', 'abyss', 2), share=0, kind='attribute',
      merge_into='ocean_swim', params={'host_if_absent': True}, values=SWIM),
 dict(id='ocean_hone_column', name='海洋之心打磨', source=('improvement', 'slashblade/dlc3_hone/ocean_heart'), share=2,
      kind='derived_damage', merge_into=COL, params={'per_level': True}, values=R['水柱级']),
 dict(id='ocean_hone_tide', name='潮汐打磨', source=('improvement', 'slashblade/dlc3_hone/tide'), share=2,
      kind='derived_damage', merge_into='ocean_tide', params={'per_level': True}, values=R['潮汐级']),
]
CONS = {
 '潮汐': dict(key='slashblade/dlc3_fuller/tide', desc='空坠斩落地命中湿润目标时掀起潮汐，造成水流伤害。'),
 '深海仪式': dict(key='slashblade/dlc3_core/deep_rite', desc='SA 命中湿润目标时引爆，波及附近两个敌人。'),
 '蔚蓝回流': dict(key='slashblade/dlc3_core/azure_backflow', desc='受到近战伤害后不久，A 系收尾命中该攻击者时回复生命值。'),
 '水刃': dict(key='slashblade/dlc3_edge/water_blade', desc='加强水柱。'),
 '渊海纹样': dict(key='armor/dlc3_trim/abyss', desc='渊海纹样的纹饰。2 件时获得水下呼吸、水中夜视并提高游泳速度，4 件时加强潮汐。'),
 '水息': dict(key='armor/dlc3_armor_socket/water_breath', desc='在水中时获得水下呼吸与水中夜视，并提高游泳速度。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/ocean_heart', name='海洋之心打磨', desc='水柱的伤害提高。'),
 dict(key='slashblade/dlc3_hone/tide', name='潮汐打磨', desc='潮汐的伤害提高。'),
]
HONE_LEVELS = {2: ('海晶碎片', 1), 3: ('海洋之心', 1), 4: ('拟态星浆', 1), 5: ('怒涛海皇锭', 1)}
EN = {
 'slashblade/dlc3_fuller/tide': ('Tide', 'Aerial Cleave landings on Soaked targets raise a tide of water damage.'),
 'slashblade/dlc3_core/deep_rite': ('Deep Rite', 'Slash Art hits on Soaked targets detonate, hitting two nearby enemies.'),
 'slashblade/dlc3_core/azure_backflow': ('Azure Backflow', 'Shortly after taking melee damage, A-combo finishers on that attacker heal you.'),
 'slashblade/dlc3_edge/water_blade': ('Water Blade', 'Strengthens Water Column.'),
 'armor/dlc3_trim/abyss': ('Abyss Trim', 'Abyss trim. Two pieces grant water breathing, underwater vision and faster swimming; four pieces strengthen Tide.'),
 'armor/dlc3_armor_socket/water_breath': ('Water Breath', 'Breathe and see underwater, and swim faster.'),
 'slashblade/dlc3_hone/ocean_heart': ('Ocean Heart Honing', 'Raises Water Column damage.'),
 'slashblade/dlc3_hone/tide': ('Tide Honing', 'Raises Tide damage.'),
}

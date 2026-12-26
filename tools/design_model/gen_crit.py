import os
from tpl import *
R={}; FS=fq(55,0.5); PG=0.2; MA4=0.69
R['暴伤10']=crit_m(10); R['暴伤4']=crit_m(4); R['暴伤3']=crit_m(3); R['精准4']=crit_p(4); R['精准3']=crit_p(3); R['幸运']=crit_p(8); R['纸符']=crit_p(5)
R['横扫']=per_proc(10,FS,1.0,'phys'); R['薄荷']=only(per_proc(4,FS,1.0,'elem'),'34'); R['横扫级']=per_proc(2,FS,1.0,'elem')
R['会心']=per_proc(10,0.6,0.95,'phys')
gam=lambda s: {g:s*unit(g)*1.05/(0.5*PG*MA4) for g in '1234'}
R['赌徒']=gam(10); R['珠光']=only(gam(4),'234'); R['赌徒级']=gam(2); R['暴伤级']=crit_m(2)
def gcell(d):
    out=[]
    for g in '1234':
        if g not in d: out.append('—'); continue
        x=d[g]; capm=CAP[g]/MA4
        out.append(f'+{capm:.2f}＋窗口' if x>capm+1e-9 else f'+{x:.2f}')
    return ' | '.join(out)
d=Doc(); w=d.w
w('# DLC3 暴击、幸运与横扫体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。暴击体系直接用主包属性暴击率、暴击伤害：刀条给暴伤，刀柄、刀鞘、刀镡给精准（暴击率），镶嵌给幸运暴击。血槽的横扫打附近的敌人，刃形的会心在暴击时追加伤害，鞘芯的赌徒在 S 评分时赌一次大额暴击。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['精准、暴伤改为主包属性 `attributeslib:crit_chance`、`attributeslib:crit_damage`，按份额换算，作用于所有暴击，不再只算「每个动作的首个命中」。原每把刀 10 个百分点、0.20 倍的上限取消，改由份额控制。',
 '横扫的入口从 A3 改为 A 系收尾（`combo_a4`），并加上主目标伤害（独立物理段）；副目标按范围规则不计预算。',
 '赌徒改为 S 评分条件的鞘芯，判定入口为 A 系收尾。幸运横扫、塑造、暴击转化、窥愿、暴戾、洞悉并入横扫、会心、赌徒与两套纹样，不再单列。',
 '直觉（击杀后加打磨进度）保留为部分材料的功能词条，不占份额。',
 '原包的暴击物品多数来自主包没有安装的模组，改为归并到 Tetra 与主包的银、金、绿宝石、娜迦鳞片、贵豪、δ 尘、飞龙核心等。'])
w()
w('## 1. 循环'); w()
for t in ['1. **常驻。** 暴伤、精准、幸运暴击按份额加暴击伤害和暴击率，对所有近战暴击生效。幸运暴击另给幸运 +1（全身上限 +2）。',
 '2. **横扫（血槽）。** A 系收尾的首个有效直击后，对主目标追加一段物理伤害，并按范围规则波及附近最多 2 个敌人（各取 30%）。玩家冷却 55 刻。',
 '3. **会心（刃形）。** 近战直击暴击时追加一段物理伤害，玩家冷却 1 秒。',
 '4. **赌徒（鞘芯）。** 评分达到 S 时，A 系收尾的首个有效直击按「当前暴击率 × 0.8」另判一次；成功时这一击的暴击伤害额外提高。',
 '5. **纹样（二选一）。** 珠光纹样 4 件：赌徒 +4 份。薄荷纹样 4 件：横扫 +4 份。']: w(t)
w()
w('横扫、会心为**独立物理段**；赌徒加在这一击的暴击伤害上（并入命中）。'); w()
w('## 2. 效果与数值'); w()
w('暴击率、暴击伤害按主包 1.5 倍暴伤口径、平均暴击率 15% 换算；赌徒按暴击配装的平均暴击率 25%（判定成功率 20%）换算。赌徒加成乘在 A 系收尾那一击上（招式倍率 0.69），超出单次上限的部分转为 3 秒全伤害加成。'); w()
effects(d,[
('暴伤','刀条材料','10','E01 常驻','`crit_damage` +x','0.85',v(R['暴伤10'],'attr')),
('精准（每件）','刀柄、刀鞘材料','各 4','E01 常驻','`crit_chance` +x','0.85',v(R['精准4'],'pct')),
('精准（每件）','刀镡材料','3','E01 常驻','同上','0.85',v(R['精准3'],'pct')),
('暴伤','缠带','4','E01 常驻','`crit_damage` +x','0.85',v(R['暴伤4'],'attr')),
('幸运暴击','镶嵌','8','E01 常驻','`crit_chance` +x；幸运 +1','0.85',v(R['幸运'],'pct')),
('暴击纸符','鞘符','5','E01 常驻','`crit_chance` +x','0.85',v(R['纸符'],'pct')),
('幸运护符','护甲镶嵌（一枚生效）','3','E01 常驻','`crit_damage` +x','0.85',v(R['暴伤3'],'attr')),
('横扫','血槽','10','E03 A 系收尾，55 刻','独立物理段；副目标 2 个各 30%','1.00',v(R['横扫'],'Bp')),
('薄荷纹样 4 件','纹饰与套装','4','并入横扫','—','1.00',v(R['薄荷'])),
('会心','刃形','10','暴击时，1 秒','独立物理段','0.95',v(R['会心'],'Bp')),
('赌徒','鞘芯','10','E03 A 系收尾，S 评分','成功时该击暴伤 +x','1.05',gcell(R['赌徒'])),
('珠光纹样 4 件','纹饰与套装（二选一）','4','并入赌徒','同上','1.05',gcell(R['珠光'])),
])
w()
w('**打磨**（三条线选一；每级 2 份）：'); w()
d.table(['打磨线','每级效果','1 档','2 档','3 档','4 档'],[
 ['暴击 I–V','暴击伤害 +（每级）',v(R['暴伤级'],'attr')],
 ['赌徒 I–V','赌徒成功时暴伤 +（每级，并入）',gcell(R['赌徒级'])],
 ['横扫 I–V','横扫伤害 +（每级，并入）',v(R['横扫级'])]],['---','---','---:','---:','---:','---:'])
w()
w('**功能类**：直觉（词条表中标「附直觉」的材料）使刀具每次合法击杀后打磨进度 +5%，每 60 刻一次，不突破当前打磨上限。'); w()
w('## 3. 材料词条表'); w()
M=[
('皮革','Tetra `skin/leather`','1.1','skin','—','—','暴伤 1 档（缠带）',1,0),
('银','Tetra 与主包 `silver`','1.1.1','metal','暴伤 1 档','精准 1 档','—',1,0),
('金','Tetra 与主包 `gold`','1.1.1','metal','—','精准 1 档','—',1,0),
('绿宝石','Tetra 与主包 `emerald`','1.1.4','gem','暴伤 1 档','精准 1 档（镡）','幸运暴击 1 档（附直觉）',1,0),
('娜迦鳞片','主包 `naga_scale`','1.2.4','metal','暴伤 1 档','精准 1 档','—',1,0),
('粗野兽牙 `undergarden:brute_tusk`','DLC 刀条材料（地下花园）','2.2','bone','暴伤 2 档','—','—',2,1),
('贵豪','主包 `regalium`','2.2.2','gem','暴伤 2 档','精准 2 档（镡）','幸运暴击 2 档（附直觉）',2,0),
('门瑞欧镀层复合锭','主包 `menril-silicon_sic_sic_cmc`','2.2.4','metal','暴伤 2 档','精准 2 档','—',2,0),
('δ 尘','主包 `delta_dust`','3.1.3','scale','—','精准 3 档（鞘、镡）','幸运暴击 3 档',3,0),
('土星环合金锭','主包 `saturn_ring_alloy_ingot`','3.3.2','metal','暴伤 3 档','精准 3 档','—',3,0),
('红色刚玉簇 `quark:red_corundum_cluster`','DLC 刀条材料（主世界 3.3 解锁后可采）','3.3','gem','暴伤 3 档','精准 3 档（镡）','—',3,1),
('飞龙核心','主包 `wyvern_core`','3.3.6','gem','暴伤 3 档','精准 3 档（镡）','幸运暴击 3 档（附直觉）',3,0),
('ε 尘','主包 `epsilon_dust`','4.1.3','scale','—','精准 4 档（鞘、镡）','幸运暴击 4 档',4,0),
('星界宝石徽章 `kubejs:astral_gem_badge`','DLC 镶嵌材料','4.2','dlc3_socket','—','—','幸运暴击 4 档（附直觉）',4,1),
]
mats_table(d,M)
w()
w('青金石、无瑕青金石（Tetra 自带镶嵌）不加词条：青金石在主包里最早何时能稳定取得尚未核实，按主世界矿物算要到 3.3，按村民交易可能更早，词条档位定不下来。4.x 没有暴击刀条材料，靠刀条材料的升格和会心 IV 档。表中的材料都可升格：DLC 材料按目标阶段重算硬度、密度，主包与 Tetra 自带材料只提高词条档（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。'); w()
w('## 4. 施工改造'); w()
C=[
('横扫','血槽','绿宝石 ×2 ＋ 铁锭','贵豪水晶 ＋ 绿宝石','飞龙核心 ＋ 绿宝石','ε 尘 ＋ 绿宝石',[1,2,3,4]),
('会心','刃形','娜迦鳞片 ×2 ＋ 金锭','门瑞欧镀层复合锭 ＋ 粗野兽牙','土星环合金锭 ＋ 红色刚玉簇','ε 尘 ＋ 星界宝石徽章',[1,2,3,4]),
('赌徒','鞘芯','—','远古金属块 ＋ 贵豪水晶','δ 尘 ＋ 红色刚玉簇','星界宝石徽章 ＋ ε 尘',[2,3,4]),
('珠光纹样','纹饰与套装','—','宿主或眼眸纹饰模板 ＋ 水星石','同 II ＋ δ 尘','同 II ＋ ε 尘',[2,3,4]),
('薄荷纹样','纹饰与套装','—','—','牧民或塑造纹饰模板 ＋ 绿宝石（3.3）','同 III ＋ ε 尘',[3,4]),
('暴击纸符','鞘符','纸 ＋ 线','纸 ＋ 贵豪水晶','纸 ＋ δ 尘','纸 ＋ ε 尘',[1,2,3,4]),
('幸运护符','护甲镶嵌','绿宝石 ＋ 紫晶石','金粒 ×4 ＋ 贵豪水晶','飞龙核心 ＋ 绿宝石','星界宝石徽章 ＋ 绿宝石',[1,2,3,4]),
]
cons_table(d,C,['打磨（三条线共用用料）','打磨','I：绿宝石','II：贵豪水晶','III：飞龙核心','IV：ε 尘；V：星界宝石徽章'])
w()
w('暴击纸符占刀鞘的鞘符位，与[刀鞘书页](DLC3-刀鞘书页体系设计.md)、战术卷轴共用一位。'); w()
w('## 5. 规则与上限'); w()
bullets(d,['**暴击。** DLC 的暴击率、暴击伤害与主包材料自带的相加，按主包的暴击流程结算一次；暴击率超过 100% 的部分无效。',
 '**横扫。** 副目标是本轮没被这一击打中的敌人；同一敌人每轮只受一次。',
 '**会心。** 只认近战直击的暴击，派生伤害不会暴击，也不触发会心。',
 '**赌徒。** 每次 A 系收尾最多判一次；评分掉出 S 后不再判定。成功时的加成超过单次上限（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）的部分转为 3 秒全伤害加成。',
 '**幸运。** DLC 给的幸运全身上限 +2，只影响战利品与幸运相关的原生判定。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 63 项暴击材料定义按下表落地。'); w()
X=[(6,'armor_socket/duke_coin_curio_armor','1.1.4','归并幸运护符 I'),(9,'armor_socket_special/pristine_emerald_armor','1.1.4','幸运护符 I'),
(27,'bone/brute_tusk','2.2','DLC 刀条材料：粗野兽牙'),(36,'bone/heavy_bone','2.2','归并粗野兽牙'),
(48,'fibre/phantom_membrane','1.1','转给幻影刃体系（Tetra 幻翼膜，缠带：剑势）'),(52,'fibre/black_beetle_vocalcord','1.1','归并 Tetra 皮革（缠带：暴伤）'),
(56,'fibre/vine_0','3.3','归并红色刚玉簇'),(74,'gem/emerald_block','1.1.4','归并 Tetra 与主包绿宝石'),
(80,'gem/red_corundum_cluster','3.3','DLC 刀条材料：红色刚玉簇'),(90,'gem/flawless_red_corundum_cluster','4.x','归并红色刚玉簇的四阶升格'),
(100,'gem/mint_crystal','4.1.3','归并横扫 IV'),(103,'gem/prismalite_gem','3.3.6','归并主包飞龙核心'),
(113,'socket/mint_crystal_shard','3.3.6','归并横扫 III（原塑造）'),(114,'heavy_core/ancient_metal_block','2.2','赌徒 II 施工料'),
(124,'heavy_core/emerald_block','1.1.4','归并横扫 I'),(133,'heavy_core/pearlescent_block','2.2','赌徒 II'),
(134,'heavy_core/prismalite_block','3.3','赌徒 III'),(136,'heavy_core/refine_meror_metal_block','3.3','归并会心 III'),
(149,'heavy_core/meror_metal_block','4.x','归并赌徒 IV'),(212,'metal/kleve_ingot','1.2.4','归并会心 I'),
(213,'metal/molten_metal_ingot','1.1.1','归并 Tetra 与主包金（精准）'),(252,'metal/behemoth_ingot','2.2.4','归并主包门瑞欧镀层复合锭'),
(255,'metal/evil_ingot','2.2.4','归并会心 II'),(263,'metal/meror_metal_ingot','2.2.2','归并主包贵豪'),
(265,'metal/pearlescent_ingot','2.1.1','珠光纹样 II 施工料'),(267,'metal/refine_meror_metal_ingot','2.2.4','归并会心 II'),
(290,'misc/eerie_shard','1.1.4','归并横扫 I（附直觉）'),(302,'paper/village_hero_honor','1.1.4','归并薄荷纹样'),
(304,'paper/map','1.1','暴击纸符 I'),(305,'paper/scroll_rolled','1.1','暴击纸符 I'),
(313,'paper/netherman_note','1.3','归并暴击纸符 I'),(314,'paper/bolok_research_notes','2.2','暴击纸符 II'),
(315,'paper/second_rounder_map','4.x','暴击纸符 IV'),(318,'paper/witch_coven_map','2.2','归并暴击纸符 II'),
(319,'paper/wonderlin_cave_map','3.1','暴击纸符 III'),(322,'paper/botanize_village_map','2.2','归并薄荷纹样'),
(329,'reagent/reagent_emerald','1.1.4','归并 Tetra 与主包绿宝石'),(377,'rod/banshee_rod','1.3','归并会心 I'),
(386,'rod/bulge_rod','1.2.4','归并会心 I'),(456,'skin/leather','1.1','归并 Tetra 皮革（缠带：暴伤）'),
(457,'skin/leivekilth_rimepelt','3.3','归并红色刚玉簇'),(473,'smithing_template_materials/emerald','1.1.4','归并薄荷纹样'),
(488,'smithing_template_materials/meror_metal_ingot','3.x','归并珠光纹样'),(489,'smithing_template_materials/refine_meror_metal_ingot','4.x','归并珠光纹样'),
(497,'socket/chungus_emerald','1.1.4','归并 Tetra 绿宝石（镶嵌）'),(504,'socket/emerald','1.1.4','归并 Tetra 绿宝石（镶嵌：幸运暴击）'),
(520,'socket/lapis','—','不加词条（青金石取得时间未核实）'),(531,'socket/pristine_emerald','1.1.4','归并 Tetra 绿宝石（镶嵌）'),
(532,'socket/pristine_lapis','—','不加词条（同青金石）'),(537,'socket/sigil_of_eden','2.2.2','归并主包贵豪（镶嵌）'),
(544,'socket/void_worm_eye','2.2.4','归并赌徒 II'),(558,'socket/machine_star','—','转给机械体系'),
(560,'socket/meltdream_crystal_0','2.2.2','归并主包贵豪'),(589,'socket/creat_netherstarite','4.2','归并星界宝石徽章'),
(592,'socket/gazing_pearl','3.3','归并会心 III（原窥愿）'),(684,'toulu/kleve_head','1.1.4','归并幸运护符 I'),
(703,'toulu/behemoth_head','2.2.2','归并幸运护符 II'),(712,'trim_smithing_template/host_armor_trim_smithing_template','1.1','珠光纹样（宿主模板；原暴击转化）'),
(713,'trim_smithing_template/raiser_armor_trim_smithing_template','3.3','薄荷纹样（模板）'),(716,'trim_smithing_template/shaper_armor_trim_smithing_template','3.3','薄荷纹样（塑造模板也可；原塑造）'),
(728,'trim_smithing_template/eye_armor_trim_smithing_template','3.3','珠光纹样（眼眸模板也可；原洞悉）'),(741,'upgrade_templates/mint_upgrade_template','4.x','归并薄荷纹样'),
(742,'upgrade_templates/pearlescent_upgrade_smithing_template','3.x','珠光纹样 III')]
disp_table(d,X)
w()
cnt=count_options([(m[7],m[8]) for m in M],[c[6] for c in C],[1,1,1])
w(f"暴击、幸运与横扫体系的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['2.x、3.x、4.x 各配一套暴击成套配装（暴伤刀条、精准柄鞘镡、幸运暴击、暴击纸符、横扫、会心、赌徒或纹样（薄荷 3.x 起）、对应打磨），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。',
 '用实际暴击率 p 与暴击倍率 m 验证期望 1 + p × (m − 1)，暴击率堆到 100% 时检查溢出无效。',
 '测赌徒在 S 评分内外的开关，以及大额成功时的上限窗口。',
 '测横扫无副目标、副目标同帧死亡等边界。'])
p=os.path.join(DOCS,'DLC3-暴击幸运与横扫体系设计.md'); print(d.save(p), cnt)
print('暴伤10',v(R['暴伤10'],'attr'),'精准4',v(R['精准4'],'pct'),'幸运',v(R['幸运'],'pct')); print('横扫',v(R['横扫'],'Bp'),'会心',v(R['会心'],'Bp')); print('赌徒',gcell(R['赌徒']))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 暴击率、暴伤直接加神话属性（attributeslib:crit_chance、crit_damage），由神话属性的暴击流程结算。
# 会心：近战直击时按玩家暴击率单独判一次（2026-12-02 作者定），成功追加独立物理段，冷却 1 秒。
# 赌徒：S 评分时 A 系收尾首中按「暴击率 × 0.8」判一次，成功这一击 ×(1 + 数值)，超出单次上限的部分转为全伤害窗口。
# 直觉：材料词条表标「附直觉」的材料多出功能词条 intuition，击杀后打磨进度 +5%，每 60 刻一次。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
CRIT = 'attributeslib:crit_chance'
EFFECTS = [
 dict(id='crit_damage', name='暴伤', source=('trait', 'crit_damage'), slots=['blade_material', 'wrap'], share=10,
      kind='attribute', params={'attribute': 'attributeslib:crit_damage', 'operation': 'addition'}, values=R['暴伤10']),
 dict(id='crit_precision', name='精准', source=('trait', 'precision'), slots=['handle_material', 'scabbard_material', 'tsuba_material'],
      share=4, kind='attribute', params={'attribute': CRIT, 'operation': 'addition'}, values=R['精准4']),
 dict(id='crit_lucky', name='幸运暴击', source=('trait', 'lucky_crit'), slots=['socket'], share=8, kind='attribute',
      params={'attribute': CRIT, 'operation': 'addition'}, values=R['幸运']),
 dict(id='crit_lucky_luck', name='幸运暴击：幸运', source=('trait', 'lucky_crit'), slots=['socket'], share=0, kind='attribute',
      params={'attribute': 'minecraft:generic.luck', 'operation': 'addition'}, values=ONE),
 dict(id='crit_paper', name='暴击纸符', source=('improvement', 'slashblade/dlc3_charm/crit_paper'), share=5, kind='attribute',
      params={'attribute': CRIT, 'operation': 'addition'}, values=R['纸符']),
 dict(id='crit_lucky_charm', name='幸运护符', source=('improvement', 'armor/dlc3_armor_socket/lucky_charm'), share=3,
      kind='attribute', params={'attribute': 'attributeslib:crit_damage', 'operation': 'addition', 'single_per_body': True},
      values=R['暴伤3']),
 dict(id='crit_sweep', name='横扫', source=('improvement', 'slashblade/dlc3_fuller/sweep'), share=10, entry='E03', cooldown=2.75,
      kind='derived_damage', params={'damage_type': 'physical', 'aoe_radius': 3, 'aoe_max': 2, 'aoe_ratio': 0.3},
      values=R['横扫']),
 dict(id='crit_trim_mint', name='薄荷纹样 4 件', source=('set', 'mint', 4), share=4, kind='derived_damage',
      merge_into='crit_sweep', values=R['薄荷']),
 dict(id='crit_insight', name='会心', source=('improvement', 'slashblade/dlc3_edge/insight'), share=10, entry='E01',
      first_hit_only=False, cooldown=1, kind='derived_damage', conditions=[{'type': 'chance_attribute', 'attribute': CRIT}],
      params={'damage_type': 'physical'}, values=R['会心']),
 dict(id='crit_gambler', name='赌徒', source=('improvement', 'slashblade/dlc3_core/gambler'), share=10, entry='E03',
      kind='merge_hit', conditions=[{'type': 'rank', 'min': 'S'}, {'type': 'chance_attribute', 'attribute': CRIT, 'scale': 0.8}],
      params={'capped': True}, values=R['赌徒']),
 dict(id='crit_trim_pearl', name='珠光纹样 4 件', source=('set', 'pearl', 4), share=4, kind='merge_hit',
      merge_into='crit_gambler', values=R['珠光']),
 dict(id='crit_intuition', name='直觉', source=('trait', 'intuition'), share=0, entry='E19', cooldown=3,
      kind='hone_progress', values={g: 0.05 for g in ONE}),
 dict(id='crit_hone_damage', name='暴击打磨', source=('improvement', 'slashblade/dlc3_hone/crit'), share=2, kind='attribute',
      params={'attribute': 'attributeslib:crit_damage', 'operation': 'addition', 'per_level': True}, values=R['暴伤级']),
 dict(id='crit_hone_gambler', name='赌徒打磨', source=('improvement', 'slashblade/dlc3_hone/gambler'), share=2,
      kind='merge_hit', merge_into='crit_gambler', params={'per_level': True}, values=R['赌徒级']),
 dict(id='crit_hone_sweep', name='横扫打磨', source=('improvement', 'slashblade/dlc3_hone/sweep'), share=2,
      kind='derived_damage', merge_into='crit_sweep', params={'per_level': True}, values=R['横扫级']),
]
CONS = {
 '横扫': dict(key='slashblade/dlc3_fuller/sweep', desc='A 系收尾命中后追加一段物理伤害，波及附近两个敌人。'),
 '会心': dict(key='slashblade/dlc3_edge/insight', desc='近战直击时按暴击率另判一次，成功时追加一段物理伤害。'),
 '赌徒': dict(key='slashblade/dlc3_core/gambler', desc='评分达到 S 时，A 系收尾按暴击率另判一次，成功时这一击的伤害提高。'),
 '珠光纹样': dict(key='armor/dlc3_trim/pearl', desc='珠光纹样的纹饰。4 件时加强赌徒。'),
 '薄荷纹样': dict(key='armor/dlc3_trim/mint', desc='薄荷纹样的纹饰。4 件时加强横扫。'),
 '暴击纸符': dict(key='slashblade/dlc3_charm/crit_paper', desc='暴击率提高。'),
 '幸运护符': dict(key='armor/dlc3_armor_socket/lucky_charm', desc='暴击伤害提高。护甲镶嵌的输出效果全身仅一枚生效。'),
}
HONES = [
 dict(key='slashblade/dlc3_hone/crit', name='暴击打磨', desc='暴击伤害提高。'),
 dict(key='slashblade/dlc3_hone/gambler', name='赌徒打磨', desc='赌徒成功时的增伤提高。'),
 dict(key='slashblade/dlc3_hone/sweep', name='横扫打磨', desc='横扫的伤害提高。'),
]
HONE_LEVELS = {1: ('绿宝石', 1), 2: ('贵豪水晶', 1), 3: ('飞龙核心', 1), 4: ('ε 尘', 1), 5: ('星界宝石徽章', 1)}
EN = {
 'slashblade/dlc3_fuller/sweep': ('Sweep', 'A-combo finishers add a physical hit that also strikes two nearby enemies.'),
 'slashblade/dlc3_edge/insight': ('Insight', 'Melee hits roll crit chance once more; on success, add a physical hit.'),
 'slashblade/dlc3_core/gambler': ('Gambler', 'At rank S, A-combo finishers roll crit chance once more; on success, that hit deals more damage.'),
 'armor/dlc3_trim/pearl': ('Pearl Trim', 'Pearl trim. Four pieces strengthen Gambler.'),
 'armor/dlc3_trim/mint': ('Mint Trim', 'Mint trim. Four pieces strengthen Sweep.'),
 'slashblade/dlc3_charm/crit_paper': ('Critical Talisman', 'Raises crit chance.'),
 'armor/dlc3_armor_socket/lucky_charm': ('Lucky Charm', 'Raises crit damage. Only one armor socket offense effect takes effect at a time.'),
 'slashblade/dlc3_hone/crit': ('Critical Honing', 'Raises crit damage.'),
 'slashblade/dlc3_hone/gambler': ('Gambler Honing', 'Raises the Gambler bonus.'),
 'slashblade/dlc3_hone/sweep': ('Sweep Honing', 'Raises Sweep damage.'),
}

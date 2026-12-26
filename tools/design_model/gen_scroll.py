import os
from tpl import *
R={}
R['猎手']=buff(5,1.10,0.3); R['贪婪']=frac(5,0.90); R['步骤']=per_proc(5,0.22,1.05,'merge',0.69); R['宇宙']=frac(5,0.90)
R['万钧']=per_proc(5,0.4,1.0,'magic'); R['生存者']={g:4.5*x for g,x in defense(4).items()}
R['石化']={g:30*x for g,x in defense(2).items()}; R['迷灯']=per_proc(3,0.1,1.20,'magic'); R['常驻2']=defense(2)
R['虚空']=only(per_proc(3,0.25,1.05,'magic'),'234'); R['魔抗2']=only({g:3*x for g,x in defense(2).items()},'234'); R['天使']=per_proc(3,0.2,1.05,'elem')
R['复苏']={g:x*0.05/0.5 for g,x in defense(2).items()}; R['以太']=only({g:3*x/0.3 for g,x in defense(2).items()},'234')
def p3(d): return ' | '.join((f'{d[g]*100:.3f}%' if g in d else '—') for g in '1234')
d=Doc(); w=d.w
w('# DLC3 战术卷轴与法术石体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。**战术卷轴**装在刀鞘的鞘符位（与书页、诅咒纸符、工坊衬件四选一），一张卷轴只用鞘符位的输出 5 份或防御 4 份之一，或者是不占份额的功能卷轴。**法术石**装在护甲镶嵌位，同一玩家只有一枚生效，用护甲镶嵌的输出 3 份与这一件的防御 2 份。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['固定伤害（0.08 × B 等）、固定回复（1 点生命）和「取最高」的写法一律改为按份额计算。',
 '法术石不再占饰品位，只放护甲镶嵌位（见[槽位与饰品总表](DLC3-槽位与饰品总表.md)）。',
 '升天卷轴的创造飞行会绕开主包的关卡通行，取消；危机护盾（原脱险）与刀鞘书页的归途重复，并入书页。夜影并入幽静纹样，星云之眼并入幻术迷灯。',
 '万钧卷轴并入雷霆的唤雷；无知、千咒转给诅咒戒指（诅咒纸符）；暴戾已并入暴击体系。充能核心、烈焰核心、海洋之石、狱刃护符、失落引擎分别由雷霆、火焰、渊海、雷霆、机械体系承接。'])
w()
w('## 1. 战术卷轴'); w()
effects(d,[
('猎手卷轴','鞘符','5','E03 A 系收尾挂标，击杀被标记的目标后 3 秒','增益：全伤害 +x%','1.10',v(R['猎手'],'pct')),
('贪婪卷轴','鞘符','5','E20 常驻，按刀上的抢夺等级（III 级满值）','近战直击 +x%','0.90',v(R['贪婪'],'pct')),
('步骤卷轴','鞘符','5','E03 A 系收尾，前 1 秒内移动过 3 格，4.5 秒','并入命中','1.05',v(R['步骤'],'pct')),
('宇宙卷轴','鞘符','5','E20 常驻，按刀上不同普通附魔的种数（8 种满值）','近战直击 +x%','0.90',v(R['宇宙'],'pct')),
('万钧卷轴','鞘符','5','并入唤雷（见雷霆体系）','魔法','1.00',v(R['万钧'],'Bm')),
])
w()
w('**防御卷轴**：生存者卷轴（防御 4 份）——受到敌对伤害后 1.5 秒内闪避成功，在 4 秒内回复最大生命的 '+v(R['生存者'],'pct').replace(' | ','／')+'，90 秒一次。'); w()
w('**功能卷轴**（不占份额）：经验修复——击杀产生经验时，最多用 2 点经验修复主手刀 3 点耐久，5 秒一次。探索卷轴 2026-12-03 移除。'); w()
w('## 2. 法术石'); w()
w('法术石只能有一枚生效，取头盔、胸甲、护腿、靴子顺序的第一枚，与其他体系的护甲镶嵌输出项（反震镶件、胸针、王魂、反刃、幸运护符、各元素法术石等）共用这一枚。'); w()
d.table(['法术石','输出 3 份','1 档','2 档','3 档','4 档','防御 2 份（本件）'],[
 ['石像之心','—','—','—','—','—','按主动技能键石化 4 秒，期间受到的伤害 −'+v(R['石化'],'pct').replace(' | ','／')+'，移速 −25%，120 秒冷却'],
 ['幻术迷灯','E16 闪避后的下一轮幻影剑首中，魔法，k 1.20',v(R['迷灯'],'Bm'),'受到的敌对直接伤害 −'+v(R['常驻2'],'pct').replace(' | ','／')],
 ['虚空珍珠','并入咒蚀（见咒印体系）',v(R['虚空'],'Bm'),'受到的魔法伤害 −'+v(R['魔抗2'],'pct').replace(' | ','／')+'（只算魔法）'],
 ['天使祝福','E15 一轮幻影剑首中，元素（圣），5 秒',v(R['天使'],'Bnc'),'受到的敌对直接伤害 −'+v(R['常驻2'],'pct').replace(' | ','／')],
 ['复苏叶','—','—','—','—','—','5 秒未受伤后每秒回复最大生命 '+p3(R['复苏']).replace(' | ','／')],
 ['以太核心','—','—','—','—','—','闪避后 3 秒内受到的投射物伤害 −'+v(R['以太'],'pct').replace(' | ','／')]],
 ['---','---','---:','---:','---:','---:','---'])
w()
w('石像之心、复苏叶、以太核心只用防御份额，换来的是不和其他输出项抢「一枚生效」的位置：它们装在其他件上时，输出项照常生效。复苏叶按「一半时间满足 5 秒未受伤」折算，以太核心按闪避后窗口占 30% 折算，石化按每 120 秒 4 秒折算。'); w()
w('## 3. 施工改造'); w()
w('卷轴与法术石的 II–IV 档在首档用料上加该阶段的催化：II 熔核炽铁，III 奇点合金，IV 托林纤维。Tetra 工作台一张原理图最多 3 格，卷轴本身就是纸，施工料不再放纸（2026-12-03 作者定）。'); w()
P=[('猎手卷轴','鞘符','骨头 ＋ 白色羊毛（1.1）',[1,2,3,4]),('贪婪卷轴','鞘符','金粒 ＋ 绿宝石（1.1）',[1,2,3,4]),
('步骤卷轴','鞘符','寒风境云 ＋ 风锻板（1.2.6）',[1,2,3,4]),('宇宙卷轴','鞘符','青金石块 ＋ 紫晶石（1.2.1）',[1,2,3,4]),
('万钧卷轴','鞘符','避雷针 ＋ 紫晶石（1.2.1）',[1,2,3,4]),('生存者卷轴','鞘符','面包 ＋ 兔皮（1.1）',[1,2,3,4]),
('经验修复卷轴','鞘符','线 ＋ 青金石（1.1）',[1]),
('石像之心','护甲镶嵌','感应砖 ＋ 铜块（1.2.3）',[1,2,3,4]),('幻术迷灯','护甲镶嵌','紫晶石 ＋ 灵魂灯笼（1.2.1）',[1,2,3,4]),
('虚空珍珠','护甲镶嵌','虚空石 ＋ 末影珍珠（2.2.2）',[2,3,4]),('天使祝福','护甲镶嵌','光之根簇 ＋ 荧石粉（1.2.3）',[1,2,3,4]),
('复苏叶','护甲镶嵌','钢叶 ＋ 甜浆果（1.2.3）',[1,2,3,4]),('以太核心','护甲镶嵌','天晶混合锭 ＋ 幽光紫水晶（2.2）',[2,3,4])]
d.table(['卷轴或法术石','配装位','首档用料'],[[a,b,c] for a,b,c,_ in P])
w()
w('## 4. 规则与上限'); w()
bullets(d,['**鞘符位**一把刀只有一项。更换卷轴时，各效果的玩家冷却继续计时。',
 '**单次上限。** 万钧、幻术迷灯、虚空珍珠按扣魔抗后的有效伤害判断，天使祝福按元素伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）。',
 '**贪婪、宇宙**按主手刀实际生效的附魔计算，主包材料附魔计入；诅咒附魔不算普通附魔。',
 '**经验修复**与主包的经验修补附魔各自结算。',
 '**天使祝福**的圣属性伤害直接用 Elder Bosses 的 `elder_bosses:curio_holy`（属于 `elder_bosses:holy` 标签，无视护甲）；首领对圣属性的倍率和饰品的圣属性减免照常生效。'])
w()
w('## 5. 原材料定义的去向'); w()
w('原包 26 项定义按下表落地。'); w()
X=[(419,'enigmaticlegacy:xp_scroll','1.1','经验修复卷轴'),(420,'enigmaticlegacy:escape_scroll','2.1','转给刀鞘书页：归途'),
(421,'enigmaticaddons:explorer_scroll','—','取消：探索卷轴 2026-12-03 移除'),(422,'enigmaticaddons:hunter_scroll','1.1','猎手卷轴'),
(423,'enigmaticaddons:survivor_scroll','1.1','生存者卷轴'),(424,'enigmaticlegacy:heaven_scroll','—','取消：创造飞行'),
(425,'enigmaticaddons:cursed_xp_scroll','—','转给诅咒戒指：诅咒纸符（原无知）'),(426,'enigmaticlegacy:avarice_scroll','1.1','贪婪卷轴'),
(427,'enigmaticaddons:thunder_scroll','1.2','万钧卷轴（并入唤雷）'),(428,'enigmaticaddons:night_scroll','2.2','转给护甲纹饰：幽静纹样'),
(429,'enigmaticlegacy:fabulous_scroll','1.2','步骤卷轴'),(430,'enigmaticlegacy:cursed_scroll','—','转给诅咒戒指：诅咒纸符（原千咒）'),
(431,'enigmaticlegacy:cosmic_scroll','1.2','宇宙卷轴'),(432,'enigmaticaddons:violence_scroll','—','转给暴击体系（暴戾已并入横扫、会心）'),
(609,'enigmaticlegacy:golem_heart','1.2','石像之心'),(610,'enigmaticlegacy:ocean_stone','—','转给渊海体系：水息'),
(611,'enigmaticaddons:hell_blade_charm','—','转给雷霆体系：充能核心'),(612,'enigmaticaddons:illusion_lantern','1.2','幻术迷灯'),
(613,'enigmaticlegacy:void_pearl','2.2','虚空珍珠'),(614,'enigmaticlegacy:eye_of_nebula','1.2','归并幻术迷灯'),
(615,'cloudy:energized_core','2.1','转给雷霆体系：充能核心'),(616,'enigmaticlegacy:blazing_core','2.2','转给火焰体系：火焰法术石'),
(618,'enigmaticlegacy:angel_blessing','1.2','天使祝福'),(619,'enigmaticaddons:revival_leaf','1.2','复苏叶'),
(620,'enigmaticaddons:lost_engine','—','转给机械体系（动力核心）'),(621,'enigmaticaddons:etherium_core','2.2','以太核心')]
disp_table(d,X)
w()
cnt=count_options([],[p[3] for p in P],[])
w(f"本文档的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 6. 验收'); w()
bullets(d,['五张输出卷轴与刀鞘书页、诅咒纸符各测一轮，确认同为鞘符 5 份时输出提升相近（贪婪、宇宙按满值）。',
 '两枚法术石装在不同护甲上，确认只有第一枚的输出生效，另一枚的防御 2 份照常。'])
p=os.path.join(DOCS,'DLC3-战术卷轴与法术石体系设计.md'); print(d.save(p), cnt)
for k in R: print(k, {g:round(x,4) for g,x in R[k].items()})

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 只导出战术卷轴（鞘符位）；法术石在 P5。II–IV 档在首档用料上加该阶段的催化，施工料不放纸（2026-12-03 作者定）。
# 猎手卷轴的标记持续 10 秒（文档未写，实装时定）；贪婪、宇宙按主手刀的附魔折算；步骤按前 1 秒的移动距离。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
CAT = {2: ('熔核炽铁', 1), 3: ('奇点合金', 1), 4: ('托林纤维', 1)}
def _tiers(first, tiers):
    cells = [[(n, c)] for n, c in first]
    return {t: cells if t == 1 else cells + [[CAT[t]]] for t in tiers}
HUNTER = {'id': 'scroll_hunter', 'max': 1, 'duration': 10, 'clear': ['death', 'dimension']}
EFFECTS = [
 dict(id='scroll_hunter_mark', name='猎手卷轴：标记', source=('improvement', 'slashblade/dlc3_charm/hunter_scroll'), share=0,
      entry='E03', kind='mark', params={'apply_mark': HUNTER}, values=ONE),
 dict(id='scroll_hunter', name='猎手卷轴', source=('improvement', 'slashblade/dlc3_charm/hunter_scroll'), share=5, entry='E19',
      kind='buff_window', conditions=[{'type': 'target_mark', 'id': 'scroll_hunter'}], params={'duration': 3},
      values=R['猎手']),
 dict(id='scroll_greed', name='贪婪卷轴', source=('improvement', 'slashblade/dlc3_charm/greed_scroll'), share=5,
      kind='conditional_bonus', params={'direct_only': True, 'scale_by_enchant': {'id': 'minecraft:looting', 'max': 3}},
      values=R['贪婪']),
 dict(id='scroll_step', name='步骤卷轴', source=('improvement', 'slashblade/dlc3_charm/step_scroll'), share=5, entry='E03',
      cooldown=4.5, kind='merge_hit', conditions=[{'type': 'moved_recently', 'blocks': 3, 'seconds': 1}],
      params={'capped': True}, values=R['步骤']),
 dict(id='scroll_cosmos', name='宇宙卷轴', source=('improvement', 'slashblade/dlc3_charm/cosmos_scroll'), share=5,
      kind='conditional_bonus', params={'direct_only': True, 'scale_by_enchant_count': 8}, values=R['宇宙']),
 dict(id='scroll_thunder', name='万钧卷轴', source=('improvement', 'slashblade/dlc3_charm/thunder_scroll'), share=5,
      kind='derived_damage', merge_into='thunder_call', values=R['万钧']),
 dict(id='scroll_survivor', name='生存者卷轴', source=('improvement', 'slashblade/dlc3_charm/survivor_scroll'), share=4,
      defensive=True, entry='E16', cooldown=90, kind='heal', conditions=[{'type': 'recent_hostile_hit', 'seconds': 1.5}],
      params={'ticks': 4, 'interval': 20}, values=R['生存者']),
 dict(id='scroll_xp_repair', name='经验修复卷轴', source=('improvement', 'slashblade/dlc3_charm/xp_repair_scroll'), share=0,
      cooldown=5, kind='xp_repair', values=ONE),
]
CONSTRUCTIONS = [
 dict(key='slashblade/dlc3_charm/hunter_scroll', name='猎手卷轴', slot='charm',
      desc='A 系收尾命中时标记目标，击杀被标记的目标后伤害短时间提高。', tiers=_tiers([('骨头', 1), ('白色羊毛', 1)], [1, 2, 3, 4])),
 dict(key='slashblade/dlc3_charm/greed_scroll', name='贪婪卷轴', slot='charm',
      desc='按刀上的抢夺等级提高近战直击伤害。', tiers=_tiers([('金粒', 1), ('绿宝石', 1)], [1, 2, 3, 4])),
 dict(key='slashblade/dlc3_charm/step_scroll', name='步骤卷轴', slot='charm',
      desc='移动中的 A 系收尾伤害提高。', tiers=_tiers([('寒风境云', 1), ('风锻板', 1)], [1, 2, 3, 4])),
 dict(key='slashblade/dlc3_charm/cosmos_scroll', name='宇宙卷轴', slot='charm',
      desc='按刀上普通附魔的种数提高近战直击伤害。', tiers=_tiers([('青金石块', 1), ('紫晶石', 1)], [1, 2, 3, 4])),
 dict(key='slashblade/dlc3_charm/thunder_scroll', name='万钧卷轴', slot='charm',
      desc='加强唤雷。', tiers=_tiers([('避雷针', 1), ('紫晶石', 1)], [1, 2, 3, 4])),
 dict(key='slashblade/dlc3_charm/survivor_scroll', name='生存者卷轴', slot='charm',
      desc='受击后不久闪避成功时，在数秒内持续回复生命值。', tiers=_tiers([('面包', 1), ('兔皮', 1)], [1, 2, 3, 4])),
 dict(key='slashblade/dlc3_charm/xp_repair_scroll', name='经验修复卷轴', slot='charm',
      desc='击杀掉落经验时，消耗少量经验值修复主手拔刀剑。', tiers=_tiers([('线', 1), ('青金石', 1)], [1])),
]
EN = {
 'slashblade/dlc3_charm/hunter_scroll': ('Hunter Scroll', 'A-combo finishers mark targets; killing a marked target briefly raises damage.'),
 'slashblade/dlc3_charm/greed_scroll': ('Greed Scroll', 'Raises melee hit damage by the blade\'s Looting level.'),
 'slashblade/dlc3_charm/step_scroll': ('Step Scroll', 'A-combo finishers while moving deal more damage.'),
 'slashblade/dlc3_charm/cosmos_scroll': ('Cosmos Scroll', 'Raises melee hit damage by the number of enchantments on the blade.'),
 'slashblade/dlc3_charm/thunder_scroll': ('Thunder Scroll', 'Strengthens Call Lightning.'),
 'slashblade/dlc3_charm/survivor_scroll': ('Survivor Scroll', 'Dodging shortly after being hit heals over a few seconds.'),
 'slashblade/dlc3_charm/xp_repair_scroll': ('Mending Scroll', 'When kills drop experience, a little of it repairs the held blade.'),
}
# 法术石（P5）：护甲镶嵌位。输出项与其他护甲镶嵌输出项共用「一枚生效」；石像之心、复苏叶、以太核心只有防御，不占这一枚。
# 石像之心用主动技能键（action = petrify），石化 4 秒、移速 −25%（移速降低 25 级）。
SK = 'armor/dlc3_armor_socket/'
EFFECTS += [
 dict(id='stone_golem_heart', name='石像之心', source=('improvement', SK + 'golem_heart'), share=2, defensive=True,
      cooldown=120, active=True, kind='active', params={'action': 'petrify', 'window': 4, 'slow_percent': 25}, values=R['石化']),
 dict(id='stone_lantern', name='幻术迷灯', source=('improvement', SK + 'illusion_lantern'), share=3, entry='E15', cooldown=5,
      kind='derived_damage', conditions=[{'type': 'recent_dodge', 'seconds': 3}],
      params={'damage_type': 'magic', 'single_per_body': True}, values=R['迷灯']),
 dict(id='stone_lantern_guard', name='幻术迷灯：防御', source=('improvement', SK + 'illusion_lantern'), share=2, defensive=True,
      kind='defense', params={'categories': ['hostile'], 'single_per_body': True}, values=R['常驻2']),
 dict(id='stone_void_pearl', name='虚空珍珠', source=('improvement', SK + 'void_pearl'), share=3, kind='derived_damage',
      merge_into='hex_corrode', params={'single_per_body': True}, values=R['虚空']),
 dict(id='stone_void_pearl_guard', name='虚空珍珠：防御', source=('improvement', SK + 'void_pearl'), share=2, defensive=True,
      kind='defense', params={'categories': ['magic'], 'single_per_body': True}, values=R['魔抗2']),
 dict(id='stone_angel', name='天使祝福', source=('improvement', SK + 'angel_blessing'), share=3, entry='E15', cooldown=5,
      kind='derived_damage', params={'damage_type': 'holy', 'single_per_body': True}, values=R['天使']),
 dict(id='stone_angel_guard', name='天使祝福：防御', source=('improvement', SK + 'angel_blessing'), share=2, defensive=True,
      kind='defense', params={'categories': ['hostile'], 'single_per_body': True}, values=R['常驻2']),
 dict(id='stone_revival_leaf', name='复苏叶', source=('improvement', SK + 'revival_leaf'), share=2, defensive=True,
      kind='periodic_heal', params={'interval': 1, 'no_damage_seconds': 5}, values=R['复苏']),
 dict(id='stone_ether_core', name='以太核心', source=('improvement', SK + 'ether_core'), share=2, defensive=True, kind='defense',
      conditions=[{'type': 'recent_dodge', 'seconds': 3}], params={'categories': ['projectile']}, values=R['以太']),
]
CONSTRUCTIONS += [
 dict(key=SK + 'golem_heart', name='石像之心', slot='armor_socket', desc='按主动技能键石化数秒，期间受到的伤害大幅降低、移动速度降低。',
      tiers=_tiers([('感应砖', 1), ('铜块', 1)], [1, 2, 3, 4])),
 dict(key=SK + 'illusion_lantern', name='幻术迷灯', slot='armor_socket',
      desc='闪避后的下一轮幻影剑首个命中追加魔法伤害；受到的敌对伤害降低。护甲镶嵌的输出效果全身仅一枚生效。',
      tiers=_tiers([('紫晶石', 1), ('灵魂灯笼', 1)], [1, 2, 3, 4])),
 dict(key=SK + 'void_pearl', name='虚空珍珠', slot='armor_socket', desc='加强咒蚀；受到的魔法伤害降低。护甲镶嵌的输出效果全身仅一枚生效。',
      tiers=_tiers([('虚空石', 1), ('末影珍珠', 1)], [2, 3, 4])),
 dict(key=SK + 'angel_blessing', name='天使祝福', slot='armor_socket',
      desc='一轮幻影剑的首个命中追加神圣伤害；受到的敌对伤害降低。护甲镶嵌的输出效果全身仅一枚生效。',
      tiers=_tiers([('光之根簇', 1), ('荧石粉', 1)], [1, 2, 3, 4])),
 dict(key=SK + 'revival_leaf', name='复苏叶', slot='armor_socket', desc='一段时间未受伤后每秒回复少量生命值。',
      tiers=_tiers([('钢叶', 1), ('甜浆果', 1)], [1, 2, 3, 4])),
 dict(key=SK + 'ether_core', name='以太核心', slot='armor_socket', desc='闪避后短时间内受到的投射物伤害降低。',
      tiers=_tiers([('天晶混合锭', 1), ('幽光紫水晶', 1)], [2, 3, 4])),
]
EN.update({
 SK + 'golem_heart': ('Golem Heart', 'The active skill key petrifies you for a few seconds, greatly reducing damage taken and slowing you.'),
 SK + 'illusion_lantern': ('Illusion Lantern', 'The first hit of the next phantom sword volley after a dodge adds magic damage; reduces hostile damage taken. Only one armor socket offense effect takes effect at a time.'),
 SK + 'void_pearl': ('Void Pearl', 'Strengthens Hex Corrosion; reduces magic damage taken. Only one armor socket offense effect takes effect at a time.'),
 SK + 'angel_blessing': ('Angel\'s Blessing', 'The first hit of a phantom sword volley adds holy damage; reduces hostile damage taken. Only one armor socket offense effect takes effect at a time.'),
 SK + 'revival_leaf': ('Revival Leaf', 'Slowly regenerates health after a while without taking damage.'),
 SK + 'ether_core': ('Ether Core', 'Briefly reduces projectile damage taken after a dodge.'),
})

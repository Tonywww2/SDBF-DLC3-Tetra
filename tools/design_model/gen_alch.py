import os
from tpl import *
R={}
R['力量']=frac(2,0.85); R['狂热']=buff(2,0.95,0.2); R['灼球']=only(per_proc(2,0.3,1.0,'elem'),'234')
R['抗性']=defense(5); R['生命']=defense(5)
R['灵蚀']=per_proc(10,0.2,1.15,'magic'); R['狂暴']=per_proc(10,0.22,1.20,'merge',0.69)
d=Doc(); w=d.w
w('# DLC3 炼金戒指与强化血槽体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。**炼金戒指**占咒戒位（与诅咒戒指二选一，输出 2 份、防御 5 份），有一个输出试剂位和一个防御试剂位。**强化血槽**是刀条的血槽位（输出 10 份），本体系提供灵蚀与狂暴两种。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['原戒指「有效试剂仅一枚」改为一攻一守两个试剂位，分别用咒戒位的输出与防御份额；功能试剂可放进任一位。',
 '原试剂各带的小额固定值（+4% 物理基伤、5% 减伤、最大生命 +2 等）改为按份额计算；耐力、力量、暴怒、隐身、哀恸等重复项归并或转出。',
 '强化血槽收拢为灵蚀、狂暴两种；爆燃、神护、星辰、超载供能分别取消、并入灵蚀、转给工坊部件和火焰体系。',
 '原试剂多来自 Born in Chaos、Unusual End、EEEAB\'s Mobs、Thermal Shock 等主包没有安装的模组，改用主包材料。'])
w()
w('## 1. 炼金戒指'); w()
bullets(d,['**戒坯。** 1.1 用金粒 ×4、铜锭、玻璃瓶制成，由随包的 Tetra JS 注册为模块化饰品，占咒戒位。',
 '**试剂位。** 一个输出位、一个防御位；功能试剂可放进任一位，放进去的那一位就不给份额。',
 '**档。** 试剂按首档用料定起始阶段，II–IV 档加催化：II 熔核炽铁，III 奇点合金，IV 托林纤维。'])
w()
effects(d,[
('力量试剂','咒戒（输出位）','2','E20 常驻','近战直击 +x%','0.85',v(R['力量'],'pct')),
('狂热试剂','咒戒（输出位）','2','E20 生命低于 40% 时（按 20% 时间折算）','增益：全伤害 +x%','0.95',v(R['狂热'],'pct')),
('灼球试剂','咒戒（输出位）','2','E17 受击，5 秒','元素（火），对攻击者','1.00',v(R['灼球'],'Bnc')),
])
w()
d.table(['试剂','配装位','份额','效果','1 档','2 档','3 档','4 档'],[
 ['抗性试剂','咒戒（防御位）','防御 5','受到的敌对直接伤害 −（常驻）',v(R['抗性'],'pct')],
 ['生命试剂','咒戒（防御位）','防御 5','最大生命 +',v(R['生命'],'pct')]],['---','---','---:','---','---:','---:','---:','---:'])
w()
w('**功能试剂**（不占份额，计入平衡模型第 6 节的全身上限）：迅捷——特殊行动冷却 −5%；第三视线——一轮幻影剑的首个目标发光 3 秒；绿宝石——幸运 +1。'); w()
w('## 2. 强化血槽'); w()
effects(d,[
('灵蚀血槽','血槽','10','E06 B 系中段挂灵蚀 6 秒，E07 B 系收尾兑现，5 秒','魔法','1.15',v(R['灵蚀'],'Bm')),
('狂暴血槽','血槽（二选一）','10','E06 B 系中段后 2 秒内 E03 A 系收尾；之后 3 秒受到的伤害 +10%','并入命中','1.20',v(R['狂暴'],'pct')),
])
w()
w('灵蚀含两步配合 +0.10；狂暴含两步配合 +0.10 与代价 +0.10。'); w()
w('## 3. 施工改造'); w()
P=[('力量试剂','咒戒','烈焰粉 ×2 ＋ 玻璃瓶（1.3）',[1,2,3,4]),('狂热试剂','咒戒','骑士金属锭 ＋ 金苹果 ＋ 蜘蛛眼（1.2.5）',[1,2,3,4]),
('灼球试剂','咒戒','熔核炽铁 ＋ 烈焰粉（2.1.2）',[2,3,4]),('抗性试剂','咒戒','感应砖 ＋ 金苹果（1.2.3）',[1,2,3,4]),
('生命试剂','咒戒','金苹果 ×2 ＋ 玻璃瓶（1.1）',[1,2,3,4]),('迅捷试剂','咒戒','红石块 ＋ 玻璃瓶（1.1）',[1]),
('第三视线试剂','咒戒','荧石粉 ＋ 蜘蛛眼（1.3）',[1]),('绿宝石试剂','咒戒','绿宝石 ×2 ＋ 玻璃瓶（1.1）',[1])]
d.table(['试剂','配装位','首档用料'],[[a,b,c] for a,b,c,_ in P])
w()
C=[('灵蚀血槽','血槽','玻璃瓶 ＋ 海神织网 ＋ 金粒','魔力钢 ＋ 玻璃瓶 ＋ 金粒','盖亚魂锭 ＋ 玻璃瓶','神门残片 ＋ 玻璃瓶',[1,2,3,4]),
('狂暴血槽','血槽','骑士金属锭 ＋ 纸 ＋ 金粒','扼塞锭 ＋ 纸 ＋ 金粒','算力锭 ＋ 纸','陨铁锭 ＋ 纸',[1,2,3,4])]
cons_table(d,C,None)
w()
w('## 4. 规则与上限'); w()
bullets(d,['**咒戒位**只有一件：炼金戒指与诅咒戒指二选一。',
 '**单次上限。** 灵蚀按扣魔抗后的有效伤害判断，余烬按元素伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）。',
 '**狂暴的承伤代价**只对 3 秒内的敌对直接伤害生效，不叠加；与诅咒戒指的承伤代价分开计算。',
 '**灵蚀**标记记录施加者和所持刀，换刀清除。'])
w()
w('## 5. 原材料定义的去向'); w()
w('原包 18 项定义按下表落地；另有咒印文档转来的绿宝石（325）、心之水晶（341）分别成为绿宝石试剂和生命试剂。'); w()
X=[(324,'minecraft:blaze_powder','1.3','力量试剂'),(326,'minecraft:glowstone_dust','1.3','第三视线试剂（功能类）'),
(327,'eeeabsmobs:heart_of_pagan','—','狂热试剂（改用骑士金属锭施工）'),(328,'minecraft:redstone','1.1','迅捷试剂（功能类）'),
(330,'born_in_chaos_v1:charmof_endurance','—','归并迅捷试剂'),(331,'born_in_chaos_v1:charmof_fury','—','转给咒印体系：暴怒'),
(332,'born_in_chaos_v1:charmof_power','—','归并力量试剂'),(333,'born_in_chaos_v1:charmof_resistance','—','抗性试剂（改用感应砖施工）'),
(334,'born_in_chaos_v1:charmof_stealth','—','取消：烟隐窗口不另设'),(335,'minecraft:ghast_tear','1.3','转给通用刀镡镶嵌：汲养'),
(337,'unusualend:blazing_orb','—','灼球试剂（改用熔核炽铁施工）'),(340,'unusualend:withering_orb','—','转给咒印体系：咒蚀'),
(350,'pasterdream:fury_spell','—','狂暴血槽'),(354,'art_of_forging:potent_mixture','—','取消：爆燃与火焰体系重复'),
(358,'enigmaticlegacy:ichor_bottle','—','归并灵蚀血槽（神护取消）'),(359,'enigmaticaddons:ichor_droplet','1.2','灵蚀血槽'),
(362,'thermal_shock:pyrogenic_energy','—','转给火焰体系：超载'),(365,'enigmaticaddons:astral_potion','—','转给工坊部件：末影衬（行动力恢复）')]
disp_table(d,X)
w()
cnt=count_options([],[p[3] for p in P]+[c[6] for c in C],[])
w(f"本文档的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 6. 验收'); w()
bullets(d,['戒指两个试剂位各装一枚，确认输出位与防御位的份额互不占用；功能试剂放进防御位时防御份额为零。',
 '灵蚀、狂暴与同档其他血槽对照，输出提升应接近同份额的其他体系。'])
p=os.path.join(DOCS,'DLC3-炼金戒指与强化血槽体系设计.md'); print(d.save(p), cnt)
for k in R: print(k, {g:round(x,4) for g,x in R[k].items()})

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 强化血槽（P4）与炼金戒指（P6，见文件末尾）。灵蚀：B 系中段挂标 6 秒（换刀清除），B 系收尾兑现；
# 狂暴：B 系中段命中后 2 秒内的 A 系收尾并入命中，之后 3 秒自己受到的敌对直接伤害 +10%（不叠加）。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
SPIRIT = {'id': 'alch_spirit', 'max': 1, 'duration': 6, 'clear': ['death', 'dimension', 'blade']}
EFFECTS = [
 dict(id='alch_spirit_mark', name='灵蚀：标记', source=('improvement', 'slashblade/dlc3_fuller/spirit_etch'), share=0,
      entry='E06', kind='mark', params={'apply_mark': SPIRIT}, values=ONE),
 dict(id='alch_spirit', name='灵蚀血槽', source=('improvement', 'slashblade/dlc3_fuller/spirit_etch'), share=10, entry='E07',
      cooldown=5, kind='derived_damage', params={'damage_type': 'magic', 'consume_mark': 'alch_spirit', 'mark_max': 1},
      values=R['灵蚀']),
 dict(id='alch_berserk', name='狂暴血槽', source=('improvement', 'slashblade/dlc3_fuller/berserk'), share=10, entry='E03',
      kind='merge_hit', conditions=[{'type': 'recent_entry', 'entry': 'E06', 'seconds': 2}],
      params={'capped': True, 'self_vulnerable': {'value': 0.1, 'seconds': 3}}, values=R['狂暴']),
]
CONS = {
 '灵蚀血槽': dict(key='slashblade/dlc3_fuller/spirit_etch', desc='B 系中段命中施加灵蚀标记，B 系收尾命中带灵蚀的目标时造成魔法伤害。'),
 '狂暴血槽': dict(key='slashblade/dlc3_fuller/berserk', desc='B 系中段命中后不久的 A 系收尾伤害提高，之后短时间内受到的伤害提高。'),
}
EN = {
 'slashblade/dlc3_fuller/spirit_etch': ('Spirit Etch Fuller', 'B-combo middle hits mark targets; B-combo finishers on marked targets deal magic damage.'),
 'slashblade/dlc3_fuller/berserk': ('Berserk Fuller', 'A-combo finishers shortly after a B-combo middle hit deal more damage, then you take more damage for a short time.'),
}

# 炼金戒指（P6，咒戒位）：戒坯 ＋ 输出试剂位 ＋ 防御试剂位，两位都可空着。试剂每档一张原理图（tpl.catalyst_items），
# 试剂自带档；功能试剂（迅捷、第三视线、绿宝石）只有 I 档，两个试剂位都能装，装在哪一位那一位就不给份额。
RING = 'sdbf_dlc3_tetra:alchemy_ring'
def _reagent(key, name, first, tiers, desc):
    return [dict(key=f'{key}_{t}', name=f'{name} {ROMAN4[t - 1]}' if len(tiers) > 1 else name,
                 items=catalyst_items(first, t), tier=t, desc=desc) for t in tiers]
def _rkeys(parts, key, tiers):
    return [f'{RING}#alchemy_{part}/{key}_{t}' for part in parts for t in tiers]
FUNC = (_reagent('swift', '迅捷试剂', [('红石块', 1), ('玻璃瓶', 1)], [1], '特殊行动冷却缩短。')
        + _reagent('third_eye', '第三视线试剂', [('荧石粉', 1), ('蜘蛛眼', 1)], [1], '一轮幻影剑的首个目标发光数秒。')
        + _reagent('emerald', '绿宝石试剂', [('绿宝石', 2), ('玻璃瓶', 1)], [1], '幸运提高。'))
EFFECTS += [
 dict(id='alch_strength', name='力量试剂', source=('item', _rkeys(['offense'], 'strength', [1, 2, 3, 4])), share=2,
      kind='conditional_bonus', params={'direct_only': True}, values=R['力量']),
 dict(id='alch_frenzy', name='狂热试剂', source=('item', _rkeys(['offense'], 'frenzy', [1, 2, 3, 4])), share=2,
      kind='conditional_bonus', conditions=[{'type': 'low_health', 'below': 0.4}], values=R['狂热']),
 dict(id='alch_fireball', name='灼球试剂', source=('item', _rkeys(['offense'], 'fireball', [2, 3, 4])), share=2, entry='E17',
      cooldown=5, kind='derived_damage', params={'damage_type': 'fire'}, values=R['灼球']),
 dict(id='alch_resist', name='抗性试剂', source=('item', _rkeys(['defense'], 'resist', [1, 2, 3, 4])), share=5, defensive=True,
      kind='defense', params={'categories': ['hostile']}, values=R['抗性']),
 dict(id='alch_life', name='生命试剂', source=('item', _rkeys(['defense'], 'life', [1, 2, 3, 4])), share=5, defensive=True,
      kind='attribute', params={'attribute': 'minecraft:generic.max_health', 'operation': 'multiply_base'}, values=R['生命']),
 dict(id='alch_swift', name='迅捷试剂', source=('item', _rkeys(['offense', 'defense'], 'swift', [1])), share=0, kind='attribute',
      params={'attribute': 'slashblade_sendims:sprint_cd', 'operation': 'addition', 'cap_group': 'sprint_cd', 'group_cap': 0.15},
      values={g: 0.05 for g in ONE}),
 dict(id='alch_third_eye', name='第三视线试剂', source=('item', _rkeys(['offense', 'defense'], 'third_eye', [1])), share=0,
      entry='E15', kind='mark', params={'apply_effects': [{'effect': 'minecraft:glowing', 'amplifier': 0, 'seconds': 3}]}, values=ONE),
 dict(id='alch_emerald', name='绿宝石试剂', source=('item', _rkeys(['offense', 'defense'], 'emerald', [1])), share=0,
      kind='attribute', params={'attribute': 'minecraft:generic.luck', 'operation': 'addition'}, values=ONE),
]
ACCESSORY = dict(item=RING, name='炼金戒指', curios_slot='hex_ring', desc='咒戒饰品。配备一个输出试剂位与一个防御试剂位。', modules=[
 dict(slot='alchemy_ring/band', name='戒坯', x=3, y=-1,
      variants=[dict(key='gold', name='金戒坯', items=[('金粒', 4), ('铜锭', 1), ('玻璃瓶', 1)], stage=1)]),
 dict(slot='alchemy_ring/offense', name='输出试剂', x=-13, y=-1, per_variant=True, variants=(
      _reagent('strength', '力量试剂', [('烈焰粉', 2), ('玻璃瓶', 1)], [1, 2, 3, 4], '近战直击伤害提高。')
      + _reagent('frenzy', '狂热试剂', [('骑士金属锭', 1), ('金苹果', 1), ('蜘蛛眼', 1)], [1, 2, 3, 4], '生命值低于四成时伤害提高。')
      + _reagent('fireball', '灼球试剂', [('熔核炽铁', 1), ('烈焰粉', 1)], [2, 3, 4], '受到伤害时对攻击者造成火焰伤害。')
      + FUNC)),
 dict(slot='alchemy_ring/defense', name='防御试剂', x=3, y=19, per_variant=True, variants=(
      _reagent('resist', '抗性试剂', [('感应砖', 1), ('金苹果', 1)], [1, 2, 3, 4], '受到的敌对伤害降低。')
      + _reagent('life', '生命试剂', [('金苹果', 2), ('玻璃瓶', 1)], [1, 2, 3, 4], '最大生命值提高。')
      + FUNC)),
])
ITEMS = {'金粒': 'minecraft:gold_nugget', '铜锭': 'minecraft:copper_ingot', '玻璃瓶': 'minecraft:glass_bottle',
         '烈焰粉': 'minecraft:blaze_powder', '金苹果': 'minecraft:golden_apple', '蜘蛛眼': 'minecraft:spider_eye',
         '红石块': 'minecraft:redstone_block', '荧石粉': 'minecraft:glowstone_dust', '绿宝石': 'minecraft:emerald'}
EN.update({
 RING: ('Alchemy Ring', 'Hex-ring accessory with one offense reagent slot and one defense reagent slot.'),
 'alchemy_ring/band': ('Band', ''), 'alchemy_ring/offense': ('Offense Reagent', ''), 'alchemy_ring/defense': ('Defense Reagent', ''),
})
for _part in ('offense', 'defense'):
    for _k, _n, _d in [('strength', 'Strength Reagent', 'Raises melee hit damage.'),
                       ('frenzy', 'Frenzy Reagent', 'Raises damage below 40% health.'),
                       ('fireball', 'Fireball Reagent', 'Deals fire damage to attackers when hit.'),
                       ('resist', 'Resistance Reagent', 'Reduces hostile damage taken.'),
                       ('life', 'Life Reagent', 'Raises max health.')]:
        for _t in range(1, 5):
            EN[f'alchemy_{_part}/{_k}_{_t}'] = (f'{_n} {ROMAN4[_t - 1]}', _d)
    for _k, _n, _d in [('swift', 'Swiftness Reagent', 'Shortens the special action cooldown.'),
                       ('third_eye', 'Third Eye Reagent', 'The first target of a phantom sword volley glows for a few seconds.'),
                       ('emerald', 'Emerald Reagent', 'Raises luck.')]:
        EN[f'alchemy_{_part}/{_k}_1'] = (_n, _d)

import os
from tpl import *
R={}
R['戒7']=frac(7,0.95); R['戒17']=frac(17,0.95); R['戒27']=frac(27,0.95); R['层']=defense(10)
R['重芯']=buff(10,0.95,0.5); R['重芯防']={g:x/0.5 for g,x in defense(6).items()}
R['纸符']=frac(5,0.95); R['咒魂纹']=only(frac(4,0.95),'4')
# 体系咒魂 7 份并入主效果时的数值（按主效果的入口、冷却与 k，同其他并入项；物理主效果的并入项不再补护甲）
SOULS=[('炽焰','火焰：熔火兑现','fire_flame_edge,fire_bone_melt',per_proc(7,0.2,1.15)),
 ('冰霜','冰霜：碎冰','frost_shatter',per_proc(7,0.25,1.15)),
 ('雷霆','雷霆：唤雷','thunder_call',per_proc(7,fq(50,0.5),1.0,'magic')),
 ('自然','瘟疫：疫爆','plague_burst',per_proc(7,0.25,1.15,tiers='234')),
 ('猩红','活体：撕咬','bio_bite',per_proc(7,0.25,1.15,'elem')),
 ('机械','机械：链锯','mech_chainsaw',per_proc(7,0.25,1.10,'elem')),
 ('末影','幻影刃：剑气','phantom_sword_qi',per_proc(7,fq(55,0.5),1.0,'elem',tiers='234')),
 ('源流','渊海：潮汐','ocean_tide',per_proc(7,0.1,1.20,'elem')),
 ('唤魔','咒印：咒蚀','hex_corrode',per_proc(7,0.25,1.05,'magic')),
 ('远古','召唤：招魂','summon_soul_call',per_proc(7,0.2,1.05,'elem')),
 ('神圣','猎首：刺击','head_thrust',per_proc(7,0.1,1.15,'elem'))]
d=Doc(); w=d.w
w('# DLC3 诅咒戒指与咒魂体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。**诅咒戒指**占咒戒位（与炼金戒指二选一），不给防御，用承担代价的方式换取更多输出：戒指本身记 7 份输出，每加一层诅咒再换 10 份。**咒魂**决定这些输出加在哪里。另有咒魂重芯（鞘芯）、诅咒纸符（鞘符）和咒魂纹样（纹饰）。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['原六槽、上百个变体的输出与承伤公式（`clamp(0.94 + 0.006 × (r₁ − 75) …)`）不再使用，改为「咒魂＋诅咒层」：输出按份额计算，代价按防御份额计算，二者等价交换。',
 '原第一槽的输出类别保留为十二种咒魂；原第二、第三槽（承伤、护甲）改为两层诅咒；第四至第六槽（工具、药效、打磨）是纯粹的非战斗代价，不进入平衡模型，取消。',
 '守卫光束、刻咒、恶意汲取取消或转出；咒魂锭作为召唤体系的 4.x 材料，不再在本体系重复给刀条词条。',
 '原变体的材料多来自 Legendary Monsters、Born in Chaos、Jerotes Village、Pasterdream、Souls Weapons、Alex\'s Caves 等主包没有安装的模组，咒魂改用主包材料施工。'])
w()
w('## 1. 诅咒戒指'); w()
bullets(d,['**戒坯。** 1.1 用铜锭与紫水晶碎片制成，由随包的 Tetra JS 注册为模块化饰品，占咒戒位。',
 '**份额。** 咒戒位的输出 2 份与防御 5 份全部记作输出，戒指基础 7 份。诅咒戒指不给任何防御。',
 '**诅咒层（最多两层）。** 承伤之咒：受到的敌对伤害 +y%；蚀甲之咒：最大生命 −y%。每层放弃 10 份防御（y = 10 份防御的有效生命），换来 10 份输出。两个诅咒槽各从两种诅咒中任选一种，可以相同（2026-12-03 作者定）。诅咒层用发酵蛛眼加骨头（承伤）或腐肉（蚀甲）施工，不分档，y 按戒指的档。',
 '**咒魂。** 决定输出的去向：「各类」咒魂给全伤害 +x%；其余咒魂把全部份额并入对应体系的主效果（同名效果按份额相加，见第 2 节）。',
 '**档与 k。** 戒指的档取咒魂的档（首档用料定起始阶段，II–IV 档加催化：II 熔核炽铁，III 奇点合金，IV 托林纤维）。k = 0.85 ＋ 代价 0.10 = 0.95。'])
w()
d.table(['配置','输出份额','效果（各类咒魂）','1 档','2 档','3 档','4 档'],[
 ['只有戒坯和咒魂','7','全伤害 +',v(R['戒7'],'pct')],
 ['＋ 一层诅咒','17','全伤害 +',v(R['戒17'],'pct')],
 ['＋ 两层诅咒','27','全伤害 +',v(R['戒27'],'pct')],
 ['每层诅咒的代价 y','防御 −10','受到的敌对伤害 ＋ 或最大生命 −',v(R['层'],'pct')]],['---','---:','---','---:','---:','---:','---:'])
w()
w('两层诅咒的 4.x 戒指相当于用约 '+f"{2*R['层']['4']:.0%}"+' 的有效生命换 '+f"{R['戒27']['4']:.0%}"+' 的输出；平衡模型第 6 节的口径下，这与把 20 份防御挪作输出等价。诅咒层在 1.x 的代价很小，收益也只有 1.x 的输出预算那么多。'); w()
w('## 2. 咒魂'); w()
d.table(['咒魂（原类别）','输出去向','首档用料（起始阶段）'],[
 ['各类','全伤害 +x%（第 1 节表）','腐化晶莲 ＋ 铼碎片（2.2.2）'],
 ['炽焰','火焰：熔火兑现','南瓜灯 ＋ 木炭（1.1）'],
 ['冰霜','冰霜：碎冰','冰霜炸弹 ＋ 骨头（1.2.8）'],
 ['雷霆','雷霆：唤雷','寒风境云 ＋ 石械核芯（1.2.3）'],
 ['自然','瘟疫：疫爆','腐化晶莲（2.2）'],
 ['猩红','活体与血肉重铸：撕咬（活体刃）','皮革 ＋ 生牛头人肉 ＋ 发酵蛛眼（1.2）'],
 ['机械','机械：链锯刃','凋灵合金锭 ＋ 铜锭（1.1）'],
 ['末影','幻影刃与剑气：剑气','紫颂果结晶 ＋ 末地钢（2.3.1）'],
 ['源流','渊海与潮汐：潮汐','海神织网 ＋ 骨头（1.2.7）'],
 ['唤魔','咒印：咒蚀','感应砖 ＋ 深板岩 ＋ 青金石（1.2.3）'],
 ['远古','召唤援击：招魂','骑士金属锭 ＋ 末影珍珠 ＋ 铜锭（1.2.5）'],
 ['神圣','猎首与战斗姿态：刺击','感应砖 ＋ 紫晶石（1.2.3）']])
w()
w('体系咒魂只在配装里有对应主效果时生效，不单独触发（2026-12-03 作者定）。每层诅咒把咒魂的数值放大为（7 ＋ 10 × 层数）÷ 7 倍。只有戒坯和咒魂时，体系咒魂给主效果加上的数值：'); w()
d.table(['咒魂','并入','1 档','2 档','3 档','4 档'],[[a,b,v(x,'Bnc')] for a,b,_,x in SOULS],['---','---','---:','---:','---:','---:'])
w()
w('并入体系主效果的份额按那边的入口、冷却和 k 结算，单次上限照常；两层诅咒的 27 份全部并入一个效果时，4.x 通常会触到单次上限，多出的部分转为 3 秒全伤害窗口。'); w()
w('## 3. 咒魂重芯、诅咒纸符与咒魂纹样'); w()
effects(d,[
('咒魂重芯：独木难支','鞘芯','10','E20 4 格内只有一个敌人时（按一半时间折算）','增益：全伤害 +x%','0.95',v(R['重芯'],'pct')),
('诅咒纸符：千咒','鞘符','5','E20 常驻，按主手刀的诅咒附魔种数（4 种满值）','近战直击 +x%','0.95',v(R['纸符'],'pct')),
('咒魂纹样 4 件','纹饰与套装','4','E20 佩戴诅咒戒指时','近战直击 +x%','0.95',v(R['咒魂纹'],'pct')),
])
w()
w('**防御**：咒魂重芯（防御 6 份）在同样条件下受到的敌对直接伤害 −'+v(R['重芯防'],'pct').replace(' | ','／')+'。千咒、独木难支以刀上的诅咒附魔或孤立作战为代价，k 含 +0.10。原无知诅咒（投入经验换伤害）并入千咒。'); w()
w('## 4. 施工改造'); w()
C=[('咒魂重芯','鞘芯','凋灵合金锭 ×2 ＋ 末影珍珠','远古金属锭 ×2 ＋ 末影珍珠','古代灵魂 ＋ 末影珍珠','咒魂锭 ×2 ＋ 神门残片',[1,2,3,4]),
('诅咒纸符','鞘符','纸 ＋ 发酵蛛眼 ＋ 黑曜石','同 I ＋ 熔核炽铁','同 I ＋ 奇点合金','同 I ＋ 托林纤维',[1,2,3,4]),
('咒魂纹样','纹饰与套装','—','—','—','咒魂锻造模板 ＋ 发酵蛛眼（4.1）',[4])]
cons_table(d,C,None)
w()
SOUL=[1,1,1,2,1,1,2,1,1,1,1]  # start group of the 11 system souls
cnt=count_options([],[c[6] for c in C]+[[2,3,4]]+[list(range(s,5)) for s in SOUL],[])
w('## 5. 规则与上限'); w()
bullets(d,['**咒戒位**只有一件：诅咒戒指与炼金戒指二选一。',
 '**承伤之咒**对敌对生物造成的全部伤害生效（含投射物、魔法和首领技能），不影响摔落、溺水等环境伤害；与狂暴血槽的短时承伤代价分开计算。**蚀甲之咒**换下戒指时保留当前生命，只截断高于新上限的部分。',
 '**诅咒层的代价**是常驻的，不随咒魂的触发条件消失。',
 '**首领。** 承伤之咒对首领的百分比伤害、真实伤害同样生效。'])
w()
w('## 6. 原材料定义的去向'); w()
w('原包 8 项材料定义按下表落地；战术卷轴转来的无知（425）、千咒（430）并入诅咒纸符。原戒指各槽的变体按所属类别归并到第 2 节的十二种咒魂，原第三槽变体归并为蚀甲之咒，第四至第六槽的变体取消。'); w()
X=[(120,'cataclysm:cursium_block（重芯）','—','咒魂重芯'),(196,'cataclysm:cursium_block（刀条）','—','归并咒魂重芯'),
(197,'cataclysm:cursium_ingot','4.1','转给召唤体系（咒魂锭：招魂 4 档）'),(236,'eeeabsmobs:ghost_steel_ingot','—','取消：守卫光束'),
(357,'enigmaticlegacy:evil_essence','2.2.2','「各类」咒魂（改用腐化晶莲 ＋ 铼碎片）'),(516,'eeeabsmobs:guardian_core','—','取消：守卫光束'),
(536,'art_of_forging:shards_of_malice','—','转给通用刀镡镶嵌：汲养'),(733,'cataclysm:cursium_upgrade_smithing_template','4.1','咒魂纹样（模板，咒翼灵骸掉落）')]
disp_table(d,X)
w()
w(f"诅咒体系的配装选项（含十二种咒魂）：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。"); w()
w('## 7. 验收'); w()
bullets(d,['同一把刀分别戴零层、一层、两层诅咒的戒指，按参考承伤与均衡怪各测一轮，核对输出与有效生命的交换比例。',
 '体系咒魂并入对应主效果时，单次上限与窗口照常。'])
p=os.path.join(DOCS,'DLC3-诅咒戒指与咒魂体系设计.md'); print(d.save(p), cnt)
for k in R: print(k, v(R[k],'pct'))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 诅咒戒指（咒戒位）：戒坯 ＋ 咒魂 ＋ 两个诅咒槽。戒指的档取咒魂的档（咒魂变体带 dlc3_tier）；诅咒层每个来源算一层，
# 带 curse_scale 的咒魂效果按（7 ＋ 10 × 层数）÷ 7 放大（引擎 LoadoutParser）。承伤之咒是负的敌对承伤减免。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
CRING = 'sdbf_dlc3_tetra:cursed_ring'
SCALE = {'base': 7, 'per': 10}
SOUL_ITEMS = {'各类': ('all', [('腐化晶莲', 1), ('铼碎片', 1)], [2, 3, 4]), '炽焰': ('blaze', [('南瓜灯', 1), ('木炭', 1)], [1, 2, 3, 4]),
 '冰霜': ('frost', [('冰霜炸弹', 1), ('骨头', 1)], [1, 2, 3, 4]), '雷霆': ('thunder', [('寒风境云', 1), ('石械核芯', 1)], [1, 2, 3, 4]),
 '自然': ('nature', [('腐化晶莲', 1)], [2, 3, 4]), '猩红': ('crimson', [('皮革', 1), ('生牛头人肉', 1), ('发酵蛛眼', 1)], [1, 2, 3, 4]),
 '机械': ('mechanic', [('凋灵合金锭', 1), ('铜锭', 1)], [1, 2, 3, 4]), '末影': ('ender', [('紫颂果结晶', 1), ('末地钢', 1)], [2, 3, 4]),
 '源流': ('source', [('海神织网', 1), ('骨头', 1)], [1, 2, 3, 4]), '唤魔': ('evoker', [('感应砖', 1), ('深板岩', 1), ('青金石', 1)], [1, 2, 3, 4]),
 '远古': ('ancient', [('骑士金属锭', 1), ('末影珍珠', 1), ('铜锭', 1)], [1, 2, 3, 4]), '神圣': ('holy', [('感应砖', 1), ('紫晶石', 1)], [1, 2, 3, 4])}
SOUL_EN = {'all': 'Versatile', 'blaze': 'Blaze', 'frost': 'Frost', 'thunder': 'Thunder', 'nature': 'Nature', 'crimson': 'Crimson',
           'mechanic': 'Mechanic', 'ender': 'Ender', 'source': 'Source', 'evoker': 'Evoker', 'ancient': 'Ancient', 'holy': 'Holy'}
def _soul_keys(key):
    return [f'{CRING}#cursed_soul/{key}_{t}' for t in SOUL_ITEMS_BY_KEY[key][2]]
SOUL_ITEMS_BY_KEY = {k: (n, f, t) for n, (k, f, t) in SOUL_ITEMS.items()}
SOUL_DESC = {'各类': '伤害提高；每层诅咒再提高。'}
EFFECTS = [
 dict(id='curse_endure', name='承伤之咒', source=('item', [f'{CRING}#cursed_curse_a/endure', f'{CRING}#cursed_curse_b/endure']),
      share=0, kind='defense', params={'categories': ['hostile'], 'curse_layer': True}, values={g: -x for g, x in R['层'].items()}),
 dict(id='curse_erode', name='蚀甲之咒', source=('item', [f'{CRING}#cursed_curse_a/erode', f'{CRING}#cursed_curse_b/erode']),
      share=0, kind='attribute', params={'attribute': 'minecraft:generic.max_health', 'operation': 'multiply_base', 'curse_layer': True},
      values={g: -x for g, x in R['层'].items()}),
 dict(id='curse_soul_all', name='咒魂：各类', source=('item', _soul_keys('all')), share=7, kind='conditional_bonus',
      params={'curse_scale': SCALE}, values=only(R['戒7'], '234')),
]
for _n, _target, _ids, _vals in SOULS:
    _k = SOUL_ITEMS[_n][0]
    EFFECTS.append(dict(id=f'curse_soul_{_k}', name=f'咒魂：{_n}', source=('item', _soul_keys(_k)), share=7, kind='derived_damage',
                        merge_into=_ids, params={'curse_scale': SCALE}, values=_vals))
    SOUL_DESC[_n] = f'将诅咒戒指的输出并入{_target.split("：")[1]}；配装中未包含{_target.split("：")[1]}时不生效。'
EFFECTS += [
 dict(id='curse_core', name='咒魂重芯：独木难支', source=('improvement', 'slashblade/dlc3_core/curse_core'), share=10,
      kind='conditional_bonus', conditions=[{'type': 'solo_enemy', 'radius': 4}], values=R['重芯']),
 dict(id='curse_core_guard', name='咒魂重芯：防御', source=('improvement', 'slashblade/dlc3_core/curse_core'), share=6,
      defensive=True, kind='defense', conditions=[{'type': 'solo_enemy', 'radius': 4}], params={'categories': ['hostile']},
      values=R['重芯防']),
 dict(id='curse_charm', name='诅咒纸符：千咒', source=('improvement', 'slashblade/dlc3_charm/curse_charm'), share=5,
      kind='conditional_bonus', params={'direct_only': True, 'scale_by_curse_count': 4}, values=R['纸符']),
 dict(id='curse_trim_4', name='咒魂纹样 4 件', source=('set', 'cursium', 4), share=4, kind='conditional_bonus',
      params={'direct_only': True, 'requires_items': [CRING]}, values=R['咒魂纹']),
]
_SOULS = []
for _n, (_k, _first, _tiers) in SOUL_ITEMS.items():
    for _t in _tiers:
        _SOULS.append(dict(key=f'{_k}_{_t}', name=f'{_n}咒魂 {ROMAN4[_t - 1]}', items=catalyst_items(_first, _t), tier=_t,
                           desc=SOUL_DESC[_n]))
_CURSES = [dict(key='endure', name='承伤之咒', items=[('发酵蛛眼', 1), ('骨头', 1)], stage=1, desc='受到的敌对伤害提高；咒魂的输出提高。'),
           dict(key='erode', name='蚀甲之咒', items=[('发酵蛛眼', 1), ('腐肉', 1)], stage=1, desc='最大生命值降低；咒魂的输出提高。')]
ACCESSORY = dict(item=CRING, name='诅咒戒指', curios_slot='hex_ring', desc='咒戒饰品。咒魂决定输出去向，诅咒层以代价换取更多输出。', modules=[
 dict(slot='cursed_ring/band', name='戒坯', x=3, y=-1,
      variants=[dict(key='copper', name='铜戒坯', items=[('铜锭', 1), ('紫水晶碎片', 1)], stage=1)]),
 dict(slot='cursed_ring/soul', name='咒魂', x=3, y=19, per_variant=True, variants=_SOULS),
 dict(slot='cursed_ring/curse_a', name='诅咒', x=-13, y=-1, per_variant=True, variants=_CURSES),
 dict(slot='cursed_ring/curse_b', name='诅咒', x=-13, y=19, per_variant=True, variants=_CURSES),
])
CONS = {
 '咒魂重芯': dict(key='slashblade/dlc3_core/curse_core', desc='周围仅有一个敌人时，伤害提高且受到的伤害降低。'),
 '诅咒纸符': dict(key='slashblade/dlc3_charm/curse_charm', desc='按主手拔刀剑上的诅咒附魔种数提高近战直击伤害。'),
 '咒魂纹样': dict(key='armor/dlc3_trim/cursium', desc='咒魂纹样的纹饰。4 件时，佩戴诅咒戒指可提高近战直击伤害。'),
}
ITEMS = {'咒魂锻造模板': 'cataclysm:cursium_upgrade_smithing_template', '咒魂锭': 'cataclysm:cursium_ingot', '南瓜灯': 'minecraft:jack_o_lantern',
         '木炭': 'minecraft:charcoal', '骨头': 'minecraft:bone', '皮革': 'minecraft:leather', '发酵蛛眼': 'minecraft:fermented_spider_eye',
         '凋灵合金锭': 'cataclysm:witherite_ingot', '铜锭': 'minecraft:copper_ingot', '深板岩': 'minecraft:deepslate',
         '青金石': 'minecraft:lapis_lazuli', '末影珍珠': 'minecraft:ender_pearl', '腐肉': 'minecraft:rotten_flesh',
         '纸': 'minecraft:paper', '黑曜石': 'minecraft:obsidian', '紫水晶碎片': 'minecraft:amethyst_shard'}
EN = {
 CRING: ('Cursed Ring', 'Hex-ring accessory. The soul decides where its output goes; curse layers trade a cost for more output.'),
 'cursed_ring/band': ('Band', ''), 'cursed_ring/soul': ('Soul', ''), 'cursed_ring/curse_a': ('Curse', ''), 'cursed_ring/curse_b': ('Curse', ''),
 'slashblade/dlc3_core/curse_core': ('Cursium Core', 'With only one enemy nearby, raises damage and reduces damage taken.'),
 'slashblade/dlc3_charm/curse_charm': ('Curse Charm', 'Raises melee hit damage by the number of curses on the held blade.'),
 'armor/dlc3_trim/cursium': ('Cursium Trim', 'Cursium trim. Four pieces raise melee hit damage while wearing a Cursed Ring.'),
}
SOUL_TARGET_EN = {'blaze': 'Molten cash-outs', 'frost': 'Shatter', 'thunder': 'Call Lightning', 'nature': 'Plague Burst',
                  'crimson': 'Bite', 'mechanic': 'Chainsaw', 'ender': 'Sword Qi', 'source': 'Tide',
                  'evoker': 'Hex Corrosion', 'ancient': 'Soul Call', 'holy': 'Dodge Thrust'}
for _n, (_k, _first, _tiers) in SOUL_ITEMS.items():
    for _t in _tiers:
        EN[f'cursed_soul/{_k}_{_t}'] = (f'{SOUL_EN[_k]} Soul {ROMAN4[_t - 1]}',
                                        'Raises damage; more with each curse layer.' if _k == 'all'
                                        else f'Adds the Cursed Ring\'s output to {SOUL_TARGET_EN[_k]}; inactive without {SOUL_TARGET_EN[_k]} in your loadout.')
for _p in ('a', 'b'):
    EN[f'cursed_curse_{_p}/endure'] = ('Curse of Endurance', 'Raises hostile damage taken; raises the soul\'s output.')
    EN[f'cursed_curse_{_p}/erode'] = ('Curse of Erosion', 'Lowers max health; raises the soul\'s output.')

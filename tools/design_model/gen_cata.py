import os
from tpl import *
R={}
R['沙暴']=only(per_proc(7,0.15,1.15,'elem'),'234'); R['凋零']=per_proc(7,0.15,1.10,'magic')
R['深渊']=only(per_proc(7,0.1,1.20,'elem'),'234'); R['风暴']=only(per_proc(7,0.4,1.0,'magic'),'34'); R['犄角']={g:x*0.05*20 for g,x in defense(10).items()}; R['守护']=only(defense(10),'234')
d=Doc(); w=d.w
w('# DLC3 灾变之心与独立饰品体系设计'); w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。**灾变之心**是锻核位（输出 7 份、防御 10 份）的四个选项之一，与熔火之心（火焰）、活体核心（活体）、动力核心（机械）、毒素瓶（瘟疫）争同一格。它有一个输出插件位和一个防御插件位。**独立饰品**放在主包已有的饰品位，与主包同档饰品侧向替换，不占 DLC 预算。'); w()
w('**与修订前的主要变化**'); w()
bullets(d,['插件效果的固定值（0.08 × B、2 点护盾等）改为按锻核位份额计算；两个插件位改为一攻一守。',
 '腾炎锭插件就是火焰体系的熔火之心，不在本页重复；风暴金属插件改用风暴精华施工。',
 '独立饰品不再写首测数值，统一参照主包同档饰品；厄运视界的血契（扣生命换伤害）绕开主包生命规则，取消。'])
w()
w('## 1. 灾变之心'); w()
bullets(d,['**基座。** 1.2.3 用铁木锭 ×2、感应砖、紫晶石制成，由随包的 Tetra JS 注册为模块化饰品，占锻核位。',
 '**插件位。** 输出插件用锻核位的 7 份输出，防御插件用 10 份防御，两位都可空着。',
 '**档。** 插件按首档用料定起始阶段，II–IV 档加催化：II 熔核炽铁，III 奇点合金，IV 托林纤维。'])
w()
effects(d,[
('沙暴瓶','输出插件','7','E09 空中连段收尾，向前方放出风刃，6 秒','元素（风），穿透 2 个','1.15',v(R['沙暴'],'Bnc')),
('凋灵合金块','输出插件','7','E12 升龙斩，凋零 3 秒，6 秒','魔法，两跳','1.10',v(R['凋零'],'Bm')),
('深渊之卵','输出插件','7','并入潮汐（见渊海与潮汐）','元素','1.20',v(R['深渊'],'Bnc')),
('风暴插件','输出插件','7','并入唤雷（见雷霆）','魔法','1.00',v(R['风暴'],'Bm')),
])
w()
d.table(['插件','配装位','份额','效果','1 档','2 档','3 档','4 档'],[
 ['恶兽犄角','防御插件','防御 10','每 20 秒获得最大生命 x% 的吸收护盾',v(R['犄角'],'pct')],
 ['守护插件','防御插件','防御 10','受到的敌对直接伤害 −（常驻）',v(R['守护'],'pct')]],['---','---','---:','---','---:','---:','---:','---:'])
w()
P=[('沙暴瓶','瓶中沙暴 `cataclysm:sandstorm_in_a_bottle` ＋ 风锻板（2.1）',[2,3,4]),
('凋灵合金块','凋灵合金块 ＋ 铁块（1.1）',[1,2,3,4]),
('深渊之卵','深渊之卵 `cataclysm:abyssal_egg` ＋ 海神织网（2.1）',[2,3,4]),
('风暴插件','风暴精华 ＋ 铜块（3.1.3）',[3,4]),
('恶兽犄角','恶兽犄角 ＋ 铁块（1.3）',[1,2,3,4]),
('守护插件','远古金属锭 ×2 ＋ 铁块（2.2.2）',[2,3,4])]
d.table(['插件','首档用料（起始阶段）'],[[a,b] for a,b,_ in P])
w()
w('瓶中沙暴、深渊之卵按灾变首领对应「之眼」所在的任务章节定为 2.1（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)）。'); w()
w('## 2. 独立饰品'); w()
w('独立饰品放在主包的 necklace、hands、feet、head 位，数值参照主包同档饰品；它们与主包饰品争同一格。'); w()
d.table(['饰品','起始阶段','效果方向'],[
 ['生命吊坠','1.1','最大生命'],['烈火吊坠','1.2.4','受到的火焰伤害降低'],['绿宝石吊坠','1.2','幸运'],
 ['十字吊坠','1.2','选一种负面状态，持续时间缩短（2.2.4 起可选两种）'],
 ['手镯','1.1','镶一颗刀镡镶嵌材料，给该材料主包属性的一半，不带 DLC 词条'],
 ['阻力靴','1.2／1.3','水上行走（1.2）、熔岩行走（1.3），功能类'],
 ['模块化手套','1.1','盔甲韧性、攻速等主包手套属性'],['皇冠','1.2','最大生命或护甲']])
w()
w('**实装取法（2026-12-03 实装时拟定，验收时对照主包同档饰品调整）。** 五件 Tetra JS 模块化饰品：项链（necklace 位，四种吊坠）、手镯与模块化手套（hands 位）、阻力靴（feet 位）、皇冠（head 位）。分档的模块同灾变之心的插件：首档用料，II–IV 档加熔核炽铁、奇点合金、托林纤维。数值按主包「数值设计」第 2.2 节各阶段组的玩家生命、护甲与韧性取一个小比例：'); w()
d.table(['饰品','模块','首档用料','1 档','2 档','3 档','4 档'],[
 ['项链','绳（必装）','线 ×3','—','—','—','—'],
 ['生命吊坠','吊坠','紫水晶碎片 ×2 ＋ 金苹果','最大生命 +3%','+5%','+7%','+9%'],
 ['烈火吊坠','吊坠','岩浆膏 ×2 ＋ 戴斯锭','受到的火焰伤害 −10%','−15%','−20%','−25%'],
 ['绿宝石吊坠','吊坠','绿宝石 ×2 ＋ 紫晶石','幸运 +1','+2','+3','+4'],
 ['十字吊坠','吊坠（不分档）','紫晶石 ＋ 状态料','所选状态的持续时间 −40%','同','同','同'],
 ['十字吊坠第二枚章片','章片（可空，只在吊坠是十字吊坠时生效）','状态料 ＋ 虚空核心（2.2.4）','另一种状态 −40%','同','同','同'],
 ['手镯','镯身（必装）','铜锭 ×2 ＋ 皮革','—','—','—','—'],
 ['手镯','镶嵌（可空）','主包任一刀镡镶嵌材料','该材料主包属性的一半','—','—','—'],
 ['模块化手套','手掌（必装）','皮革 ×2 ＋ 线','—','—','—','—'],
 ['模块化手套','指节','铁锭 ×2 ＋ 皮革','盔甲韧性 +0.5，攻速 +0.1','+1.5，+0.1','+3，+0.1','+5，+0.1'],
 ['阻力靴','靴身（必装）','皮革 ×3 ＋ 线 ×2','—','—','—','—'],
 ['阻力靴','靴底','天蓝境云 ×2 ＋ 皮革（水上，1.2）；岩浆膏 ×2 ＋ 天蓝境云（水上与熔岩，1.3）','功能类','—','—','—'],
 ['皇冠','冠圈（必装）','金锭 ×3 ＋ 紫晶石','—','—','—','—'],
 ['皇冠','冠饰（生命）','金苹果 ＋ 紫晶石','最大生命 +3%','+5%','+7%','+9%'],
 ['皇冠','冠饰（护甲）','铁块 ＋ 紫晶石','护甲 +1','+5','+11','+17']])
w()
w('十字吊坠可选的状态与状态料：中毒（蜘蛛眼）、凋零（凋零玫瑰）、缓慢（蛛网）、虚弱（发酵蛛眼）、挖掘疲劳（海晶碎片）、失明（墨囊）、饥饿（腐肉）、黑暗（幽匿块）。换状态在 Tetra 加工台重新施工。阻力靴站在水源或熔岩源的表面上，潜行时沉入。'); w()
w('## 3. 规则与上限'); w()
bullets(d,['**锻核位**只有一格，灾变之心、熔火之心、活体核心、动力核心、毒素瓶五选一。',
 '**单次上限。** 沙暴瓶按元素伤害、凋灵合金块按扣魔抗后的有效伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）。',
 '**恶兽犄角的护盾**与其他 DLC 吸收护盾相加，由 DLC 统一写入吸收值。'])
w()
w('## 4. 原材料定义的去向'); w()
X=[(799,'cataclysm:abyssal_egg','2.1','深渊之卵插件（并入潮汐）'),(800,'kubejs:essence_of_the_storm_metal','3.1','风暴插件（改用风暴精华施工，并入唤雷）'),
(801,'cataclysm:ignitium_ingot','2.2.3','转给火焰体系：熔火之心'),(802,'cataclysm:monstrous_horn','1.3','恶兽犄角插件'),
(803,'cataclysm:sandstorm_in_a_bottle','2.1','沙暴瓶插件'),(804,'cataclysm:witherite_block','1.1','凋灵合金块插件')]
disp_table(d,X)
w()
cnt=count_options([],[p[2] for p in P],[])
w(f"灾变之心的配装选项：1.x {cnt['1']} 项、2.x {cnt['2']} 项、3.x {cnt['3']} 项、4.x {cnt['4']} 项。独立饰品不计。"); w()
w('## 5. 验收'); w()
bullets(d,['灾变之心与熔火之心、活体核心、动力核心、毒素瓶各测一轮，同为锻核位 7／10 份时输出与防御提升相近。',
 '独立饰品与主包同档饰品对照，确认是侧向替换。'])
p=os.path.join(DOCS,'DLC3-灾变之心与独立饰品体系设计.md'); print(d.save(p), cnt)
for k in R: print(k, R[k])

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 灾变之心（锻核位）：基座 ＋ 输出插件位 ＋ 防御插件位，两个插件位都可空着。插件每档一张原理图（首档用料 ＋ 该档催化），
# 插件自带档（dlc3_tier），两个插件各按自己的档结算。独立饰品见下方 P6 第二部分。
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
HEART = 'sdbf_dlc3_tetra:cataclysm_heart'
def _plugin(key, name, first, tiers, desc):
    """一个插件的各档变体（tpl.catalyst_items：I 档不加催化，从 II 档起始的插件 II 档也加熔核炽铁）。"""
    return [dict(key=f'{key}_{t}', name=f'{name} {ROMAN4[t - 1]}', items=catalyst_items(first, t), tier=t, desc=desc)
            for t in tiers]
def _keys(part, key, tiers):
    return [f'{HEART}#cataclysm_{part}/{key}_{t}' for t in tiers]
EFFECTS = [
 dict(id='cata_sandstorm', name='沙暴瓶', source=('item', _keys('offense', 'sandstorm_bottle', [2, 3, 4])), share=7, entry='E09',
      cooldown=6, kind='derived_damage', params={'damage_type': 'wind', 'line': {'length': 8, 'max': 2, 'falloff': 0.0}},
      values=R['沙暴']),
 dict(id='cata_witherite', name='凋灵合金块', source=('item', _keys('offense', 'witherite', [1, 2, 3, 4])), share=7, entry='E12',
      cooldown=6, kind='derived_damage',
      params={'damage_type': 'magic', 'ticks': 2, 'interval': 20,
              'apply_effects': [{'effect': 'minecraft:wither', 'amplifier': 0, 'seconds': 3}]}, values=R['凋零']),
 dict(id='cata_abyssal_egg', name='深渊之卵', source=('item', _keys('offense', 'abyssal_egg', [2, 3, 4])), share=7,
      kind='derived_damage', merge_into='ocean_tide', values=R['深渊']),
 dict(id='cata_storm', name='风暴插件', source=('item', _keys('offense', 'storm', [3, 4])), share=7, kind='derived_damage',
      merge_into='thunder_call', values=R['风暴']),
 dict(id='cata_horn', name='恶兽犄角', source=('item', _keys('defense', 'monstrous_horn', [1, 2, 3, 4])), share=10, defensive=True,
      kind='periodic_shield', params={'interval': 20}, values=R['犄角']),
 dict(id='cata_guardian', name='守护插件', source=('item', _keys('defense', 'guardian', [2, 3, 4])), share=10, defensive=True,
      kind='defense', params={'categories': ['hostile']}, values=R['守护']),
]
_OFF = (_plugin('sandstorm_bottle', '沙暴瓶', [('瓶中沙暴', 1), ('风锻板', 1)], [2, 3, 4], '空中连段收尾时向前方放出风刃，穿透两个敌人。')
        + _plugin('witherite', '凋灵合金块', [('凋灵合金块', 1), ('铁块', 1)], [1, 2, 3, 4], '升龙斩命中时造成两段魔法伤害并施加凋零。')
        + _plugin('abyssal_egg', '深渊之卵', [('深渊之卵', 1), ('海神织网', 1)], [2, 3, 4], '加强潮汐。')
        + _plugin('storm', '风暴插件', [('风暴精华', 1), ('铜块', 1)], [3, 4], '加强唤雷。'))
_DEF = (_plugin('monstrous_horn', '恶兽犄角', [('恶兽犄角', 1), ('铁块', 1)], [1, 2, 3, 4], '每 20 秒获得一次吸收护盾。')
        + _plugin('guardian', '守护插件', [('远古金属锭', 2), ('铁块', 1)], [2, 3, 4], '受到的敌对伤害降低。'))
ACCESSORY = [dict(item=HEART, name='灾变之心', curios_slot='forge_heart',
 desc='锻核饰品。配备一个输出插件位与一个防御插件位。',
 modules=[
  dict(slot='cataclysm_heart/base', name='基座', x=3, y=-1,
       variants=[dict(key='ironwood', name='铁木基座', items=[('铁木锭', 2), ('感应砖', 1), ('紫晶石', 1)], stage=1)]),
  dict(slot='cataclysm_heart/offense', name='输出插件', x=-13, y=-1, per_variant=True, variants=_OFF),
  dict(slot='cataclysm_heart/defense', name='防御插件', x=3, y=19, per_variant=True, variants=_DEF),
 ])]
ITEMS = {'瓶中沙暴': 'cataclysm:sandstorm_in_a_bottle', '深渊之卵': 'cataclysm:abyssal_egg', '凋灵合金块': 'cataclysm:witherite_block',
         '恶兽犄角': 'cataclysm:monstrous_horn', '风暴精华': 'cataclysm:essence_of_the_storm'}
EN = {
 HEART: ('Cataclysm Heart', 'Forge-heart accessory with one offense plugin slot and one defense plugin slot.'),
 'cataclysm_heart/base': ('Base', ''), 'cataclysm_heart/offense': ('Offense Plugin', ''), 'cataclysm_heart/defense': ('Defense Plugin', ''),
}
for _v, _en in [('sandstorm_bottle', ('Sandstorm Bottle', 'Aerial combo finishers release a forward wind blade that pierces two enemies.')),
                ('witherite', ('Witherite Block', 'Rising Star hits deal two ticks of magic damage and inflict Wither.')),
                ('abyssal_egg', ('Abyssal Egg', 'Strengthens Tide.')), ('storm', ('Storm Plugin', 'Strengthens Call Lightning.'))]:
    for _t in range(1, 5):
        EN[f'cataclysm_offense/{_v}_{_t}'] = (f'{_en[0]} {ROMAN4[_t - 1]}', _en[1])
for _v, _en in [('monstrous_horn', ('Monstrous Horn', 'Grants an absorption shield every 20 seconds.')),
                ('guardian', ('Guardian Plugin', 'Reduces hostile damage taken.'))]:
    for _t in range(1, 5):
        EN[f'cataclysm_defense/{_v}_{_t}'] = (f'{_en[0]} {ROMAN4[_t - 1]}', _en[1])

# 独立饰品（P6 第二部分）：五件 Tetra JS 模块化饰品，属性由 Tetra 直接给（Tetra JS 的 providerAttribute），
# 烈火吊坠的火焰减伤与十字吊坠的缩短由模组引擎读主包饰品位（只认本模组物品）。数值是实装时拟定的，见第 2 节。
NECK = 'sdbf_dlc3_tetra:necklace'
CROSS = [('poison', '中毒', '蜘蛛眼'), ('wither', '凋零', '凋零玫瑰'), ('slowness', '缓慢', '蛛网'), ('weakness', '虚弱', '发酵蛛眼'),
         ('mining_fatigue', '挖掘疲劳', '海晶碎片'), ('blindness', '失明', '墨囊'), ('hunger', '饥饿', '腐肉'), ('darkness', '黑暗', '幽匿块')]
CROSS_EN = {'poison': 'Poison', 'wither': 'Wither', 'slowness': 'Slowness', 'weakness': 'Weakness', 'mining_fatigue': 'Mining Fatigue',
            'blindness': 'Blindness', 'hunger': 'Hunger', 'darkness': 'Darkness'}
LIFE = {1: 0.03, 2: 0.05, 3: 0.07, 4: 0.09}
def _tiered(key, name, first, desc, attrs=None, tiers=(1, 2, 3, 4)):
    return [dict(key=f'{key}_{t}', name=f'{name} {ROMAN4[t - 1]}', items=catalyst_items(first, t), tier=t, desc=desc,
                 **({'attributes': attrs(t)} if attrs else {})) for t in tiers]
EFFECTS += [
 dict(id='acc_fire_pendant', name='烈火吊坠', source=('item', [f'{NECK}#necklace_pendant/fire_{t}' for t in range(1, 5)]), share=0,
      kind='defense', params={'categories': ['fire']}, values={'1': 0.10, '2': 0.15, '3': 0.20, '4': 0.25}),
]
for _k, _n, _m in CROSS:
    EFFECTS.append(dict(id=f'acc_cross_{_k}', name=f'十字吊坠：{_n}', source=('item', f'{NECK}#necklace_pendant/cross_{_k}'), share=0,
                        kind='effect_shorten', params={'effect': f'minecraft:{_k}'}, values={g: 0.4 for g in ONE}))
    EFFECTS.append(dict(id=f'acc_cross_plate_{_k}', name=f'十字章片：{_n}', source=('item', f'{NECK}#necklace_plate/{_k}'),
                        share=0, kind='effect_shorten',
                        params={'effect': f'minecraft:{_k}', 'requires_items': [f'{NECK}#necklace_pendant/cross_*']},
                        values={g: 0.4 for g in ONE}))
ACCESSORY += [
 dict(item=NECK, name='项链', curios_slot='necklace', desc='独立饰品。吊坠决定效果：生命、烈火、绿宝石或十字。', modules=[
  dict(slot='necklace/cord', name='绳', x=3, y=-1, variants=[dict(key='string', name='丝绳', items=[('线', 3)], stage=1)]),
  dict(slot='necklace/pendant', name='吊坠', x=3, y=19, per_variant=True, variants=(
       _tiered('life', '生命吊坠', [('紫水晶碎片', 2), ('金苹果', 1)], '最大生命值提高。',
               lambda t: {'*minecraft:generic.max_health': LIFE[t]})
       + _tiered('fire', '烈火吊坠', [('岩浆膏', 2), ('戴斯锭', 1)], '受到的火焰伤害降低。')
       + _tiered('emerald', '绿宝石吊坠', [('绿宝石', 2), ('紫晶石', 1)], '幸运提高。', lambda t: {'minecraft:generic.luck': t})
       + [dict(key=f'cross_{k}', name=f'十字吊坠（{n}）', items=[('紫晶石', 1), (m, 1)], stage=1,
               desc=f'{n}的持续时间缩短。') for k, n, m in CROSS])),
  dict(slot='necklace/plate', name='章片', x=-13, y=19, per_variant=True, variants=[
       dict(key=k, name=f'章片（{n}）', items=[(m, 1), ('虚空核心', 1)], stage=2, desc=f'吊坠是十字吊坠时，{n}的持续时间也缩短。')
       for k, n, m in CROSS]),
 ]),
 dict(item='sdbf_dlc3_tetra:bracelet', name='手镯', curios_slot='hands', desc='独立饰品。镶嵌一颗刀镡镶嵌材料，获得其一半的基础属性。', modules=[
  dict(slot='bracelet/band', name='镯身', x=3, y=-1, variants=[dict(key='copper', name='铜镯身', items=[('铜锭', 2), ('皮革', 1)], stage=1)]),
  dict(slot='bracelet/gem', name='镶嵌', x=3, y=19, from_main_sockets=0.5, variants=[]),
 ]),
 dict(item='sdbf_dlc3_tetra:glove', name='模块化手套', curios_slot='hands', desc='独立饰品。指节提高盔甲韧性与攻击速度。', modules=[
  dict(slot='glove/palm', name='手掌', x=3, y=-1, variants=[dict(key='leather', name='皮手掌', items=[('皮革', 2), ('线', 1)], stage=1)]),
  dict(slot='glove/knuckle', name='指节', x=3, y=19, per_variant=True, variants=_tiered(
       'iron', '铁指节', [('铁锭', 2), ('皮革', 1)], '盔甲韧性与攻击速度提高。',
       lambda t: {'minecraft:generic.armor_toughness': [0.5, 1.5, 3, 5][t - 1], 'minecraft:generic.attack_speed': 0.1})),
 ]),
 dict(item='sdbf_dlc3_tetra:wader_boots', name='阻力靴', curios_slot='feet', desc='独立饰品。可站在水面或熔岩表面，潜行时沉入。', modules=[
  dict(slot='wader_boots/shell', name='靴身', x=3, y=-1, variants=[dict(key='leather', name='皮靴身', items=[('皮革', 3), ('线', 2)], stage=1)]),
  dict(slot='wader_boots/sole', name='靴底', x=3, y=19, per_variant=True, variants=[
       dict(key='water', name='水上靴底', items=[('天蓝境云', 2), ('皮革', 1)], stage=1, effects={'dlc3_water_walk': 1},
            desc='可站在水源表面，潜行时沉入。'),
       dict(key='lava', name='熔岩靴底', items=[('岩浆膏', 2), ('天蓝境云', 1)], stage=1,
            effects={'dlc3_water_walk': 1, 'dlc3_lava_walk': 1}, desc='可站在水源或熔岩源表面，潜行时沉入。')]),
 ]),
 dict(item='sdbf_dlc3_tetra:crown', name='皇冠', curios_slot='head', desc='独立饰品。冠饰提高最大生命值或护甲值。', modules=[
  dict(slot='crown/band', name='冠圈', x=3, y=-1, variants=[dict(key='gold', name='金冠圈', items=[('金锭', 3), ('紫晶石', 1)], stage=1)]),
  dict(slot='crown/jewel', name='冠饰', x=3, y=19, per_variant=True, variants=(
       _tiered('life', '生命冠饰', [('金苹果', 1), ('紫晶石', 1)], '最大生命值提高。', lambda t: {'*minecraft:generic.max_health': LIFE[t]})
       + _tiered('armor', '护甲冠饰', [('铁块', 1), ('紫晶石', 1)], '护甲值提高。',
                 lambda t: {'minecraft:generic.armor': [1, 5, 11, 17][t - 1]}))),
 ]),
]
ITEMS.update({'凋零玫瑰': 'minecraft:wither_rose', '蛛网': 'minecraft:cobweb', '海晶碎片': 'minecraft:prismarine_shard',
              '墨囊': 'minecraft:ink_sac', '幽匿块': 'minecraft:sculk', '岩浆膏': 'minecraft:magma_cream', '戴斯锭': 'ad_astra:desh_ingot',
              '天蓝境云': 'aether:blue_aercloud'})
EN.update({
 NECK: ('Necklace', 'Standalone accessory. The pendant decides the effect: life, flame, emerald or cross.'),
 'necklace/cord': ('Cord', ''), 'necklace/pendant': ('Pendant', ''), 'necklace/plate': ('Plate', ''),
 'sdbf_dlc3_tetra:bracelet': ('Bracelet', 'Standalone accessory. Holds one tsuba socket material and grants half of its base stats.'),
 'bracelet/band': ('Band', ''), 'bracelet/gem': ('Socket', ''),
 'sdbf_dlc3_tetra:glove': ('Modular Glove', 'Standalone accessory. The knuckles raise armor toughness and attack speed.'),
 'glove/palm': ('Palm', ''), 'glove/knuckle': ('Knuckles', ''),
 'sdbf_dlc3_tetra:wader_boots': ('Wader Boots', 'Standalone accessory. Lets you stand on water or lava; sneak to sink.'),
 'wader_boots/shell': ('Shell', ''), 'wader_boots/sole': ('Sole', ''),
 'sdbf_dlc3_tetra:crown': ('Crown', 'Standalone accessory. The jewel raises max health or armor.'),
 'crown/band': ('Band', ''), 'crown/jewel': ('Jewel', ''),
 'wader_sole/water': ('Water Sole', 'Lets you stand on water sources; sneak to sink.'),
 'wader_sole/lava': ('Lava Sole', 'Lets you stand on water or lava sources; sneak to sink.'),
})
for _t in range(1, 5):
    EN[f'necklace_pendant/life_{_t}'] = (f'Life Pendant {ROMAN4[_t - 1]}', 'Raises max health.')
    EN[f'necklace_pendant/fire_{_t}'] = (f'Flame Pendant {ROMAN4[_t - 1]}', 'Reduces fire damage taken.')
    EN[f'necklace_pendant/emerald_{_t}'] = (f'Emerald Pendant {ROMAN4[_t - 1]}', 'Raises luck.')
    EN[f'glove_knuckle/iron_{_t}'] = (f'Iron Knuckles {ROMAN4[_t - 1]}', 'Raises armor toughness and attack speed.')
    EN[f'crown_jewel/life_{_t}'] = (f'Life Jewel {ROMAN4[_t - 1]}', 'Raises max health.')
    EN[f'crown_jewel/armor_{_t}'] = (f'Armor Jewel {ROMAN4[_t - 1]}', 'Raises armor.')
for _k, _n, _m in CROSS:
    EN[f'necklace_pendant/cross_{_k}'] = (f'Cross Pendant ({CROSS_EN[_k]})', f'Shortens {CROSS_EN[_k]}.')
    EN[f'necklace_plate/{_k}'] = (f'Plate ({CROSS_EN[_k]})', f'With a cross pendant, also shortens {CROSS_EN[_k]}.')

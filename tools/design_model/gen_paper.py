import os
from tpl import DOCS
from calc import *
import io
def row(d,pct=False,typ='elem',tiers='1234'):
    c=[]
    for g in '1234':
        if g not in tiers: c.append('—'); continue
        x=d[g]
        if pct: c.append(f'{x:.1%}'); continue
        eff = x*(1-G[g]['mr']/100) if typ=='magic' else (x-G[g]['r'] if typ=='phys' else x)
        if eff>CAP[g]+1e-9: c.append(f'{x*CAP[g]/eff:.2f} B＋窗口')
        else: c.append(f'{x:.2f} B')
    return ' | '.join(c)
F=per_proc(5,0.15,1.25); M=per_proc(5,0.1,1.25,'magic'); X=per_proc(5,0.1,1.2,'magic')
DR=buff(5,1.05,0.6); L=per_proc(5,0.2,1.2,'phys'); H=buff(5,1.0,0.5)
d=defense(4); WIN={g:x/0.3 for g,x in d.items()}; SH={g:x*1.2*0.05*120 for g,x in d.items()}
o=io.StringIO(); w=lambda s='': o.write(s+'\n')
w('# DLC3 刀鞘书页体系设计')
w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订，并按决定**移除灵魂方舟**。原包可更换书页（旅行卷轴、笔记、地图）落在刀鞘的**鞘符**位，与[战术卷轴](DLC3-战术卷轴与法术石体系设计.md)、诅咒纸符、[暴击纸符](DLC3-暴击幸运与横扫体系设计.md)共用一位，每把刀一张。纸板定义继续作为轻柄。')
w()
w('**灵魂方舟的处理。** 方舟在致死时传送撤离，会绕开主包「玩家被击杀后击杀者回满血」的规则，已整体删除。原方舟两项材料定义改为：返回卷轴 → 「归途」（低血时的吸收护盾，不阻止死亡）；绑定卷轴原改为「定标」（指向已绑定的工作台），2026-12-03 移除。同理，战术卷轴的「脱险」、咒魂护甲的濒死保护、灾变之心的复苏保护也已改为不免死的低血护盾。')
w()
w('## 1. 效果与数值')
w()
w('鞘符位的份额为输出 5、防御 4，一张书页只用其中一类。数值按平衡模型第 5、6 节计算；魔法伤害受怪物魔抗削减，表中为名义值，单次上限按对均衡怪的有效伤害判断。')
w()
w('| 书页 | 份额 | 入口与冷却 | 结算 | k | 1 档 | 2 档 | 3 档 | 4 档 |')
w('| --- | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: |')
w(f"| 入梦（粉色笔记） | 输出 5 | E13 SA 首个命中目标，3 秒梦痕：该目标受到的伤害 +x% | 减益窗口 | 1.05 | — | {row(DR,True,tiers='234').split(' | ',1)[1]} |")
w(f"| 放逐（传送卷轴） | 输出 5 | E16 闪避成功后 35 刻内的一轮幻影剑，首个敌人；5.5 秒 | 魔法；附带击退与 10% 减速 1.25 秒 | 1.20 | — | {row(X,typ='magic',tiers='234').split(' | ',1)[1]} |")
w(f"| 风压（风之笔记） | 输出 5 | E08 上挑标记 2 秒，E09 空中连段收尾兑现；6 秒 | 元素（风） | 1.25 | — | — | {' | '.join(row(F).split(' | ')[2:])} |")
w(f"| 暮影刻痕（暗色笔记、至暗卷轴） | 输出 5 | E09 空中连段收尾标记 2 秒，E10 下劈落地兑现；6 秒 | 魔法 | 1.25 | — | — | {' | '.join(row(M,typ='magic').split(' | ')[2:])} |")
w(f"| 奢侈打击（猪灵据点地图） | 输出 5 | E04 A 系 EX 收尾，消耗 1 个金粒；5 秒 | 独立物理段 | 1.20 | — | — | — | {row(L,typ='phys').split(' | ')[3]} |")
w(f"| 狩猎指引（巨人猎人营地地图） | 输出 5 | E19 击杀后 5 秒全伤害 +x% | 增益窗口 | 1.00 | — | — | — | {row(H,True).split(' | ')[3]} |")
w(f"| 砺护（砂纸） | 防御 4 | E02 A 系起手后 1.5 秒内首次受到的敌对直接伤害 −x%；5 秒 | 减伤 | — | {row(WIN,True)} |")
w(f"| 归途（返回卷轴） | 防御 4 | 生命降到 30% 以下时获得吸收护盾 6 秒，护盾为最大生命的 x%；120 秒 | 护盾 | 1.20 | — | {row(SH,True,tiers='234').split(' | ',1)[1]} |")
w('| 空白书页（纸） | — | 刀鞘部件耐久 +5%，可覆写为其他书页 | 无 | — | — | — | — | — |')
w('| 厚卷轴 | — | 刀鞘部件耐久 +10%，完整度 +1 | 无 | — | — | — | — | — |')
w('| 羊皮纸 | — | E02 A 系起手首击使普通目标移速 −8%，1 秒；4 秒 | 控制，功能类 | — | — | — | — | — |')
w()
w('奢侈打击与[金属体系](DLC3-金属刀身与刀鞘重芯体系设计.md)刀条的同名效果按份额相加，一次结算（消耗 1 个金粒）。狩猎指引的窗口与其他体系的击杀增益各自结算。放逐、羊皮纸的减速用 DLC 状态效果「移速降低」（每级移速 −1%），首领不吃（2026-12-03 作者定）。')
w()
w('## 2. 施工')
w()
w('书页是鞘符位的改造，用多格原理图施工；档位按施工所用的最高阶段材料。Tetra 工作台一张原理图最多 3 格，书页本身就是纸，施工料不再放纸或地图（空白书页、厚卷轴除外；2026-12-03 作者定）。暮影刻痕 IV 的神门残片顶替 III 的混沌核心。')
w()
w('| 书页 | 档 | 施工料 |')
w('| --- | --- | --- |')
for r in [('空白书页','1.1','纸'),('厚卷轴','1.1','纸 ×3 ＋ 线'),('砺护','1.1','沙子 ＋ 燧石（I）；之后各档加该阶段的防御催化：铁木锭（II）、压缩铁锭（III）、泰坦二型复合锭（IV）'),('羊皮纸','1.2','皮革'),('归途','2.1','末影珍珠 ＋ 熔核炽铁（II）；III 加奇点合金；IV 加托林纤维'),('放逐','2.2','末影珍珠 ＋ 幽光紫水晶（II）；III 加泰拉钢；IV 加氮质体膜片'),('入梦','2.2','粉色染料 ＋ 幽光紫水晶（II）；III 加古代灵魂；IV 加氮质体膜片'),('风压','3.1','风暴精华 ＋ 云母钢锭（III）；IV 加风暴氢晶'),('暮影刻痕','3.x','墨囊 ＋ 遗忆骸骨 ＋ 混沌核心（III）；IV 为墨囊 ＋ 遗忆骸骨 ＋ 神门残片'),('奢侈打击','4.1','黑石 ＋ 金块 ＋ 神门残片'),('狩猎指引','4.1','铁木锭 ＋ 骨块 ＋ 强韧神经腺')]:
    w(f'| {r[0]} | {r[1]} | {r[2]} |')
w()
w('**纸芯杆**（DLC 注册物品，纸 ×4 ＋ 木棍 → 1）：刀柄材料，rod 类别，硬度和密度取 1.1 档攻击参考的 85%，完整度 +1，移速 +2%（计入功能类上限），修理用纸。')
w()
w('## 3. 原材料定义的去向')
w()
w('| 编号 | 原定义 | 新阶段 | 落点 |')
w('| ---: | --- | --- | --- |')
for r in [(298,'paper/paper','1.1','空白书页'),(299,'paper/sandpaper','1.1','砺护'),(300,'paper/pergamyn','1.2','羊皮纸'),(301,'paper/return_scroll','2.1','归途（原灵魂方舟 I）'),(303,'paper/pink_note','2.2','入梦'),(306,'paper/bound_scroll','—','取消：定标（原灵魂方舟 II）2026-12-03 移除'),(307,'paper/warp_scroll','2.2','放逐'),(308,'paper/thicc_scroll','1.1','厚卷轴'),(309,'paper/darkest_scroll','3.x','暮影刻痕（高档施工）'),(310,'paper/dark_note','3.x','暮影刻痕'),(312,'paper/wind_note','3.1','风压'),(320,'paper/piglin_base_map','4.1','奢侈打击'),(321,'paper/wilderness_giant_hunter_camp_map','4.1','狩猎指引'),(366,'rod/cardboard','1.1','纸芯杆（注册物品）')]:
    w(f'| {r[0]} | `{r[1]}` | {r[2]} | {r[3]} |')
w()
w('配装选项（按施工档计，纸芯杆含四阶升格）：1.x 5 项、2.x 4 项、3.x 6 项、4.x 9 项。')
w()
w('## 4. 验收')
w()
w('- 一把刀只能装一张书页；换书页不重置玩家冷却。')
w('- 归途在致死伤害下不阻止死亡；玩家死亡后击杀者照常回满血。')
w('- 暮影刻痕与放逐的魔法伤害对高魔抗怪物明显降低，堆魔法穿透后回升。')
w('- 风压与风之力体系的空中追加、晶柱的碎晶在同一次空中收尾上分别结算，各自冷却。')
open(os.path.join(DOCS,'DLC3-刀鞘书页体系设计.md'),'w',encoding='utf-8').write(o.getvalue()); print(len(o.getvalue()))

# ---------------------------------------------------------------- 导出（export.py 读取，写法见 README）
# 书页装在鞘符位（改造组 dlc3_charm），一把刀一张；施工料不放纸或地图（空白书页、厚卷轴除外）。
# 放逐、羊皮纸的减速用 DLC 状态效果「移速降低」；奢侈打击并入金属体系的同名效果（扣 1 个金粒）；归途按这次受伤后的生命判断。
def _only(d, t): return {g: x for g, x in d.items() if g in t}
ONE = {'1': 1, '2': 1, '3': 1, '4': 1}
CH = 'slashblade/dlc3_charm/'
WINDM = {'id': 'paper_wind', 'max': 1, 'duration': 2, 'clear': ['death', 'dimension']}
DUSKM = {'id': 'paper_dusk', 'max': 1, 'duration': 2, 'clear': ['death', 'dimension']}
EFFECTS = [
 dict(id='paper_dream', name='入梦', source=('improvement', CH + 'dream_note'), share=5, entry='E13', kind='vulnerable',
      params={'arm_seconds': 2, 'duration': 3}, values=_only(DR, '234')),
 dict(id='paper_warp', name='放逐', source=('improvement', CH + 'warp_scroll'), share=5, entry='E15', cooldown=5.5,
      kind='derived_damage', conditions=[{'type': 'recent_dodge', 'seconds': 1.75}],
      params={'damage_type': 'magic', 'knockback_target': {'strength': 1.0}, 'slow': {'percent': 10, 'seconds': 1.25}},
      values=_only(X, '234')),
 dict(id='paper_wind_mark', name='风压：标记', source=('improvement', CH + 'wind_note'), share=0, entry='E08', kind='mark',
      params={'apply_mark': WINDM}, values=_only(ONE, '34')),
 dict(id='paper_wind', name='风压', source=('improvement', CH + 'wind_note'), share=5, entry='E09', cooldown=6,
      kind='derived_damage', params={'damage_type': 'wind', 'consume_mark': 'paper_wind', 'mark_max': 1}, values=_only(F, '34')),
 dict(id='paper_dusk_mark', name='暮影刻痕：标记', source=('improvement', CH + 'dusk_note'), share=0, entry='E09', kind='mark',
      params={'apply_mark': DUSKM}, values=_only(ONE, '34')),
 dict(id='paper_dusk', name='暮影刻痕', source=('improvement', CH + 'dusk_note'), share=5, entry='E10', cooldown=6,
      kind='derived_damage', params={'damage_type': 'magic', 'consume_mark': 'paper_dusk', 'mark_max': 1}, values=_only(M, '34')),
 dict(id='paper_lavish', name='奢侈打击（书页）', source=('improvement', CH + 'piglin_map'), share=5, kind='derived_damage',
      merge_into='metal_lavish', params={'host_if_absent': True}, values=_only(per_proc(5, 0.2, 1.2, 'elem'), '4')),
 dict(id='paper_hunt', name='狩猎指引', source=('improvement', CH + 'hunter_map'), share=5, entry='E19', kind='buff_window',
      params={'duration': 5}, values=_only(H, '4')),
 dict(id='paper_hone', name='砺护', source=('improvement', CH + 'sandpaper'), share=4, defensive=True, entry='E02', cooldown=5,
      kind='guard', params={'window': 1.5}, values=WIN),
 dict(id='paper_return', name='归途', source=('improvement', CH + 'return_scroll'), share=4, defensive=True, entry='E17',
      cooldown=120, kind='shield', conditions=[{'type': 'hp_after_hit_below', 'below': 0.3}], params={'duration': 6},
      values=_only(SH, '234')),
 dict(id='paper_parchment', name='羊皮纸', source=('improvement', CH + 'parchment'), share=0, entry='E02', cooldown=4,
      kind='mark', params={'slow': {'percent': 8, 'seconds': 1}}, values=ONE),
]
def _t(base, extra, tiers):
    cells = [[(n, c)] for n, c in base]
    return {t: cells + ([[extra[t]]] if t in extra else []) for t in tiers}
CONSTRUCTIONS = [
 dict(key=CH + 'blank_page', name='空白书页', slot='charm', desc='刀鞘耐久略微提高，可以覆写为其他书页。',
      tiers={1: [[('纸', 1)]]}, improvement={'durabilityMultiplier': 1.05}),
 dict(key=CH + 'thick_scroll', name='厚卷轴', slot='charm', desc='刀鞘耐久提高，完整度 +1。',
      tiers={1: [[('纸', 3)], [('线', 1)]]}, improvement={'durabilityMultiplier': 1.1, 'integrity': 1}),
 dict(key=CH + 'sandpaper', name='砺护', slot='charm', desc='A 系起手后不久，首次受到的敌对伤害降低。',
      tiers=_t([('沙子', 1), ('燧石', 1)], {2: ('铁木锭', 1), 3: ('压缩铁锭', 1), 4: ('泰坦二型复合锭', 1)}, [1, 2, 3, 4])),
 dict(key=CH + 'parchment', name='羊皮纸', slot='charm', desc='A 系起手首击使普通目标短暂减速。', tiers={1: [[('皮革', 1)]]}),
 dict(key=CH + 'return_scroll', name='归途', slot='charm', desc='生命值降至较低时获得吸收护盾。',
      tiers=_t([('末影珍珠', 1), ('熔核炽铁', 1)], {3: ('奇点合金', 1), 4: ('托林纤维', 1)}, [2, 3, 4])),
 dict(key=CH + 'warp_scroll', name='放逐', slot='charm', desc='闪避成功后不久的一轮幻影剑，首个敌人受到魔法伤害并被击退、减速。',
      tiers=_t([('末影珍珠', 1), ('幽光紫水晶', 1)], {3: ('泰拉钢', 1), 4: ('氮质体膜片', 1)}, [2, 3, 4])),
 dict(key=CH + 'dream_note', name='入梦', slot='charm', desc='SA 命中的目标短时间内受到的伤害提高。',
      tiers=_t([('粉色染料', 1), ('幽光紫水晶', 1)], {3: ('古代灵魂', 1), 4: ('氮质体膜片', 1)}, [2, 3, 4])),
 dict(key=CH + 'wind_note', name='风压', slot='charm', desc='上斩标记目标，空中连段收尾兑现风属性伤害。',
      tiers=_t([('风暴精华', 1), ('云母钢锭', 1)], {4: ('风暴氢晶', 1)}, [3, 4])),
 dict(key=CH + 'dusk_note', name='暮影刻痕', slot='charm', desc='空中连段收尾标记目标，空坠斩落地兑现魔法伤害。',
      tiers={3: [[('墨囊', 1)], [('遗忆骸骨', 1)], [('混沌核心', 1)]], 4: [[('墨囊', 1)], [('遗忆骸骨', 1)], [('神门残片', 1)]]}),
 dict(key=CH + 'piglin_map', name='奢侈打击', slot='charm', desc='A 系 EX 收尾消耗 1 个金粒，追加一段物理伤害。',
      tiers={4: [[('黑石', 1)], [('金块', 1)], [('神门残片', 1)]]}),
 dict(key=CH + 'hunter_map', name='狩猎指引', slot='charm', desc='击杀后伤害短时间提高。',
      tiers={4: [[('铁木锭', 1)], [('骨块', 1)], [('强韧神经腺', 1)]]}),
]
ITEMS = {'沙子': 'minecraft:sand', '燧石': 'minecraft:flint', '粉色染料': 'minecraft:pink_dye', '墨囊': 'minecraft:ink_sac',
         '黑石': 'minecraft:blackstone', '金块': 'minecraft:gold_block', '皮革': 'minecraft:leather'}
EN = {
 CH + 'blank_page': ('Blank Page', 'Slightly raises scabbard durability; can be overwritten with another page.'),
 CH + 'thick_scroll': ('Thick Scroll', 'Raises scabbard durability; +1 integrity.'),
 CH + 'sandpaper': ('Sandpaper', 'Shortly after an A-combo opener, the first hostile hit taken is reduced.'),
 CH + 'parchment': ('Parchment', 'A-combo openers briefly slow normal targets.'),
 CH + 'return_scroll': ('Return Scroll', 'Grants an absorption shield when health drops low.'),
 CH + 'warp_scroll': ('Warp Scroll', 'The first enemy of a phantom sword volley shortly after a dodge takes magic damage, is knocked back and slowed.'),
 CH + 'dream_note': ('Dream Note', 'Targets hit by a Slash Art take more damage for a short time.'),
 CH + 'wind_note': ('Wind Note', 'Upper Slash marks targets; aerial combo finishers cash in wind damage.'),
 CH + 'dusk_note': ('Dusk Carving', 'Aerial combo finishers mark targets; Aerial Cleave landings cash in magic damage.'),
 CH + 'piglin_map': ('Lavish Strike', 'A-combo EX finishers spend a gold nugget to add a physical hit.'),
 CH + 'hunter_map': ('Hunting Guide', 'Kills briefly raise damage.'),
}

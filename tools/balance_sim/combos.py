"""招式、连招与环境的参数（理论验证用的假设，见报告第 2 节）。"""

# 招式：combo 为拔刀剑招式状态（决定入口），ticks 为动作时长，hits 为（第几刻、招式倍率 m）。
# 动作时长取拔刀剑 1.9.67 招式表（ComboStateRegistry）：接下一招的帧数（30 帧/秒折成刻），命中刻与倍率取各招 doSlash 的
# 时间轴与伤害比例。每次 doSlash 都算一次命中（B 系连刺每段 7 次）。招式倍率 m = doSlash 比例 + 0.25，与平衡模型一致：
# A 系 0.44 → 0.69、B 系 0.244 → 0.494、C 0.88 → 1.13、空中连段 0.28 → 0.53、EX（SenDims 改写）0.75 → 1.0；
# 上挑、升龙、下劈落地、迅冲斩不走 doSlash 时间轴，沿用平衡模型的 0.85／1.0／0.69。
A, B, EX, UP, C, AIR = 0.69, 0.494, 1.0, 0.85, 1.13, 0.53


def flurry(first, last, m=B, extra=()):
    return [(t, m) for t in range(first, last + 1)] + list(extra)


ACTIONS = {
    'a1': dict(combo='combo_a1', ticks=4, hits=[(0, A)]),
    'a2': dict(combo='combo_a2', ticks=4, hits=[(0, A)]),
    'a3': dict(combo='combo_a3', ticks=7, hits=[(2, A), (6, A)]),
    'a4': dict(combo='combo_a4', ticks=14, hits=[(8, A), (9, A)]),
    'ex': dict(combo='combo_a4_ex', ticks=15, hits=[(7, EX), (14, EX)]),
    'a5ex': dict(combo='combo_a5ex', ticks=22, hits=[(15, EX), (17, EX), (19, EX)]),
    'c': dict(combo='combo_c', ticks=10, hits=[(2, C), (3, C)]),
    'b1': dict(combo='combo_b1', ticks=15, hits=flurry(6, 14, extra=[(6, B)])),
    'b2': dict(combo='combo_b2', ticks=7, hits=flurry(0, 6)),
    'b3': dict(combo='combo_b3', ticks=7, hits=flurry(0, 6)),
    'b4': dict(combo='combo_b4', ticks=7, hits=flurry(0, 6)),
    'b5': dict(combo='combo_b5', ticks=7, hits=flurry(0, 6)),
    'b6': dict(combo='combo_b6', ticks=7, hits=flurry(0, 6)),
    'b7': dict(combo='combo_b7', ticks=22, hits=flurry(0, 7, extra=[(12, B), (13, B)])),
    'up': dict(combo='upperslash', ticks=8, hits=[(7, UP)], launch=True, ap_cost=400),
    'upj': dict(combo='upperslash_jump', ticks=9, hits=[], air=True, move=True),
    'ar1': dict(combo='aerial_rave_a1', ticks=6, hits=[(5, AIR)], air=True),
    'ar2': dict(combo='aerial_rave_a2', ticks=6, hits=[(5, AIR)], air=True),
    'ar3': dict(combo='aerial_rave_a3', ticks=10, hits=[(1, AIR), (9, AIR)], air=True),
    'cleave': dict(combo='aerial_cleave_landing', ticks=20, hits=[(12, EX)], air=True),
    'rapid': dict(combo='rapid_slash', ticks=13, hits=[(4, A), (8, A)], move=True, ap_cost=800),
    'rising': dict(combo='rising_star', ticks=14, hits=[(12, UP)], launch=True, air=True),
    'dodge': dict(combo=None, ticks=6, hits=[], move=True, dodge=True),
    'walk': dict(combo=None, ticks=10, hits=[], move=True),
}
# 消耗行动力的招式没钱时被取消，改出 A1。
FALLBACK = 'a1'
# SA：4 击 × 0.8；超 SA：6 击 × 1.0；一轮幻影剑：5 把 × 0.15，在之后 10 刻内陆续命中。
SA = dict(ticks=20, hits=[(6, 0.8), (9, 0.8), (12, 0.8), (16, 0.8)])
SUPER = dict(ticks=30, hits=[(6, 1.0), (10, 1.0), (14, 1.0), (18, 1.0), (22, 1.0), (26, 1.0)])
VOLLEY = dict(swords=5, m=0.15, first=4, spacing=2)
# 行动力（Umapyoi 马魂 + SenDims）：每刻自然回 1；拔刀剑每命中一个目标回 (15 + 上限 × 0.5%) × (首领 1、其他 0.25)
# × 行动力恢复属性；闪避耗 100 + 上限 × 5%，闪避成功回 50 + 上限 × 5%（乘行动力恢复）；迅冲斩 800、上挑 400；
# SA 默认 200 + 上限 × 20%，超 SA 400 + 上限 × 30%（主包 sa_ap_cost.js）。行动力上限按 6000–12000 算，不分阶段
# （作者给定）：主表取中值，两端另跑。
AP_MAX_RANGE = (6000, 12000)
AP_MAX = 9000
AP_REGEN_PER_TICK = 1
AP_HIT = (15, 0.005)
AP_HIT_RATIO = {'boss': 1.0, 'other': 0.25}
AP_DODGE_COST = (100, 0.05)
AP_DODGE_GAIN = (50, 0.05)
AP_SA_COST = (200, 0.2)
AP_SUPER_COST = (400, 0.3)
RANKS = ['C', 'B', 'A', 'S', 'SS', 'SSS']


def P(**kw):
    base = dict(cycle=[], sa=True, sa_extra_ticks=8, super_every=20.0, volley_every=5.0, dodge_every=10.0,
                incoming=0.3, melee_share=0.7, parry_every=None, rank={'S': 0.7, 'SS': 0.35, 'SSS': 0.1},
                p_far=0.3, p_move=0.25, crouch_sa=True, eat_every=40.0, sa_reserve=0)
    base.update(kw)
    return base


REF_CYCLE = (['a1', 'a2', 'a3', 'a4'] * 2 + ['a1', 'a2', 'a3', 'ex'] + ['b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7']
             + ['c', 'up', 'ar1', 'ar2', 'ar3', 'cleave', 'rapid', 'a1', 'a2', 'a3', 'a4', 'rising', 'rapid', 'c'])
COMBOS = {
    'ref': ('参考混合', P(cycle=REF_CYCLE)),
    'a4_loop': ('A1–A4 循环', P(cycle=['a1', 'a2', 'a3', 'a4'])),
    'ex_loop': ('A1–A3 接 EX 循环', P(cycle=['a1', 'a2', 'a3', 'ex'])),
    'a_loop': ('A 系连打（A4 与 EX 交替）', P(cycle=['a1', 'a2', 'a3', 'a4', 'a1', 'a2', 'a3', 'ex'])),
    'b_loop': ('B 系连打', P(cycle=['b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7'])),
    'ab_full': ('A＋B 整套连段', P(cycle=['a1', 'a2', 'a3', 'a4', 'b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7', 'ex'])),
    'c_b': ('C 系接 B 系', P(cycle=['c', 'b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7', 'c', 'a1', 'a2'])),
    'a_air': ('A 系收尾接空中连段', P(cycle=['a1', 'a2', 'a3', 'a4', 'up', 'ar1', 'ar2', 'ar3', 'cleave'], p_move=0.35,
                                      sa_reserve=400)),
    'c_loop': ('C 系为主', P(cycle=['c', 'c', 'a1', 'a2', 'a3', 'a4'])),
    'aerial': ('空中连段', P(cycle=['up', 'upj', 'ar1', 'ar2', 'ar3', 'cleave', 'a1', 'a2'], p_move=0.4, sa_reserve=400)),
    'mobile': ('迅冲／升龙机动', P(cycle=['rapid', 'a1', 'a2', 'a3', 'a4', 'rising', 'ar1', 'rapid', 'a1', 'a2'],
                              p_far=0.5, p_move=0.6, sa_reserve=800)),
    'dodge': ('闪避反击', P(cycle=['a1', 'a2', 'rapid', 'a1', 'a2', 'a3', 'a4'], dodge_every=3.0, incoming=0.15,
                          p_move=0.5)),
    'sa_burst': ('SA 爆发', P(cycle=['b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7'], sa_extra_ticks=12,
                              volley_every=4.0, rank={'S': 0.85, 'SS': 0.55, 'SSS': 0.2})),
    'tank': ('站桩受击', P(cycle=['a1', 'a2', 'a3', 'a4', 'b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7'], dodge_every=None,
                       incoming=0.6, p_move=0.1)),
    'phantom': ('幻影剑为主', P(cycle=['a1', 'a2', 'a3', 'a4', 'c'], volley_every=2.5)),
    'casual': ('普通玩家（不刻意凑入口）', P(cycle=['a1', 'a2', 'a3', 'a1', 'a2', 'a3', 'a4', 'b1', 'b2', 'b3'],
                                   sa_extra_ticks=2, super_every=None, volley_every=8.0, dodge_every=15.0,
                                   rank={'S': 0.4, 'SS': 0.1, 'SSS': 0.0}, crouch_sa=False)),
}
# 首领破防窗：招架破防后 6 秒内的爆发顺序（超 SA 冷却好时先放）
BREAK_BURST = ['ex', 'c', 'a1', 'a2', 'a3', 'ex', 'rising', 'ar1', 'ar2', 'ar3', 'cleave']

ENVS = {
    'std': ('标准（白天、陆地、生命多在半血以上）', dict(wet=False, night=False, dark=False, p_low=0.15)),
    'wet': ('雨天或水中', dict(wet=True, night=False, dark=False, p_low=0.15)),
    'night': ('夜晚或暗处', dict(wet=False, night=True, dark=True, p_low=0.15)),
    'low': ('残血作战', dict(wet=False, night=False, dark=False, p_low=0.6)),
}
ENV_DEFAULTS = dict(looting=3, enchant_count=6, curse_count=2, food=20, durability=0.9)

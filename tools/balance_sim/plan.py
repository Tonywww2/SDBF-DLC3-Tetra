"""平衡调整方案：按输出手法定基线与目标，按效果类别重算数值（作者 2026-12-08 口径）。

- B 系流派成套后比主包 B 系连打高 T × TB_RATIO（原目标 T 减半）；
- 手法档位加成：A1–A4、A 接 EX 0；B 系 7.5%；空中、迅冲 15%；C 系 25%；闪避 35%；
- 通用效果三类：无条件（按 B 系定值）、x 连段中增强（按 x 定值，其他连段降低）、B 连段中增强（介于两者）；
- 只调数值与平衡模型参数，入口与效果结构不变（连段条件是唯一的新条件，待作者批准）。

本模块只做计算：各手法的基线、入口频率与目标，以及每条效果的新旧数值比（λ）。
模拟器用 `loadout.PLAN = Plan(...)` 打开新口径，`plan_run.py` 跑验证，`plan_report.py` 生成方案文档。
"""
import json
import os

from data import get

HERE = os.path.dirname(os.path.realpath(__file__))
OUT = os.path.join(HERE, 'out')

TB_RATIO = 0.5                     # B 系流派的提升 = 原目标 T × 0.5
# 前期缓拉平（作者同意）：各手法的目标从「与 B 系流派同样的相对提升」向「总伤害相近」靠拢的比例
EPS = {1: 1 / 3, 2: 2 / 3, 3: 1.0, 4: 1.0}
GROUP_T = {1: 0.1475, 2: 0.35, 3: 0.65, 4: 1.00}   # 各阶段组子阶段 T 的平均（平衡模型第 1 节）
SPEEDUP = 0.9                      # 怪物生命倍率 = max(1, (1 + B 系流派提升) × 0.9)

# 单一手法：key、名称、代表连招、档位加成、连段族。各体系的主打手法是由这些连段组合的轮换（rotations.py 注册）
STYLES = [
    ('A', 'A1–A4 循环', 'a4_loop', 0.0, 'A'),
    ('AEX', 'A1–A3 接 EX', 'ex_loop', 0.0, 'A'),
    ('B', 'B 系连打', 'b_loop', 0.075, 'B'),
    ('AIR', '空中连段', 'aerial', 0.15, 'AIR'),
    ('RUSH', '迅冲斩与升龙斩', 'mobile', 0.15, 'RUSH'),
    ('C', 'C 系', 'c_loop', 0.25, 'C'),
    ('DODGE', '闪避反击', 'dodge', 0.35, 'DODGE'),
]
PURE = [s[0] for s in STYLES]
# 各连段族的档位（作者给定）
FAMILY_TIER = {'A': 0.0, 'B': 0.075, 'C': 0.25, 'AIR': 0.15, 'RUSH': 0.15, 'DODGE': 0.35}
STYLE = {s[0]: s for s in STYLES}
STYLE_COMBO = {s[0]: s[2] for s in STYLES}
PURE_OF_COMBO = {s[2]: s[0] for s in STYLES}
# 跨连段的手法（轮换与其他连招）：档位 = 其中最难一族的档位 + 每多一种连段族 ROT_STEP
# （作者 2026-12-09：复杂手法的理论输出要高于简单手法，鼓励多操作）。闪避算一族；C 系、迅冲段里的 A 系招式属于该段
ROT_STEP = 0.05
# 换打法的上限：主打手法与该打法两者目标中较高者 × (1 + ALT_TOL)；3.x 起即主打目标 × max(1, 档位比) × (1 + ALT_TOL)
# （作者 2026-12-09：最强打法较简单的不要超出目标太多，较复杂的可以多超出一点）
ALT_TOL = 0.03
# 方案里的规则修改（作者 2026-12-09 定）：效果 id → 新条件
RULE_CHANGES = {
    # 小凝风刃：原为「凝风刃冷却中」（凝风刃冷却 6 秒），改为凝风刃触发后 10 秒内（新条件 recent_effect）
    'wind_breeze': [{'type': 'recent_effect', 'id': 'wind_blade', 'seconds': 10}],
}


def register_style(key, name, combo, fam):
    """注册一种轮换手法。"""
    if key not in STYLE:
        STYLES.append((key, name, combo, None, fam))
        STYLE[key] = STYLES[-1]
        STYLE_COMBO[key] = combo


def combo_families(combo):
    """连招用到的连段族（闪避手法与每 4 秒闪避的轮换含闪避族）。"""
    import combos
    import rotations
    if combo in rotations.ROT_SEGS:
        segs, dodge = rotations.ROT_SEGS[combo]
        fams = list(dict.fromkeys(rotations.SEG_FAM[sg] for sg in segs))
        return fams + (['DODGE'] if dodge else [])
    if combo in PURE_OF_COMBO:
        return [STYLE[PURE_OF_COMBO[combo]][4]]
    fams = list(dict.fromkeys(ACTION_FAMILY[a] for a in combos.COMBOS[combo][1]['cycle'] if a in ACTION_FAMILY))
    if 'C' in fams or 'RUSH' in fams:
        fams = [f for f in fams if f != 'A']
    return fams


def combo_premium(combo):
    """连招的档位加成：单一手法取作者给定的档位，跨连段的取最难一族 + 每多一族 ROT_STEP。"""
    if combo in PURE_OF_COMBO:
        return STYLE[PURE_OF_COMBO[combo]][3]
    fams = combo_families(combo)
    if not fams:
        return 0.0
    return max(FAMILY_TIER[f] for f in fams) + ROT_STEP * (len(fams) - 1)
FAMILIES = ['A', 'B', 'C', 'AIR', 'RUSH', 'DODGE']
FAMILY_NAME = {'A': 'A 系（含 EX）', 'B': 'B 系', 'C': 'C 系', 'AIR': '空中（上挑、空中连段、下劈）',
               'RUSH': '迅冲斩、升龙斩之后 3 秒', 'DODGE': '闪避成功后 3 秒'}
ACTION_FAMILY = {'a1': 'A', 'a2': 'A', 'a3': 'A', 'a4': 'A', 'ex': 'A', 'a5ex': 'A', 'c': 'C',
                 'b1': 'B', 'b2': 'B', 'b3': 'B', 'b4': 'B', 'b5': 'B', 'b6': 'B', 'b7': 'B',
                 'up': 'AIR', 'upj': 'AIR', 'ar1': 'AIR', 'ar2': 'AIR', 'ar3': 'AIR', 'cleave': 'AIR',
                 'rapid': 'RUSH', 'rising': 'RUSH'}
DODGE_WINDOW = 3.0                 # 闪避族：闪避成功后这么多秒内算「闪避中」
RUSH_WINDOW = 3.0                  # 迅冲族：迅冲斩、升龙斩之后这么多秒内算「迅冲中」（迅冲是起手招，后面接普通连段）

# 专属入口 → 手法（入口本身限定了连段）
ENTRY_STYLE = {'E02': 'A', 'E03': 'A', 'E04': 'AEX', 'E05': 'C', 'E06': 'B', 'E07': 'B',
               'E08': 'AIR', 'E09': 'AIR', 'E10': 'AIR', 'E11': 'RUSH', 'E12': 'RUSH', 'E16': 'DODGE'}
# 通用入口（任何连段都会出现）：E01 每击、E13 SA、E14 超 SA、E15 幻影剑、E17 受击、E18 招架、E19 击杀、常驻
OLD_RATE = {'E01': 4.0, 'E02': 0.6, 'E03': 0.5, 'E04': 0.25, 'E05': 0.25, 'E06': 0.25, 'E07': 0.2, 'E08': 0.2,
            'E09': 0.15, 'E10': 0.1, 'E11': 0.25, 'E12': 0.15, 'E13': 0.2, 'E14': 0.05, 'E15': 0.2, 'E16': 0.1,
            'E17': 0.3, 'E18': 0.03, 'E19': 0.2}
PARRY_RATE = 1 / 30                # 首领战的招架破防频率（enemies.boss 的 parry_every）

# 体系主打手法（拟定，待作者确认）。None：无主打手法，通用效果按 B 系定值（无条件类）。
# 体系是否有自己的主打手法（轮换由 rotations.py 按配装里本体系效果的入口组合）。None：没有主打手法
SYSTEM_STYLE = {
    'fire': 'own', 'plague': 'own', 'charge': 'own', 'thunder': 'own', 'frenzy': 'own', 'phantom': 'own',
    'crit': 'own', 'stone': 'own', 'metal': 'own', 'frost': 'own', 'bio': 'own', 'magnet': 'own', 'mech': 'own',
    'hex': 'own', 'wind': 'own', 'ocean': 'own', 'phys': 'own', 'summon': 'own', 'headhunt': 'own',
    'armor': None, 'socket': None, 'shop': None, 'curse': None, 'scroll': None, 'wood': None, 'forge': None,
    'trim': None, 'paper': None, 'alchemy': None, 'cataclysm': None, 'seal': None,
}
SYSTEM_NAME = {
    'fire': '火焰', 'plague': '瘟疫与迷失', 'charge': '贯虹蓄力', 'thunder': '雷霆', 'frenzy': '癫火',
    'phantom': '幻影刃与剑气', 'crit': '暴击、幸运与横扫', 'stone': '石骨易碎刃', 'metal': '金属刀身与重芯',
    'socket': '通用刀镡镶嵌', 'frost': '冰霜', 'bio': '活体与血肉重铸', 'shop': '工坊部件与护心行装',
    'magnet': '磁场', 'mech': '机械', 'hex': '咒印与特殊部件', 'wind': '风之力', 'ocean': '渊海与潮汐',
    'phys': '物理破甲与猛刺', 'summon': '召唤援击', 'headhunt': '猎首与战斗姿态', 'curse': '诅咒戒指与咒魂',
    'scroll': '战术卷轴与法术石', 'armor': '轻重护甲与反击', 'wood': '木柄、刀鞘与织带', 'forge': '模块化锻锤',
    'trim': '护甲纹饰', 'paper': '刀鞘书页', 'alchemy': '炼金戒指与强化血槽', 'cataclysm': '灾变之心与独立饰品',
    'seal': '荣耀之证头盔',
}
# 没有主打手法的体系：效果按入口所属的单一手法或无条件类定值
SHARED_SYSTEMS = {sys_ for sys_, st in SYSTEM_STYLE.items() if st is None}

# 通用效果三类的参数（拟定，待作者确认）
OUT_B = 1.0      # x 连段中增强类在其他连段的数值 = 无条件类数值 × OUT_B
KAPPA_C = 0.10   # B 连段中增强类在 B 系中的数值 = 无条件类数值 × (1 + KAPPA_C)
OUT_C = 0.5      # B 连段中增强类在其他连段的数值 = 无条件类数值 × OUT_C

PER_HIT_ATTRS = {'fire_damage', 'cold_damage', 'armor_pierce', 'magic_penetration'}
PCT_ATTRS = {'crit_chance', 'crit_damage', 'slashblade_damage', 'armor_shred', 'ap_gain_percentage'}
PROC_KINDS = {'derived_damage', 'merge_hit', 'next_hit', 'sa_followup'}
PCT_KINDS = {'conditional_bonus', 'buff_window', 'vulnerable', 'armor_shred'}
CONST_KINDS = {'mark_dot'}


def build_style(build):
    """配装的主打手法：本体系效果所在入口组合成的轮换（rotations.py）。"""
    if build is None:
        return None
    import rotations
    return rotations.style_of(build)


def parse_fam(fam):
    """连段族写法：单段 'A'；轮换 'E03+E09@8#A,AIR'（各段的关键入口都在最近 8 秒内触发过，且当前招式属于 A、AIR）。"""
    if fam is None:
        return None, None, None
    if '@' in fam:
        f, rest = fam.split('@')
        w, _, fams = rest.partition('#')
        return f.split('+'), float(w), (fams.split(',') if fams else None)
    return fam.split('+'), None, None


class Measure:
    """各手法（单一与轮换）的主包基线（÷ 平衡模型 D）、入口频率、连段内比例与各族出招时间：
    由 plan_run.py 用主包配装实测，存于 out/plan_measure.json。"""

    def __init__(self, path=None):
        p = path or os.path.join(OUT, 'plan_measure.json')
        raw = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
        self.base, self.rate, self.phi, self.ticks, self.cycle = {}, {}, {}, {}, {}
        for k, v in raw.items():
            s, g = k.split('|')
            key = (s, int(g))
            self.base[key] = v['base']
            self.rate[key] = v['rate']
            self.phi[key] = v['phi']
            self.ticks[key] = v['ticks']
            if 'cycle_s' in v:
                self.cycle[key] = v['cycle_s']

    def style_base(self, s, g):
        return self.base[(s, g)]

    def style_rate(self, s, g, entry):
        if entry == 'E18':
            return PARRY_RATE
        return self.rate[(s, g)].get(entry, 0.0)


class EffectInfo:
    """效果的入口、宿主、标记与资源来源（不依赖实测）。"""

    def __init__(self):
        self.D = get()
        self._marks, self._res = None, None

    def host(self, e, seen=()):
        """并入项随宿主；只靠 after 触发的随所跟的效果（跟几个不同入口的效果时按通用效果）。"""
        if e.get('entry'):
            return e
        for t in e['merge_targets']:
            h = self.D.by_id.get(t)
            if h and h['id'] not in seen:
                return self.host(h, seen + (e['id'],))
        after = [self.D.by_id[t] for t in e['params'].get('after', []) if t in self.D.by_id and t not in seen]
        if after:
            hs = [self.host(h, seen + (e['id'],)) for h in after]
            if len({h.get('entry') for h in hs}) == 1:
                return hs[0]
        return e

    def entry_of(self, e):
        h = self.host(e)
        if e['kind'] == 'sa_followup' or h['kind'] == 'sa_followup':
            return 'E13'
        return h.get('entry') or None

    def entries_of(self, e):
        """主入口连同 also_entries。"""
        first = self.entry_of(e)
        if first is None:
            return []
        return [first] + [x for x in self.host(e)['params'].get('also_entries', []) if x != first]

    def specific(self, e):
        es = self.entries_of(e)
        return bool(es) and all(x in ENTRY_STYLE for x in es)

    def mark_sources(self, mid):
        if self._marks is None:
            self._marks = {}
            for x in self.D.effects:
                for key in ('apply_mark', 'spread_mark'):
                    am = x['params'].get(key)
                    if am:
                        self._marks.setdefault(am['id'], []).append((x, am))
        return self._marks.get(mid, [])

    def resource_sources(self, rid):
        if self._res is None:
            self._res = {}
            for x in self.D.effects:
                gr = x['params'].get('gain_resource')
                if gr:
                    self._res.setdefault(gr['id'], []).append(x)
        return self._res.get(rid, [])

    def chain_entries(self, e):
        """效果所需标记或资源的来源入口。"""
        h = self.host(e)
        p = h['params']
        mids = [c.get('id') for c in h['conditions'] if c['type'] == 'target_mark']
        if p.get('consume_mark'):
            mids.append(p['consume_mark'])
        out = [x.get('entry') for m in mids for x, _ in self.mark_sources(m)]
        if p.get('consume_resource'):
            out += [x.get('entry') for x in self.resource_sources(p['consume_resource'])]
        return [x for x in out if x]

    def system_of(self, e):
        return self.D.system_of[self.host(e)['id']]

    def conditions_of(self, e):
        """效果的条件（含方案里的规则修改）。"""
        return RULE_CHANGES.get(e['id'], e['conditions'])

    def needs_other_segment(self, e):
        """条件指向别的入口的效果（冷却中、最近触发过），且那个入口不在本效果的连段族里。"""
        h = self.host(e)
        own = {ENTRY_STYLE.get(x) for x in self.entries_of(e)}
        for c in self.conditions_of(h):
            if c['type'] in ('on_cooldown', 'recent_effect') and c.get('id') in self.D.by_id:
                es = self.entries_of(self.D.by_id[c['id']])
                if es and {ENTRY_STYLE.get(x) for x in es} - own:
                    return True
        return False


class Plan(EffectInfo):
    def __init__(self, measure=None, cal=None, cal_out=None, phi_eff=None):
        super().__init__()
        self.M = measure or Measure()
        self.cal = cal or {}
        self.cal_out = cal_out or {}     # 换打法约束对连段外数值的系数（≤ 1）
        self.phi_eff = phi_eff or {}     # 各校准项实测的连段内占比（按数值归一），没有时用整套手法的占比
        self.notes = {}

    # ---------------------------------------------------------------- 目标与 1 份
    def D_g(self, g):
        return self.D.groups[g]['baseline_output']

    def premium(self, s, g=4):
        """档位加成：单一手法取作者给定的档位，轮换按 combo_premium（最难一族 + 每多一族 5%）。"""
        if STYLE[s][3] is not None:
            return STYLE[s][3]
        return combo_premium(STYLE_COMBO[s])

    def combo_target(self, combo, g, base):
        """任一连招按同样口径的目标（÷ D）：base 为它的主包基线（÷ D），档位按 combo_premium。"""
        t0 = base * (1 + GROUP_T[g] * TB_RATIO)
        full = self.M.style_base('B', g) * (1 + GROUP_T[g] * TB_RATIO) / (1 + STYLE['B'][3]) * (1 + combo_premium(combo))
        return t0 + EPS[g] * (full - t0)

    def alt_cap(self, s, combo, g, base):
        """主打手法为 s 的配装改打 combo 时的上限（÷ D）：主打手法与该连招两者目标中较高者 × (1 + ALT_TOL)。
        3.x 起完全拉平，等于主打目标 × max(1, 档位比) × (1 + ALT_TOL)；前期只部分拉平，按各自的主包基线。"""
        return max(self.target(s, g), self.combo_target(combo, g, base)) * (1 + ALT_TOL)

    def target_full(self, s, g):
        """完全拉平时的目标（÷ D）：共同目标 × (1 + 档位加成)。"""
        b = self.M.style_base('B', g) * (1 + GROUP_T[g] * TB_RATIO)
        return b / (1 + STYLE['B'][3]) * (1 + self.premium(s, g))

    def target(self, s, g):
        """手法 s 在阶段组 g 的目标每秒伤害（÷ D）：从「与 B 系流派同样的相对提升」向完全拉平靠拢 EPS。"""
        t0 = self.M.style_base(s, g) * (1 + GROUP_T[g] * TB_RATIO)
        return t0 + EPS[g] * (self.target_full(s, g) - t0)

    def uplift(self, s, g):
        return self.target(s, g) / self.M.style_base(s, g) - 1

    def unit_new(self, s, g):
        """手法 s 的 1 份（B／秒）。"""
        return (self.target(s, g) - self.M.style_base(s, g)) * self.D_g(g) / self.D.groups[g]['available_shares']

    def unit_old(self, g):
        return self.D.groups[g]['unit']

    @staticmethod
    def monster_health(stage_target):
        return max(1.0, (1 + stage_target * TB_RATIO) * SPEEDUP)

    # ---------------------------------------------------------------- 效果分类
    def own_style(self, e, build):
        """效果属于配装本体系（且体系有主打手法）时，返回配装的主打手法；没有配装时取该体系第一套配装的。"""
        sys_ = self.system_of(e)
        if SYSTEM_STYLE.get(sys_) is None:
            return None
        if build is not None:
            return build_style(build) if build.system == sys_ else None
        import rotations
        return rotations.system_default(sys_)

    def classify(self, e, build):
        """返回 (类别, 定值手法, 连段族)。类别：s 专属入口；r 轮换里的专属入口（轮换中与轮换外两个数值）；
        a 无条件；b 本手法连段中增强；c B 连段中增强。
        本体系的效果都按配装的主打手法（轮换）定值；别的体系与通用部件的专属入口效果按入口所属的单一手法。"""
        st = self.own_style(e, build)
        if st is not None:
            if self.specific(e):
                # 单一手法：入口本身就限定了连段；轮换：轮换中按轮换定值，轮换外按入口所属的单一手法。
                # 主连段不是 B 的轮换里，B 系入口的效果按 B 系连打定值（B 段基线最高，不另给）
                if '@' not in STYLE[st][4]:
                    return 's', st, None
                pure = ENTRY_STYLE[self.entries_of(e)[0]]
                if pure == 'B' and 'B' not in (parse_fam(STYLE[st][4])[2] or []):
                    # 要靠轮换里别段的效果才能触发的（例如小凝风刃跟在凝风刃之后），只打 B 系出不来，按轮换定值
                    if self.needs_other_segment(e):
                        return 's', st, None
                    return 's', 'B', None
                return 'r', st, STYLE[st][4]
            if st == 'B':
                return 'c', 'B', 'B'
            return 'b', st, STYLE[st][4]
        es = self.entries_of(e)
        if es and all(x in ENTRY_STYLE for x in es) and len({ENTRY_STYLE[x] for x in es}) == 1:
            return 's', ENTRY_STYLE[es[0]], None
        return 'a', 'B', None

    def value_type(self, e):
        k = e['kind']
        if k in PROC_KINDS:
            return 'proc'
        if k in PCT_KINDS:
            return 'pct'
        if k in CONST_KINDS:
            return 'const'
        if k == 'attribute':
            a = e['params'].get('attribute', '').split(':')[-1]
            if a in PER_HIT_ATTRS:
                return 'hit'
            if a in PCT_ATTRS:
                return 'pct'
        return None

    # ---------------------------------------------------------------- 频率
    def entry_rate(self, e, s, g, old=False):
        """各入口频率之和（另挂入口的效果在哪个入口都能触发）。"""
        es = self.entries_of(e)
        if old:
            return sum(OLD_RATE[x] for x in es)
        return sum(self.M.style_rate(s, g, x) for x in es)

    def chain_rate(self, e, s, g, f):
        """被标记或资源限制的效果：消耗的取兑现与来源频率中较低者；只看标记的按标记覆盖率折算。"""
        h = self.host(e)
        p = h['params']
        mids = [c.get('id') for c in h['conditions'] if c['type'] == 'target_mark']
        consume = p.get('consume_mark')
        rid = p.get('consume_resource')
        if rid:
            srcs = [x for x in self.resource_sources(rid) if x.get('entry')]
            if srcs:
                f = min(f, sum(self.M.style_rate(s, g, x['entry']) for x in srcs))
        for mid in set(mids + ([consume] if consume else [])):
            srcs = [(x, am) for x, am in self.mark_sources(mid) if x.get('entry')]
            if not srcs:
                continue
            fs = sum(self.M.style_rate(s, g, x['entry']) for x, _ in srcs)
            if mid == consume:
                f = min(f, fs)
            else:
                dur = max(float(am.get('duration', 5)) for _, am in srcs)
                f *= min(1.0, fs * dur)
        return f

    def _rates(self, e, s, g):
        cd = float(e.get('cooldown') or self.host(e).get('cooldown') or 0)
        cap = (1 / cd) if cd > 0 else float('inf')
        f_old = min(self.entry_rate(e, s, g, old=True), cap)
        f_new = min(self.chain_rate(e, s, g, self.entry_rate(e, s, g)), cap)
        if f_new < max(0.005, 0.1 * f_old):
            self.notes[e['id']] = f'在{STYLE[s][1]}里打不出，保持旧频率'
            f_new = f_old
        return f_old, f_new

    def rate_of(self, e, s, g):
        """效果在手法 s 代表连招里的触发频率（次／秒）；没有入口的按每秒 1 次。"""
        if not self.entries_of(e):
            cd = float(e.get('cooldown') or self.host(e).get('cooldown') or 0)
            return min(1.0, (1 / cd) if cd > 0 else 1.0)
        return self._rates(e, s, g)[1]

    # ---------------------------------------------------------------- 数值比
    def lam(self, e, g, s):
        """效果按手法 s 定值时，新数值 ÷ 旧数值。"""
        vt = self.value_type(e)
        if vt is None or not (self.host(e).get('share') or e.get('share')):
            return 1.0
        ru = self.unit_new(s, g) / self.unit_old(g)
        has_entry = bool(self.entries_of(e))
        if vt == 'proc':
            if not has_entry:
                return ru
            f_old, f_new = self._rates(e, s, g)
            return ru * f_old / f_new
        if vt == 'hit':
            return ru * OLD_RATE['E01'] / max(0.5, self.M.style_rate(s, g, 'E01'))
        if vt == 'const':
            return ru
        # 百分比：按手法基线折算；入口触发的窗口按覆盖率折算。暴击率与暴击伤害相乘，各取平方根
        r = ru * 1.0 / self.M.style_base(s, g)
        if e['kind'] == 'attribute' and e['params'].get('attribute', '').split(':')[-1] in ('crit_chance', 'crit_damage'):
            return r ** 0.5
        dur = e['params'].get('duration')
        if has_entry and dur and e['kind'] in ('buff_window', 'vulnerable'):
            dur = float(dur)
            f_old, f_new = self._rates(e, s, g)
            r *= min(1.0, f_old * dur) / min(1.0, f_new * dur)
        return r

    def phi_of(self, fam, s, g, e):
        """手法 s 的代表连招里，效果处在连段族 fam 中的比例。"""
        ph = self.M.phi.get((s, g))
        if not ph:
            return 1.0
        entry = self.entry_of(e)
        vt = self.value_type(e)
        key = 'sa' if entry in ('E13', 'E14') else 'volley' if entry == 'E15' else 'hit' if vt == 'hit' or entry == 'E01' else 'dmg'
        return max(0.05, ph.get(key, 1.0))

    def scale(self, e, g, build):
        """(连段内数值比, 连段外 ÷ 连段内, 连段族, 窗口所属族, 窗口族外比例, 定值手法)，连段内数值比含校准系数。
        只调伤害类数值（value_type 不为空）；标记层数、资源、时长、防御、治疗等保持原值，也不分连段内外。"""
        if self.value_type(e) is None or e.get('defensive'):
            return 1.0, 1.0, None, None, 1.0, None
        r = self.scale_raw(e, g, build)
        key = self.cal_key(e, build, g)
        c = self.cal.get(key, 1.0)
        co = self.cal_out.get(key, 1.0)
        lin = r[0] * c
        if r[2] is not None or r[3] is not None:
            # 校准只调连段内（轮换中）的数值，连段外保持按 B 系或入口所属手法定的值（换打法约束可再下调，co ≤ 1）
            r = (r[0], min(1.0, r[1] * co / c), r[2], r[3], min(1.0, r[4] * co / c), r[5])
        # 护甲穿透最多抵消重甲怪的全部护甲，再高没有用
        if e['kind'] == 'attribute' and e['params'].get('attribute', '').endswith('armor_pierce'):
            v = (e['values'] or {}).get(str(g))
            G = self.D.groups[g]
            cap = 1.75 * G['armor_ratio'] * G['reference_attack']
            if v and float(v) * lin > cap:
                lin = cap / float(v)
        return (lin,) + tuple(r[1:])

    def cal_key(self, e, build, g):
        """校准系数按效果（宿主）、定值手法与阶段组分开记。"""
        return f"{self.host(e)['id']}|{self.design_loop(e, build)[1]}|{g}"

    def design_loop(self, e, build):
        """效果按哪套代表连招校准：专属入口与本手法连段中增强类按其手法，无条件类与 B 连段中增强类按 B 系连打。"""
        cls, s, _ = self.classify(e, build)
        return cls, s, STYLE_COMBO[s] if cls in ('s', 'b', 'r') else STYLE_COMBO['B']

    def expected(self, e, g, build, shares):
        """按新口径，这条效果（连同并入项，共 shares 份）在其校准连招里应提供的每秒伤害（B／秒）。"""
        cls, s, _ = self.design_loop(e, build)
        if cls in ('s', 'b', 'r'):
            return shares * self.unit_new(s, g)
        return shares * self.unit_new('B', g) * ((1 + KAPPA_C) if cls == 'c' else 1.0)

    def scale_raw(self, e, g, build):
        """增益窗口与溢出窗口：专属入口的只加成本手法的伤害；两类增强效果在族外按族外数值；无条件类不限。"""
        cls, s, fam = self.classify(e, build)
        if cls == 's':
            wfam = STYLE[s][4]
            if '@' in wfam and self.specific(e):
                # 轮换定值、但只在某一段触发的（小凝风刃在 B 系中段）：窗口与溢出跟着触发的那一段
                wfam = STYLE[ENTRY_STYLE[self.entries_of(e)[0]]][4]
            return self.lam(e, g, s), 1.0, None, wfam, 0.0, s
        if cls == 'r':
            lx = self.lam(e, g, s)
            lout = min(self.lam(e, g, ENTRY_STYLE[self.entries_of(e)[0]]), lx)
            phi = self.phi_eff.get(self.cal_key(e, build, g)) or self.phi_of(fam, s, g, e)
            lin = max(lout, (lx - (1 - phi) * lout) / phi)
            return lin, lout / lin, fam, fam, lout / lin, s
        lb = self.lam(e, g, 'B')
        if cls == 'a':
            return lb, 1.0, None, None, 1.0, 'B'
        if cls == 'c':
            lin, lout = lb * (1 + KAPPA_C), lb * OUT_C
            return lin, lout / lin, fam, fam, lout / lin, 'B'
        lx = self.lam(e, g, s)
        lout = min(lb * OUT_B, lx)
        phi = self.phi_eff.get(self.cal_key(e, build, g)) or self.phi_of(fam, s, g, e)
        lin = max(lout, (lx - (1 - phi) * lout) / phi)
        return lin, lout / lin, fam, fam, lout / lin, s


def load_cal(path=None, key='cal'):
    p = path or os.path.join(OUT, 'plan_cal.json')
    if not os.path.exists(p):
        return {}
    return json.load(open(p, encoding='utf-8')).get(key, {})

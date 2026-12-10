"""平衡调整方案的实测、校准与验证。用法：python plan_run.py choose（选各配装的主打手法，写 out/plan_choice.json）；
python plan_run.py（全流程）；python plan_run.py alt（只重跑换打法上限校准与验证）

0. 选手法：每套配装在候选手法（本体系各段组成的轮换与 16 套标准连招）里按现有数值模拟 3.x、4.x，
   选本体系效果打出伤害最多的一套（作者 2026-12-09）。

1. 实测：各单一手法与各体系的轮换，用主包配装（不带 DLC）量基线、入口频率、连段内比例与各族出招时间，
   写到 out/plan_measure.json。
2. 校准：逐条效果（6 轮）、按「体系 × 手法 × 阶段组」（4 轮）、换打法上限（3 轮），写到 out/plan_cal.json。
3. 验证：成套配装 × 阶段组 × 全部连招（原 16 套、全部轮换与本配装轮换的简化打法，均衡怪），主打手法与
   B 系连打另对重甲怪、首领、3 只怪群各跑一遍，写到 out/plan_results.json。
怪物生命统一按主包 B 系连打打这只怪约 hp_seconds 秒定，再乘方案的生命倍率。
"""
import json
import math
import multiprocessing as mp
import os

import data as _data
_data.get().use_base()   # 方案按调整前的数值计算（导出数据已含调整时换回调整前的数值）
from scipy.optimize import minimize

import loadout
import plan as P
import rotations
import run
from builds import BUILDS as FULL
from combos import COMBOS, ENVS
from data import get, STAGES
from engine import Sim
from enemies import ENEMIES
from loadout import Loadout

INFO = P.EffectInfo()

SEEDS = (1, 2)
EXTRA_ENEMIES = ('heavy', 'boss', 'pack3')
CAL_ROUNDS = 6
CAL_STEP = (0.5, 2.0)      # 前两轮每轮的调整范围，之后 ×0.8–×1.25
CAL_RANGE = (0.25, 4.0)    # 校准系数的总范围
CAL_MIN_REAL = 0.05        # 实现率低于此值的效果视为在该手法里打不出，不校准
SYS_ROUNDS = 6
SYS_STEP = (0.7, 1.4)
SYS_DAMP = 0.6             # 每轮按 (应得 ÷ 实得) 的这个次方调整（输出随数值陡增的体系防止来回振荡）
ALT_ROUNDS = 6             # 求解轮数；之后再跑一轮只量不调，每个体系 × 阶段组取实测最好的一轮
ALT_RANGE = (0.5, 2.0)     # 换打法约束对每项连段内数值的累计调整范围（下调时最多可退回到未校准的公式值）
ALT_STEP = (0.7, 1.4)      # 每轮的调整范围（线性近似只在小范围内可信）
ALT_DAMP = 0.7             # 每轮只走解出步长的这个比例（暴击率乘暴击伤害等非线性处防止来回振荡）
OUT_MIN = 0.5              # 连段外数值最多降到原来的一半
ALT_W_MAIN, ALT_W_ALT = 4e4, 1e4

STYLE_KEYS = list(P.PURE) + [k for k in rotations.all_styles() if k not in P.PURE]
ALL_COMBOS = list(COMBOS)
# 各配装主打轮换的简化打法（少一种连段或不闪避），以及选手法时的全部候选，只对本配装跑
SIMPLER = {b.name: rotations.simpler(b) for b in FULL}
CANDIDATES = {b.name: [P.STYLE_COMBO[rotations.register_candidate(k, x, b)] for k, x in rotations.candidates(b)]
              for b in FULL}


def build_combos(b):
    extra = [c for c in SIMPLER[b.name] + CANDIDATES[b.name] if c not in ALL_COMBOS]
    return ALL_COMBOS + list(dict.fromkeys(extra))


def plan_stage(g):
    st = run.group_stage(g)
    D = get()
    ks = [k for k in STAGES if k.startswith(f'{g}_')]
    st['monster_health'] = sum(P.Plan.monster_health(D.stages[k]['target']) for k in ks) / len(ks)
    return st


def ref_hp(st, enemy, seed):
    en = ENEMIES[enemy][1]
    if en['hp_seconds'] is None:
        return None
    ref = run.sim(None, st, 'b_loop', enemy, 'std', seed)
    return ref.dmg / run.SECONDS / en['count'] * en['hp_seconds']


# ------------------------------------------------------------------ 1. 实测
def measure_one(args):
    s, g, seed = args
    st = plan_stage(g)
    hp1 = ref_hp(st, 'bal', seed)
    combo = P.STYLE_COMBO[s]
    sim = Sim(None, st, COMBOS[combo][1], ENEMIES['bal'][1], ENVS['std'][1], seed=seed, seconds=run.SECONDS,
              hp=hp1 * st['monster_health'])
    fam = P.STYLE[s][4]
    sim.watch(fam)
    sim.run()
    D = get().groups[g]['baseline_output']
    return s, g, dict(base=sim.dmg / run.SECONDS / D,
                      rate={k: v / run.SECONDS for k, v in sim.entry_count.items()},
                      phi={k: (sim.phi[fam][k] / sim.phi_tot[k] if sim.phi_tot[k] else 1.0) for k in sim.phi_tot},
                      ticks=dict(sim.fam_ticks), cycle_s=run.SECONDS / max(1e-9, sim.cycles))


def measure():
    tasks = [(s, g, sd) for s in STYLE_KEYS for g in (1, 2, 3, 4) for sd in SEEDS]
    with mp.Pool() as pool:
        out = pool.map(measure_one, tasks)
    acc = {}
    for s, g, d in out:
        acc.setdefault(f'{s}|{g}', []).append(d)
    res = {}
    for k, ds in acc.items():
        n = len(ds)
        res[k] = dict(base=sum(d['base'] for d in ds) / n,
                      rate={e: sum(d['rate'].get(e, 0) for d in ds) / n for e in {x for d in ds for x in d['rate']}},
                      phi={x: sum(d['phi'][x] for d in ds) / n for x in ds[0]['phi']},
                      ticks={f: sum(d['ticks'].get(f, 0) for d in ds) / n for f in {x for d in ds for x in d['ticks']}},
                      cycle_s=sum(d['cycle_s'] for d in ds) / n)
    json.dump(res, open(os.path.join(P.OUT, 'plan_measure.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


# ------------------------------------------------------------------ 0. 选主打手法
CHOOSE_GROUPS = (3, 4)


def choose_init(base):
    loadout.PLAN = None
    BASE.update(base)


def choose_one(args):
    """按现有数值（不开方案）：一套配装在一种候选手法里，本体系效果与全部的每秒伤害（÷ D）。"""
    bi, g, combo, seed = args
    b = FULL[bi]
    st = run.group_stage(g)
    base = BASE[(g, combo, 'bal', seed)]
    lo = Loadout(b, g)
    s = run.sim(lo, st, combo, 'bal', 'std', seed, hp=base['hp'] * st['monster_health'])
    own = 0.0
    for i in lo.active:
        if not i.defensive and P.EffectInfo.system_of(INFO, i.e) == b.system:
            own += s.ledger.get(i.id, 0.0) + s.ledger.get('overflow:' + i.id, 0.0)
    D = get().groups[g]['baseline_output']
    return (bi, g, combo), own / run.SECONDS / D, s.dmg / run.SECONDS / D


def choose_base_one(key):
    g, combo, enemy, seed = key
    st = run.group_stage(g)
    return key, dict(hp=ref_hp(st, enemy, seed))


def choose():
    cands = {}
    for bi, b in enumerate(FULL):
        cs = []
        for kind, x in rotations.candidates(b):
            k = rotations.register_candidate(kind, x, b)
            cs.append((k, kind, x))
        cands[bi] = cs
    tasks = [(bi, g, P.STYLE_COMBO[k], sd) for bi, cs in cands.items() for k, _, _ in cs for g in CHOOSE_GROUPS
             for sd in SEEDS if Loadout(FULL[bi], g).offense_shares() >= 20]
    keys = sorted({(g, c, 'bal', sd) for _, g, c, sd in tasks})
    with mp.Pool() as pool:
        base = dict(pool.map(choose_base_one, keys))
    with mp.Pool(initializer=choose_init, initargs=(base,)) as pool:
        res = pool.map(choose_one, tasks, chunksize=16)
    acc = {}
    for (bi, g, combo), own, tot in res:
        a = acc.setdefault((bi, combo), [0.0, 0.0, 0])
        a[0] += own
        a[1] += tot
        a[2] += 1
    choice, scores = {}, {}
    for bi, cs in cands.items():
        b = FULL[bi]
        shares = rotations.composition(b)[0]
        rows = []
        for k, kind, x in cs:
            a = acc.get((bi, P.STYLE_COMBO[k]))
            if not a:
                continue
            first = x[0][0] if kind == 'rot' else None
            rows.append((a[0] / a[2], a[1] / a[2], shares.get(first, -1.0), k, kind, x))
        rows.sort(key=lambda r: (-round(r[0], 9), -r[2], r[3]))
        best = rows[0]
        k, kind, x = best[3], best[4], best[5]
        choice[b.name] = (dict(kind='std', combo=x) if kind == 'std' else
                          dict(kind='rot', segs=list(x[0]), dodge=x[1], ents=list(x[2])))
        choice[b.name]['key'] = k
        scores[b.name] = [[r[3], P.STYLE_COMBO[r[3]], r[0], r[1]] for r in rows]
    json.dump(dict(choice=choice, scores=scores, groups=list(CHOOSE_GROUPS)),
              open(rotations.CHOICE_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for b in FULL:
        print(b.name, choice[b.name]['key'], round(scores[b.name][0][2], 3))


# ------------------------------------------------------------------ 公用
PLAN = None
BASE = {}


def init(base, cal=None, cal_out=None, phi_eff=None):
    global PLAN
    PLAN = P.Plan(cal=P.load_cal() if cal is None else cal,
                  cal_out=P.load_cal(key='cal_out') if cal_out is None else cal_out,
                  phi_eff=P.load_cal(key='phi_eff') if phi_eff is None else phi_eff)
    loadout.PLAN = PLAN
    BASE.update(base)


def base_one(key):
    """主包基线（怪物生命按主包 B 系连打定）。"""
    g, combo, enemy, seed = key
    st = plan_stage(g)
    if ENEMIES[enemy][1]['hp_seconds'] is None:
        return key, run.baseline(st, combo, enemy, 'std', seed)
    hp1 = ref_hp(st, enemy, seed)
    scaled = run.sim(None, st, combo, enemy, 'std', seed, hp=hp1 * st['monster_health'])
    return key, dict(dps=scaled.dmg / run.SECONDS, hp=hp1, sa=scaled.sa_count, dmg=scaled.dmg)


def bases(keys):
    with mp.Pool() as pool:
        return dict(pool.map(base_one, sorted(set(keys))))


def filler(lo, g, combo, style, enemy='bal', seed=1):
    """空位按方案的 1 份补足：主打手法的代表连招按该手法的 1 份，其他连招按无条件类（B 系 1 份按基线折算）。"""
    G = get().groups[g]
    off = max(0.0, G['available_shares'] - lo.offense_shares())
    if combo == P.STYLE_COMBO[style]:
        return off * PLAN.unit_new(style, g), off
    b = BASE.get((g, combo, enemy, seed)) or BASE.get((g, combo, 'bal', seed))
    rb = BASE.get((g, 'b_loop', enemy, seed)) or BASE.get((g, 'b_loop', 'bal', seed))
    rel = (b['dps'] / rb['dps']) if b and rb else 1.0
    return off * PLAN.unit_new('B', g) * rel, off


def sim_build(bi, g, combo, enemy, seed):
    b = FULL[bi]
    st = plan_stage(g)
    lo = Loadout(b, g)
    base = BASE[(g, combo, enemy, seed)]
    hp = None if base['hp'] is None else base['hp'] * st['monster_health']
    return b, lo, base, run.sim(lo, st, combo, enemy, 'std', seed, hp=hp)


# ------------------------------------------------------------------ 2. 校准
def cal_one(args):
    """一套配装在一套连招里，各效果（宿主）的实得与应得。"""
    bi, g, combo, seed = args
    b, lo, base, s = sim_build(bi, g, combo, 'bal', seed)
    out = []
    for i in lo.active:
        if i.defensive:
            continue
        hs = lo.host_shares(i)
        if hs <= 0:
            continue
        cls, sty, loop = PLAN.design_loop(i.e, b)
        if loop != combo:
            continue
        got = (s.ledger.get(i.id, 0.0) + s.ledger.get('overflow:' + i.id, 0.0)) / run.SECONDS
        out.append((PLAN.cal_key(i.e, b, g), got, PLAN.expected(i.e, g, b, hs)))
    return out


def sys_one(args):
    """一套配装在主打手法里：可调的体系效果实得、应得的部分。"""
    bi, g, seed = args
    b = FULL[bi]
    style = P.build_style(b)
    combo = P.STYLE_COMBO[style]
    b, lo, base, s = sim_build(bi, g, combo, 'bal', seed)
    fill, _ = filler(lo, g, combo, style)
    unit = PLAN.unit_new(style, g)
    tunable, fixed, dead = 0.0, 0.0, 0.0
    keys = set()
    for i in lo.active:
        if i.defensive:
            continue
        hs = lo.host_shares(i)
        got = (s.ledger.get(i.id, 0.0) + s.ledger.get('overflow:' + i.id, 0.0)) / run.SECONDS
        cls, sty, loop = PLAN.design_loop(i.e, b)
        if hs > 0 and got < 0.05 * hs * unit:
            dead += hs * unit
        elif loop == combo and PLAN.system_of(i.e) == b.system:
            tunable += got
            keys.add(PLAN.cal_key(i.e, b, g))
        else:
            fixed += got
    rest = s.dmg / run.SECONDS - tunable - fixed
    target = PLAN.target(style, g) * get().groups[g]['baseline_output']
    return (b.system, style, g), tunable, target - fill - dead - fixed - rest, sorted(keys)


def phi_one(args):
    """连段内占比：一套配装在主打手法里，两类增强效果与轮换中的专属入口按数值归一后在连段内、连段外各打了多少。"""
    bi, g, combo, seed = args
    b, lo, base, s = sim_build(bi, g, combo, 'bal', seed)
    out = []
    for i in lo.active:
        if i.defensive or i.fam is None or PLAN.design_loop(i.e, b)[2] != combo:
            continue
        sc = PLAN.scale(i.e, min(4, max(1, i.tier or g)), b)
        lin, lout = sc[0], sc[0] * sc[1]
        tot = s.ledger.get(i.id, 0.0) + s.ledger.get('overflow:' + i.id, 0.0)
        o = s.ledger_out.get(i.id, 0.0)
        out.append((PLAN.cal_key(i.e, b, g), (tot - o) / lin if lin > 0 else 0.0, o / lout if lout > 0 else 0.0))
    return out


def measure_phi(base, tasks):
    """修正模型偏差（2026-12-09）：连段内占比按每个校准项实测，不再用整套手法的伤害占比。"""
    mains = [t for t in tasks if t[2] == P.STYLE_COMBO[P.build_style(FULL[t[0]])]]
    with mp.Pool(initializer=init, initargs=(base, {}, {}, {})) as pool:
        res = pool.map(phi_one, mains, chunksize=8)
    acc = {}
    for out in res:
        for k, i_, o_ in out:
            a = acc.setdefault(k, [0.0, 0.0])
            a[0] += i_
            a[1] += o_
    return {k: max(0.05, a[0] / (a[0] + a[1])) for k, a in acc.items() if a[0] + a[1] > 0}


def calibrate():
    cal, cal_out = {}, {}
    init({}, cal, cal_out, {})
    tasks, keys = [], set()
    for bi, b in enumerate(FULL):
        for g in (1, 2, 3, 4):
            lo = Loadout(b, g)
            if lo.offense_shares() < 20:
                continue
            loops = {PLAN.design_loop(i.e, b)[2] for i in lo.active if not i.defensive and lo.host_shares(i) > 0}
            loops.add(P.STYLE_COMBO[P.build_style(b)])
            for c in loops:
                for sd in SEEDS:
                    tasks.append((bi, g, c, sd))
                    keys.add((g, c, 'bal', sd))
            for sd in SEEDS:
                keys.add((g, 'b_loop', 'bal', sd))
    base = bases(keys)
    phi = measure_phi(base, tasks)
    print('phi measured', len(phi))
    hist = []
    for rnd in range(CAL_ROUNDS):
        with mp.Pool(initializer=init, initargs=(base, dict(cal), {}, phi)) as pool:
            res = pool.map(cal_one, tasks, chunksize=8)
        acc = {}
        for out in res:
            for eid, got, exp in out:
                a = acc.setdefault(eid, [0.0, 0.0])
                a[0] += got
                a[1] += exp
        real = {eid: (a[0] / a[1] if a[1] > 0 else 0.0) for eid, a in acc.items()}
        hist.append(real)
        lo_s, hi_s = CAL_STEP if rnd < 2 else (0.8, 1.25)
        for eid, r in real.items():
            if r < CAL_MIN_REAL:
                continue
            step = min(hi_s, max(lo_s, 1 / r))
            cal[eid] = min(CAL_RANGE[1], max(CAL_RANGE[0], cal.get(eid, 1.0) * step))
        print('round', rnd, 'median |1-r|', sorted(abs(1 - r) for r in real.values())[len(real) // 2])
    effect_cal = dict(cal)
    stasks = [(bi, g, sd) for bi, b in enumerate(FULL) for g in (1, 2, 3, 4) if Loadout(b, g).offense_shares() >= 20
              for sd in SEEDS]
    factors = {}
    for rnd in range(SYS_ROUNDS):
        with mp.Pool(initializer=init, initargs=(base, dict(cal), {}, phi)) as pool:
            res = pool.map(sys_one, stasks, chunksize=4)
        acc = {}
        for key, tun, want, ks in res:
            a = acc.setdefault(key, [0.0, 0.0, set()])
            a[0] += tun
            a[1] += want
            a[2].update(ks)
        for key, (tun, want, ks) in acc.items():
            if tun <= 0:
                continue
            f = min(SYS_STEP[1], max(SYS_STEP[0], (max(want, 1e-9) / tun) ** SYS_DAMP))
            factors[key] = factors.get(key, 1.0) * f
            for k in ks:
                if cal.get(k, 1.0) >= CAL_RANGE[1] - 1e-9:
                    continue          # 逐条校准已到上限、加了也没用的（例如护甲穿透打满），不再放大
                cal[k] = cal.get(k, 1.0) * f
        print('system round', rnd)
    sys_cal = dict(cal)
    alt_log = alt_calibrate(cal, cal_out, phi)
    json.dump(dict(cal=cal, cal_out=cal_out, phi_eff=phi, effect_cal=effect_cal, sys_cal=sys_cal,
                   system=[[list(k), v] for k, v in factors.items()], alt=alt_log,
                   real_first=hist[0], real_last=hist[-1], rounds=CAL_ROUNDS, sys_rounds=SYS_ROUNDS,
                   alt_rounds=ALT_ROUNDS),
              open(os.path.join(P.OUT, 'plan_cal.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return base


# ------------------------------------------------------------------ 2b. 换打法上限
def alt_one(args):
    """一套配装在一套连招里：总输出（÷ D，含空位）与本体系各校准项按连段内、连段外结算的部分。"""
    bi, g, combo, seed = args
    b, lo, base, s = sim_build(bi, g, combo, 'bal', seed)
    style = P.build_style(b)
    fill, _ = filler(lo, g, combo, style)
    D = get().groups[g]['baseline_output']
    cin, cout = {}, {}
    for i in lo.active:
        if i.defensive or PLAN.system_of(i.e) != b.system:
            continue
        k = PLAN.cal_key(i.e, b, g)
        tot = s.ledger.get(i.id, 0.0) + s.ledger.get('overflow:' + i.id, 0.0)
        o = s.ledger_out.get(i.id, 0.0)
        cin[k] = cin.get(k, 0.0) + (tot - o) / run.SECONDS / D
        cout[k] = cout.get(k, 0.0) + o / run.SECONDS / D
    return (bi, g, combo), (s.dmg / run.SECONDS + fill) / D, cin, cout


def combo_bases(base):
    """各连招的主包基线（÷ D，种子平均）：{(阶段组, 连招): 值}。"""
    acc = {}
    for (g, c, e, sd), v in base.items():
        if e == 'bal':
            acc.setdefault((g, c), []).append(v['dps'] / get().groups[g]['baseline_output'])
    return {k: sum(v) / len(v) for k, v in acc.items()}


def alt_calibrate(cal, cal_out, phi):
    """换打法上限：每套配装改打其他连招、轮换与简化打法时，不超过 Plan.alt_cap；超出的按体系与阶段组
    重分配本体系效果的连段内数值、下调连段外数值，主打手法保持。"""
    log = []
    acc_in = {}
    start = dict(cal)
    todo = [(bi, g) for bi, b in enumerate(FULL) for g in (1, 2, 3, 4) if Loadout(b, g).offense_shares() >= 20]
    keys = {(g, c, 'bal', sd) for bi, g in todo for c in build_combos(FULL[bi]) for sd in SEEDS}
    base = bases(keys)
    bc = combo_bases(base)
    flagged = None
    ref_main = {}              # 主打手法要保持的水平：第一轮的实测与目标取小
    best = {}                  # (体系, 阶段组) → (实测得分, {校准项: (连段内, 连段外)})
    for rnd in range(ALT_ROUNDS + 1):
        cur = todo if flagged is None else [(bi, g) for bi, g in todo if (FULL[bi].system, g) in flagged]
        tasks = [(bi, g, c, sd) for bi, g in cur for c in build_combos(FULL[bi]) for sd in SEEDS]
        with mp.Pool(initializer=init, initargs=(base, dict(cal), dict(cal_out), phi)) as pool:
            res = pool.map(alt_one, tasks, chunksize=8)
        acc = {}
        for key, tot, cin, cout in res:
            a = acc.setdefault(key, [0.0, {}, {}, 0])
            a[0] += tot
            a[3] += 1
            for k, v in cin.items():
                a[1][k] = a[1].get(k, 0.0) + v
            for k, v in cout.items():
                a[2][k] = a[2].get(k, 0.0) + v
        p = P.Plan(cal=cal, cal_out=cal_out, phi_eff=phi)
        groups, viol = {}, {}
        for (bi, g, combo), (tot, cin, cout, n) in acc.items():
            b = FULL[bi]
            groups.setdefault((b.system, g), []).append((bi, g, combo, tot / n, {k: v / n for k, v in cin.items()},
                                                         {k: v / n for k, v in cout.items()}))
        for (sys_, g), rows in groups.items():
            for bi, _, combo, tot, cin, cout in rows:
                st = P.build_style(FULL[bi])
                if combo == P.STYLE_COMBO[st] and (bi, g) not in ref_main:
                    ref_main[(bi, g)] = min(tot, p.target(st, g))
        scores = {}
        for (sys_, g), rows in groups.items():
            worst, score = 0.0, 0.0
            for bi, _, combo, tot, cin, cout in rows:
                st = P.build_style(FULL[bi])
                if combo != P.STYLE_COMBO[st]:
                    v = tot / p.alt_cap(st, combo, g, bc[(g, combo)]) - 1
                    worst = max(worst, v)
                    score += ALT_W_ALT * max(0.0, v) ** 2
                else:
                    score += ALT_W_MAIN * (tot / ref_main[(bi, g)] - 1) ** 2
            gk = {k for r in rows for k in list(r[4]) + list(r[5])}
            score += sum(math.log(acc_in.get(k, 1.0)) ** 2 + math.log(cal_out.get(k, 1.0)) ** 2 for k in gk)
            viol[(sys_, g)] = worst
            scores[(sys_, g)] = score
            if (sys_, g) not in best or score < best[(sys_, g)][0]:
                best[(sys_, g)] = (score, rnd, {k: (cal.get(k, 1.0), cal_out.get(k, 1.0)) for k in gk})
        bad = {k for k, v in viol.items() if v > 0.0}
        flagged = bad if flagged is None else (flagged | bad)
        entry = dict(round=rnd, violations={f'{k[0]}|{k[1]}': v for k, v in viol.items() if v > 0},
                     scores={f'{k[0]}|{k[1]}': v for k, v in scores.items() if k in flagged})
        print('alt round', rnd, 'violating groups', len(bad), 'max', max(viol.values()) if viol else 0)
        if rnd == ALT_ROUNDS:
            log.append(entry)
            break
        changed = {}
        # 标记过的体系每轮都重解：既压换打法，也把主打手法拉回第一轮的水平（线性近似有偏差）
        for key in sorted(flagged & set(groups)):
            m_in, m_out, info = alt_fit(groups[key], key[1], p, cal, cal_out, acc_in, bc, ref_main, start)
            for k, m in m_in.items():
                cal[k] = cal.get(k, 1.0) * m
                acc_in[k] = acc_in.get(k, 1.0) * m
            for k, m in m_out.items():
                cal_out[k] = cal_out.get(k, 1.0) * m
            changed[f'{key[0]}|{key[1]}'] = info
        entry['changed'] = changed
        log.append(entry)
    # 每个体系 × 阶段组取实测得分最好的一轮
    chosen = {}
    for key, (score, rnd, snap) in best.items():
        chosen[f'{key[0]}|{key[1]}'] = rnd
        for k, (ci, co) in snap.items():
            cal[k] = ci
            if co != 1.0:
                cal_out[k] = co
            else:
                cal_out.pop(k, None)
    log.append(dict(chosen=chosen))
    return log


def alt_fit(rows, g, p, cal, cal_out, acc_in, bc, ref_main, start):
    """线性近似下求乘数：min Σ(ln 累计乘数)² + W主·Σ(主打/目标 − 1)² + W换·Σ max(0, 换打法/上限 − 1)²。"""
    keys = sorted({k for r in rows for k, v in r[4].items() if v > 1e-6})
    okeys = sorted({k for r in rows for k, v in r[5].items() if v > 1e-6})
    n, m = len(keys), len(okeys)
    if n + m == 0:
        return {}, {}, {}
    bounds = []
    s0, s1 = math.log(ALT_STEP[0]), math.log(ALT_STEP[1])
    for k in keys:
        floor = min(ALT_RANGE[0], 1.0 / start.get(k, 1.0))
        lo_ = max(s0, math.log(floor / acc_in.get(k, 1.0)), math.log(CAL_RANGE[0] / cal.get(k, 1.0)))
        hi_ = min(s1, math.log(ALT_RANGE[1] / acc_in.get(k, 1.0)), math.log(CAL_RANGE[1] / cal.get(k, 1.0)))
        bounds.append((min(0.0, lo_), max(0.0, hi_)))
    for k in okeys:
        bounds.append((min(0.0, max(s0, math.log(OUT_MIN / cal_out.get(k, 1.0)))), 0.0))
    mains, alts = [], []
    for bi, _, combo, tot, cin, cout in rows:
        st = P.build_style(FULL[bi])
        vi = [cin.get(k, 0.0) for k in keys]
        vo = [cout.get(k, 0.0) for k in okeys]
        if combo == P.STYLE_COMBO[st]:
            mains.append((tot, vi, vo, ref_main[(bi, g)]))
        else:
            alts.append((tot, vi, vo, p.alt_cap(st, combo, g, bc[(g, combo)])))

    def model(z, tot, vi, vo):
        x = tot
        for j in range(n):
            x += (math.exp(z[j]) - 1) * vi[j]
        for j in range(m):
            x += (math.exp(z[n + j]) - 1) * vo[j]
        return x

    # 调整量按相对第 3 步开始时的累计值计（小违例不引起大调整）
    off = [math.log(acc_in.get(k, 1.0)) for k in keys] + [math.log(cal_out.get(k, 1.0)) for k in okeys]

    def f(z):
        v = sum((t + o) ** 2 for t, o in zip(z, off))
        for tot, vi, vo, t in mains:
            v += ALT_W_MAIN * (model(z, tot, vi, vo) / t - 1) ** 2
        for tot, vi, vo, cap in alts:
            v += ALT_W_ALT * max(0.0, model(z, tot, vi, vo) / cap - 1) ** 2
        return v

    r = minimize(f, [0.0] * (n + m), method='L-BFGS-B', bounds=bounds)
    z = [x * ALT_DAMP for x in r.x]
    m_in = {k: math.exp(z[j]) for j, k in enumerate(keys) if abs(z[j]) > 1e-4}
    m_out = {k: math.exp(z[n + j]) for j, k in enumerate(okeys) if abs(z[n + j]) > 1e-4}
    before = max((tot / cap - 1 for tot, _, _, cap in alts), default=0.0)
    after = max((model(z, tot, vi, vo) / cap - 1 for tot, vi, vo, cap in alts), default=0.0)
    mdev = max((abs(model(z, tot, vi, vo) / t - 1) for tot, vi, vo, t in mains), default=0.0)
    return m_in, m_out, dict(m_in=m_in, m_out=m_out, before=before, after=after, main_dev=mdev)


# ------------------------------------------------------------------ 3. 验证
def one(args):
    bi, g, combo, enemy, seed = args
    b, lo, base, s = sim_build(bi, g, combo, enemy, seed)
    style = P.build_style(b)
    fill, off = filler(lo, g, combo, style, enemy, seed)
    dps = s.dmg / run.SECONDS
    D = get().groups[g]['baseline_output']
    return dict(build=b.name, system=b.system, style=style, g=g, combo=combo, enemy=enemy, seed=seed,
                base_dps=base['dps'], dlc_dps=dps, fill=fill, fill_shares=off, shares=lo.offense_shares(),
                rel=(dps + fill) / D, uplift=(dps + fill) / base['dps'] - 1,
                ledger={k: v / run.SECONDS for k, v in s.ledger.items() if k != 'base'},
                entries={k: v / run.SECONDS for k, v in s.entry_count.items()})


def rerun_alt():
    """只重跑换打法上限校准（从已存的按体系校准结果开始）。"""
    path = os.path.join(P.OUT, 'plan_cal.json')
    j = json.load(open(path, encoding='utf-8'))
    cal, cal_out, phi = dict(j['sys_cal']), {}, j.get('phi_eff', {})
    rotations.apply_windows(P.Measure())
    init({}, cal, cal_out, phi)
    j['alt'] = alt_calibrate(cal, cal_out, phi)
    j['cal'], j['cal_out'], j['alt_rounds'] = cal, cal_out, ALT_ROUNDS
    json.dump(j, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def main(only_alt=False):
    if only_alt:
        rerun_alt()
    else:
        measure()
        print('measured', len(STYLE_KEYS), 'styles')
        rotations.apply_windows(P.Measure())
        calibrate()
    init({})
    tasks = []
    for bi, b in enumerate(FULL):
        style = P.build_style(b)
        for g in (1, 2, 3, 4):
            if Loadout(b, g).offense_shares() < 20:
                continue
            for c in build_combos(b):
                for sd in SEEDS:
                    tasks.append((bi, g, c, 'bal', sd))
            for c in {P.STYLE_COMBO[style], 'b_loop'}:
                for e in EXTRA_ENEMIES:
                    for sd in SEEDS:
                        tasks.append((bi, g, c, e, sd))
    keys = {(g, c, e, sd) for _, g, c, e, sd in tasks} | {(g, 'b_loop', e, sd) for _, g, c, e, sd in tasks}
    base = bases(keys)
    with mp.Pool(initializer=init, initargs=(base,)) as pool:
        out = pool.map(one, tasks, chunksize=8)
    p = P.Plan(cal=P.load_cal(), cal_out=P.load_cal(key='cal_out'), phi_eff=P.load_cal(key='phi_eff'))
    used = list(dict.fromkeys(c for t in tasks for c in [t[2]]))
    meta = dict(
        styles={s: dict(name=P.STYLE[s][1], combo=P.STYLE[s][2], fam=P.STYLE[s][4],
                        premium={g: p.premium(s, g) for g in (1, 2, 3, 4)},
                        base={g: p.M.style_base(s, g) for g in (1, 2, 3, 4)},
                        target={g: p.target(s, g) for g in (1, 2, 3, 4)},
                        target_full={g: p.target_full(s, g) for g in (1, 2, 3, 4)},
                        uplift={g: p.uplift(s, g) for g in (1, 2, 3, 4)},
                        unit={g: p.unit_new(s, g) for g in (1, 2, 3, 4)}) for s in STYLE_KEYS},
        build_style={b.name: P.build_style(b) for b in FULL}, combos=ALL_COMBOS,
        simpler=SIMPLER, candidates=CANDIDATES, combo_names={c: COMBOS[c][0] for c in used},
        combo_premium={c: P.combo_premium(c) for c in used},
        combo_base={f'{g}|{c}': v for (g, c), v in combo_bases(base).items()},
        combo_families={c: P.combo_families(c) for c in used})
    json.dump(dict(meta=meta, runs=out), open(os.path.join(P.OUT, 'plan_results.json'), 'w', encoding='utf-8'),
              ensure_ascii=False)
    print('runs', len(out))


RECHOOSE_TOL = 0.05


def rechoose():
    """按新数值复核：本配装的候选里，若有一套在 4.x 超出上限 5% 以上，说明它在新数值下比主打手法强，
    改用其中每秒伤害最高的一套（档位按它的连段族），写回 out/plan_choice.json，之后要重跑全流程。"""
    J = json.load(open(os.path.join(P.OUT, 'plan_results.json'), encoding='utf-8'))
    M = J['meta']
    C = json.load(open(rotations.CHOICE_PATH, encoding='utf-8'))
    p = P.Plan(cal=P.load_cal(), cal_out=P.load_cal(key='cal_out'), phi_eff=P.load_cal(key='phi_eff'))
    rel = {}
    for r in J['runs']:
        if r['enemy'] == 'bal' and r['g'] == 4:
            rel.setdefault((r['build'], r['combo']), []).append(r['rel'])
    changed = []
    for b in FULL:
        st = P.build_style(b)
        best = None
        for c in CANDIDATES[b.name]:
            xs = rel.get((b.name, c))
            if not xs or c == P.STYLE_COMBO[st]:
                continue
            x = sum(xs) / len(xs)
            if x > p.alt_cap(st, c, 4, M['combo_base'][f'4|{c}']) * (1 + RECHOOSE_TOL) and (best is None or x > best[1]):
                best = (c, x)
        if best is None:
            continue
        for kind, x in rotations.candidates(b):
            k = rotations.register_candidate(kind, x, b)
            if P.STYLE_COMBO[k] == best[0]:
                C['choice'][b.name] = (dict(kind='std', combo=x) if kind == 'std' else
                                       dict(kind='rot', segs=list(x[0]), dodge=x[1], ents=list(x[2])))
                C['choice'][b.name].update(key=k, rechosen_from=st)
                changed.append((b.name, st, k))
                break
    json.dump(C, open(rotations.CHOICE_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for t in changed:
        print('rechosen', *t)
    print('changed', len(changed))


if __name__ == '__main__':
    import sys
    if sys.argv[1:] == ['choose']:
        choose()
    elif sys.argv[1:] == ['rechoose']:
        rechoose()
    else:
        main(only_alt=sys.argv[1:] == ['alt'])

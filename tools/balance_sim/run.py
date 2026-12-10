"""跑完整矩阵：体系成套配装 × 阶段组 × 连招 × 敌人（另跑逐阶段、环境与多随机种子），结果写到 out/results.json。

用法：python run.py [--quick] [--ap=行动力上限]（不带 --ap 用 combos.AP_MAX，写 results.json；带则写 results_ap<值>.json）
"""
import json
import multiprocessing as mp
import os
import sys

from budget import design_output
from builds import BUILDS as FULL, MIXED

BUILDS = FULL + MIXED
KIND = ['full'] * len(FULL) + ['mixed'] * len(MIXED)
from combos import COMBOS, ENVS
from data import get, STAGES
from enemies import ENEMIES
from engine import Sim
from loadout import Loadout

SECONDS = 120
SEEDS = (1, 2)
MC_SEEDS = tuple(range(1, 11))
BREAK_AT = 40


def group_stage(g):
    """阶段组平均：护甲比、魔抗、目标 T、生命倍率取组内各子阶段的平均。"""
    D = get()
    ks = [k for k in STAGES if k.startswith(f'{g}_')]
    st = {f: sum(D.stages[k][f] for k in ks) / len(ks) for f in ('target', 'monster_health', 'armor_ratio',
                                                                   'magic_resistance', 'baseline_output')}
    st.update(key=f'{g}.x', g=g, group=str(g))
    return st


def sim(lo, st, combo, enemy, env, seed, hp=None, break_at=None):
    return Sim(lo, st, COMBOS[combo][1], ENEMIES[enemy][1], ENVS[env][1], seed=seed, seconds=SECONDS, hp=hp,
               break_at=break_at).run()


def baseline(st, combo, enemy, env, seed):
    """主包基线：先用打不死的怪量出每秒伤害，再定怪物生命（基线约 hp_seconds 秒一只）。"""
    en = ENEMIES[enemy][1]
    inf = sim(None, st, combo, enemy, env, seed)
    dps = inf.dmg / SECONDS
    if en['hp_seconds'] is None:
        return dict(dps=dps, hp=None, kill=None, sa=inf.sa_count, dmg=inf.dmg)
    hp1 = dps / en['count'] * en['hp_seconds']
    unscaled = sim(None, st, combo, enemy, env, seed, hp=hp1)
    scaled = sim(None, st, combo, enemy, env, seed, hp=hp1 * st['monster_health'])
    return dict(dps=scaled.dmg / SECONDS, hp=hp1, kill=SECONDS / max(1, unscaled.kills) * en['count'],
                sa=scaled.sa_count, dmg=scaled.dmg)


def filler(lo, g):
    D = get()
    G = D.groups[g]
    off = max(0.0, G['available_shares'] - lo.offense_shares())
    dfn = max(0.0, 100 - lo.defense_shares())
    return off * G['unit'], dfn * G['defense_unit'], off, dfn


BASE = {}


def base_one(key):
    g, combo, enemy, env, seed, stage_key = key
    st = get().stage(stage_key) if stage_key else group_stage(g)
    b = baseline(st, combo, enemy, env, seed)
    if enemy == 'boss' and env == 'std':
        b['window'] = sim(None, st, combo, enemy, env, seed, break_at=BREAK_AT).dmg_window
    return key, b


def init(base):
    BASE.update(base)


def one(args):
    bi, g, combo, enemy, env, seed, stage_key = args
    D = get()
    b = BUILDS[bi]
    st = D.stage(stage_key) if stage_key else group_stage(g)
    lo = Loadout(b, g)
    base = BASE[(g, combo, enemy, env, seed, stage_key)]
    hp = None if base['hp'] is None else base['hp'] * st['monster_health']
    s = sim(lo, st, combo, enemy, env, seed, hp=hp)
    fill_out, fill_def, off_fill, def_fill = filler(lo, g)
    dps = s.dmg / SECONDS
    secs = SECONDS
    mixed = KIND[bi] == 'mixed'
    if mixed:
        fill_out, fill_def, off_fill, def_fill = 0.0, 0.0, 0.0, 0.0
    res = dict(build=b.name, system=b.system, kind=KIND[bi], g=g, stage=st['key'], combo=combo, enemy=enemy, env=env, seed=seed,
               target=st['target'], base_dps=base['dps'], dlc_dps=dps, fill=fill_out, fill_shares=off_fill,
               shares=lo.offense_shares(), uplift_sys=dps / base['dps'] - 1,
               uplift=(dps + fill_out) / base['dps'] - 1,
               kill=None if base['kill'] is None else secs / max(1, s.kills) * ENEMIES[enemy][1]['count'],
               base_kill=base['kill'], per_sa=(s.dmg / max(1, s.sa_count)) / (base['dmg'] / max(1, base['sa'])),
               ehp_sys=(s.raw_in / max(1e-9, s.net_in - s.healed) if s.net_in - s.healed > 1e-9 else 10.0)
               * (1 + s.max_health) - 1 if s.raw_in else 0.0,
               def_fill=fill_def, def_shares=lo.defense_shares(),
               ledger={k: v / secs for k, v in s.ledger.items() if k != 'base'},
               entries={k: v / secs for k, v in s.entry_count.items()})
    if enemy == 'boss' and env == 'std':
        sb = sim(lo, st, combo, enemy, env, seed, break_at=BREAK_AT)
        res['break'] = (sb.dmg_window + fill_out * 6) / max(1e-9, base['window']) - 1
    return res


def tasks_main(quick=False):
    T = []
    combos = list(COMBOS) if not quick else ['ref', 'b_loop']
    enemies = list(ENEMIES) if not quick else ['bal', 'heavy']
    for bi in range(len(BUILDS)):
        for g in (1, 2, 3, 4):
            if Loadout(BUILDS[bi], g).offense_shares() < 20:
                continue
            if KIND[bi] == 'mixed':
                for c in ('ref', 'casual'):
                    for e in ('bal', 'heavy'):
                        for sd in SEEDS:
                            T.append((bi, g, c, e, 'std', sd, None))
                continue
            for c in combos:
                for e in enemies:
                    for sd in SEEDS:
                        T.append((bi, g, c, e, 'std', sd, None))
    return T


def best_combos(out):
    """主打连招：2.x–4.x 对均衡怪时，这套配装每秒伤害（相对该阶段组的平衡模型基线）平均最高的一套。"""
    acc = {}
    for r in out:
        if r['kind'] == 'full' and r['enemy'] == 'bal' and r['g'] >= 2:
            rel = r['dlc_dps'] / get().groups[r['g']]['baseline_output']
            acc.setdefault(r['build'], {}).setdefault(r['combo'], []).append(rel)
    return {b: max(cs, key=lambda c: sum(cs[c]) / len(cs[c])) for b, cs in acc.items()}


def tasks_extra(best):
    T = []
    for bi in range(len(BUILDS)):
        if KIND[bi] != 'full':
            continue
        ic = best[BUILDS[bi].name]
        for g in (1, 2, 3, 4):
            if Loadout(BUILDS[bi], g).offense_shares() < 20:
                continue
            for env in ENVS:
                if env != 'std':
                    for sd in SEEDS:
                        T.append((bi, g, ic, 'bal', env, sd, None))
            for sd in MC_SEEDS:
                if sd not in SEEDS:
                    T.append((bi, g, ic, 'bal', 'std', sd, None))
        for sk in STAGES:
            if Loadout(BUILDS[bi], int(sk[0])).offense_shares() >= 20:
                for sd in SEEDS:
                    T.append((bi, int(sk[0]), ic, 'bal', 'std', sd, sk))
    return T


def run_all(T, pool):
    global BASE
    keys = sorted({(t[1], t[2], t[3], t[4], t[5], t[6]) for t in T} - set(BASE), key=str)
    BASE.update(dict(pool.map(base_one, keys, chunksize=8)))
    with mp.Pool(max(1, os.cpu_count() or 1), initializer=init, initargs=(BASE,)) as p2:
        return p2.map(one, T, chunksize=16)


def budget_table():
    D = get()
    rows = []
    for b in FULL:
        for g in (1, 2, 3, 4):
            lo = Loadout(b, g)
            unit = D.groups[g]['unit']
            for i in lo.active:
                if i.defensive:
                    continue
                s = lo.host_shares(i)
                o, why = design_output(i, g)
                if s <= 0 and o <= 0:
                    continue
                rows.append(dict(build=b.name, system=b.system, g=g, effect=i.id, name=i.e['name'], kind=i.kind,
                                 entry=i.entry, shares=s, design=o, k=o / (s * unit) if s else None, why=why,
                                 value=i.value, cooldown=i.cooldown))
    return rows


if __name__ == '__main__':
    quick = '--quick' in sys.argv
    ap = next((int(a.split('=')[1]) for a in sys.argv if a.startswith('--ap=')), None)
    if ap:
        import combos
        combos.AP_MAX = ap
    with mp.Pool(max(1, os.cpu_count() or 1)) as pool:
        out = run_all(tasks_main(quick), pool)
        best = best_combos(out)
        out += run_all(tasks_extra(best), pool)
    print(len(out), 'runs')
    os.makedirs(os.path.join(os.path.dirname(os.path.realpath(__file__)), 'out'), exist_ok=True)
    name = 'results.json' if not ap else f'results_ap{ap}.json'
    path = os.path.join(os.path.dirname(os.path.realpath(__file__)), 'out', name)
    json.dump(dict(runs=out, best=best, budget=budget_table(), builds=[dict(name=b.name, system=b.system, note=b.note, kind=k)
                                                             for b, k in zip(BUILDS, KIND)]),
              open(path, 'w', encoding='utf-8'), ensure_ascii=False)
    print('wrote', path)

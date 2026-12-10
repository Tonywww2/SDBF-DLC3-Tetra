"""汇总 out/results.json：报告与数据看板共用。"""
import collections
import json
import os
import statistics

from combos import COMBOS, ENVS
from data import get, STAGES
from enemies import ENEMIES

HERE = os.path.dirname(os.path.realpath(__file__))
GROUP_T = {1: 0.15, 2: 0.35, 3: 0.65, 4: 1.00}
TOL = 0.05


def load(path=None):
    return json.load(open(path or os.path.join(HERE, 'out', 'results.json'), encoding='utf-8'))


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def pct(xs, q):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None
    i = (len(xs) - 1) * q
    lo, hi = int(i), min(len(xs) - 1, int(i) + 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


class Results:
    def __init__(self, J):
        self.J = J
        self.runs = J['runs']
        self.full = [b['name'] for b in J['builds'] if b['kind'] == 'full']
        self.mixed = [b['name'] for b in J['builds'] if b['kind'] == 'mixed']
        self.system = {b['name']: b['system'] for b in J['builds']}
        self.best = J['best']
        self.idx = collections.defaultdict(list)
        for r in self.runs:
            self.idx[(r['build'], r['stage'], r['combo'], r['enemy'], r['env'])].append(r)

    def get(self, build, g, combo, enemy='bal', env='std', stage=None, seeds=(1, 2)):
        rs = self.idx.get((build, stage or f'{g}.x', combo, enemy, env), [])
        return [r for r in rs if seeds is None or r['seed'] in seeds]

    def m(self, field, *a, **k):
        return mean([r.get(field) for r in self.get(*a, **k)])

    def groups_of(self, build):
        return [g for g in (1, 2, 3, 4) if self.get(build, g, self.best[build])]

    def kill_ratio(self, build, g, combo, enemy='bal'):
        rs = self.get(build, g, combo, enemy)
        if not rs:
            return None
        u = mean([r['uplift'] for r in rs])
        return mean([r.get('monster_health_x', None) for r in rs]) if False else None if u is None else \
            self.health(rs[0]) / (1 + u)

    @staticmethod
    def health(r):
        D = get()
        ks = [k for k in STAGES if k.startswith(f"{r['g']}_")] if r['stage'].endswith('.x') else [r['stage']]
        return sum(D.stages[k]['monster_health'] for k in ks) / len(ks)

    def effect_rows(self, g, combo_of=None, enemy='bal'):
        """每个宿主效果在主打连招下的实现：实际输出 ÷（份额 × 1 份）。"""
        D = get()
        unit = D.groups[g]['unit']
        bud = {(b['build'], b['g'], b['effect']): b for b in self.J['budget']}
        rows = []
        combo_of = combo_of or self.best
        for b in self.full:
            rs = self.get(b, g, combo_of[b], enemy)
            if not rs:
                continue
            led = collections.defaultdict(float)
            for r in rs:
                for k, v in r['ledger'].items():
                    led[k.replace('overflow:', '')] += v / len(rs)
            for (bb, gg, eid), x in bud.items():
                if bb != b or gg != g or x['shares'] <= 0:
                    continue
                real = led.get(eid, 0.0)
                rows.append(dict(build=b, system=self.system[b], effect=eid, name=x['name'], kind=x['kind'],
                                 entry=x['entry'], shares=x['shares'], real=real, per_share=real / (x['shares'] * unit),
                                 design=x['design'], k=x['k'], why=x['why'],
                                 ratio=real / x['design'] if x['design'] > 1e-9 else None))
        return rows

    def entry_rates(self, g=3):
        out = {}
        for c in COMBOS:
            rs = self.get(self.full[0], g, c, 'bal')
            out[c] = {k: mean([r['entries'].get(k, 0) for r in rs]) for k in [f'E{n:02d}' for n in range(1, 20)]}
        return out

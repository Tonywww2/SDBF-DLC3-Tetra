"""由 out/plan_measure.json、plan_cal.json、plan_results.json 生成 docs/DLC3-平衡调整方案.md。

用法：python plan_report.py [docs 目录]
"""
import json
import os
import statistics
import sys

import data as _data
_data.get().use_base()   # 方案按调整前的数值计算（导出数据已含调整时换回调整前的数值）
import loadout
import plan as P
import rotations
from builds import BUILDS as FULL
from combos import COMBOS
from data import get, STAGES
from loadout import Loadout

HERE = P.HERE
DOCS = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get('DLC3_DOCS')
        or os.path.normpath(os.path.join(HERE, '..', '..', 'docs')))
D = get()
rotations.all_styles()
for _b in FULL:
    rotations.simpler(_b)
    for _k, _x in rotations.candidates(_b):
        rotations.register_candidate(_k, _x, _b)
rotations.apply_windows(P.Measure())
J = json.load(open(os.path.join(P.OUT, 'plan_results.json'), encoding='utf-8'))
CALJ = json.load(open(os.path.join(P.OUT, 'plan_cal.json'), encoding='utf-8'))
PL = P.Plan(cal=CALJ['cal'], cal_out=CALJ.get('cal_out', {}), phi_eff=CALJ.get('phi_eff', {}))
loadout.PLAN = PL
META = J['meta']
CN = META['combo_names']
G4 = (1, 2, 3, 4)
GN = {1: '1.x', 2: '2.x', 3: '3.x', 4: '4.x'}
SN = {s: P.STYLE[s][1] for s in P.STYLE}
ACT_CN = {'a1': 'A1', 'a2': 'A2', 'a3': 'A3', 'a4': 'A4', 'ex': 'EX', 'c': 'C', 'up': '上挑', 'upj': '跳跃',
          'ar1': '空中 1', 'ar2': '空中 2', 'ar3': '空中 3', 'cleave': '下劈', 'rapid': '迅冲斩', 'rising': '升龙斩'}
ACT_CN.update({f'b{i}': f'B{i}' for i in range(1, 8)})
EN_NAME = {'E01': '每击', 'E02': 'A 起手', 'E03': 'A 收尾', 'E04': 'EX 收尾', 'E05': 'C 系', 'E06': 'B 中段',
           'E07': 'B 收尾', 'E08': '上挑', 'E09': '空中收尾', 'E10': '下劈落地', 'E11': '迅冲斩', 'E12': '升龙斩',
           'E13': 'SA', 'E14': '超 SA', 'E15': '幻影剑', 'E16': '闪避成功', 'E17': '受击', 'E18': '招架破防', 'E19': '击杀'}
CLS_NAME = {'s': '专属入口', 'r': '轮换中的专属入口', 'a': '无条件', 'b': '本手法连段中增强', 'c': 'B 连段中增强'}
FAM_CN = {'A': 'A 系', 'B': 'B 系', 'C': 'C 系', 'AIR': '空中', 'RUSH': '迅冲', 'DODGE': '闪避后 3 秒'}
FAM_SHORT = {'A': 'A', 'B': 'B', 'C': 'C', 'AIR': '空中', 'RUSH': '迅冲', 'DODGE': '闪避'}
CPREM = META['combo_premium']
PURE = P.PURE


class Doc:
    def __init__(self):
        self.lines = []

    def w(self, t=''):
        self.lines.append(t)

    def table(self, head, rows, align=None):
        self.w('| ' + ' | '.join(head) + ' |')
        self.w('| ' + ' | '.join(align or ['---'] + ['---:'] * (len(head) - 1)) + ' |')
        for r in rows:
            self.w('| ' + ' | '.join(str(x) for x in r) + ' |')
        self.w()


def pc(x, sign=True):
    if x is None:
        return '—'
    if abs(x) < 0.005:
        return '0%'
    s = f'{x * 100:+.0f}%' if sign else f'{x * 100:.0f}%'
    return s.replace('-', '−')


def cjk_join(a, b):
    """中文与拉丁字母、数字之间加空格。"""
    if a and b and (a[-1].isascii() != b[0].isascii()) and (a[-1].isalnum() or b[0].isalnum()):
        return a + ' ' + b
    return a + b


def pp(x):
    t = f'{x * 100:.1f}'.rstrip('0').rstrip('.')
    return f'{t}%'


def f2(x):
    return '—' if x is None else f'{x:.2f}'


def fx(x):
    return '—' if x is None else f'×{x:.2f}'


def num(v):
    if v is None:
        return '—'
    if abs(v) >= 100:
        return f'{v:.0f}'
    return f'{v:.3g}'


def fam_text(fam):
    """连段族的说明文字。"""
    keys, window, fams = P.parse_fam(fam)
    if window is None:
        return FAM_CN.get(fam, fam)
    ks = '、'.join('闪避成功' if k == 'E16' else EN_NAME[k] for k in keys)
    fs = '、'.join(FAM_CN[f] for f in fams) if fams else ''
    return cjk_join(f'最近 {window:.0f} 秒内打到', ks) + '，' + cjk_join('当前招式属于', fs)


def style_text(s):
    if s in PURE:
        return SN[s]
    return SN[s]


# ------------------------------------------------------------------ 结果索引
IDX = {}
for r in J['runs']:
    IDX.setdefault((r['build'], r['g'], r['combo'], r['enemy']), []).append(r)
BS = META['build_style']
TGT = {s: {int(g): v for g, v in d['target'].items()} for s, d in META['styles'].items()}
TGT_FULL = {s: {int(g): v for g, v in d['target_full'].items()} for s, d in META['styles'].items()}


def rel(b, g, c, e='bal'):
    rs = IDX.get((b, g, c, e))
    return sum(r['rel'] for r in rs) / len(rs) if rs else None


def ledger(b, g, c, e='bal'):
    rs = IDX.get((b, g, c, e)) or []
    acc = {}
    for r in rs:
        for k, v in r['ledger'].items():
            acc[k] = acc.get(k, 0.0) + v / len(rs)
    return acc


def dev(b, g, c=None, e='bal'):
    s = BS[b]
    x = rel(b, g, c or P.STYLE_COMBO[s], e)
    return None if x is None else x / TGT[s][g] - 1


def builds_in(g):
    return [b.name for b in FULL if rel(b.name, g, P.STYLE_COMBO[BS[b.name]]) is not None]


def gap_parts(bname, g):
    """主打手法里打不出的效果：入口不在轮换里的（off），入口在但条件不满足的（zero）。"""
    b = next(x for x in FULL if x.name == bname)
    st = BS[bname]
    c = P.STYLE_COMBO[st]
    acc = ledger(bname, g, c)
    Dg = D.groups[g]['baseline_output']
    unit = PL.unit_new(st, g) / Dg
    lo = Loadout(b, g)
    off, zero = [], []
    for i in lo.active:
        if i.defensive:
            continue
        hs = lo.host_shares(i)
        if hs <= 0:
            continue
        got = (acc.get(i.id, 0) + acc.get('overflow:' + i.id, 0)) / Dg
        if got >= 0.05 * hs * unit:
            continue
        own = PL.entries_of(i.e)
        if own and all(PL.M.style_rate(st, g, x) < 0.01 for x in own):
            off.append((i, hs))
        else:
            zero.append((i, hs))
    return off, zero, unit


def adjusted(bname, g):
    off, zero, unit = gap_parts(bname, g)
    st = BS[bname]
    r0 = rel(bname, g, P.STYLE_COMBO[st])
    return (r0 + sum(h for _, h in off + zero) * unit) / TGT[st][g] - 1


def build_combos(b):
    extra = META['simpler'].get(b, []) + META.get('candidates', {}).get(b, [])
    return META['combos'] + list(dict.fromkeys(c for c in extra if c not in META['combos']))


def cap(b, g, c):
    return PL.alt_cap(BS[b], c, g, META['combo_base'][f'{g}|{c}'])


def best_alt(b, g):
    """主打手法以外的全部连招、轮换与简化打法里，相对各自上限最高的一套：(连招, 每秒伤害, 对上限)。"""
    own = P.STYLE_COMBO[BS[b]]
    best = None
    for c in build_combos(b):
        x = rel(b, g, c)
        if c == own or x is None:
            continue
        v = x / cap(b, g, c) - 1
        if best is None or v > best[2]:
            best = (c, x, v)
    return best


def strongest(b, g):
    """主打手法以外每秒伤害最高的一套：(连招, 每秒伤害)。"""
    own = P.STYLE_COMBO[BS[b]]
    xs = [(rel(b, g, c), c) for c in build_combos(b) if c != own and rel(b, g, c) is not None]
    x, c = max(xs)
    return c, x


def simpler_best(b, g):
    """档位低于主打手法的打法里每秒伤害最高的一套，对主打手法每秒伤害的偏差：(连招, 偏差)。"""
    st = BS[b]
    own = P.STYLE_COMBO[st]
    p0 = META['styles'][st]['premium'][str(g)]
    x0 = rel(b, g, own)
    xs = [(rel(b, g, c) / x0 - 1, c) for c in build_combos(b)
          if c != own and CPREM[c] < p0 - 1e-9 and rel(b, g, c) is not None]
    if not xs:
        return None
    v, c = max(xs)
    return c, v


def combo_label(c, b=None):
    """连招名；轮换连招注明是哪套配装的主打轮换，简化打法注明。"""
    name = CN[c]
    if c.startswith('rot:'):
        owners = [x.name for x in FULL if P.STYLE_COMBO.get(BS[x.name]) == c]
        if owners:
            return name + f'（{owners[0]}{"等" if len(owners) > 1 else ""}的轮换）'
        if b is not None and c in META['simpler'].get(b, []):
            return name + '（简化）'
    return name


def fams_text(c):
    return '＋'.join(FAM_SHORT[f] for f in META['combo_families'][c])


def contexts():
    """每条效果出现在哪些模拟配装里（决定类别与定值手法）；不在任何配装里的按体系第一套配装。"""
    ctx = {}
    for b in FULL:
        lo = Loadout(b, 4)
        live = [i for i in lo.active] + [m for i in lo.active for m in i.merged]
        for i in live:
            if i in lo.orphans:
                continue
            ctx.setdefault(i.id, []).append(b)
    return ctx


def vtype_cn(e):
    return {'proc': '派生伤害与并入命中', 'hit': '每击属性', 'pct': '按比例', 'const': '持续掉血'}.get(PL.value_type(e))


def factor_rows(ctx):
    out = []
    for e in D.effects:
        if e.get('defensive') or not (e.get('share') or 0) > 0 or vtype_cn(e) is None:
            continue
        seen = set()
        for b in ctx.get(e['id']) or [None]:
            cls, s, fam = PL.classify(e, b)
            if (cls, s) in seen:
                continue
            seen.add((cls, s))
            f1 = PL.scale(e, 1, b)[0] if e['values'].get('1') is not None else None
            f4 = PL.scale(e, 4, b)[0] if e['values'].get('4') is not None else None
            out.append((e, b, cls, s, vtype_cn(e), f1, f4))
    return out


VARIANT_TOL = 0.03
_LANG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'mod', 'src', 'generated', 'resources',
                                    'assets', 'sdbf_dlc3_tetra', 'lang', 'zh_cn.json'), encoding='utf-8'))
SYS_CN = P.SYSTEM_NAME


def key_cn(cat, k):
    """关键部件的显示名。"""
    if cat == 'form':
        return _LANG.get(f'tetra.improvement.slashblade/dlc3_form/{k}.name', k) + '刀式'
    if cat == 'trait':
        return next((e['name'] for e in D.effects if (e.get('source') or {}).get('type') == 'trait'
                     and e['source'].get('key') == k), k) + '词条'
    return _LANG.get(f'tetra.improvement.{k}.name', k)
VARIANT_CATS = [('form', '刀式'), ('trait', '刀条词条'), ('slashblade/dlc3_core/', '鞘芯'), ('slashblade/dlc3_edge/', '刃形'),
                ('slashblade/dlc3_hone/', '打磨'), ('slashblade/dlc3_fuller/', '血槽'), ('slashblade/dlc3_charm/', '鞘符')]


def build_key(b, cat):
    """配装在某类关键部件上的取值（没有为 None）。"""
    if cat == 'form':
        return b.form
    if cat == 'trait':
        return b.parts.get('blade')
    ks = [k for k, _ in b.imps if k.startswith(cat)] + [k for k in b.hones if k.startswith(cat)]
    return ks[0] if len(ks) == 1 else None


def variants(frows):
    """定值随配装不同的效果按关键部件分变体：体系 → (类别, 类别名, {配装: 关键部件}, [效果 id])。
    任一档相差不到 VARIANT_TOL 的不分，取体系第一套配装的数值。"""
    by = {}
    for e, b, cls, s_, vt, f1, f4 in frows:
        if b is not None:
            by.setdefault(e['id'], []).append(b)
    out = {}
    for eid, bs in by.items():
        if len(bs) < 2:
            continue
        e = D.by_id[eid]
        diff = 0
        for g in G4:
            if e['values'].get(str(g)) is None:
                continue
            xs = [PL.scale(e, g, b)[0] for b in bs]
            diff = max(diff, max(xs) / max(1e-12, min(xs)) - 1)
        if diff <= VARIANT_TOL:
            continue
        sysb = [b for b in FULL if b.system == bs[0].system]
        for cat, cn in VARIANT_CATS:
            ks = [build_key(b, cat) for b in sysb]
            if all(ks) and len(set(ks)) == len(ks):
                out.setdefault(bs[0].system, (cat, cn, {b.name: k for b, k in zip(sysb, ks)}, []))[3].append(eid)
                break
        else:
            raise SystemExit(f'{eid}：体系里的配装没有可区分的关键部件')
    return out


def run_cfg(name):
    import plan_run
    return getattr(plan_run, name)


def alt_notes():
    """第 2.2 节的说明（随结果生成）。"""
    out = ['**上限按档位放宽。** 主打 A1–A4、A 接 EX 的配装（暴击、雷霆、冰霜等）改打 B 系连打时，上限按 B 系的档位放宽 7.5%，'
           '这类配装的通用效果在 B 系里按连段外数值（无条件类）结算。轮换配装改打同档的另一种组合只放宽 3%。',
           '**前期。** 1.x、2.x 只部分拉平（作者 12-08 定前期缓拉平，12-09 确认保持），B 系连打等基线高的打法本来就最强，'
           '上限按各自的目标；「更简单的打法比主打手法高」只在 3.x 起有意义，上面的套数也只看 3.x 起。']
    mag = [x.name for x in FULL if x.system == 'magnet']
    vals = {(n, g): best_alt(n, g) for n in mag for g in (3, 4) if rel(n, g, P.STYLE_COMBO[BS[n]]) is not None}
    if any(v[2] > 0.03 for v in vals.values()):
        c = max(vals.values(), key=lambda t: t[2])[0]
        out.append(cjk_join('**磁场。** 改打', CN[c]) + '（与主打轮换同档）仍高出上限：' + '；'.join(
            f'{n} ' + '／'.join(f'{GN[g]} {pc(vals[(n, g)][2])}' for g in (3, 4) if (n, g) in vals) for n in mag) + '。'
            '磁场的效果几乎都靠 C 系挂的北极标记（放电由 SA、幻影剑消耗标记，磁吸、激活器跟着放电），C 系越密越强，'
            '效果之间重分配压不住；轮换已按「来源标记接不上时主连段一次」改为「B 系、C 系」。南极另把南极重芯并入放电'
            '（放电 45 份，北极 35 份），与北极共用放电的数值，压南极会把北极压到目标以下。作者 12-09 定：接受现状，'
            '磁场的最强打法是 C 系接 B 系（与主打轮换同档），不再按部件分开校准。')
    return out


def breeze_note():
    """小凝风刃在风之力轮换里的实得（4.x）。"""
    b = next(x for x in FULL if x.system == 'wind')
    st = BS[b.name]
    acc = ledger(b.name, 4, P.STYLE_COMBO[st])
    lo = Loadout(b, 4)
    i = lo.by_id['wind_breeze']
    hs = lo.host_shares(i)
    got = (acc.get('wind_breeze', 0) + acc.get('overflow:wind_breeze', 0))
    want = hs * PL.unit_new(st, 4)
    return (f'**小凝风刃。** 条件改为凝风刃触发后 10 秒内（原为凝风刃冷却中，即凝风刃之后 6 秒）。风之力的轮换（空中连段、空中连段、B 系）'
            '里，B 系中段在凝风刃之后约 5.4–6.5 秒，原条件只赶上前一半，出招稍慢就打不出；改后整段 B 系都在窗口内，每轮稳定一次'
            f'（小凝风刃冷却 4 秒）。按轮换定值、窗口跟着 B 段，4.x 实得为应得的 {got / want * 100:.0f}%。')


def alt_adjustments():
    """换打法约束改了哪些校准项：{(体系, 定值手法, 阶段组): ([(效果名, 连段内乘数)], [(效果名, 连段外乘数)])}。"""
    sys_cal = CALJ.get('sys_cal', CALJ['cal'])
    out = {}
    for k, v in CALJ['cal'].items():
        m = v / sys_cal.get(k, 1.0)
        if abs(m - 1) > 0.01:
            host, st, g = k.split('|')
            out.setdefault((D.system_of[host], st, int(g)), ([], []))[0].append((D.by_id[host]['name'], m, v))
    for k, m in CALJ.get('cal_out', {}).items():
        if abs(m - 1) > 0.01:
            host, st, g = k.split('|')
            out.setdefault((D.system_of[host], st, int(g)), ([], []))[1].append((D.by_id[host]['name'], m))
    return out


def main():
    d = Doc()
    w = d.w
    ctx = contexts()
    frows = factor_rows(ctx)

    def fmed(pred, col):
        xs = [r[col] for r in frows if pred(r) and r[col] is not None]
        return (statistics.median(xs), len(xs)) if xs else (None, 0)

    groups = [('B 系入口（单一手法）', lambda r: r[3] == 'B' and r[2] == 's'),
              ('通用效果按 B 系定值（无条件、B 连段中增强）', lambda r: r[3] == 'B' and r[2] in ('a', 'c'))]
    for s_ in ('A', 'AEX', 'C', 'AIR', 'RUSH', 'DODGE'):
        groups.append((f'{SN[s_]}（单一手法）', lambda r, x=s_: r[3] == x and r[2] in ('s', 'b')))
    groups.append(('轮换：轮换中的专属入口', lambda r: r[2] == 'r'))
    groups.append(('轮换：本手法连段中增强', lambda r: r[2] == 'b' and r[3] not in PURE))
    summ = []
    for label, pred in groups:
        for vt in ('派生伤害与并入命中', '每击属性', '按比例', '持续掉血'):
            m1, n1 = fmed(lambda r, p=pred, v=vt: p(r) and r[4] == v, 5)
            m4, n4 = fmed(lambda r, p=pred, v=vt: p(r) and r[4] == v, 6)
            if n4:
                summ.append((label, vt, m1, m4, n4))
    smap = {(a, b): (c, d_) for a, b, c, d_, _ in summ}
    g4v = lambda k, v: fx(smap.get((k, v), (None, None))[1])
    names = [b.name for b in FULL]
    devs = {g: {b: dev(b, g) for b in builds_in(g)} for g in G4}
    within = {g: sum(1 for v in devs[g].values() if abs(v) <= 0.10) for g in G4}
    med = {g: statistics.median(devs[g].values()) for g in G4}
    adj4 = {b: adjusted(b, 4) for b in builds_in(4)}
    adj_in5 = sum(1 for v in adj4.values() if abs(v) <= 0.05)
    alts = {g: {b: best_alt(b, g) for b in builds_in(g)} for g in G4}
    worst = {g: max(((v[2], b, v[0]) for b, v in alts[g].items()), key=lambda t: t[0]) for g in G4}
    over_cap = {g: sum(1 for v in alts[g].values() if v[2] > 0.005) for g in G4}
    over_cap3 = {g: sum(1 for v in alts[g].values() if v[2] > 0.03) for g in G4}
    simp = {g: {b: simpler_best(b, g) for b in builds_in(g)} for g in G4}
    simp_n = {g: sum(1 for v in simp[g].values() if v is not None) for g in G4}
    simp_over = {g: sum(1 for v in simp[g].values() if v is not None and v[1] > 0.005) for g in G4}
    simp_worst = {g: max(((v[1], b, v[0]) for b, v in simp[g].items() if v is not None), default=(0.0, None, None))
                  for g in G4}
    alt_adj = alt_adjustments()
    nonb_b = {g: max(((rel(b, g, 'b_loop') or 0) / TGT['B'][g] - 1, b) for b in builds_in(g) if BS[b] != 'B') for g in G4}
    cal = CALJ['cal']
    eff_cal = list(CALJ.get('effect_cal', cal).values())
    sysf = [v for _, v in CALJ.get('system', [])]
    hp_old = {k: D.stages[k]['monster_health'] for k in STAGES}
    hp_new = {k: P.Plan.monster_health(D.stages[k]['target']) for k in STAGES}
    rot_builds = [b for b in FULL if BS[b.name] not in PURE]

    w('# DLC3 平衡调整方案')
    w()
    w('本文按作者 2026-12-08、12-09 的口径设计平衡调整：主包 B 系连打远强于其他连段，针对 B 系的词条与效果调低，'
      '其他连段给更高的增幅，目标是各流派用各自适合的输出手法时总伤害相近，手法越复杂可以越高。输出手法不固定在一套连招，'
      '而是按体系的效果组合成连段轮换（例如两次空中连段接一次 B 系），轮换越复杂目标越高。本文定方案（数值、平衡模型参数与'
      '作者定下的少量规则修改），作者 2026-12-09 已逐条审定（第 4 节），已按第 5 节改了设计脚本、体系文档、导出数据与模组（未进游戏）。依据：[理论平衡验证](DLC3-理论平衡验证.md)的模型与主包实测口径、'
      '[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)、[触发入口分配表](DLC3-触发入口分配表.md)。表中数字由 '
      '`python tools/balance_sim/plan_run.py` 与 `python tools/balance_sim/plan_report.py` 生成。')
    w()
    w('作者定的口径：')
    w()
    for t in ['B 系流派成套后比主包 B 系连打高原目标 T 的一半（1.x 约 7%、2.x 约 18%、3.x 约 33%、4.x 50%）。',
              '手法档位加成 0／15／35%：A1–A4 循环、A 接 EX 为 0；B 系连打介于简单与中等之间（7.5%）；空中连段、迅冲斩为中等（15%）；'
              'C 系介于中等与复杂之间（25%）；闪避为复杂（35%）。',
              '通用效果分三类：无条件的按 B 系连打定值；「x 连段中增强、其他连段降低（包括 B）」的按 x 定值；'
              '「B 连段中增强、其他连段降低」的介于两者之间。两类增强效果在本连段之外的数值由方案自定。',
              '输出手法不必固定在一套连招；体系的次要效果在别的连段入口上时，按「主连段几次、次连段一次」组合轮换。',
              '跨连段的手法，具体数值由方案拟定，总伤害符合设计即可（档位加成按 12-09 的要求定规则，见下）。',
              '前期平缓一些；怪物生命倍率随 B 系流派的新提升下调；首领战不单独设档；超 SA 先不考虑。',
              '连段判定尽量精确：用拔刀剑能力里的招式数据，必要时请 SenDims 让命中带上精确的招式 id。',
              '只调数值与平衡模型参数，不改入口和效果结构（作者另定的规则修改除外，见下）。',
              '（12-09）复杂输出手法的理论输出要高于简单的，鼓励多操作；轮换规则也按这一条定。',
              '（12-09）换一种打法超出目标的配装小幅调整：最强打法较简单的不要超出目标太多，较复杂的可以多超出一点。',
              '（12-09）风之力的小凝风刃放宽到凝风刃触发后 10 秒内，新增条件。',
              '（12-09）本文的拟定逐条审定通过，见第 4 节；之后作者改为「每个体系用本体系效果收益最高的手法，并与单一手法对比」，'
              '同一效果在不同配装里定值不同的按关键部件分变体。']:
        w(f'- {t}')
    w()

    # ------------------------------------------------------------ 结论
    w('## 结论')
    w()
    w('- **目标。** 每种输出手法的目标 = 共同目标 × (1 + 档位加成)，B 系流派正好比主包 B 系连打高 T 的一半。4.x 时单一手法的目标'
      '（÷ 平衡模型基线 D）：' + '、'.join(f'{SN[s]} {TGT[s][4]:.2f}' for s in PURE) + '。前期缓拉平：1.x 只拉平三分之一、'
      '2.x 三分之二，3.x 起完全拉平（第 1.1 节）。')
    w(f'- **输出手法。** 每套配装用本体系效果收益最高的手法（作者 2026-12-09）：在本体系各段组成的轮换与不带特殊设定的标准连招里，'
      f'按现有数值选本体系效果打出伤害最多的一套；{len(rot_builds)} 套是跨连段的手法。档位加成取最难一族的档位，每多一种连段族'
      f'再加 {P.ROT_STEP * 100:.0f}%，所以复杂手法的目标高于其中任何一段的单一手法（第 1.3 节；与单一手法的对照见第 2.3 节）。')
    w('- **数值。** 每种手法（单一或轮换）按自己的主包基线与目标定「1 份」，入口频率取实测；本体系的效果按配装的主打手法定值，'
      '轮换里的专属入口效果另带「轮换外」的值（按入口所属的单一手法）；再逐条、按体系与按换打法上限校准（第 1.4–1.7 节）。')
    w(f'- **验证。** 35 套成套配装用各自的主打手法，对目标的偏差中位数 1.x {pc(med[1])}、2.x {pc(med[2])}、3.x {pc(med[3])}、'
      f'4.x {pc(med[4])}；4.x 落在 ±10% 内的 {within[4]}／{len(devs[4])} 套，把打不出的次要效果换成本手法的效果后 '
      f'{adj_in5}／{len(adj4)} 套落在 ±5% 内。'
      + (f'非 B 体系改打 B 系连打，4.x 最多比 B 系目标高 {nonb_b[4][0] * 100:.0f}%（{nonb_b[4][1]}）。' if nonb_b[4][0] > 0.005
         else '非 B 体系改打 B 系连打都不超过 B 系目标。') + '详见第 2 节。')
    w(f'- **换打法的上限。** 改打其他连招、别的轮换或简化打法时，3.x 起上限 = 主打手法的目标 × max(1, 该打法与主打手法的档位比) × '
      f'{1 + P.ALT_TOL:.2f}：较简单的打法最多高出 {P.ALT_TOL * 100:.0f}%，较复杂的按档位差多高一些；前期按各自的目标（第 1.9 节）。超出的按体系与阶段组'
      f'把在该打法里偏强的效果调低、偏弱的调高（主打手法不变），并下调连段外数值（第 1.7 节第 3 步，'
      f'{len({(k[0], k[2]) for k in alt_adj})} 个体系 × 阶段组有调整）。调整后 3.x 超出上限的 {over_cap[3]}／{len(alts[3])} 套'
      f'（最多 {pc(worst[3][0])}，{worst[3][1]}），4.x {over_cap[4]}／{len(alts[4])} 套'
      + (f'，最多 {pc(worst[4][0])}（{worst[4][1]}，{CN[worst[4][2]]}）。' if over_cap[4] else '。'))
    w(f'- **复杂手法高于简单手法。** 主打轮换的简化打法（少一种连段或不闪避）与档位更低的其他打法，4.x 有 {simp_over[4]}／{simp_n[4]} '
      '套配装里最强的一套比主打手法高' + (f'，最多 {pc(simp_worst[4][0])}（{simp_worst[4][1]}，{CN[simp_worst[4][2]]}）' if simp_over[4] else '')
      + '（第 2.2 节）。')
    w('- **小凝风刃。** 条件从「凝风刃冷却中」（凝风刃冷却 6 秒）改为「凝风刃触发后 10 秒内」，新增条件 `recent_effect`（作者已定）。'
      '它在 B 系中段触发，但要先在空中连段打出凝风刃，单打 B 系出不来，改按风之力的轮换定值（第 1.5、1.6 节）。')
    kb, kg = 'B 系入口（单一手法）', '通用效果按 B 系定值（无条件、B 连段中增强）'
    w('- **数值变化的方向（4 档倍数中位数，含校准）。** 按 B 系定值的每击属性 '
      f'{g4v(kg, "每击属性")}、按比例的效果 {g4v(kg, "按比例")}，这两类在 B 系里原本超出最多，调低约一半；B 系入口的派生伤害 '
      f'{g4v(kb, "派生伤害与并入命中")}（原本按每秒 4 击定额，对 B 系的高基线偏弱）。单一手法的派生伤害：A1–A4 '
      f'{g4v(SN["A"] + "（单一手法）", "派生伤害与并入命中")}、A 接 EX {g4v(SN["AEX"] + "（单一手法）", "派生伤害与并入命中")}；'
      f'轮换中的专属入口 {g4v("轮换：轮换中的专属入口", "派生伤害与并入命中")}。1 档的倍数更大。逐条见第 3 节。')
    w(f'- **怪物生命倍率下调。** 4.x 从 {hp_old["4_1"]:.2f}／{hp_old["4_2"]:.2f} 降到 {hp_new["4_1"]:.2f}／{hp_new["4_2"]:.2f}，'
      '1.x 全部回到 1（第 1.8 节）。')
    w('- **连段判定与规则修改（作者 2026-12-09 全部批准）。** 模组在命中事件里判入口与连段族：斩击实体的命中取斩击生成时记下的招式'
      '（SenDims 1.1.10 的 `ComboHitContext`，需求与实现见 [SenDims 连段命中需求](DLC3-SenDims连段命中需求.md)），其余取拔刀剑能力的 '
      '`getComboSeq()`，斩击晚一两刻命中时不再差一招。已批准：新条件「连段族」`combo_family` 与 `recent_effect`；轮换中的判定用'
      '已有的 `recent_entry` 组合；一个效果两套数值；窗口随连段族生效；溢出规则修改；平衡模型新增手法表、实测频率表与校准系数表'
      '（第 1.6 节、第 4 节）。')
    w()

    # ------------------------------------------------------------ 1
    w('## 1. 新口径')
    w()
    w('### 1.1 目标')
    w()
    w('`完全拉平的目标 = 主包 B 系连打基线 × (1 + T × 0.5) ÷ (1 + 7.5%) × (1 + 档位加成)`；'
      '`不拉平的目标 = 本手法的主包基线 × (1 + T × 0.5)`（与 B 系流派同样的相对提升）；'
      '`目标 = 不拉平 + 拉平比例 × (完全拉平 − 不拉平)`，拉平比例 1.x ⅓、2.x ⅔、3.x 与 4.x 为 1。'
      'B 系连打两者相同，B 系流派始终比主包 B 系连打高 T 的一半。基线与目标都写成平衡模型基线 D 的倍数（D = 4 × (0.637 − r) × B）。')
    w()
    rows = []
    for g in G4:
        rows.append([GN[g], pc(P.GROUP_T[g], False), pc(P.GROUP_T[g] * P.TB_RATIO, False), f'{P.EPS[g]:.2f}',
                     f2(META['styles']['B']['base'][str(g)]), f2(TGT['B'][g]), f2(TGT['A'][g]), f2(TGT_FULL['A'][g])])
    d.table(['阶段组', '原目标 T', 'B 系流派提升', '拉平比例', '主包 B 系连打', 'B 系流派目标', 'A1–A4 目标', 'A1–A4 完全拉平'], rows)

    w('### 1.2 单一手法')
    w()
    rows = []
    for s in PURE:
        cyc = COMBOS[P.STYLE_COMBO[s]][1]['cycle']
        seq = '→'.join(ACT_CN.get(a, a) for a in cyc) + ('，每 3 秒闪避一次' if s == 'DODGE' else '')
        base = META['styles'][s]['base']
        rows.append([SN[s], seq, pp(PL.premium(s)), '／'.join(f'{base[str(g)]:.2f}' for g in G4),
                     '／'.join(f'{TGT[s][g]:.2f}' for g in G4), '／'.join(pc(TGT[s][g] / base[str(g)] - 1) for g in G4)])
    d.table(['手法', '代表连招', '档位加成', '主包基线 1.x／2.x／3.x／4.x', '目标', '需要的提升'], rows,
            ['---', '---', '---:', '---:', '---:', '---:'])
    w('- 空中连段与迅冲斩的基线低：上挑 400、迅冲斩 800 行动力，放不起时改出 A1；两者也几乎放不出 SA。')
    w()

    w('### 1.3 各配装的主打手法')
    w()
    for t in ['**选法（作者 2026-12-09）。** 每套配装在候选手法里按现有数值模拟 3.x、4.x，选本体系效果打出伤害最多的一套。',
              '**候选。** 本体系有份额的专属入口效果按入口归到连段（A 起手、A 收尾 → A1–A4；EX 收尾 → A 接 EX；C 系 → C 系段'
              '（C、C、A1–A4）；B 中段、B 收尾 → B 系；上挑、空中收尾、下劈 → 空中连段；迅冲斩、升龙斩 → 迅冲段（迅冲斩、A1–A4、'
              '升龙斩））；份额不少于 5 份的连段、份额最多的连段与标记、资源的来源连段组成轮换，各段打 1–2 次，可以另加 B 段'
              '（攒行动力），闪避成功的效果不少于 5 份时可以加每 4 秒闪避。另加能打到本体系全部关键入口、不带特殊设定的标准连招；'
              '幻影剑为主（幻影剑频率加倍）、站桩受击（受击加倍、不闪避）、SA 爆发（评分更高）、普通玩家、参考混合不作候选。'
              'SA 入口的效果是体系主力（不少于其他连段份额的一半）时按 B 段计。',
              '**复核。** 按新数值重跑后，本配装的某个候选超出上限 5% 以上时，说明它在新数值下比主打手法强，改用它再重跑'
              '（`plan_run.py rechoose`）。',
              f'**档位加成 = 最难一族的档位 + 每多一种连段族 {P.ROT_STEP * 100:.0f}%**（作者 2026-12-09：复杂手法的理论输出要高于'
              '简单手法）。A1–A4 与 A 接 EX 同属 A 族；C 系、迅冲段里的 A 系招式属于该段；每 4 秒闪避算一族。原 16 套连招按同一口径定档'
              f'（例如 C 系接 B 系为 C＋B，{pp(P.combo_premium("c_b"))}；A 系收尾接空中连段为 A＋空中，{pp(P.combo_premium("a_air"))}）。',
              '**「轮换中」。** 最近若干秒（一轮循环再加 2 秒，一轮按主包实测，含 SA、闪避与行动力不足改出 A1 的时间）内各段的'
              '关键入口都打到过，且当前招式属于轮换里的连段。B 段打得不是最多（含并列）时 B 段不算「轮换中」（B 段的效果按 B 系连打'
              '定值），防止多插 B 系吃高基线。']:
        w(f'- {t}')
    w()
    CH = json.load(open(os.path.join(P.OUT, 'plan_choice.json'), encoding='utf-8'))
    rows = []
    for b in FULL:
        st = BS[b.name]
        base = META['styles'][st]['base']
        sc = CH['scores'].get(b.name, [])
        own = next((r[2] for r in sc if r[0] == st), None)
        rule = rotations.key_of(*rotations.rule_rotation(b.name))
        own_rule = next((r[2] for r in sc if r[0] == rule), None)
        rows.append([b.name, SN[st], fam_text(P.STYLE[st][4]) if '@' in P.STYLE[st][4] else '—', fams_text(P.STYLE_COMBO[st]),
                     pp(PL.premium(st)), '／'.join(f'{base[str(g)]:.2f}' for g in G4), '／'.join(f'{TGT[st][g]:.2f}' for g in G4),
                     pc(TGT[st][4] / base['4'] - 1),
                     pc(own / own_rule - 1) if own and own_rule and rule != st else '—'])
    d.table(['配装', '主打手法（一轮的连段顺序）', '轮换中', '连段族', '档位加成', '主包基线 1.x／2.x／3.x／4.x', '目标', '4.x 提升',
             '本体系效果比原规则轮换'], rows, ['---', '---', '---', '---', '---:', '---:', '---:', '---:', '---:'])
    w('「本体系效果比原规则轮换」：按现有数值，本体系效果在选定手法里打出的伤害相对原规则（份额最多的连段打两次、其余一次）组成的'
      '轮换，3.x 与 4.x 平均；「—」为与原规则相同。')
    w()

    w('### 1.4 1 份与单次数值')
    w()
    w('`手法 s 的 1 份 = (目标 − 主包基线) × D ÷ 可用份额`（可用份额沿用 81／90／96／100）。各结算方式的单次数值把原公式里的'
      '「1 份」「参考频率」「D」换成定值手法的取值：')
    w()
    for t in ['派生伤害、并入命中、下一击：`份额 × 1 份 × k ÷ f`，f 取定值手法实测的入口频率（与 `20 ÷ 冷却刻` 取小）；'
              '另挂入口（`also_entries`）的按各入口频率之和。',
              '标记与资源链：消耗标记或资源的，f 再与来源入口的频率取小；只看标记的，按标记覆盖率（挂标频率 × 标记持续时间，最多 1）折算。',
              '每击属性（每击元素、护甲穿透、魔法穿透）：按定值手法每秒直击数折算（原按每秒 4 击）；护甲穿透不超过重甲怪的护甲。',
              '按比例的（增益窗口、条件加成、易伤、刀剑伤害系数、护甲撕裂、行动力恢复）：除以定值手法的主包基线（原除以 D）；'
              '入口触发的窗口再按覆盖率折算。暴击率与暴击伤害相乘，各取上述倍数的平方根。持续掉血只随 1 份缩放。',
              '在定值手法里打不出的（频率不到原参考频率的十分之一）保持原频率。',
              'k 照旧（0.85–1.35），档位加成已经写进目标，k 只反映同一手法内的条件与代价。']:
        w(f'- {t}')
    w()
    w('4.x 单一手法代表连招的入口实测频率（次／秒，E01 为每秒直击数；轮换的频率见 `out/plan_measure.json`）：')
    w()
    ents = ['E01', 'E02', 'E03', 'E04', 'E05', 'E06', 'E07', 'E08', 'E09', 'E10', 'E11', 'E12', 'E13', 'E15', 'E16', 'E19']
    rows = [[SN[s]] + [f'{PL.M.style_rate(s, 4, e):.2f}' if PL.M.style_rate(s, 4, e) >= 0.005 else '—' for e in ents]
            for s in PURE]
    d.table(['手法'] + [f'{e} {EN_NAME[e]}' for e in ents], rows)

    w('### 1.5 效果分类')
    w()
    for t in ['**本体系的效果按配装的主打手法定值。** 有主打手法的体系（火焰、冰霜、雷霆等 19 个），其效果按配装的主打手法'
              '（单一或轮换）定值：专属入口的效果在单一手法里单值；在轮换里为**轮换中的专属入口**，轮换中按轮换定值、'
              '轮换外按入口所属的单一手法定值。主连段不是 B 的轮换里，B 系入口的效果按 B 系连打定值；但要靠轮换里别段的效果'
              '才能触发的（条件指向别段入口的效果，例如小凝风刃要先打出凝风刃）单打 B 系出不来，按轮换定值。',
              '**通用效果**（每击、SA、幻影剑、受击、招架、击杀、常驻）按作者的三类：主打手法为 B 系连打的为 **B 连段中增强**，'
              f'B 系里取无条件类 × {1 + P.KAPPA_C:.1f}、其他连段 × {P.OUT_C:.1f}；主打其他手法的为**本手法连段中增强**，'
              f'本手法（轮换中）按该手法定值、其他连段取无条件类 × {P.OUT_B:.0f}；没有主打手法的体系（诅咒、卷轴、纹饰、书页等通用部件）'
              '为**无条件**，按 B 系连打定值。',
              '**通用部件的专属入口效果**（例如卷轴的步骤在 A 收尾）按入口所属的单一手法定值。',
              '两类增强效果与轮换中的专属入口，在主打手法里并不总处在「连段内」，连段内的数值按该效果实测的连段内占比'
              '（按数值归一，主打手法里实测）补足，使整轮平均正好到定值。原先用整套手法的伤害占比，对只在某些段触发的效果放大过头'
              '（2026-12-09 修正）。',
              '**同一效果在不同配装里定值不同的，按关键部件分变体**（作者 2026-12-09，第 1.5 节末的表）。',
              '并入项随宿主；只靠 `after` 触发的随所跟的效果（跟几个不同入口的效果时按通用效果）。']:
        w(f'- {t}')
    w()

    w('**变体。** 同一效果在体系的几套配装里定值不同（任一档相差 '
      f'{VARIANT_TOL * 100:.0f}% 以上，或连段内外数值不同时「连段内」的判定不同）时，按配装的关键部件拆成变体：刀式用已有的 `form`，刀条词条用已有的 `requires_traits`，'
      '改造与打磨用新参数 `requires_improvements`（作者 2026-12-09 批准）。体系第一套配装的变体为默认，装着其他变体的'
      '关键部件时换成那一个（例如瘟疫的四种撒毒刃形都取撒毒的变体）。相差不到该比例的不分，取第一套配装的数值。')
    w()
    VAR = variants(frows)
    import plan_export
    TABLE, _ = plan_export.build()
    vrows = []
    for sy, (cat, cn, keys, _) in VAR.items():
        sysb = {b.name for b in FULL if b.system == sy}
        eids = [x for x, v in TABLE.items() if v.get('variants') and (ctx.get(x) or [None])[0] is not None
                and ctx[x][0].name in sysb]
        vrows.append([SYS_CN.get(sy, sy), cn, '；'.join(f'{n}：{key_cn(cat, k)}' for n, k in keys.items()),
                      f'{len(eids)} 条：' + '、'.join(D.by_id[x]['name'] for x in eids)])
    d.table(['体系', '按', '各配装的关键部件（第一套为默认）', '变体效果'], vrows, ['---', '---', '---', '---'])
    w()

    w('### 1.6 连段判定与结算规则（作者 2026-12-09 已批准）')
    w()
    for t in ['**现状。** 模组在拔刀剑的命中事件 `SlashBladeEvent.HitEvent` 与护甲前的 `LivingHurtEvent` 里取这次命中所属的招式'
              '（见下一条），经 `EntryResolver` 把招式 id 映射到入口（`_end` 子状态归到所属招式）。'
              '连段族用同一份数据：招式 id → 族（A：`combo_a1`–`combo_a5`、`combo_a4_ex`；B：`combo_b1`–`combo_b7`、`combo_b_end*`；'
              'C：`combo_c`；空中：`upperslash*`、`aerial_rave_*`、`aerial_cleave*`；迅冲：`rapid_slash*`、`rising_star*`），'
              '与 `entries.json` 同源，加一列即可。SA 招式（`judgement_cut`、`void_slash` 等）不属于任何族，SA、幻影剑与派生伤害看'
              '玩家最近一次连段招式的族。',
              '**精度。** 斩击由 `AttackManager.doSlash` 生成斩击实体 `EntitySlashEffect`，实体在之后的刻里结算命中再发 `HitEvent`。'
              '招式最后一两刻发出的斩击可能在玩家已进入下一招后才命中，这时主手拔刀剑能力的 `ISlashBladeState#getComboSeq()` '
              '已是下一招，多出在两系衔接处（例如 A4 接 B1）。SenDims 1.1.10 起在斩击实体加入世界时记下发出者当时的招式，'
              '命中结算期间由 `ComboHitContext.current(attacker)` 查询（需求与实现见 [SenDims 连段命中需求](DLC3-SenDims连段命中需求.md)），'
              '只在服务端记录，不影响刀光显示与光影兼容。`EventRouter` 在 `HitEvent` 与 `LivingHurtEvent` 里先查它判入口与连段族，'
              '贯虹认 SA 的命中也先查它；不是斩击实体造成的命中（幻影剑、直接伤害等）退回 `getComboSeq()`。用斩击实体出招的 SA '
              '记的是 SA 自己的招式，查不到入口，也不改连段族。',
              '**条件 `combo_family`（单一手法用，新条件，已批准）。** 参数 `family`：A、B、C、aerial、rush。A、B、C、aerial：本次命中来自该系'
              '招式即成立；rush：迅冲斩、升龙斩之后 3 秒内成立（迅冲是起手招）。闪避手法沿用已有的 `recent_dodge`（3 秒）。',
              '**轮换中（不需要新原语）。** 写成已有条件的组合：各段关键入口的 `recent_entry`（秒数 = 一轮循环 + 2 秒）全部成立，'
              '且 `combo_family` 属于轮换里的连段。',
              '**两种数值。** 两类增强效果与轮换中的专属入口带「连段内」「连段外」两个数值，导出写成 `values` 与 `values_out`。'
              '常驻属性（暴击、每击元素、刀剑伤害系数等）若属于这几类，改由 DLC 在命中时按条件取值，不再用常驻属性修饰。',
              '**窗口带连段族。** 增益窗口记下触发效果的连段族，族外按族外数值；溢出窗口只在所属族里生效。防止在弱连段攒窗口、'
              '换到高基线的连段里用。',
              '**溢出规则。** 派生伤害超出单次上限的部分仍转成 3 秒窗口，但只加成直击（普攻、SA、幻影剑），按定值手法的主包基线折算'
              '（原按 D），每次溢出单独计时、可叠加。单次上限本身不变（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）。',
              '**条件 `recent_effect`（作者 2026-12-09 已定）。** 参数 `id`、`seconds`：该效果最近 `seconds` 秒内触发过即成立。'
              '`PlayerState` 在效果触发时记下时刻（与冷却同一处）。小凝风刃（`wind_breeze`）的条件由 `on_cooldown wind_blade` 改为 '
              '`recent_effect wind_blade 10`；凝风刃自身的冷却（6 秒）不变。']:
        w(f'- {t}')
    w()

    w('### 1.7 校准系数')
    w()
    w('公式只管频率、基线与份额，算不到效果自身的机制（标记链断裂、单次上限、条件成立率、与其他效果相互放大）。校准分三步，'
      '前两步只调连段内（轮换中）的数值，连段外保持按 B 系或入口所属手法定的值；第 3 步还可以下调连段外数值：')
    w()
    w(f'1. **逐条。** 每条效果（连同并入项）在其定值手法的代表循环里实测「实得 ÷ 应得」，按阶段组分别校准，迭代 '
      f'{CALJ.get("rounds", 6)} 轮（前两轮每轮 ×0.5–×2，之后 ×0.8–×1.25），总范围 ×{run_cfg("CAL_RANGE")[0]}–'
      f'×{run_cfg("CAL_RANGE")[1]:.0f}。应得 = 份额 × 定值手法的 1 份'
      f'（B 连段中增强类再 × {1 + P.KAPPA_C:.1f}）。共 {len(eff_cal)} 项，系数中位数 ×{statistics.median(eff_cal):.2f}，'
      f'{sum(1 for v in eff_cal if v <= 0.5)} 项 ≤ ×0.5、{sum(1 for v in eff_cal if v >= 2)} 项 ≥ ×2、'
      f'{sum(1 for v in eff_cal if v >= run_cfg("CAL_RANGE")[1] - 0.01)} 项到上限 ×{run_cfg("CAL_RANGE")[1]:.0f}。')
    w(f'2. **按体系。** 效果之间相互依赖时（例如瘟疫撒毒施加的状态供迷失计数），再按「体系 × 主打手法 × 阶段组」乘一个系数'
      f'（迭代 {CALJ.get("sys_rounds", 6)} 轮，每轮按「应得 ÷ 实得」的 {run_cfg("SYS_DAMP")} 次方、限 ×0.7–×1.4），'
      '使成套配装在主打手法里正好到目标（打不出的位置按本手法的 1 份计）。'
      f'共 {len(sysf)} 个，中位数 ×{statistics.median(sysf) if sysf else 1:.2f}，范围 ×{min(sysf) if sysf else 1:.2f}–'
      f'×{max(sysf) if sysf else 1:.2f}。')
    w()
    alt_in = [m for _, (a, _) in alt_adj.items() for _, m, _ in a]
    alt_out = [m for _, (_, o) in alt_adj.items() for _, m in o]
    w(f'3. **换打法上限。** 每套配装改打其他连招、别的轮换与本轮换的简化打法（第 1.9 节），超出上限的按「体系 × 阶段组」求一组'
      f'乘数：在超出的打法里贡献偏高的效果调低、在主打手法里贡献偏高的调高，主打手法的每秒伤害保持（高于目标的拉回目标），'
      f'连段外数值可以下调；相对第 2 步结果的累计调整尽量小（只超出一点的不值得大改），每项连段内 ×{run_cfg("ALT_RANGE")[0]}–×{run_cfg("ALT_RANGE")[1]:.0f}（前两步放大过的，'
      f'下调时最多退回未校准的公式值）、'
      f'连段外最低 ×{run_cfg("OUT_MIN")}。线性近似求解 {CALJ.get("alt_rounds", 4)} 轮（每轮重跑模拟，每项每轮 ×{run_cfg("ALT_STEP")[0]}–'
      f'×{run_cfg("ALT_STEP")[1]}，只走解出步长的 {run_cfg("ALT_DAMP") * 100:.0f}%），再跑一轮只量不调，每个体系 × 阶段组取实测最好的一轮。共 {len({(k[0], k[2]) for k in alt_adj})} 个体系 × 阶段组有调整，'
      f'连段内 {len(alt_in)} 项（×{min(alt_in, default=1):.2f}–×{max(alt_in, default=1):.2f}），'
      f'连段外 {len(alt_out)} 项（×{min(alt_out, default=1):.2f}–×{max(alt_out, default=1):.2f}），见第 2.2 节。')
    w()
    w('三步的乘积就是第 3 节倍数里的校准部分（第 3 步下调的连段外数值体现在「连段外」一列）。校准系数作为平衡模型的新参数写进'
      '设计脚本，每次改效果机制后重跑。')
    w()

    w('### 1.8 怪物生命倍率')
    w()
    w('`怪物生命倍率 = max(1, (1 + B 系流派提升) × 0.9)`，即成套 B 系流派比主包 B 系连打快约 10%。')
    w()
    d.table(['阶段'] + [k.replace('_', '.') for k in STAGES],
            [['原倍率'] + [f'{hp_old[k]:.2f}' for k in STAGES], ['新倍率'] + [f'{hp_new[k]:.2f}' for k in STAGES]])

    w('### 1.9 换打法的上限')
    w()
    w(f'`上限 = max(主打手法的目标, 该打法的目标) × {1 + P.ALT_TOL:.2f}`，该打法的目标按第 1.1 节同一公式（用它自己的主包基线与'
      '档位加成）。3.x 起完全拉平，上限即 `主打手法的目标 × max(1, (1 + 该打法的档位加成) ÷ (1 + 主打手法的档位加成)) × '
      f'{1 + P.ALT_TOL:.2f}`：比主打手法简单或同档的打法最多高出 {P.ALT_TOL * 100:.0f}%，更复杂的按档位差多高一些，例如主打 '
      f'A1–A4（0%）的配装改打 B 系连打（7.5%）可以高约 {((1.075) * (1 + P.ALT_TOL) - 1) * 100:.0f}%。1.x、2.x 只部分拉平，'
      'B 系连打等基线高的打法本来就高（作者定的前期缓拉平），上限按各自的目标。参与比较的打法：原 16 套连招、全部配装的主打轮换，'
      '以及本配装轮换的简化打法（少一种连段或不闪避），均衡怪。原 16 套连招的档位见下表。')
    w()
    rows = [[CN[c], fams_text(c), pp(CPREM[c])] for c in META['combos'] if not c.startswith('rot:')]
    d.table(['连招', '连段族', '档位加成'], rows, ['---', '---', '---:'])

    # ------------------------------------------------------------ 2
    w('## 2. 验证')
    w()
    w(f'按新口径重算并校准后重跑模拟：35 套成套配装 × 4 个阶段组 × {len(META["combos"])} 套连招（原 16 套与全部轮换）另加本配装轮换的'
      f'简化打法（共 {len({c for v in META["simpler"].values() for c in v} - set(META["combos"]))} 套），均衡怪；'
      '主打手法与 B 系连打另对重甲怪、首领、3 只怪群各跑一遍。怪物生命统一按主包 B 系连打约 5 秒一只定，再乘新的生命倍率。'
      '空位按定值手法的 1 份补足。偏差 = 每秒伤害 ÷ 目标 − 1。')
    w()
    w('### 2.1 主打手法')
    w()
    rows = []
    for b in names:
        st = BS[b]
        rows.append([b, SN[st]] + [pc(devs[g].get(b)) for g in G4] + [f2(rel(b, 4, P.STYLE_COMBO[st])), f2(TGT[st][4])])
    d.table(['配装', '主打手法', '1.x', '2.x', '3.x', '4.x', '4.x 每秒伤害（÷ D）', '4.x 目标'], rows,
            ['---', '---', '---:', '---:', '---:', '---:', '---:', '---:'])

    w('### 2.2 换打法')
    w()
    w('每套配装在 4.x 改打其他打法的结果：相对上限最高的一套（上限见第 1.9 节）；档位低于主打手法的打法（简化打法与更简单的'
      '其他连招）里最强的一套对主打手法的偏差，按作者的要求应为负（复杂手法更高）。')
    w()
    rows = []
    for b in names:
        st = BS[b]
        x0 = rel(b, 4, P.STYLE_COMBO[st])
        c, x, dv = alts[4][b]
        sb = simp[4][b]
        rows.append([b, f'{SN[st]}（{pp(PL.premium(st))}）', f2(x0), f'{combo_label(c, b)}（{pp(CPREM[c])}）', f2(x), pc(dv),
                     f'{combo_label(sb[0], b)}（{pp(CPREM[sb[0]])}）' if sb else '—', pc(sb[1]) if sb else '—'])
    d.table(['配装', '主打手法（档位）', '主打每秒伤害（÷ D）', '最接近上限的打法（档位）', '每秒伤害', '对上限',
             '更简单的打法里最强的', '对主打'], rows, ['---', '---', '---:', '---', '---:', '---:', '---', '---:'])
    w('超出上限的套数：' + '、'.join(f'{GN[g]} {over_cap[g]}（超出 3% 以上 {over_cap3[g]}）' for g in G4) + '；最多：' + '；'.join(
        f'{GN[g]} {pc(worst[g][0])}（{worst[g][1]}，{combo_label(worst[g][2], worst[g][1])}）' for g in G4) + '。')
    w()
    w('更简单的打法比主打手法高的套数（3.x 起）：' + '、'.join(f'{GN[g]} {simp_over[g]}／{simp_n[g]}' for g in (3, 4)) + '；最多：'
      + '；'.join((f'{GN[g]} {pc(simp_worst[g][0])}（{simp_worst[g][1]}，{combo_label(simp_worst[g][2], simp_worst[g][1])}）'
                  if simp_over[g] else f'{GN[g]} 没有（最接近的 {pc(simp_worst[g][0])}，{simp_worst[g][1]}）')
                 if simp_worst[g][1] else f'{GN[g]} —' for g in (3, 4)) + '。1.x、2.x 见下面「前期」。')
    w()
    if alt_adj:
        w('换打法上限校准（第 1.7 节第 3 步）改动的效果，乘在逐条与按体系校准之后：')
        w()
        rows = []
        for (sys_, st, g), (ins, outs) in sorted(alt_adj.items(), key=lambda t: (list(P.SYSTEM_STYLE).index(t[0][0]), t[0][1],
                                                                                    t[0][2])):
            who = '、'.join(b.name for b in FULL if b.system == sys_ and BS[b.name] == st) or SN[st]
            rows.append([P.SYSTEM_NAME[sys_], who, GN[g], '、'.join(f'{n} {fx(m)}' + (f'（三步合计 {fx(t)}）' if abs(m - 1) > 0.4 else '')
                                                         for n, m, t in sorted(ins, key=lambda t: t[1])) or '—',
                         '、'.join(f'{n} {fx(m)}' for n, m in sorted(outs, key=lambda t: t[1])) or '—'])
        d.table(['体系', '配装', '阶段组', '连段内', '连段外'], rows, ['---', '---', '---', '---', '---'])
    for t in alt_notes():
        w(f'- {t}')
    w()

    w('### 2.3 单一手法对照（4.x）')
    w()
    w('每套配装改打各单一手法时的每秒伤害，写成主打手法每秒伤害的百分比（作者 2026-12-09：与标准手法对比）。单一手法的档位：'
      + '、'.join(f'{SN[s_]} {pp(PL.premium(s_))}' for s_ in PURE) + '。主打手法档位更高时，单一手法应低于 100%。')
    w()
    rows = []
    for b in names:
        st = BS[b]
        x0 = rel(b, 4, P.STYLE_COMBO[st])
        cells = []
        for s_ in PURE:
            x = rel(b, 4, P.STYLE_COMBO[s_])
            mark = '' if x is None or PL.premium(s_) >= PL.premium(st) - 1e-9 or x <= x0 * 1.005 else '＊'
            cells.append('—' if x is None else f'{x / x0 * 100:.0f}%{mark}')
        rows.append([b, f'{SN[st]}（{pp(PL.premium(st))}）', pc(x0 / TGT[st][4] - 1)] + cells)
    d.table(['配装', '主打手法（档位）', '主打对目标'] + [SN[s_] for s_ in PURE], rows,
            ['---', '---', '---:'] + ['---:'] * len(PURE))
    starred = sum(r.count('＊') for row in rows for r in row if isinstance(r, str))
    w(f'＊为档位比主打手法低、却比主打手法强的（{starred} 处）。')
    w()

    w('### 2.4 其他敌人（4.x，主打手法）')
    w()
    rows = []
    for e, name in (('bal', '均衡怪'), ('heavy', '重甲怪'), ('boss', '首领'), ('pack3', '3 只怪群')):
        xs = [dev(b, 4, None, e) for b in names]
        xs = [x for x in xs if x is not None]
        rows.append([name, pc(statistics.median(xs)), pc(min(xs)), pc(max(xs))])
    d.table(['敌人', '偏差中位数', '最低', '最高'], rows)
    w('目标按均衡怪定，重甲怪、首领与怪群只看相对：重甲怪对每击护甲穿透与独立物理段不利；怪群里每次斩击都命中全部敌人，'
      '主包基线成倍增长；首领战命中回的行动力是普通怪的 4 倍，迅冲斩、上挑与 SA 都更常出（作者定首领战不单独设档）。')
    w()

    w('### 2.5 剩余差距的来源（4.x）')
    w()
    rows = []
    for b in names:
        off, zero, unit = gap_parts(b, 4)
        if not off and not zero:
            continue
        rows.append([b, SN[BS[b]], pc(devs[4][b]),
                     '、'.join(f'{i.e["name"]}（{EN_NAME.get(PL.entry_of(i.e), "常驻")}，{h:.0f} 份）' for i, h in off) or '—',
                     '、'.join(f'{i.e["name"]}（{h:.0f} 份）' for i, h in zero) or '—', pc(adj4[b])])
    d.table(['配装', '主打手法', '偏差', '入口不在主打手法里的', '条件不满足、打不出的', '换成本手法效果后'], rows,
            ['---', '---', '---:', '---', '---', '---:'])
    for t in ['**处理。** 作者 12-09 定：打不出的效果维持不补，由配装自己换成能打出的效果；看过咒蚀、猎首·强斩的差距来源后再次确认维持现状。',
              '**条件类。** 金属游侠要 4 格内至少 2 只敌人，渊海的海之子要雨天或水中，在单体、晴天的验证里为 0；'
              '咒印的咒刻（魔法穿透）在模拟里不单独记账。',
              '**SA 放不出。** 空中连段把行动力花在上挑上，SA 几乎为 0；SA 不是主力的空中体系（渊海的深海仪式、瘟疫的永恒疯狂）'
              '在主打手法里打不出（作者认可）。',
              '**超 SA。** 稳蓄（超 SA）在任何手法里都放不出，先不考虑，保留原值。',
              breeze_note(),
              '**仍有偏差的。** 换成本手法效果后超出 ±5% 的：' + ('、'.join(f'{b}（{pc(v)}）' for b, v in
                                                            sorted(adj4.items(), key=lambda t: t[1]) if abs(v) > 0.05) or '无') +
              '。多为输出随数值变化很陡或效果相互放大，按体系校准只能取中间。']:
        w(f'- {t}')
    w()

    # ------------------------------------------------------------ 3
    w('## 3. 各体系的数值调整')
    w()
    w('每条输出效果（有份额的）在新口径下的倍数 = 公式倍数 × 校准系数，按材料档 1–4 分别给出（连段内、轮换中的值）；「连段外」为'
      '两类增强效果与轮换中的专属入口在连段外（轮换外）相对连段内的比例。新值 = 现有数值 × 倍数，单位同现有数值'
      '（× B、比例或属性点数）。同一效果在不同主打手法的配装里（召唤核心、猎首刀式、瘟疫刀条等）分行列出；模拟配装里没有的效果'
      '按该体系第一套配装的手法、只有公式倍数。')
    w()
    w('倍数中位数（按定值手法、类别与结算方式）：')
    w()
    d.table(['定值手法与类别', '结算方式', '1 档', '4 档', '条数'], [[a, b, fx(c), fx(d_), n] for a, b, c, d_, n in summ],
            ['---', '---', '---:', '---:', '---:'])
    big = [r for r in frows if r[6] is not None and r[6] >= 10]
    huge = sorted([r for r in big if r[6] >= 20], key=lambda r: -r[6])
    w(f'4 档倍数在 ×10 以上的 {len(big)} 处，×20 以上的 {len(huge)} 处'
      + ('：' + '；'.join(f'{r[0]["name"]}（{r[1].name if r[1] else "未入配装"}，{fx(r[6])}，约每 '
                         f'{1 / max(1e-9, PL.rate_of(r[0], r[3], 4)):.0f} 秒触发一次）' for r in huge) if huge else '')
      + '。这些多是在主打手法里很少触发的效果（例如 SA 入口的效果在 SA 很少的手法里），份额固定，触发越少单次越大；'
      '超过单次上限的部分按溢出规则转成窗口。')
    w()
    by_sys = {}
    for e in D.effects:
        if e.get('defensive') or not (e.get('share') or 0) > 0:
            continue
        by_sys.setdefault(D.system_of[e['id']], []).append(e)
    for sys_ in P.SYSTEM_STYLE:
        es = by_sys.get(sys_)
        if not es:
            continue
        w(f'### {P.SYSTEM_NAME[sys_]}')
        w()
        rows = []
        for e in es:
            seen = set()
            for b in ctx.get(e['id']) or [None]:
                cls, s, fam = PL.classify(e, b)
                if (cls, s) in seen:
                    continue
                seen.add((cls, s))
                facs = ['—' if e['values'].get(str(t)) is None else fx(PL.scale(e, t, b)[0]) for t in G4]
                out = PL.scale(e, 4, b)[1]
                v4 = e['values'].get('4')
                new4 = None if v4 is None else float(v4) * PL.scale(e, 4, b)[0]
                ent = PL.entries_of(e)
                rows.append([f'{e["name"]}（`{e["id"]}`）', '、'.join(EN_NAME.get(x, x) for x in ent) or '常驻',
                             CLS_NAME[cls], SN[s], '／'.join(facs), f'{out:.2f}' if cls in ('b', 'c', 'r') else '—',
                             f'{num(float(v4)) if v4 is not None else "—"} → {num(new4)}'])
        d.table(['效果', '入口', '类别', '定值手法', '倍数 1／2／3／4 档', '连段外', '4 档数值 现有 → 新'], rows,
                ['---', '---', '---', '---', '---:', '---:', '---:'])

    # ------------------------------------------------------------ 4
    w('## 4. 作者审定（2026-12-09）')
    w()
    w('逐条确认，全部按本文的拟定执行：')
    w()
    for t in ['**轮换（第 1.3 节）。** 轮换的组成规则（主连段两次、次连段一次；来源标记接不上时主连段一次；迅冲为主加 B 段攒行动力；'
              'SA 为主力的按 B 段计；闪避效果不少于 5 份时每 4 秒闪避）、「轮换中」的判定、各配装的轮换：同意。',
              f'**轮换档位（第 1.3 节）。** 最难一族的档位 + 每多一种连段族 {P.ROT_STEP * 100:.0f}%：同意。',
              f'**换打法的上限（第 1.9 节）。** 上限公式与宽容度 {P.ALT_TOL * 100:.0f}%：同意。第 3 步校准的幅度（每项连段内 '
              f'×{run_cfg("ALT_RANGE")[0]}–×{run_cfg("ALT_RANGE")[1]:.0f}、连段外最低 ×{run_cfg("OUT_MIN")}，实际调整见第 2.2 节）：同意。',
              '**磁场·南极（第 2.2 节）。** 接受现状，最强打法是 C 系接 B 系。',
              f'**两类增强效果的连段外数值（第 1.5 节）。** 本手法连段中增强类在连段外 = 无条件类 × {P.OUT_B:.0f}；B 连段中增强类在 B 系里 '
              f'× {1 + P.KAPPA_C:.1f}、连段外 × {P.OUT_C:.1f}；轮换中的专属入口在轮换外按入口所属的单一手法定值：同意。',
              '**校准系数作为平衡模型的新参数（第 1.7 节）。** 手法表、实测频率表、校准系数表由 `tools/balance_sim` 导出给设计脚本：同意。',
              '**打不出的效果（第 2.5 节）。** 维持不补，由配装自己换效果。',
              '**新条件与结算规则（第 1.6 节，逐条批准）。** `combo_family`；轮换中用 `recent_entry` 与 `combo_family` 组合；'
              '一个效果两套数值（`values`、`values_out`，常驻属性类增强效果改为命中时取值）；窗口带连段族；溢出规则修改：全部批准。'
              '`recent_effect`（小凝风刃）此前已定。',
              '**SenDims（第 1.6 节）。** 作者在 SenDims 里实现命中带招式 id（1.1.10 的 `ComboHitContext`，2026-12-09 完成）；'
              'DLC 不另加 Mixin。']:
        w(f'- {t}')
    w()
    w('审定后的修订（2026-12-09），需要作者确认：')
    w()
    for t in ['**主打手法按本体系效果收益选（第 1.3 节）。** 候选与限制按作者确认的口径；选出的手法与原规则不同的配装见第 1.3 节表格。',
              '**模型修正。** 连段内占比按每个效果实测（原先用整套手法的伤害占比，只在某些段触发的效果被放大过头）；「轮换中」的'
              '时限按实测的一轮（含 SA、闪避）加 2 秒；逐条校准的上限回到 ×4。',
              '**按关键部件分变体（第 1.5 节）。** 新参数 `requires_improvements`（作者已批准）。改选手法后冰霜、暴击、雷霆的两套配装'
              '也用了不同的手法，同样分变体（冰霜、雷霆按鞘芯，暴击按打磨）。',
              '**仍然偏大的数值（第 3 节开头）。** 很少触发的效果单次数值仍大，超出单次上限的按溢出规则转成窗口。']:
        w(f'- {t}')
    w()

    # ------------------------------------------------------------ 5
    w('## 5. 实装（2026-12-09）')
    w()
    for t in ['**数据流。** 本文的结果由 `tools/balance_sim/plan_export.py` 写成 `tools/design_model/plan_effects.json`：每条效果记调整前'
              '数值的倍数（按档）、连段外数值的倍数、连段内的判定、增益窗口与溢出窗口的连段族、溢出折算的基线和变体。'
              '`export.py` 导出时把倍数乘到体系脚本的数值上，调整前的数值另存给 balance_sim。原拟在 `coef()` 里按手法重算，'
              '改为倍数表：体系脚本的公式不动，体系脚本改了数值时倍数照样适用。只调伤害类数值，标记层数、资源、时长、防御、治疗不变。',
              '**文档。** 各体系文档第 2 节末新增「平衡调整后的数值」（连段内／连段外、连段内的判定、变体），第 2 节其余各表为调整前的基准；'
              '平衡模型新增第 12 节，怪物生命倍率改为 `max(1, (1 + T ÷ 2) × 0.9)`；触发入口分配表第 1 节新增招式 → 连段族表。',
              '**模组。** 效果表读 `values_out`、`family`、`window_family`、`window_out`、`overflow_base`、`variants`；`entries.json` 新增'
              '招式 → 连段族。`engine/Families` 在出招（`DoSlashEvent`）、命中、入口事件与伤害结算时记下当前连段族，按「连段内」判定切换'
              '配装里分内外的数值，属性类的同时改写属性修饰（命中时取值）。新条件 `combo_family`、`recent_effect`（效果生效时记下时刻），'
              '新参数 `requires_improvements`；`LoadoutParser` 按刀式、刀条词条或改造选变体。增益窗口按连段族折算；带 `overflow_base` 的'
              '溢出只加成直击、按定值手法基线折算、每次单独计时。',
              '**顺带修正。** 玩家状态里「上一次击杀、闪避、受击、SA、近战受击」的初值 `Long.MIN_VALUE` 在「最近几秒内」的判断里溢出，'
              '一开始就判为成立（recent_kill、recent_dodge、sa_recent、recent_hostile_hit、受击后减伤等），初值改为 `Long.MIN_VALUE / 2`。',
              '**小凝风刃。** 条件改为 `recent_effect wind_blade 10`，风之力体系文档已同步；改造的玩家描述改为「凝风刃触发后不久，B 系中段的首个命中'
              '放出小凝风刃，造成风伤。」（英文同步，作者 2026-12-09 批准），FTB 章节「Tetra 拓展」的风之力说明同步改。',
              '**内容包。** 怪物生命倍率换成第 1.8 节的新表（1.x 不再加倍率）。',
              '**取整（作者 2026-12-09）。** 导出给模组的数值（连段内、连段外与变体，升格的攻击修饰与刀魂强化）按 export.py 的 `nice` 取整：'
              '100、10、5、1、0.5、0.1、0.05、0.01 的倍数里改动不超过 5% 的最粗一级，都超过时保持原值，百分数按百分数取整。效果的 2734 个数值里'
              ' 2258 个有改动，平均 1.6%、最多 5%。取整前的导出数据按模组规则重现第 2 节的 14076 次验证运行（差别小于 0.001%）；取整后同样的运行'
              '有 98% 在 ±3.6% 内。渊海的水柱（9.56 → 10）、潮汐（6.69 → 7）与冰霜的碎冰、凝滞起初让渊海 4.x、冰霜·凝滞 4.x 的主打手法'
              '偏离 +13.3%、−6.1%（超上限部分走的溢出随之放大缩小），这四条效果里改动超过 1% 的数值改为再细一级（9.5、6.5 等）。'
              '之后主打手法（134 组配装与阶段组）全部在 ±5% 内、131 组在 ±3.4% 内，偏差最大的是暴击·赌徒、猎首·横扫 4.x −4.5%，'
              '渊海 4.x +1.5%、冰霜·凝滞 4.x −4.1%；换打法 6160 组里 41 组比取整前高 3% 以上，最多 +11.6%。',
              '**命中所属的招式（2026-12-09）。** `EventRouter` 判入口与连段族、`ChargeTracker` 认贯虹的 SA 命中，都先查 SenDims 的 '
              '`ComboHitContext`，取不到时退回 `getComboSeq()`；`mods.toml` 的 SenDims 依赖改为 1.1.10 起。',
              '**待办。** 全部改动未进游戏，等作者统一验收。']:
        w(f'- {t}')
    w()
    w('## 6. 重跑')
    w()
    w('```')
    w('python tools/balance_sim/plan_run.py choose    # 按现有数值选各配装的主打手法，约 5 分钟')
    w('python tools/balance_sim/plan_run.py           # 实测各手法、逐条、按体系与换打法上限校准、重跑验证，约 11 分钟')
    w('python tools/balance_sim/plan_run.py rechoose  # 按新数值复核主打手法；有改选时重跑上一行')
    w('python tools/balance_sim/plan_report.py        # 生成本文')
    w('python tools/balance_sim/plan_export.py        # 写 tools/design_model/plan_effects.json')
    w('python tools/design_model/export.py            # 导出模组数据（套上方案），再重新生成体系文档')
    w('python tools/balance_sim/run.py                # 按导出数据实测（理论平衡验证）')
    w('```')
    w()
    os.makedirs(DOCS, exist_ok=True)
    path = os.path.join(DOCS, 'DLC3-平衡调整方案.md')
    open(path, 'w', encoding='utf-8').write('\n'.join(d.lines).rstrip() + '\n')
    print('wrote', path)


if __name__ == '__main__':
    main()

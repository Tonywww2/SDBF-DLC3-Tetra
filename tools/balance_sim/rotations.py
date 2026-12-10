"""各体系的主打手法：按配装里本体系效果所在的入口，把单一连段组合成轮换（作者 2026-12-08：
输出手法不必固定在一套连招，例如一次 B 系、两次空中连段）。

规则：本体系有份额的专属入口效果按入口归到连段（A 起手、A 收尾 → A1–A4；EX 收尾 → A 接 EX；C 系 → C；
B 中段、B 收尾 → B 系；上挑、空中收尾、下劈 → 空中；迅冲斩、升龙斩 → 迅冲），标记与资源的来源入口也算进来；
份额最多的为主连段，打两次，其余每段打一次（主、主、次……，循环时次连段前后都挨着主连段）；标记、资源的来源在
次连段、主连段打两次一轮会超过标记（资源）时长的，主连段只打一次。闪避成功的效果有份额时每 4 秒闪避一次。
只有一种连段的就是对应的单一手法。
"""
import itertools
import json
import os
from functools import lru_cache

import combos
import plan as P
from builds import BUILDS as FULL
from loadout import Loadout

SEG = {'A': ['a1', 'a2', 'a3', 'a4'], 'AEX': ['a1', 'a2', 'a3', 'ex'], 'B': ['b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7'],
       'C': ['c', 'c', 'a1', 'a2', 'a3', 'a4'], 'AIR': ['up', 'upj', 'ar1', 'ar2', 'ar3', 'cleave'],
       'RUSH': ['rapid', 'a1', 'a2', 'a3', 'a4', 'rising']}
SEG_NAME = {'A': 'A1–A4', 'AEX': 'A 接 EX', 'B': 'B 系', 'C': 'C 系', 'AIR': '空中连段', 'RUSH': '迅冲'}
SEG_FAM = {'A': 'A', 'AEX': 'A', 'B': 'B', 'C': 'C', 'AIR': 'AIR', 'RUSH': 'RUSH'}
ENTRY_SEG = {'E02': 'A', 'E03': 'A', 'E04': 'AEX', 'E05': 'C', 'E06': 'B', 'E07': 'B', 'E08': 'AIR', 'E09': 'AIR',
             'E10': 'AIR', 'E11': 'RUSH', 'E12': 'RUSH'}
SECONDARY_MIN = 5          # 次连段至少要有这么多份额（或是标记、资源的来源）
DODGE_MIN = 5
TPS = 20
INFO = P.EffectInfo()
ROT_SEGS = {}              # 轮换连招 → (各段, 是否每 4 秒闪避)
# 招式 → 入口（与 entries.json 一致），标准连招按它找本体系的关键入口
ACTION_ENTRY = {'a1': 'E02', 'a2': 'E02', 'a4': 'E03', 'ex': 'E04', 'a5ex': 'E04', 'c': 'E05', 'b3': 'E06', 'b4': 'E06',
                'b7': 'E07', 'up': 'E08', 'upj': 'E08', 'ar3': 'E09', 'cleave': 'E10', 'rapid': 'E11', 'rising': 'E12'}
# 各配装选定的主打手法（plan_run.py choose 写入；作者 2026-12-09：每个体系用本体系效果收益最高的手法）
CHOICE_PATH = os.path.join(P.OUT, 'plan_choice.json')
CHOICE = json.load(open(CHOICE_PATH, encoding='utf-8'))['choice'] if os.path.exists(CHOICE_PATH) else {}


def composition(build):
    """(各连段的份额, 来源连段集合, 闪避份额, 各段关键入口, 来源段 → 用它的段, 来源段 → 标记或资源的最短时长)。"""
    import loadout
    saved, loadout.PLAN = loadout.PLAN, None     # 只看份额与入口，不用方案数值（也避免递归）
    try:
        lo = Loadout(build, 4)
    finally:
        loadout.PLAN = saved
    shares, need, dodge, sa = {}, set(), 0.0, 0.0
    ent = {}
    consume = {}                   # 来源段 → 用它的标记或资源的段
    src_dur = {}                   # 来源段 → 标记或资源的最短时长（秒）
    for i in lo.active:
        if i.defensive or INFO.system_of(i.e) != build.system:
            continue
        hs = lo.host_shares(i)
        es = INFO.entries_of(i.e)
        if not es:
            continue
        if 'E16' in es and hs > 0:
            dodge += hs
        if 'E13' in es and hs > 0:
            sa += hs / len(es)
        segs = [x for x in es if x in ENTRY_SEG]
        for x in segs:
            if hs > 0:
                sg = ENTRY_SEG[x]
                shares[sg] = shares.get(sg, 0.0) + hs / len(segs)
                ent.setdefault(sg, {})
                ent[sg][x] = ent[sg].get(x, 0.0) + hs / len(segs)
        for sg, dur in chain_durations(i.e):
            if hs > 0 and dur:
                src_dur[sg] = min(src_dur.get(sg, dur), dur)
        for x in INFO.chain_entries(i.e):
            if x in ENTRY_SEG and hs > 0:
                need.add(ENTRY_SEG[x])
                ent.setdefault(ENTRY_SEG[x], {}).setdefault(x, 0.0)
                for sg in {ENTRY_SEG[y] for y in segs}:
                    if sg != ENTRY_SEG[x]:
                        consume.setdefault(ENTRY_SEG[x], set()).add(sg)
    keys = {sg: max(d, key=lambda x: (d[x], x)) for sg, d in ent.items() if d}
    # SA 入口的效果是体系主力（不少于其他连段份额的一半）时，按 B 段计：SA 要行动力，B 系命中多、回得最快
    if sa >= SECONDARY_MIN and sa >= 0.5 * max(shares.values(), default=0.0):
        shares['B'] = shares.get('B', 0.0) + sa
    return shares, need, dodge, keys, consume, src_dur


def chain_durations(e):
    """效果所需标记或资源的来源段与时长：[(来源段, 秒)]。"""
    h = INFO.host(e)
    p = h['params']
    mids = [c.get('id') for c in h['conditions'] if c['type'] == 'target_mark']
    if p.get('consume_mark'):
        mids.append(p['consume_mark'])
    out = [(ENTRY_SEG[x['entry']], float(am.get('duration') or 0)) for m in mids for x, am in INFO.mark_sources(m)
           if x.get('entry') in ENTRY_SEG]
    if p.get('consume_resource'):
        out += [(ENTRY_SEG[x['entry']], float(x['params']['gain_resource'].get('duration') or 0))
                for x in INFO.resource_sources(p['consume_resource']) if x.get('entry') in ENTRY_SEG]
    return out


def cycle_seconds(segs):
    return sum(combos.ACTIONS[a]['ticks'] for sg in segs for a in SEG[sg]) / TPS


@lru_cache(maxsize=None)
def rule_rotation(name):
    """原规则组成的轮换（份额最多的主连段两次、其余一次）：(各段, 是否闪避, 关键入口)。"""
    b = next(x for x in FULL if x.name == name)
    shares, need, dodge, keys, consume, src_dur = composition(b)
    if not shares and need:
        shares = {k: 0.0 for k in need}
    if not shares:
        return ('B',), False, ()
    # 份额相同时先取不耗行动力、基线高的连段
    pref = ['B', 'AEX', 'A', 'C', 'AIR', 'RUSH']
    main = max(shares, key=lambda k: (shares[k], -pref.index(k)))
    others = sorted(k for k, v in shares.items() if k != main and v >= SECONDARY_MIN and k not in need)
    # 用主连段标记的段紧跟主连段；标记、资源的来源段放最后，循环时紧接着主连段兑现
    after_main = sorted(consume.get(main, set()) & set(others))
    sec = after_main + [k for k in others if k not in after_main] + [k for k in sorted(need - {main}) if k not in others]
    if 'A' in sec and 'AEX' in sec:
        sec.remove('A')
    # 迅冲斩耗 800 行动力：轮换里没有 B 系时加一段 B 系攒行动力（B 系命中多、回得快）
    if 'RUSH' in (main, *sec) and 'B' not in (main, *sec):
        sec = sec + ['B']
    segs = (main, main) + tuple(sec)
    # 标记、资源的来源在次连段时，主连段打两次一轮会超过标记（资源）时长的，主连段只打一次
    if any(sg != main and sg in segs and cycle_seconds(segs) > dur for sg, dur in src_dur.items()):
        segs = (main,) + tuple(sec)
    ents = tuple(keys[sg] for sg in dict.fromkeys(segs) if sg in keys)
    return segs, dodge >= DODGE_MIN, ents


def key_of(segs, dodge, ents=()):
    if len(set(segs)) == 1 and not dodge:
        return segs[0]
    return '+'.join(segs) + ('+闪避' if dodge else '') + ('｜' + '+'.join(ents) if ents else '')


def b_is_main(segs):
    """B 段打得最多（含并列）时算主连段，B 段算「轮换中」（作者 2026-12-09）。"""
    n = {sg: segs.count(sg) for sg in segs}
    return 'B' in n and n['B'] == max(n.values())


def register(segs, dodge, ents):
    key = key_of(segs, dodge, ents)
    if key in P.STYLE:
        return key
    cycle = [a for sg in segs for a in SEG[sg]]
    ticks = sum(combos.ACTIONS[a]['ticks'] for a in cycle)
    window = int(ticks / TPS + 0.999) + 2
    # 轮换中：最近 window 秒内各段的关键入口都触发过（用已有条件 recent_entry 组合，不需要新原语）
    keys = list(ents) + (['E16'] if dodge else [])
    # 另要求当前招式属于轮换里的连段（C 段、迅冲段里也打 A 系），插进别的连段不算
    # B 系基线最高：主连段不是 B 时，轮换里的 B 段按 B 系定值，不算「轮换中」
    seg_fams = []
    b_main = b_is_main(segs)
    for sg in segs:
        for f in [SEG_FAM[sg]] + (['A'] if sg in ('C', 'RUSH') else []):
            if f not in seg_fams and not (f == 'B' and not b_main):
                seg_fams.append(f)
    fam = ('+'.join(keys) + f'@{window}#' + ','.join(seg_fams)) if len(set(segs)) > 1 or dodge else SEG_FAM[segs[0]]
    reserve = 800 if 'RUSH' in segs else 400 if 'AIR' in segs else 0
    kw = dict(cycle=cycle, sa_reserve=reserve)
    if 'AIR' in segs:
        kw['p_move'] = 0.4
    if 'RUSH' in segs:
        kw.update(p_far=0.5, p_move=0.6)
    if dodge:
        kw['dodge_every'] = 4.0
    combo = 'rot:' + key
    name = '、'.join(SEG_NAME[sg] for sg in segs) + ('，每 4 秒闪避' if dodge else '')
    combos.COMBOS[combo] = (name, combos.P(**kw))
    ROT_SEGS[combo] = (tuple(segs), bool(dodge))
    P.register_style(key, name, combo, fam)
    return key


def arrange(first, cnt, consume, need):
    """一种段落组合的出招顺序：先打 first，用它标记的段紧跟，来源段放最后；同一段连着打 cnt 次。"""
    rest = [k for k in sorted(cnt) if k != first]
    after = [k for k in rest if k in consume.get(first, set())]
    last = [k for k in rest if k in need and k not in after]
    mid = [k for k in rest if k not in after and k not in last]
    out = []
    for k in [first] + after + mid + last:
        out += [k] * cnt[k]
    return tuple(out)


def candidates(build):
    """候选手法：本体系各段组成的轮换（主连段为打得最多的任一段、各段打 1–2 次、含不含 B 段、含不含闪避），
    另加 16 套标准连招。返回 [('rot', (各段, 闪避, 关键入口)) 或 ('std', 连招)]。"""
    shares, need, dodge, keys, consume, src_dur = composition(build)
    segs = {k for k, v in shares.items() if v >= SECONDARY_MIN} | set(need)
    if shares:
        segs.add(max(shares, key=lambda k: shares[k]))
    # 标准连招：不带特殊设定、能打到本体系全部关键入口的才算（作者 2026-12-09）
    req = {keys[sg] for sg in segs if sg in keys}
    out = [('std', c) for c in STD_COMBOS
           if req <= {ACTION_ENTRY.get(a) for a in combos.COMBOS[c][1]['cycle']}]
    if not segs:
        return out
    for with_b in ([False, True] if 'B' not in segs else [False]):
        S = sorted(segs | ({'B'} if with_b else set()))
        for counts in itertools.product([1, 2], repeat=len(S)):
            cnt = dict(zip(S, counts))
            top = max(counts)
            for first in [k for k in S if cnt[k] == top]:
                order = arrange(first, cnt, consume, need)
                ents = tuple(keys[sg] for sg in dict.fromkeys(order) if sg in keys)
                for dd in ([False, True] if dodge >= DODGE_MIN else [False]):
                    if len(set(order)) == 1 and len(order) > 1 and not dd:
                        continue                  # 只有一段时，打两次与打一次是同一种手法
                    out.append(('rot', (order, dd, ents)))
    seen, uniq = set(), []
    for kind, x in out:
        k = (kind, x if kind == 'std' else key_of(*x))
        if k not in seen:
            seen.add(k)
            uniq.append((kind, x))
    return uniq


# 带特殊设定的标准连招不作主打手法的候选：幻影剑为主（幻影剑频率加倍）、站桩受击（受击加倍、不闪避）、SA 爆发
# （评分更高）、普通玩家、参考混合
STD_SPECIAL = {'phantom', 'tank', 'sa_burst', 'casual', 'ref'}
STD_COMBOS = [c for c in combos.COMBOS if not c.startswith('rot:') and not c.startswith('std:') and c not in STD_SPECIAL]


def register_candidate(kind, x, build):
    """注册候选手法为方案手法，返回手法 key。"""
    if kind == 'rot':
        return register(*x)
    return register_std(x, build)


def register_std(combo, build):
    """标准连招当作主打手法：单一手法直接用；跨连段的按连招里的连段族与本体系的关键入口判「轮换中」。"""
    if combo in P.PURE_OF_COMBO:
        return P.PURE_OF_COMBO[combo]
    shares, need, dodge, keys, consume, src_dur = composition(build)
    cyc = combos.COMBOS[combo][1]['cycle']
    ents = tuple(dict.fromkeys(k for k in keys.values() if any(ACTION_ENTRY.get(a) == k for a in cyc)))
    key = 'std:' + combo + ('｜' + '+'.join(ents) if ents else '')
    if key in P.STYLE:
        return key
    ticks = {}
    for a in cyc:
        f = P.ACTION_FAMILY.get(a)
        if f:
            ticks[f] = ticks.get(f, 0) + combos.ACTIONS[a]['ticks']
    main = max(ticks, key=lambda f: ticks[f])
    fams = [f for f in ticks if not (f == 'B' and main != 'B')]
    if len(ticks) == 1:
        fam = main
    else:
        window = int(sum(combos.ACTIONS[a]['ticks'] for a in cyc) / TPS + 0.999) + 2
        fam = '+'.join(ents) + f'@{window}#' + ','.join(fams) if ents else main
    P.register_style(key, combos.COMBOS[combo][0], combo, fam)
    return key


def apply_windows(M):
    """「轮换中」的时限 = 一轮循环 + 2 秒，一轮按主包实测（含 SA、闪避、行动力不足改出 A1 的时间），各阶段组取最长。"""
    for key, st in list(P.STYLE.items()):
        fam = st[4]
        if not fam or '@' not in fam:
            continue
        cyc = [M.cycle[(key, g)] for g in (1, 2, 3, 4) if (key, g) in M.cycle]
        if not cyc:
            continue
        keys, window, fams = P.parse_fam(fam)
        new = '+'.join(keys) + f'@{int(max(cyc) + 0.999) + 2}#' + ','.join(fams or [])
        P.STYLE[key] = st[:4] + (new,)


def chosen(build):
    """配装的主打手法：(类型, 数据)。没有选定结果时按原规则组成轮换。"""
    c = CHOICE.get(build.name)
    if c is None:
        return 'rot', rule_rotation(build.name)
    if c['kind'] == 'std':
        return 'std', c['combo']
    return 'rot', (tuple(c['segs']), bool(c['dodge']), tuple(c['ents']))


def style_of(build):
    kind, x = chosen(build)
    return register_candidate(kind, x, build)


def system_default(sys_):
    b = next((x for x in FULL if x.system == sys_), None)
    return style_of(b) if b is not None else None


def all_styles():
    """全部成套配装的主打手法（注册轮换），按出现顺序。"""
    out = []
    for b in FULL:
        k = style_of(b)
        if k not in out:
            out.append(k)
    return out


def describe(build):
    kind, x = chosen(build)
    return x if kind == 'rot' else ((), False, ())


def simpler(build):
    """配装主打轮换的简化打法：去掉一种非主连段（或不闪避），作为「复杂手法应高于简单手法」的对照。
    只有 SEG_FAM 不同的段才算一种连段族；去掉后只剩一种连段的就是对应的单一手法（已在 16 套连招里）。"""
    kind, x = chosen(build)
    if kind != 'rot':
        return []
    segs, dodge, ents = x
    out = []
    main = segs[0]
    if dodge:
        out.append(register(segs, False, ents))
    fams = list(dict.fromkeys(SEG_FAM[sg] for sg in segs))
    for f in fams:
        if f == SEG_FAM[main]:
            continue
        rest = tuple(sg for sg in segs if SEG_FAM[sg] != f)
        if len(set(rest)) == 1 and not dodge:
            continue
        keep = tuple(k for k in ents if ENTRY_SEG.get(k) in rest)
        out.append(register(rest, dodge, keep))
    return [P.STYLE_COMBO[k] for k in dict.fromkeys(out) if P.STYLE_COMBO[k] != P.STYLE_COMBO[style_of(build)]]

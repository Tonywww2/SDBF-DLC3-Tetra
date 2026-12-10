"""把平衡调整方案写成 design_model 的输入 tools/design_model/plan_effects.json，由 export.py 套到导出数据上。

每条效果记调整前数值的倍数（按效果所在的档），而不是数值本身，体系脚本改了调整前的数值时倍数照样适用；
数值差得多了再重跑 plan_run.py。字段（写法见 tools/design_model/README.md）：
values（连段内、轮换中的倍数）、values_out（连段外的倍数）、family（连段内的判定）、window_family 与 window_out
（增益窗口与溢出窗口所属的连段族、族外比例）、overflow_base（溢出按定值手法的主包基线折算，× 平衡模型的基线输出）、
variants（按关键部件分的变体，字段同上）。

用法：python plan_export.py（先跑 plan_run.py；之后运行 tools/design_model/export.py）。
"""
import data as _data
_data.get().use_base()   # 方案按调整前的数值计算
import json
import os

import plan_report as R

P, PL, D, FULL = R.P, R.PL, R.D, R.FULL
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'design_model', 'plan_effects.json'))
WINDOW_KINDS = {'buff_window'}
TOL = 1e-6


def fam_conditions(fam):
    """连段族写法（plan.parse_fam）→ 模组的条件：combo_family、recent_entry、recent_dodge。"""
    if fam is None:
        return None
    if fam == 'DODGE':
        return [{'type': 'recent_dodge', 'seconds': P.DODGE_WINDOW}]
    if fam == 'RUSH':
        return [{'type': 'combo_family', 'families': ['RUSH'], 'seconds': P.RUSH_WINDOW}]
    if '@' not in fam:
        return [{'type': 'combo_family', 'families': [fam]}]
    keys, window, fams = P.parse_fam(fam)
    out = []
    fams = [f for f in (fams or []) if f != 'DODGE']
    if fams:
        out.append({'type': 'combo_family', 'families': fams})
    w = round(window, 1)
    for k in keys:
        out.append({'type': 'recent_dodge', 'seconds': w} if k == 'E16' else {'type': 'recent_entry', 'entry': k, 'seconds': w})
    return out


def runtime_host(e):
    """模组里并入项的数值加到并入目标（沿 merge_into 一直到不再并入的效果）。"""
    seen = set()
    while e['merge_targets'] and e['id'] not in seen:
        seen.add(e['id'])
        t = D.by_id.get(e['merge_targets'][0])
        if t is None:
            break
        e = t
    return e


def r6(x):
    return round(float(x), 6)


def fields(e, b):
    """效果在配装 b 里的方案字段（调整前数值的倍数与连段族）。"""
    h = runtime_host(e)
    merged = h is not e
    tiers = [g for g in '1234' if e['values'].get(g) is not None]
    f = {'values': {}, 'values_out': {}, 'window_out': {}, 'overflow_base': {}}
    fam = wfam = None
    for g in tiers:
        lin, outr, fam_e, wfam_e, wout, style = PL.scale(e, int(g), b)
        f['values'][g] = r6(lin)
        if merged:
            _, outr, fam, wfam, wout, style = PL.scale(h, int(g), b)
        else:
            fam, wfam = fam_e, wfam_e
        if fam is not None:
            f['values_out'][g] = r6(lin * outr)
        if not merged:
            if wfam is not None and e['kind'] in WINDOW_KINDS:
                f['window_out'][g] = r6(wout)
            if style:
                # 伤害类效果超出单次上限时都按新规则溢出（派生伤害、持续掉血、SA 追击、并入命中等）
                f['overflow_base'][g] = r6(PL.M.style_base(style, min(4, int(g))))
    if not merged:
        if fam is not None:
            f['family'] = fam_conditions(fam)
        if wfam is not None:
            f['window_family'] = fam_conditions(wfam)
    if all(abs(f['values_out'].get(g, f['values'][g]) - f['values'][g]) <= TOL for g in f['values']):
        # 连段内外相同（例如防御、计数类效果），不用判连段族
        f.pop('family', None)
        f['values_out'] = {}
    return {k: v for k, v in f.items() if v}


def trivial(f):
    return (all(abs(x - 1) <= TOL for x in f.get('values', {}).values())
            and not any(k in f for k in ('values_out', 'family', 'window_family', 'window_out', 'overflow_base')))


def differs(a, b):
    if set(a) != set(b):
        return True
    for k in a:
        if isinstance(a[k], dict):
            if set(a[k]) != set(b[k]) or any(abs(a[k][g] / max(1e-12, b[k][g]) - 1) > R.VARIANT_TOL for g in a[k]):
                return True
        elif a[k] != b[k]:
            return True
    return False


def requirement(cat, key):
    if cat == 'form':
        return {'form': key}
    if cat == 'trait':
        return {'requires_traits': [key]}
    return {'requires_improvements': [key]}


def build():
    """方案字段表：效果 id → 字段（只列和调整前不同的）；第二项为有变体的条数。"""
    ctx = R.contexts()
    var = R.variants(R.factor_rows(ctx))
    out = {}
    nvar = 0
    for e in D.effects:
        if not e.get('values'):
            continue
        bs = ctx.get(e['id']) or [None]
        sys_ = bs[0].system if bs[0] is not None else None
        sysb = [b for b in FULL if sys_ is not None and b.system == sys_]
        default = sysb[0] if sysb and sysb[0] in bs else bs[0]
        base = fields(e, default)
        variants = []
        if sys_ in var:
            cat, _, keys, _ = var[sys_]
            for b in sysb:
                if b is default or b not in bs:
                    continue
                fb = fields(e, b)
                if differs(fb, base):
                    variants.append(dict(requirement(cat, keys[b.name]), **fb))
        if variants:
            base['variants'] = variants
            nvar += 1
        if trivial(base) and not variants:
            continue
        out[e['id']] = dict(base, name=e['name'], system=D.system_of[e['id']])
    return out, nvar


def main():
    out, nvar = build()
    doc = {'note': '平衡调整方案（docs/DLC3-平衡调整方案.md）：调整前数值的倍数与连段族，由 tools/balance_sim/plan_export.py 生成，'
                   'export.py 读取。不要手改。',
           'effects': out}
    with open(OUT, 'w', encoding='utf-8') as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write('\n')
    print(f'wrote {os.path.normpath(OUT)}：{len(out)} 条效果，{nvar} 条有变体')


if __name__ == '__main__':
    main()

"""模型一：按入口参考频率复算（平衡模型第 5 节的口径），从导出的数值反推每个效果的设计输出（B/秒）与隐含 k。"""
from data import get

HPS = 4.0
M_ENTRY = {'E01': 0.637, 'E02': 0.69, 'E03': 0.69, 'E04': 1.0, 'E05': 0.69, 'E06': 0.494, 'E07': 0.494, 'E08': 0.85,
           'E09': 0.69, 'E10': 1.0, 'E11': 0.69, 'E12': 0.85, 'E16': 0.637}
PCRIT, MCRIT = 0.15, 1.5
COV_FOLLOWUP = 0.3 * 0.85 * 0.7
C2 = 0.7


def freq(inst):
    D = get()
    es = [inst.entry] + list(inst.params.get('also_entries', []))
    f = sum((D.entries[e]['frequency'] or 0) for e in es if e in D.entries)
    if inst.cooldown > 0:
        f = min(f, 1.0 / inst.cooldown)
    return f


def design_output(inst, g):
    """效果在参考频率、满层、条件成立时的设计输出（B/秒，对均衡怪）。返回 (输出, 说明)。"""
    D = get()
    G = D.groups[g]
    Dg, r, mr = G['baseline_output'], G['armor_ratio'], G['magic_resistance']
    p, v, k = inst.params, inst.value, inst.kind
    if k == 'derived_damage':
        if inst.entry is None:
            return 0.0, '跟随宿主'
        dt = p.get('settle') or {'magic': 'magic', 'physical': 'phys', 'true': 'true'}.get(p.get('damage_type', 'fire'), 'elem')
        eff = {'magic': v * (1 - mr / 100), 'phys': v - r}.get(dt, v)
        if p.get('scale_by_charge'):
            eff *= C2
        return eff * freq(inst), dt
    if k == 'merge_hit':
        if inst.entry is None:
            return 0.0, '跟随宿主'
        return v * M_ENTRY.get(inst.entry, 0.637) * freq(inst), 'merge'
    if k == 'next_hit':
        return v * M_ENTRY['E16'] * freq(inst), 'next_hit'
    if k in ('buff_window', 'vulnerable'):
        if inst.entry is None:
            return 0.0, '跟随宿主'
        up = min(1.0, float(p.get('duration', 3)) * freq(inst))
        return v * Dg * up, f'窗口覆盖 {up:.0%}'
    if k == 'conditional_bonus':
        return v * Dg, '条件按常成立'
    if k == 'sa_followup':
        return v * Dg * COV_FOLLOWUP, 'SA 三成×首击后 85%×c² 0.7'
    if k == 'armor_shred':
        up = min(1.0, float(p.get('duration', 4)) * freq(inst))
        return min(0.5, v) * r * HPS * up, f'窗口覆盖 {up:.0%}'
    if k == 'attribute':
        a = p.get('attribute', '').split(':')[-1]
        if a == 'crit_chance':
            return v * (MCRIT - 1) / (1 + PCRIT * (MCRIT - 1)) * Dg, '暴击率'
        if a == 'crit_damage':
            return v * PCRIT / (1 + PCRIT * (MCRIT - 1)) * Dg, '暴伤'
        if a == 'slashblade_damage':
            return v * Dg, '拔刀剑伤害系数'
        if a in ('fire_damage', 'cold_damage'):
            return v / G['reference_attack'] * HPS, '每击元素'
        if a == 'armor_pierce':
            return min(v / G['reference_attack'], r) * HPS, '护甲穿透'
        if a == 'armor_shred':
            return v * r * HPS, '护甲撕裂'
        if a == 'ap_gain_percentage':
            return 0.3 * v * Dg, '行动力'
        return 0.0, '功能或防御'
    return 0.0, ''

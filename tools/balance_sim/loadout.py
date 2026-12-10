"""按 LoadoutParser 的规则把一套配装汇总成效果实例（同名按份额相加、并入、修正、上限组）。"""
import copy
import json
import os

from data import PART_SLOT, HONE_LEVEL, get

# 平衡调整方案（plan.Plan）：打开后按新口径缩放数值，连段增强类效果带连段族
PLAN = None


class Inst:
    def __init__(self, e):
        self.e = e
        self.id = e['id']
        self.kind = e['kind']
        self.entry = e.get('entry')
        self.cooldown = float(e.get('cooldown') or 0)
        self.first_hit_only = e.get('first_hit_only', True)
        self.conditions = e['conditions']
        self.params = copy.deepcopy(e['params'])
        self.tier = 0
        self.shares = 0.0
        self._v = 0.0
        self.fam = None
        self.out = 1.0
        self.wfam, self.wout, self.style = None, 1.0, None
        self._vo = 0.0          # 连段外数值的合计（导出数据带 values_out 时）
        self.ob = None          # 溢出折算的基线倍数（导出数据的 overflow_base）
        self.merged = []
        self.sources = []

    def add(self, tier, shares, value, src, value_out=None):
        self.tier = max(self.tier, tier)
        self.shares += shares
        self._v += value
        self._vo += value if value_out is None else value_out
        self.sources.append(src)

    def scale(self, f):
        self._v *= f
        self._vo *= f

    # 方案口径：连段增强类效果在所属连段族之外按 out 折算（Inst.CTX 为正在跑的 Sim）
    CTX = None

    @property
    def value(self):
        if self.fam is not None and Inst.CTX is not None and not Inst.CTX.in_family(self.fam):
            return self._v * self.out
        return self._v

    @value.setter
    def value(self, x):
        self._v = x

    @property
    def defensive(self):
        return bool(self.e.get('defensive'))

    def __repr__(self):
        return f'<{self.id} t{self.tier} s{self.shares:.2f} v{self.value:.4f}>'


class Build:
    """一套配装。parts：部件 → 词条 key；imps：[(改造 key, 件数)]，打磨线自动按阶段组取等级；
    sets：纹样 → 件数；items：饰品（含「物品#变体」）；form：猎首刀式。"""

    def __init__(self, name, system, parts=None, imps=None, hones=None, sets=None, items=None, form=None,
                 sockets=None, note=''):
        self.name = name
        self.system = system
        self.parts = parts or {}
        self.imps = imps or []
        self.hones = hones or []
        self.sets = sets or {}
        self.items = items or []
        self.form = form
        self.sockets = sockets or []
        self.note = note


_TRAIT_SHARE = None


def trait_share_types():
    global _TRAIT_SHARE
    if _TRAIT_SHARE is None:
        d = json.load(open(os.path.join(get().root, 'material_traits.json'), encoding='utf-8'))
        _TRAIT_SHARE = {}
        for m in d['materials']:
            for t in m['traits']:
                _TRAIT_SHARE.setdefault(t['trait'], t['share'])
    return _TRAIT_SHARE


class Loadout:
    def pv(self, e, tier, g):
        """效果数值；方案口径下乘连段内的数值比（按效果所在档的阶段组）。导出数据已含方案时按配装选定的变体取值。"""
        if PLAN is None:
            v = self.tuning(e).get('values', {}).get(str(tier))
            return None if v is None else float(v)
        v = get().value(e, tier)
        if v is None:
            return v
        return v * PLAN.scale(e, min(4, max(1, int(g))), self.build)[0]

    def pvo(self, e, tier):
        """连段外数值（导出数据的 values_out，没有时同连段内）；方案口径下不用。"""
        if PLAN is not None:
            return None
        t = self.tuning(e)
        v = (t.get('values_out') or t.get('values') or {}).get(str(tier))
        return None if v is None else float(v)

    def tuning(self, e):
        """导出数据按关键部件分的变体：配装装着变体的部件时用变体，否则用效果本身（与模组的 LoadoutParser 一致）。"""
        cache = self.__dict__.setdefault('_tuning', {})
        if e['id'] in cache:
            return cache[e['id']]
        b = self.build
        keys = [k for k, _ in b.imps] + list(b.hones) + list(b.sockets)
        out = e
        for v in e.get('variants') or []:
            if 'form' in v:
                ok = v['form'] == b.form
            elif v.get('requires_traits'):
                ok = all(t in set(b.parts.values()) for t in v['requires_traits'])
            else:
                ok = any(k.startswith(r) for r in v.get('requires_improvements', []) for k in keys)
            if ok:
                out = v
                break
        cache[e['id']] = out
        return out

    def __init__(self, build, g):
        D = get()
        self.build = build
        self.g = g
        by_id = {}
        trait_ids = set(build.parts.values())
        items = list(build.items)
        lv = {'imp': g}

        def allowed(e):
            p = e['params']
            if 'requires_items' in p:
                ok = False
                for want in p['requires_items']:
                    if want.endswith('*'):
                        ok |= any(c.startswith(want[:-1]) for c in items)
                    else:
                        ok |= want in items
                if not ok:
                    return False
            if 'requires_traits' in p and not all(t in trait_ids for t in p['requires_traits']):
                return False
            if 'requires_improvements' in p:
                keys = [k for k, _ in build.imps] + list(build.hones) + list(build.sockets)
                if not any(k.startswith(r) for r in p['requires_improvements'] for k in keys):
                    return False
            if 'form' in p:
                return p.get('default_form', False) if build.form is None else p['form'] == build.form
            return True

        st = trait_share_types()
        for part, trait in build.parts.items():
            slot = PART_SLOT[part]
            kind = st.get(trait, 'offense')
            part_shares = D.slot_shares[slot][kind]
            for e in D.by_trait.get(trait, []):
                if e.get('slots') and slot not in e['slots']:
                    continue
                if not allowed(e):
                    continue
                v = self.pv(e, g, g)
                if v is None:
                    continue
                k = part_shares / e['share'] if e.get('share') else 1
                vo = self.pvo(e, g)
                by_id.setdefault(e['id'], Inst(e)).add(g, part_shares if e.get('share') else 0, v * k, f'{part}:{trait}',
                                                       None if vo is None else vo * k)
        single = {}
        imps = [(k, n, g, False) for k, n in build.imps] + [(k, 1, HONE_LEVEL[g], True) for k in build.hones]
        imps += [(k, 1, g, False, i) for i, k in enumerate(build.sockets)]
        for rec in imps:
            key, weight, level = rec[0], rec[1], rec[2]
            piece = rec[4] if len(rec) > 4 else None
            for e in D.by_imp.get(key, []):
                if not allowed(e):
                    continue
                per_level = e['params'].get('per_level', False)
                tier = min(level, 4) if per_level else level
                v = self.pv(e, tier, tier)
                if v is None:
                    continue
                vo = self.pvo(e, tier)
                if per_level:
                    v *= level
                    vo = None if vo is None else vo * level
                if e['params'].get('single_per_body') and piece is not None:
                    k2 = e['id'] if e.get('defensive') else '*'
                    chosen = single.setdefault(k2, piece)
                    if chosen != piece:
                        continue
                nom = (e.get('share') or 0) * weight * (level if per_level else 1)
                by_id.setdefault(e['id'], Inst(e)).add(tier, nom, v * weight, key, None if vo is None else vo * weight)
        for it in items:
            for e in D.by_item.get(it, []):
                if not allowed(e):
                    continue
                v = self.pv(e, g, g)
                if v is None:
                    continue
                by_id.setdefault(e['id'], Inst(e)).add(g, e.get('share') or 0, v, it, self.pvo(e, g))
        for key, pieces in build.sets.items():
            defs = list(D.by_set.get(key, [])) + list(D.by_set.get('*', []))
            for e in defs:
                if pieces + 1e-9 < e['source'].get('pieces', 0) or not allowed(e):
                    continue
                v = self.pv(e, g, g)
                if v is None:
                    continue
                by_id.setdefault(e['id'], Inst(e)).add(g, e.get('share') or 0, v, f'set:{key}x{pieces}', self.pvo(e, g))
        layers = sum(len(i.sources) for i in by_id.values() if i.params.get('curse_layer'))
        if layers:
            for i in by_id.values():
                cs = i.params.get('curse_scale')
                if cs:
                    f = (cs.get('base', 7) + cs.get('per', 10) * layers) / cs.get('base', 7)
                    i.scale(f)
                    i.shares *= f
        pending = [i for i in by_id.values() if i.e['merge_targets']]
        for i in pending:
            ts = i.e['merge_targets']
            if not any(t in by_id for t in ts) and i.params.get('host_if_absent'):
                host = D.by_id.get(ts[0])
                if host:
                    by_id[host['id']] = Inst(host)
                    by_id[host['id']].tier = i.tier
        merged_away = []
        self.orphans = []
        for i in pending:
            if not any(t in by_id and by_id[t] is not i for t in i.e['merge_targets']):
                self.orphans.append(i)
            for t in i.e['merge_targets']:
                into = by_id.get(t)
                if into is not None and into is not i:
                    into._v += i._v
                    into._vo += i._vo
                    into.tier = max(into.tier, i.tier)
                    into.merged.append(i)
                    if 'merge_params' in i.params and not i.conditions:
                        into.params.update(copy.deepcopy(i.params['merge_params']))
                    break
            merged_away.append(i)
        for i in by_id.values():
            if 'cap_value' in i.params:
                i._v = min(i._v, i.params['cap_value'])
                i._vo = min(i._vo, i.params['cap_value'])
        groups = {}
        for i in by_id.values():
            if i in merged_away or 'cap_group' not in i.params:
                continue
            gr = groups.setdefault(i.params['cap_group'], [0.0, float('inf')])
            gr[0] += i.value
            if 'group_cap' in i.params:
                gr[1] = min(gr[1], i.params['group_cap'])
        for i in by_id.values():
            if i in merged_away or 'cap_group' not in i.params:
                continue
            gr = groups[i.params['cap_group']]
            if gr[0] > gr[1] and gr[0] > 0:
                i.scale(gr[1] / gr[0])
        self.by_id = by_id
        self.merged_away = merged_away
        self.modifiers = {}
        self.after = {}
        self.by_entry = {}
        self.passives = []
        for i in by_id.values():
            if i in merged_away:
                continue
            p = i.params
            if i.kind == 'modifier':
                k = p['target'] + '.' + p['param']
                self.modifiers[k] = self.modifiers.get(k, 0) + p['add'] * i.value
            for a in p.get('after', []):
                self.after.setdefault(a, []).append(i)
            if i.kind == 'active' or i.entry in (None, 'E20'):
                self.passives.append(i)
            else:
                self.by_entry.setdefault(i.entry, []).append(i)
                for also in p.get('also_entries', []):
                    self.by_entry.setdefault(also, []).append(i)
        self.active = [i for i in by_id.values() if i not in merged_away]
        if PLAN is not None:
            for i in by_id.values():
                i.conditions = PLAN.conditions_of(i.e)
            for i in self.active:
                _, i.out, i.fam, i.wfam, i.wout, i.style = PLAN.scale(i.e, min(4, max(1, i.tier or g)), build)
        else:
            # 导出数据已含平衡调整方案：连段族是条件列表（combo_family、recent_entry、recent_dodge），与模组一致
            for i in self.active:
                t = self.tuning(i.e)
                tier = str(min(4, max(1, i.tier or g)))
                if t.get('family') and 'values_out' in t and i._v:
                    i.fam, i.out = list(t['family']), i._vo / i._v
                if t.get('window_family'):
                    i.wfam = list(t['window_family'])
                    i.wout = float((t.get('window_out') or {}).get(tier, 0.0))
                if (t.get('overflow_base') or {}).get(tier):
                    i.ob = float(t['overflow_base'][tier])

    def modifier(self, target, param):
        return self.modifiers.get(target + '.' + param, 0.0)

    def at(self, entry):
        return self.by_entry.get(entry, [])

    def attr(self, name):
        """属性词条合计（attribute 原语，按属性 id 的最后一段）。"""
        tot = 0.0
        for i in self.active:
            if i.kind == 'attribute' and i.params.get('attribute', '').split(':')[-1] == name:
                tot += i.value
        return tot

    def offense_shares(self):
        """本配装的输出份额合计（含并入项；打磨线按等级计，诅咒层按换算后的份额）。"""
        return sum(i.shares for i in self.by_id.values() if not i.defensive and i not in self.orphans)

    def host_shares(self, inst):
        """效果连同并入它的各项的份额。"""
        return inst.shares + sum(m.shares for m in inst.merged)

    def defense_shares(self):
        return sum(i.shares for i in self.by_id.values() if i.defensive and i not in self.orphans)

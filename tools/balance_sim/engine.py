"""逐刻事件模拟：按 EffectRuntime／EffectKinds／Settlement 的规则结算一套配装在一段连招里的伤害与承伤。

单位：伤害以 B（出招时拔刀剑攻击面板）计，玩家生命以最大生命计。护甲按平衡模型的口径折成每击固定扣 r × B，
单击至少保留 20%（主包护甲减伤上限 80%）。
"""
import heapq

import combos
import loadout as _lo
from plan import ACTION_FAMILY, FAMILIES, DODGE_WINDOW, RUSH_WINDOW, parse_fam
import math
import random

from combos import (ACTIONS, SA, SUPER, VOLLEY, RANKS, ENV_DEFAULTS, BREAK_BURST, FALLBACK,
                    AP_REGEN_PER_TICK, AP_HIT, AP_HIT_RATIO, AP_DODGE_COST, AP_DODGE_GAIN, AP_SA_COST, AP_SUPER_COST)
from data import get
from enemies import MR_CAP

PASSIVE = {'attribute', 'defense', 'merge_hit', 'active', 'modifier', 'conditional_bonus', 'sa_followup', 'mark_dot',
           'gain_on_eat', 'periodic_heal', 'water_affinity', 'periodic_shield', 'scavenge', 'xp_repair',
           'looting_chance', 'periodic_block', 'night_vision', 'heal_penalty', 'piglin_neutral', 'effect_shorten'}
HIT_ENTRIES = {f'E{n:02d}' for n in range(1, 13)}
TPS = 20
NEVER = -10 ** 9
BASE_CRIT_C, BASE_CRIT_M = 0.15, 1.5
ARMOR_FLOOR = 0.2


def sec(p, key, default):
    return int(round(float(p.get(key, default)) * TPS))


class Target:
    def __init__(self, idx, hp, r, mr, boss):
        self.idx, self.hp, self.maxhp, self.r, self.mr, self.boss = idx, hp, hp, r, mr, boss
        self.alive = True
        self.marks = {}
        self.vuln, self.vuln_until, self.vuln_src = 0.0, NEVER, None
        self.shred, self.shred_until, self.shred_src = 0.0, NEVER, None
        self.shred_over = (0.0, NEVER, None)
        self.burn_until = NEVER
        self.effects = {}
        self.control = {}
        self.dots = set()
        self.air_until = NEVER

    def stacks(self, mid, now):
        m = self.marks.get(mid)
        return m['stacks'] if m and m['until'] > now else 0

    def try_control(self, kind, interval, now):
        if self.control.get(kind, NEVER) > now:
            return False
        self.control[kind] = now + interval
        return True


class Sim:
    def __init__(self, lo, stage, combo, enemy, env, seed=1, seconds=120, hp=None, break_at=None):
        D = get()
        self.D, self.lo, self.st = D, lo, stage
        self.g = stage['g']
        self.cp, self.en = combo, enemy
        self.env = dict(ENV_DEFAULTS)
        self.env.update(env)
        self.rng = random.Random(seed)
        self.end = int(seconds * TPS)
        self.now = 0
        self.q = []
        self.qseq = 0
        self.ledger = {}
        self.ledger_out = {}       # 方案口径：其中按连段外数值结算的部分
        self.fired_at = {}
        self.dmg = 0.0
        self.dmg_window = 0.0
        self.break_at = None if break_at is None else int(break_at * TPS)
        self.break_end = None
        # 玩家状态
        self.cd, self.windows, self.res, self.res_last = {}, {}, {}, {}
        self.armed, self.next_hits, self.fired_action, self.fired_sa = [], [], set(), {}
        self.sa_id, self.sa_tick, self.sa_charge, self.sa_first, self.sa_follow = 0, NEVER, 0.0, False, False
        self.charge_floor, self.charge_floor_until, self.charge_storage, self.charge_storage_until = 0.0, NEVER, 0.0, NEVER
        self.last_kill = self.last_dodge = self.last_hostile = self.last_move = NEVER
        self.last_entry, self.last_attacker = {}, None
        self.last_melee = (None, 0.0, NEVER)
        self.ap_max = combos.AP_MAX
        # 开战时的行动力取半次 SA 的量，近似持续作战的平均（不计开战满行动力的额外 SA）
        self.ap, self.sa_count, self.kills, self.kill_ticks = 0.5 * self.cost(AP_SA_COST), 0, 0, []
        self.ap_spent = 0.0
        self.action, self.action_air, self.crouch = None, False, False
        self.self_vuln, self.self_vuln_until = 0.0, NEVER
        # 承伤
        self.raw_in = self.net_in = self.healed = 0.0
        self.shield, self.shield_until, self.guards, self.block_ready = 0.0, NEVER, {}, 0
        self.periodic_next = {}
        self.entry_count = {}
        self.ref_atk = D.groups[self.g]['reference_attack']
        # 方案口径：当前连段族（最近一次连段招式），以及各连段族的伤害、直击、SA、幻影剑计数（算连段内比例）
        self.cur_fam = None
        self.phi = {f: dict(dmg=0.0, hit=0, sa=0, volley=0) for f in FAMILIES}
        self.phi_tot = dict(dmg=0.0, hit=0, sa=0, volley=0)
        self.fam_ticks = {}
        self.fam_last = {}
        _lo.Inst.CTX = self
        self.refresh_attrs()
        a = (lambda n: lo.attr(n)) if lo else (lambda n: 0.0)
        self.max_health = a('max_health')
        self.player_mr = a('magic_resistance')
        # 目标
        r = stage['armor_ratio'] * enemy.get('r_mult', 1.0)
        mr = min(MR_CAP, stage['magic_resistance'] + enemy.get('mr_add', 0))
        self.tr, self.tmr = r, mr
        self.hp_unit = hp
        self.targets = [self.spawn(i) for i in range(enemy['count'])]

    # ------------------------------------------------------------------ 基础
    def spawn(self, idx):
        hp = float('inf') if self.hp_unit is None else self.hp_unit
        return Target(idx, hp, self.tr, self.tmr, self.en['boss'])

    def at(self, tick, fn):
        self.qseq += 1
        heapq.heappush(self.q, (tick, self.qseq, fn))

    def ready(self, key):
        return self.cd.get(key, NEVER) <= self.now

    def start_cd(self, key, seconds):
        if seconds > 0:
            self.cd[key] = self.now + int(round(seconds * TPS))

    def main(self):
        for t in self.targets:
            if t.alive:
                return t
        return None

    def alive(self):
        return [t for t in self.targets if t.alive]

    def others(self, t, n):
        return [o for o in self.alive() if o is not t][:max(0, n)]

    def book(self, key, amount):
        if amount:
            self.ledger[key] = self.ledger.get(key, 0.0) + amount
            if self.lo is not None and _lo.PLAN is not None:
                i = self.lo.by_id.get(key)
                if i is not None and i.fam is not None and not self.in_family(i.fam):
                    self.ledger_out[key] = self.ledger_out.get(key, 0.0) + amount

    def in_family(self, fam):
        if isinstance(fam, list):
            # 导出数据的连段族：条件列表，全部成立为连段内（与模组 engine/Families 一致）
            for c in fam:
                t, w = c['type'], c.get('seconds')
                if t == 'combo_family':
                    if w is None:
                        ok = self.cur_fam in c['families']
                    else:
                        ok = any(self.now - self.fam_last.get(f, NEVER) <= w * TPS for f in c['families'])
                elif t == 'recent_entry':
                    ok = self.now - self.last_entry.get(c['entry'], NEVER) <= w * TPS
                elif t == 'recent_dodge':
                    ok = self.now - self.last_dodge <= w * TPS
                else:
                    ok = False
                if not ok:
                    return False
            return True
        if fam == 'DODGE':
            return self.now - self.last_dodge <= DODGE_WINDOW * TPS
        if fam == 'RUSH':
            return self.now - self.fam_last.get('RUSH', NEVER) <= RUSH_WINDOW * TPS
        if '@' in fam:
            # 轮换：最近 window 秒内各段都出过招（闪避段看最近一次闪避）
            keys, window, fams = parse_fam(fam)
            if fams and self.cur_fam not in fams:
                return False
            for k in keys:
                last = self.last_dodge if k == 'E16' else self.last_entry.get(k, NEVER)
                if self.now - last > window * TPS:
                    return False
            return True
        return self.cur_fam == fam

    def refresh_attrs(self):
        """属性词条合计；方案口径下随连段族变化，每次出招时重算。"""
        a = (lambda n: self.lo.attr(n)) if self.lo else (lambda n: 0.0)
        self.crit_c = BASE_CRIT_C + a('crit_chance')
        self.crit_m = BASE_CRIT_M + a('crit_damage')
        self.sb_dmg = a('slashblade_damage')
        self.fire_hit = (a('fire_damage') + a('cold_damage')) / self.ref_atk
        self.pierce = a('armor_pierce') / self.ref_atk
        self.shred_attr = a('armor_shred')
        self.mpen = a('magic_penetration')
        self.ap_gain = a('ap_gain_percentage')

    def count_phi(self, key, amount=1):
        self.phi_tot[key] += amount
        for f in self.phi:
            if self.in_family(f):
                self.phi[f][key] += amount

    def watch(self, fam):
        """另统计某个连段族（轮换）的连段内比例。"""
        self.phi.setdefault(fam, dict(dmg=0.0, hit=0, sa=0, volley=0))

    def resource(self, rid):
        r = self.res.get(rid)
        if not r:
            return 0
        if 0 < r['until'] <= self.now:
            del self.res[rid]
            return 0
        return r['amount']

    def add_resource(self, rid, amount, mx, duration):
        r = self.res.setdefault(rid, dict(amount=0, until=0))
        if 0 < r['until'] <= self.now:
            r['amount'] = 0
        r['amount'] = max(0, min(mx, r['amount'] + amount))
        r['until'] = self.now + duration if duration > 0 else 0
        return r['amount']

    def consume_resource(self, rid, amount=0):
        have = self.resource(rid)
        used = have if amount <= 0 else min(have, amount)
        if used > 0:
            self.res[rid]['amount'] -= used
            if self.res[rid]['amount'] <= 0:
                del self.res[rid]
        return used

    def damage_bonus(self, direct=True):
        tot, parts = 0.0, {}
        for k, (v, until, fam, out, direct_only) in list(self.windows.items()):
            if until <= self.now:
                del self.windows[k]
            elif direct_only and not direct:
                continue
            else:
                if fam is not None and not self.in_family(fam):
                    v *= out
                tot += v
                k = k.split('#')[0]
                parts[k] = parts.get(k, 0) + v
        return tot, parts

    def add_window(self, key, bonus, ticks, fam=None, out=1.0, direct_only=False):
        """全伤害窗口；方案口径下带连段族时，族外按 out 折算；direct_only 只加成直击。"""
        self.windows[key] = (bonus, self.now + ticks, fam, out, direct_only)

    def hp_sample(self):
        if self.rng.random() < self.env['p_low']:
            return self.rng.uniform(0.1, 0.5)
        return self.rng.uniform(0.5, 1.0)

    def rank_ok(self, need):
        lvl = RANKS.index(need)
        if lvl <= RANKS.index('A'):
            return True
        return self.rng.random() < self.cp['rank'].get(need, 0.0)

    # ------------------------------------------------------------------ 条件
    def cond(self, c, target, source=None):
        t, now = c['type'], self.now
        if t == 'target_burning':
            return target is not None and target.burn_until > now
        if t == 'target_mark':
            return target is not None and target.stacks(c['id'], now) >= c.get('min', 1)
        if t == 'player_resource':
            return self.resource(c['id']) >= c.get('min', 1)
        if t == 'crouching':
            return self.crouch
        if t == 'rank':
            return self.rank_ok(c['min'])
        if t == 'in_water_or_rain':
            return self.env['wet']
        if t == 'target_airborne':
            return target is not None and target.air_until > now and not target.boss
        if t == 'player_airborne':
            return self.action_air
        if t == 'low_health':
            return self.hp_sample() < c['below']
        if t == 'night':
            return self.env['night']
        if t == 'on_cooldown':
            return not self.ready(c['id'])
        if t == 'recent_effect':
            # 方案新增条件：某效果最近 seconds 秒内触发过
            return now - self.fired_at.get(c['id'], NEVER) <= c['seconds'] * TPS
        if t == 'any':
            return any(self.cond(x, target, source) for x in c['conditions'])
        if t == 'source_melee':
            return source == 'melee'
        if t == 'sa_recent':
            return now - self.sa_tick <= c['seconds'] * TPS
        if t == 'target_effects':
            return target is not None and self.count_effects(target, c['effects']) >= c.get('min', 1)
        if t == 'health_above':
            return self.hp_sample() >= c['min']
        if t == 'chance_attribute':
            name = c['attribute'].split(':')[-1]
            v = self.crit_c if name == 'crit_chance' else (self.lo.attr(name) if self.lo else 0)
            return self.rng.random() < v * c.get('scale', 1)
        if t == 'recent_kill':
            return now - self.last_kill <= c['seconds'] * TPS
        if t == 'recent_dodge':
            return now - self.last_dodge <= c['seconds'] * TPS
        if t == 'recent_entry':
            return now - self.last_entry.get(c['entry'], NEVER) <= c['seconds'] * TPS
        if t == 'food_level':
            return self.env['food'] >= c.get('min', 1)
        if t == 'nearby_enemies':
            return target is not None and len(self.alive()) >= c.get('min', 1)
        if t == 'target_far':
            return target is not None and self.rng.random() < self.cp['p_far']
        if t == 'durability_above':
            return self.env['durability'] >= c['min']
        if t == 'moved_recently':
            return now - self.last_move <= c['seconds'] * TPS or self.rng.random() < self.cp['p_move']
        if t == 'target_last_attacker':
            return (target is not None and self.last_attacker == target.idx
                    and now - self.last_hostile <= c['seconds'] * TPS)
        if t == 'recent_hostile_hit':
            return now - self.last_hostile <= c['seconds'] * TPS
        if t == 'has_shield':
            return self.shield > 0 and self.shield_until > now
        if t == 'target_within':
            return target is not None
        if t == 'solo_enemy':
            return len(self.alive()) == 1
        if t == 'light_below':
            return self.env['dark']
        if t == 'hp_after_hit_below':
            return self.hp_sample() < c['below']
        if t == 'boss':
            return target is not None and target.boss
        if t == 'not_boss':
            return target is not None and not target.boss
        return False

    def conds(self, inst, target, source=None):
        return all(self.cond(c, target, source) for c in inst.conditions)

    def count_effects(self, target, names):
        return sum(1 for n in names if target.effects.get(n, NEVER) > self.now)

    # ------------------------------------------------------------------ 入口
    def fire(self, entry, target, source=None):
        if entry == 'E01' or entry not in HIT_ENTRIES or ('cnt:' + entry) not in self.fired_action:
            self.entry_count[entry] = self.entry_count.get(entry, 0) + 1
            if entry in HIT_ENTRIES:
                self.fired_action.add('cnt:' + entry)
        if not self.lo:
            return
        for inst in self.lo.at(entry):
            if inst.kind in PASSIVE:
                continue
            arm = float(inst.params.get('arm_seconds', 0))
            if arm > 0 and target is None:
                if self.ready(inst.id):
                    self.armed = [a for a in self.armed if a[0].id != inst.id]
                    self.armed.append((inst, entry, self.now + int(round(arm * TPS))))
                continue
            self.try_fire(inst, entry, target, source)

    def can_pay(self, p):
        c = p.get('cost')
        if c and self.resource(c['id']) < c.get('amount', 1):
            return False
        return True

    def pay(self, p):
        c = p.get('cost')
        if c:
            self.consume_resource(c['id'], c.get('amount', 1))

    def try_fire(self, inst, entry, target, source=None):
        if not self.ready(inst.id):
            return False
        if not self.conds(inst, target, source):
            return False
        once = inst.params.get('once_per_sa', False)
        if once and self.fired_sa.get(inst.id) == self.sa_id:
            return False
        defer = bool(inst.params.get('cost', {}).get('defer'))
        if not defer and not self.can_pay(inst.params):
            return False
        if inst.first_hit_only and entry in HIT_ENTRIES:
            if inst.id in self.fired_action:
                return False
            self.fired_action.add(inst.id)
        if not self.run_kind(inst, entry, target):
            return False
        if not defer:
            self.pay(inst.params)
        if once:
            self.fired_sa[inst.id] = self.sa_id
        self.start_cd(inst.id, inst.cooldown)
        self.fired_at[inst.id] = self.now
        for nxt in self.lo.after.get(inst.id, []):
            self.try_fire(nxt, entry, target, source)
        return True

    def on_direct_hit(self, target):
        if not self.armed:
            return
        for a in list(self.armed):
            inst, entry, until = a
            if until < self.now or self.try_fire(inst, entry, target):
                if a in self.armed:
                    self.armed.remove(a)

    # ------------------------------------------------------------------ 原语
    def run_kind(self, inst, entry, target):
        k = inst.kind
        if k == 'derived_damage':
            ok = self.derived(inst, target)
        elif k == 'buff_window':
            ok = self.buff_window(inst)
        elif k == 'resource':
            ok = True
        elif k == 'mark':
            ok = target is not None
        elif k == 'shield':
            self.grant_shield(inst.value, sec(inst.params, 'duration', 5))
            ok = True
        elif k == 'heal':
            self.heal(inst.value)
            ok = True
        elif k == 'vulnerable':
            if target is None:
                return False
            if target.vuln_until <= self.now:
                target.vuln = 0
            if inst.value >= target.vuln:
                target.vuln_src = inst.id
            target.vuln = max(target.vuln, inst.value)
            target.vuln_until = max(target.vuln_until, self.now + sec(inst.params, 'duration', 4))
            ok = True
        elif k == 'armor_shred':
            ok = self.armor_shred(inst, target)
        elif k == 'next_hit':
            self.next_hits = [n for n in self.next_hits if n[0].id != inst.id]
            self.next_hits.append((inst, self.now + sec(inst.params, 'window', 1.5)))
            ok = True
        elif k == 'guard':
            self.guards[inst.id] = (inst.value, self.now + sec(inst.params, 'window', 2.5))
            ok = True
        elif k == 'retaliate_heal':
            who, amount, tick = self.last_melee
            ok = target is not None and who == target.idx and self.now - tick <= sec(inst.params, 'window', 3)
            if ok:
                self.heal_amount(amount * inst.value)
                self.last_melee = (None, 0.0, NEVER)
        elif k in ('cleanse', 'hone_progress', 'attribute_window', 'self_damage'):
            ok = True
        else:
            ok = False
        if ok:
            self.side_effects(inst, target)
        return ok

    def buff_window(self, inst):
        p = inst.params
        if 'consume_resource' in p and self.consume_resource(p['consume_resource']) <= 0:
            return False
        self.add_window(inst.id, inst.value, sec(p, 'duration', 3), inst.wfam, inst.wout)
        return True

    def armor_shred(self, inst, target):
        if target is None:
            return False
        p = inst.params
        ticks = sec(p, 'duration', 4)
        interval = sec(p, 'interval', 0)
        if interval > 0 and not target.try_control('armor_shred', interval, self.now):
            return False
        cap = float(p.get('cap', 0.5))
        if inst.value > cap:
            target.shred_over = ((inst.value - cap) * float(p.get('overflow_ratio', 0.2)), self.now + ticks, inst.id)
        if target.shred_until <= self.now:
            target.shred = 0
        target.shred = max(target.shred, min(cap, inst.value))
        target.shred_src = inst.id
        target.shred_until = max(target.shred_until, self.now + ticks)
        return True

    def side_effects(self, inst, target):
        p = inst.params
        if 'apply_mark' in p and target is not None:
            self.apply_mark(target, p['apply_mark'])
        if 'gain_resource' in p:
            r = p['gain_resource']
            rid = r['id']
            dur = sec(r, 'duration', 0)
            if dur > 0:
                dur += int(round(self.lo.modifier(rid, 'resource_duration') * TPS))
            mx = int(r.get('max', 1)) + int(round(self.lo.modifier(rid, 'resource_max')))
            interval = int(r.get('interval', 0))
            gain = int(r.get('amount', 1))
            last = self.res_last.get(rid)
            if interval > 0 and last is not None and self.now - last < interval:
                gain = 0
            else:
                self.res_last[rid] = self.now
            self.add_resource(rid, gain, mx, dur)
        if 'ignite_seconds' in p and target is not None:
            secs = float(p['ignite_seconds']) + self.lo.modifier(inst.id, 'ignite_seconds')
            target.burn_until = max(target.burn_until, self.now + int(round(secs)) * TPS)
        if 'gain_action_power' in p:
            a = p['gain_action_power']
            key = 'ap:' + inst.id
            if sec(a, 'interval', 0) <= 0 or self.ready(key):
                self.ap = min(self.ap_max, self.ap + self.ap_max * float(a.get('percent_max', 0)))
                self.start_cd(key, sec(a, 'interval', 0) / TPS)
        if 'apply_effects' in p and target is not None:
            self.apply_effects(target, p['apply_effects'])
        if 'spread_mark' in p and target is not None:
            m = p['spread_mark']
            for o in self.others(target, int(m.get('count', 2))):
                self.apply_mark(o, m)
        if 'spray_effects' in p and target is not None:
            s = p['spray_effects']
            self.apply_effects(target, s['effects'])
            for o in self.others(target, int(s.get('count', 3)) - 1):
                self.apply_effects(o, s['effects'])
        if 'charge_floor' in p:
            f = p['charge_floor']
            self.charge_floor = float(f.get('value', 0.8))
            self.charge_floor_until = self.now + sec(f, 'duration', 8)

    def apply_effects(self, target, lst):
        for o in lst:
            interval = sec(o, 'interval', 0)
            if interval > 0 and not target.try_control('effect:' + o['effect'], interval, self.now):
                continue
            target.effects[o['effect']] = max(target.effects.get(o['effect'], NEVER), self.now + sec(o, 'seconds', 3))

    def apply_mark(self, target, m):
        mid = m['id']
        mx = int(m.get('max', 1))
        dur = sec(m, 'duration', 5) + int(round(self.lo.modifier(mid, 'duration') * TPS))
        interval = int(m.get('interval', 0))
        mk = target.marks.setdefault(mid, dict(stacks=0, until=NEVER, last=NEVER, spent=False))
        if mk['until'] <= self.now:
            mk['stacks'], mk['spent'] = 0, False
        if interval > 0 and mk['last'] != NEVER and self.now - mk['last'] < interval:
            return
        mk['last'] = self.now
        mk['stacks'] = min(mx, mk['stacks'] + int(m.get('stacks', 1)))
        mk['until'] = self.now + dur
        if 'apply_effects' in m:
            self.apply_effects(target, m['apply_effects'])
        self.start_dots(target, mid)
        if mk['stacks'] >= mx and 'on_full' in m:
            full = m['on_full']
            conv = full['convert']
            del target.marks[mid]
            fd = sec(full, 'duration', 3) + int(round(self.lo.modifier(conv, 'duration') * TPS))
            target.marks[conv] = dict(stacks=1, until=self.now + fd, last=self.now, spent=False)

    def consume_mark(self, target, mid, keep=False):
        mk = target.marks.get(mid)
        if not mk or mk['until'] <= self.now or mk['spent']:
            if mk and mk['until'] <= self.now:
                del target.marks[mid]
            return 0
        if keep:
            mk['spent'] = True
        else:
            del target.marks[mid]
        return mk['stacks']

    def start_dots(self, target, mid):
        for inst in self.lo.passives:
            if inst.kind != 'mark_dot' or inst.params.get('mark') != mid:
                continue
            key = inst.id
            if key in target.dots:
                continue
            target.dots.add(key)
            p = inst.params
            interval = max(1, sec(p, 'interval', 1))
            first = [True]

            def tick(inst=inst, p=p, target=target, key=key, interval=interval, first=first):
                if not target.alive or target.stacks(mid, self.now) <= 0:
                    target.dots.discard(key)
                    return
                amt = self.settle(inst, inst.value, p.get('settle', 'elem'), target)
                self.deal(target, amt, p.get('settle', 'elem'), inst.id)
                if first[0] and 'first_effects' in p:
                    self.apply_effects(target, p['first_effects'])
                first[0] = False
                self.at(self.now + interval, tick)

            self.at(self.now + interval, tick)

    # ------------------------------------------------------------------ 结算
    def settle(self, inst, mult, settle, target):
        """Settlement.derived：单次上限按对均衡怪（该档阶段组平均）的有效伤害判，超出部分转 3 秒窗口。"""
        G = self.D.groups[max(1, inst.tier)]
        if settle == 'magic':
            eff = mult * (1 - G['magic_resistance'] / 100)
        elif settle == 'phys':
            eff = mult - G['armor_ratio']
        else:
            eff = mult
        raw = mult
        if eff > G['cap']:
            over = eff - G['cap']
            raw = {'magic': G['cap'] / (1 - G['magic_resistance'] / 100),
                   'phys': G['cap'] + G['armor_ratio']}.get(settle, G['cap'])
            self.overflow(inst, over)
        bonus, _ = self.damage_bonus(direct=False)
        cb, _ = self.cond_bonus(target, True)
        return raw * (1 + bonus + cb)

    def overflow(self, inst, over):
        G = self.D.groups[max(1, inst.tier)]
        secs = self.D.window_seconds
        ref = G['baseline_output']
        if _lo.PLAN is None and inst.ob:
            # 导出数据的溢出折算（overflow_base）：与方案口径相同，只加成直击、单独计时、族外为 0
            self.qseq += 1
            self.add_window(f'overflow:{inst.id}#{self.qseq}', over / (ref * inst.ob * secs), int(secs * TPS), inst.wfam,
                            0.0, True)
            return
        if _lo.PLAN is not None and inst.style:
            # 方案口径：溢出按定值手法的目标输出折成窗口，窗口只加成所属连段族
            # 方案口径：溢出只加成直击，按定值手法的主包基线折算；每次溢出单独计时、可叠加
            gg = min(4, max(1, inst.tier))
            ref = _lo.PLAN.M.style_base(inst.style, gg) * G['baseline_output']
            self.qseq += 1
            # 溢出窗口只在所属连段族里生效（族外为 0），防止在弱连段攒溢出、在高基线的连段里用
            self.add_window(f'overflow:{inst.id}#{self.qseq}', over / (ref * secs), int(secs * TPS), inst.wfam,
                            0.0, True)
            return
        self.add_window('overflow:' + inst.id, over / (ref * secs), int(secs * TPS))

    def r_eff(self, target):
        shred = max(target.shred if target.shred_until > self.now else 0.0, 0.0)
        r = target.r * (1 - min(0.95, shred + self.shred_attr))
        return max(0.0, r - self.pierce)

    def reduce(self, target, amount, settle):
        if settle == 'magic':
            return amount * (1 - (target.mr - self.mpen) / 100)
        if settle == 'phys':
            return max(ARMOR_FLOOR * amount, amount - self.r_eff(target))
        return amount

    def vuln(self, target):
        return target.vuln if target.vuln_until > self.now else 0.0

    def deal(self, target, amount, settle, key):
        """派生伤害打到目标：易伤 → 护甲／魔抗。"""
        if not target.alive or amount <= 0:
            return 0.0
        a = amount * (1 + self.vuln(target))
        eff = self.reduce(target, a, settle)
        self.book(key, eff)
        self.hurt(target, eff)
        return eff

    def hurt(self, target, eff, melee=False):
        self.dmg += eff
        self.count_phi('dmg', eff)
        if self.break_end is not None and self.now <= self.break_end:
            self.dmg_window += eff
        target.hp -= eff
        if target.hp <= 0 and target.alive:
            self.kill(target, melee)

    def kill(self, target, melee=False):
        target.alive = False
        self.kills += 1
        self.kill_ticks.append(self.now)
        self.last_kill = self.now
        self.fire('E19', target, 'melee' if melee else 'other')
        self.targets[target.idx] = self.spawn(target.idx)
        self.pending_walk = True

    def cond_bonus(self, target, derived):
        tot, parts = 0.0, {}
        if not self.lo:
            return tot, parts
        for inst in self.lo.passives:
            if inst.kind != 'conditional_bonus':
                continue
            p = inst.params
            if derived and p.get('direct_only'):
                continue
            if not self.conds(inst, target):
                continue
            if 'per_effect' in p:
                if target is None:
                    continue
                pe = p['per_effect']
                n = self.count_effects(target, pe['effects'])
                v = inst.value * min(n, pe.get('max', n))
            elif 'scale_by_enchant' in p:
                v = inst.value * min(1.0, self.env['looting'] / p['scale_by_enchant']['max'])
            elif 'scale_by_curse_count' in p:
                v = inst.value * min(1.0, self.env['curse_count'] / p['scale_by_curse_count'])
            elif 'scale_by_enchant_count' in p:
                v = inst.value * min(1.0, self.env['enchant_count'] / p['scale_by_enchant_count'])
            else:
                v = inst.value
            tot += v
            parts[inst.id] = v
        return tot, parts

    def derived(self, inst, target):
        if target is None or not target.alive:
            return False
        p = dict(inst.params)
        for m in inst.merged:
            if m.conditions and 'merge_params' in m.params and all(self.cond(c, target) for c in m.conditions):
                p.update(m.params['merge_params'])
        settle = p.get('settle') or {'magic': 'magic', 'physical': 'phys', 'true': 'true'}.get(
            p.get('damage_type', 'fire'), 'elem')
        mult = inst.value
        for m in inst.merged:
            if m.conditions and not all(self.cond(c, target) for c in m.conditions):
                mult -= m.value
        if 'consume_resource' in p:
            used = self.consume_resource(p['consume_resource'])
            if used <= 0 and p.get('require_resource', True):
                return False
            mult *= min(1.0, used / float(p.get('resource_max', 1)))
        if 'consume_mark' in p:
            keep = self.lo.modifier(p['consume_mark'], 'keep_on_consume') > 0
            stacks = self.consume_mark(target, p['consume_mark'], keep)
            if stacks <= 0 and p.get('require_mark', True):
                return False
            mult *= min(1.0, stacks / float(p.get('mark_max', 1)))
        if 'scale_by_mark' in p:
            m = p['scale_by_mark']
            stacks = target.stacks(m['id'], self.now)
            if stacks <= 0:
                return False
            mult *= min(1.0, stacks / float(m.get('max', 1)))
        if p.get('scale_by_charge'):
            mult *= self.sa_charge ** 2
        ticks = max(1, int(p.get('ticks', 1)))
        interval = max(1, int(p.get('interval', 20)))
        amount = self.settle(inst, mult / ticks, settle, target)
        sec_targets, ratio = [], 0.0
        line, falloff = [], 0.0
        if 'line' in p:
            l = p['line']
            line = self.others(target, int(l.get('max', 2)) - 1)
            falloff = float(l.get('falloff', 0.5))
        sides = int(p.get('side_blades', 0)) + int(p.get('parallel_blades', 0))
        side_t = [o for o in self.others(target, sides + len(line)) if o not in line][:sides]
        if float(p.get('aoe_radius', 0)) > 0:
            sec_targets = self.others(target, int(p.get('aoe_max', 2)))
            if sec_targets:
                ratio = min(float(p.get('aoe_ratio', 0.3)), self.D.secondary_cap / len(sec_targets))
        split = p.get('split')
        side_ratio = float(p.get('side_ratio', 0.3))
        retarget = float(p.get('retarget', 0))

        def hit():
            tgt = target
            if not tgt.alive:
                if retarget > 0 and self.main() is not None:
                    self.deal(self.main(), amount, settle, inst.id)
                return
            if split:
                self.deal(tgt, amount * (1 - float(split.get('ratio', 0.5))), settle, inst.id)
                if tgt.alive:
                    self.deal(tgt, amount * float(split.get('ratio', 0.5)), settle, inst.id)
            else:
                self.deal(tgt, amount, settle, inst.id)
            for e in line:
                self.deal(e, amount * falloff, settle, inst.id)
            for e in side_t:
                self.deal(e, amount * side_ratio, settle, inst.id)
            for e in sec_targets:
                self.deal(e, amount * ratio, settle, inst.id)

        delay = int(p.get('delay', 0))
        if delay > 0:
            self.at(self.now + delay, hit)
        else:
            hit()
        for i in range(1, ticks):
            self.at(self.now + delay + i * interval, hit)
        return True

    def merge_mult(self, entry, target, amount):
        if not self.lo or entry is None:
            return 1.0, {}
        bonus, parts = 0.0, {}
        for inst in self.lo.at(entry):
            if inst.kind != 'merge_hit' or not self.ready(inst.id):
                continue
            if inst.first_hit_only:
                if inst.id in self.fired_action:
                    continue
                self.fired_action.add(inst.id)
            if not self.conds(inst, target) or not self.can_pay(inst.params):
                continue
            self.pay(inst.params)
            p = inst.params
            if 'consume_mark' in p and target is not None:
                self.consume_mark(target, p['consume_mark'])
            add = inst.value
            if 'random_range' in p:
                lo, hi = p['random_range']
                add *= lo + self.rng.random() * (hi - lo)
            if 'self_vulnerable' in p:
                self.self_vuln = p['self_vulnerable']['value']
                self.self_vuln_until = self.now + sec(p['self_vulnerable'], 'seconds', 3)
            if p.get('capped') and amount > 0:
                cap = self.D.groups[max(1, inst.tier)]['cap']
                if amount * add > cap:
                    self.overflow(inst, amount * add - cap)
                    add = cap / amount
            bonus += add
            parts[inst.id] = add
            self.start_cd(inst.id, inst.cooldown)
        return 1 + bonus, parts

    def next_hit_mult(self, amount):
        if not self.next_hits:
            return 1.0, {}
        bonus, parts = 0.0, {}
        for n in list(self.next_hits):
            self.next_hits.remove(n)
            inst, until = n
            if until < self.now or not self.can_pay(inst.params):
                continue
            self.pay(inst.params)
            add = inst.value
            if inst.params.get('capped') and amount > 0:
                cap = self.D.groups[max(1, inst.tier)]['cap']
                if amount * add > cap:
                    self.overflow(inst, amount * add - cap)
                    add = cap / amount
            bonus += add
            parts[inst.id] = add
        return 1 + bonus, parts

    def followup(self, kind, spawned_after_sa):
        if not self.lo or not self.sa_follow or self.now - self.sa_tick > 100:
            return 0.0, None
        if kind == 'sa' or (kind == 'phantom' and spawned_after_sa):
            if not self.sa_first:
                self.sa_first = True
                return 0.0, None
            inst = next((i for i in self.lo.passives if i.kind == 'sa_followup'), None)
            if inst:
                return inst.value * self.sa_charge ** 2, inst.id
        return 0.0, None

    def direct_hit(self, target, m, kind, entry=None, spawned_after_sa=False):
        """玩家的一次直接伤害（普攻、SA、超 SA、幻影剑）。"""
        if target is None or not target.alive:
            return
        if kind == 'combo':
            self.count_phi('hit')
            self.fire('E01', target)
            if entry:
                self.fire(entry, target)
            self.last_entry['E01'] = self.now
            if entry:
                self.last_entry[entry] = self.now
            ratio = AP_HIT_RATIO['boss' if target.boss else 'other']
            self.ap = min(self.ap_max, self.ap + int((AP_HIT[0] + self.ap_max * AP_HIT[1]) * ratio * (1 + self.ap_gain)))
        if not target.alive:
            return
        crit_base = 1 + BASE_CRIT_C * (BASE_CRIT_M - 1)
        contrib = {}
        amt = m
        if kind == 'combo':
            cm = 1 + min(1.0, self.crit_c) * (self.crit_m - 1)
            amt *= cm
            if self.lo and cm > crit_base:
                self.crit_parts(contrib, cm / crit_base - 1)
        if self.sb_dmg:
            amt *= 1 + self.sb_dmg
            for i in self.lo.active:
                if i.kind == 'attribute' and i.params.get('attribute', '').endswith('slashblade_damage'):
                    contrib[i.id] = contrib.get(i.id, 0) + i.value
        base_amt = m * (crit_base if kind == 'combo' else 1.0)
        v = self.vuln(target)
        if v:
            contrib[target.vuln_src] = contrib.get(target.vuln_src, 0) + v
        bonus, wparts = self.damage_bonus()
        cb, cparts = self.cond_bonus(target, False)
        fb, fid = self.followup(kind, spawned_after_sa)
        so = target.shred_over[0] if target.shred_over[1] > self.now else 0.0
        for k, x in list(wparts.items()) + list(cparts.items()):
            contrib[k] = contrib.get(k, 0) + x
        if fb:
            contrib[fid] = contrib.get(fid, 0) + fb
        if so:
            contrib[target.shred_over[2]] = contrib.get(target.shred_over[2], 0) + so
        amt *= (1 + v) * (1 + bonus + cb + fb + so)
        if kind == 'combo':
            mm, mparts = self.merge_mult(entry, target, amt)
            nm, nparts = self.next_hit_mult(amt)
            amt *= mm * nm
            for k, x in list(mparts.items()) + list(nparts.items()):
                contrib[k] = contrib.get(k, 0) + x
        self.on_direct_hit(target)
        if not target.alive:
            return
        eff = max(ARMOR_FLOOR * amt, amt - self.r_eff(target))
        eff_plain_armor = max(ARMOR_FLOOR * amt, amt - target.r)
        base_eff = max(ARMOR_FLOOR * base_amt, base_amt - target.r)
        self.book('base', base_eff)
        if self.lo:
            d_armor = eff - eff_plain_armor
            if d_armor > 0:
                self.armor_parts(d_armor, target)
            d_mult = eff_plain_armor - base_eff
            tot = sum(contrib.values())
            if tot > 0 and d_mult:
                for k, x in contrib.items():
                    self.book(k, d_mult * x / tot)
        self.hurt(target, eff, melee=kind in ('combo', 'sa', 'super'))
        if kind == 'combo' and self.fire_hit and target.alive:
            extra = self.fire_hit * (1 + v) * (1 + bonus + cb)
            for i in self.lo.active:
                if i.kind == 'attribute' and i.params.get('attribute', '').split(':')[-1] in ('fire_damage', 'cold_damage'):
                    self.book(i.id, extra * i.value / (self.fire_hit * self.ref_atk))
            self.hurt(target, extra)

    def crit_parts(self, contrib, rel):
        w = {}
        for i in self.lo.active:
            a = i.params.get('attribute', '') if i.kind == 'attribute' else ''
            if a.endswith('crit_chance'):
                w[i.id] = i.value * (self.crit_m - 1)
            elif a.endswith('crit_damage'):
                w[i.id] = i.value * min(1.0, self.crit_c)
        tot = sum(w.values())
        for k, x in w.items():
            contrib[k] = contrib.get(k, 0) + rel * x / tot

    def armor_parts(self, d, target):
        w = {}
        shred = target.shred if target.shred_until > self.now else 0.0
        if shred and target.shred_src:
            w[target.shred_src] = shred * target.r
        for i in self.lo.active:
            a = i.params.get('attribute', '') if i.kind == 'attribute' else ''
            if a.endswith('armor_shred'):
                w[i.id] = i.value * target.r
            elif a.endswith('armor_pierce'):
                w[i.id] = i.value / self.ref_atk
        tot = sum(w.values())
        for k, x in w.items():
            self.book(k, d * x / tot)

    # ------------------------------------------------------------------ 承伤
    def grant_shield(self, frac, ticks):
        if self.shield_until <= self.now or frac >= self.shield:
            self.shield = frac
        self.shield_until = max(self.shield_until, self.now + ticks)

    def heal(self, frac):
        if self.rng.random() < 0.9:
            self.heal_amount(frac)

    def heal_amount(self, frac):
        pen = sum(i.value for i in self.lo.passives if i.kind == 'heal_penalty') if self.lo else 0
        self.healed += frac * (1 - pen)

    def defense_reduction(self, cat, attacker):
        tot = 0.0
        if not self.lo:
            return 0.0
        for inst in self.lo.passives:
            if inst.kind != 'defense':
                continue
            p = inst.params
            if inst.conditions and not self.conds(inst, attacker, 'melee' if cat == 'melee' else 'other'):
                continue
            cats = p.get('categories')
            if cats and not self.cat_match(cats, cat):
                continue
            if 'cost' in p:
                if not self.can_pay(p):
                    continue
                self.pay(p)
            if 'after_hit_seconds' in p and self.now - self.last_hostile > p['after_hit_seconds'] * TPS:
                continue
            if 'per_resource' in p:
                pr = p['per_resource']
                n = self.resource(pr['id'])
                tot += inst.value * min(n, pr.get('max', n))
            elif 'per_attacker_effect' in p:
                pe = p['per_attacker_effect']
                n = self.count_effects(attacker, pe['effects']) if attacker else 0
                tot += inst.value * min(n, pe.get('max', n))
            else:
                tot += inst.value
        return min(0.8, tot)

    @staticmethod
    def cat_match(cats, cat):
        for c in cats:
            if c in ('all', 'hostile'):
                return True
            if c == cat:
                return True
            if c == 'physical' and cat in ('melee', 'projectile'):
                return True
        return False

    def incoming(self, size):
        attacker = self.rng.choice(self.alive()) if self.alive() else None
        mix = self.en['incoming']
        x, cat = self.rng.random(), 'melee'
        for k, w in mix.items():
            if x < w:
                cat = k
                break
            x -= w
        self.raw_in += size
        amt = size * (1 - self.defense_reduction(cat, attacker))
        if cat == 'magic' and self.player_mr:
            amt *= 1 - min(0.8, self.player_mr / 100)
        if self.lo:
            block = next((i for i in self.lo.passives if i.kind == 'periodic_block'), None)
            if block and self.block_ready <= self.now and amt > 0:
                amt = 0
                self.block_ready = self.now + int(round(block.value * TPS))
        for v, until in self.guards.values():
            if until > self.now:
                amt *= 1 - v
        self.guards.clear()
        if self.self_vuln_until > self.now:
            amt *= 1 + self.self_vuln
        if self.shield > 0 and self.shield_until > self.now:
            absorbed = min(self.shield, amt)
            self.shield -= absorbed
            amt -= absorbed
        self.net_in += amt
        if attacker is not None:
            self.last_attacker = attacker.idx
            self.fire('E17', attacker, 'melee' if cat == 'melee' else 'other')
            if cat == 'melee':
                self.last_melee = (attacker.idx, amt, self.now)
        self.last_hostile = self.now

    def periodic(self):
        if not self.lo:
            return
        for inst in self.lo.passives:
            p = inst.params
            if inst.kind == 'periodic_heal':
                if self.periodic_next.get(inst.id, NEVER) > self.now:
                    continue
                self.periodic_next[inst.id] = self.now + sec(p, 'interval', 5)
                if 'min_resource' in p and self.resource(p['min_resource']['id']) < p['min_resource'].get('min', 1):
                    continue
                if 'no_damage_seconds' in p and self.now - self.last_hostile < sec(p, 'no_damage_seconds', 5):
                    continue
                if not self.can_pay(p):
                    continue
                self.heal(inst.value)
                self.pay(p)
            elif inst.kind == 'periodic_shield':
                if self.periodic_next.get(inst.id, NEVER) > self.now:
                    continue
                iv = sec(p, 'interval', 30)
                self.periodic_next[inst.id] = self.now + iv
                self.grant_shield(inst.value, iv)

    def eat(self, nutrition=6):
        if not self.lo:
            return
        done = set()
        for inst in self.lo.passives:
            if inst.kind != 'gain_on_eat':
                continue
            r = inst.params['gain_resource']
            if r['id'] in done:
                continue
            done.add(r['id'])
            amount = int(round(nutrition * inst.value * (1 + self.lo.modifier(r['id'], 'eat_bonus'))))
            mx = int(r.get('max', 1)) + int(round(self.lo.modifier(r['id'], 'resource_max')))
            self.add_resource(r['id'], amount, mx, sec(r, 'duration', 0))

    # ------------------------------------------------------------------ 动作
    def cost(self, pair):
        return pair[0] + self.ap_max * pair[1]

    def pay_ap(self, amount):
        self.ap -= amount
        self.ap_spent += amount

    def start_action(self, name):
        a = ACTIONS[name]
        if a.get('ap_cost'):
            if self.ap < a['ap_cost']:
                name, a = FALLBACK, ACTIONS[FALLBACK]
            else:
                self.pay_ap(a['ap_cost'])
        if a.get('dodge'):
            c = self.cost(AP_DODGE_COST)
            if self.ap < c:
                name, a = FALLBACK, ACTIONS[FALLBACK]
            else:
                self.pay_ap(c)
                self.ap = min(self.ap_max, self.ap + int(self.cost(AP_DODGE_GAIN) * (1 + self.ap_gain)))
        self.fired_action = set()
        self.action = name
        fam = ACTION_FAMILY.get(name)
        if fam:
            self.fam_ticks[fam] = self.fam_ticks.get(fam, 0) + a['ticks']
            self.fam_last[fam] = self.now
        elif a.get('dodge'):
            self.fam_ticks['DODGE'] = self.fam_ticks.get('DODGE', 0) + a['ticks']
        if fam and fam != self.cur_fam:
            self.cur_fam = fam
            if self.lo:
                self.refresh_attrs()
        elif a.get('dodge') and self.lo:
            self.refresh_attrs()
        self.action_air = a.get('air', False)
        self.crouch = False
        if a.get('move'):
            self.last_move = self.now
        entry = self.D.combo_entry.get(a['combo']) if a['combo'] else None
        if a.get('dodge'):
            self.last_dodge = self.now
            self.fire('E16', self.main())
        for off, m in a['hits']:
            def h(m=m, entry=entry, launch=a.get('launch')):
                t = self.main()
                if t is None:
                    return
                self.direct_hit(t, m, 'combo', entry)
                if launch and t.alive:
                    t.air_until = self.now + 30
                cl = self.en.get('cleave', 0)
                if cl:
                    for o in self.others(t, 10):
                        if self.rng.random() < cl:
                            self.direct_hit(o, m, 'combo', entry)
            self.at(self.now + off, h)
        return a['ticks']

    def start_sa(self):
        self.fired_action = set()
        self.sa_count += 1
        self.count_phi('sa')
        extra = self.cp['sa_extra_ticks']
        p = 0.5 + 0.5 * max(0.0, min(1.0, extra / 12))
        floor = self.charge_floor if self.charge_floor_until > self.now else 0.0
        storage = self.charge_storage if self.charge_storage_until > self.now else 0.0
        self.charge_floor, self.charge_floor_until, self.charge_storage, self.charge_storage_until = 0, NEVER, 0, NEVER
        self.sa_charge = min(1.0, max(p, floor) + storage)
        self.sa_id += 1
        self.sa_tick = self.now
        self.sa_first = False
        if self.lo:
            for inst in self.lo.by_id.values():
                cs = inst.params.get('charge_storage')
                if cs:
                    self.charge_storage = min(cs.get('max', 0.28), p * cs.get('ratio', 0.16))
                    self.charge_storage_until = self.now + sec(cs, 'duration', 8)
                    break
            fu = next((i for i in self.lo.passives if i.kind == 'sa_followup'), None)
            self.sa_follow = fu is not None and self.ready(fu.id)
            if self.sa_follow:
                self.start_cd(fu.id, fu.cooldown)
        self.crouch = self.cp['crouch_sa']
        self.action, self.action_air = 'sa', False
        self.fire('E13', None)
        for off, m in SA['hits']:
            def h(m=m):
                t = self.main()
                if t is None:
                    return
                self.direct_hit(t, m, 'sa')
                for o in self.others(t, 10):
                    self.direct_hit(o, m, 'sa')
            self.at(self.now + extra + off, h)
        return SA['ticks'] + extra

    def start_super(self):
        self.fired_action = set()
        self.action, self.action_air = 'super', False
        self.crouch = self.cp['crouch_sa']
        self.fire('E14', None)
        for off, m in SUPER['hits']:
            def h(m=m):
                t = self.main()
                if t is None:
                    return
                self.direct_hit(t, m, 'super')
                for o in self.others(t, 10):
                    self.direct_hit(o, m, 'super')
            self.at(self.now + off, h)
        return SUPER['ticks']

    def volley(self):
        spawn = self.now
        self.count_phi('volley')
        after_sa = self.now - self.sa_tick <= 100
        state = {'first': True}
        for i in range(VOLLEY['swords']):
            def h(state=state):
                t = self.main()
                if t is None:
                    return
                if state['first']:
                    state['first'] = False
                    self.fire('E15', t)
                self.direct_hit(t, VOLLEY['m'], 'phantom', spawned_after_sa=after_sa)
            self.at(spawn + VOLLEY['first'] + i * VOLLEY['spacing'], h)

    # ------------------------------------------------------------------ 主循环
    def every(self, seconds, offset=0.0):
        return None if not seconds else int(round(seconds * TPS)), int(round(offset * TPS))

    def run(self):
        cp = self.cp
        cyc = cp['cycle']
        ci = 0
        self.cycles = 0.0
        busy_until = 0
        self.pending_walk = False
        next_super = int((cp['super_every'] or 0) * TPS) or None
        next_volley = int(1.5 * TPS) if cp['volley_every'] else None
        next_dodge = int((cp['dodge_every'] or 0) * TPS) or None
        rate = cp['incoming']
        hit_size = 0.05 / rate if rate else 0
        next_in = int(self.rng.expovariate(rate) * TPS) if rate else None
        parry_every = self.en.get('parry_every')
        next_parry = int(parry_every * TPS) if parry_every else None
        next_eat = int(cp['eat_every'] * TPS) if cp['eat_every'] else None
        burst = []
        while self.now < self.end:
            while self.q and self.q[0][0] <= self.now:
                _, _, fn = heapq.heappop(self.q)
                fn()
            self.ap = min(self.ap_max, self.ap + AP_REGEN_PER_TICK)
            if self.now % TPS == 0:
                self.periodic()
            if next_in is not None and self.now >= next_in:
                self.incoming(hit_size)
                next_in = self.now + max(1, int(self.rng.expovariate(rate) * TPS))
            if next_parry is not None and self.now >= next_parry:
                self.fire('E18', self.main())
                next_parry += int(parry_every * TPS)
            if self.break_at is not None and self.now == self.break_at:
                self.fire('E18', self.main())
                self.break_end = self.now + 6 * TPS
                burst = list(BREAK_BURST)
                if next_super is not None:
                    next_super = self.now
            if next_eat is not None and self.now >= next_eat:
                self.eat()
                next_eat += int(cp['eat_every'] * TPS)
            if next_volley is not None and self.now >= next_volley:
                self.volley()
                next_volley += int(cp['volley_every'] * TPS)
            if self.now >= busy_until:
                if self.pending_walk:
                    self.pending_walk = False
                    busy_until = self.now + self.start_action('walk')
                elif next_super is not None and self.now >= next_super and self.ap >= self.cost(AP_SUPER_COST):
                    self.pay_ap(self.cost(AP_SUPER_COST))
                    busy_until = self.now + self.start_super()
                    next_super = self.now + int(cp['super_every'] * TPS)
                elif cp['sa'] and self.ap >= self.cost(AP_SA_COST) + cp['sa_reserve']:
                    self.pay_ap(self.cost(AP_SA_COST))
                    busy_until = self.now + self.start_sa()
                elif next_dodge is not None and self.now >= next_dodge:
                    busy_until = self.now + self.start_action('dodge')
                    next_dodge = self.now + int(cp['dodge_every'] * TPS)
                elif burst:
                    busy_until = self.now + self.start_action(burst.pop(0))
                else:
                    busy_until = self.now + self.start_action(cyc[ci % len(cyc)])
                    ci += 1
                    self.cycles = ci / len(cyc)
            self.now += 1
        return self

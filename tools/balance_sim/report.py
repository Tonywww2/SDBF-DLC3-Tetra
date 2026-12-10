"""由 out/results.json 生成 docs/DLC3-理论平衡验证.md 与数据看板用的 CSV（out/dash/）。

用法：python report.py [docs 目录]
"""
import csv
import os
import statistics
import sys

from analysis import Results, load, mean, pct, GROUP_T, TOL, HERE
from builds import BUILDS, MIXED
from combos import COMBOS, ENVS, ACTIONS, SA, SUPER, VOLLEY, AP_MAX, AP_MAX_RANGE
from data import get, STAGES, HONE_LEVEL
from enemies import ENEMIES, MR_CAP
from loadout import Loadout

DOCS = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get('DLC3_DOCS')
        or os.path.normpath(os.path.join(HERE, '..', '..', 'docs')))
D = get()
R = Results(load())
G4 = (1, 2, 3, 4)
GN = {1: '1.x', 2: '2.x', 3: '3.x', 4: '4.x'}
CN = {k: v[0] for k, v in COMBOS.items()}
EN = {k: v[0] for k, v in ENEMIES.items()}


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


def p(x, sign=False):
    if x is None:
        return '—'
    return f'{x:+.0%}' if sign else f'{x:.0%}'


def pp(x):
    return '—' if x is None else f'{x * 100:+.0f}'


def f2(x):
    return '—' if x is None else f'{x:.2f}'


def best_u(b, g, enemy='bal', field='uplift'):
    return R.m(field, b, g, R.best[b], enemy)


def per_share(b, g, combo=None):
    combo = combo or R.best[b]
    us, bd, sh = R.m('uplift_sys', b, g, combo), R.m('base_dps', b, g, combo), R.m('shares', b, g, combo)
    if us is None or not sh:
        return None
    return us * bd / (sh * D.groups[g]['unit'])


def spread(g, field='uplift', builds=None):
    us = [best_u(b, g, field=field) for b in (builds or R.full)]
    us = [u for u in us if u is not None]
    return min(us), max(us), (1 + max(us)) / (1 + min(us)) - 1, statistics.median(us)


def effect_table(g):
    """每个效果：在所属配装主打连招下的每份实现率，以及 16 套连招里最好的一套。"""
    bud = [x for x in R.J['budget'] if x['g'] == g and x['shares'] > 0]
    out = {}
    unit = D.groups[g]['unit']
    for x in bud:
        b, eid = x['build'], x['effect']
        best = (0.0, None)
        main = None
        for c in COMBOS:
            rs = R.get(b, g, c, 'bal')
            if not rs:
                continue
            v = mean([r['ledger'].get(eid, 0) + r['ledger'].get('overflow:' + eid, 0) for r in rs]) / (x['shares'] * unit)
            if c == R.best[b]:
                main = v
            if v > best[0]:
                best = (v, c)
        cur = out.get(eid)
        if cur is None or (main or 0) > (cur['main'] or 0):
            out[eid] = dict(x, main=main, best=best[0], best_combo=best[1], system=R.system[b])
    return out


def main():
    d = Doc()
    w = d.w
    entry_ids = [f'E{n:02d}' for n in range(1, 20)]
    er = R.entry_rates(3)
    sp = {g: spread(g) for g in G4}
    passed = {g: sum(1 for b in R.full if best_u(b, g) is not None and abs(best_u(b, g) - GROUP_T[g]) <= TOL) for g in G4}
    total = {g: sum(1 for b in R.full if best_u(b, g) is not None) for g in G4}
    ref_med = {g: statistics.median([u for u in (R.m('uplift', b, g, 'ref') for b in R.full) if u is not None]) for g in G4}
    cas_med = {g: statistics.median([u for u in (R.m('uplift', b, g, 'casual') for b in R.full) if u is not None]) for g in G4}

    w('# DLC3 理论平衡验证')
    w()
    w('2026-12-08 用 `tools/balance_sim`（Python）对导出数据做的理论验证：按引擎的结算规则，模拟各体系成套配装在不同阶段组、'
      '连招、敌人和环境下的输出，并与[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)的目标对照。本文只报告，不改数值；'
      '调整建议只涉及平衡模型的参数（目标 T、配装位份额、k、参考频率）。表中数字由 `python tools/balance_sim/run.py` '
      '与 `python tools/balance_sim/report.py` 生成，改参数或数据后重跑即可。')
    w()
    w('## 结论')
    w()
    b0 = R.full[0]
    ratio = lambda g, c, e='bal': mean([r['base_dps'] for r in R.get(b0, g, c, e)]) / D.groups[g]['baseline_output']
    rb = {g: ratio(g, 'b_loop') for g in G4}
    ra = {g: ratio(g, 'a4_loop') for g in G4}
    div = statistics.median(list(rb.values()))
    er4 = R.entry_rates(4)
    sa_rate = lambda c, e: mean([r['entries'].get('E13', 0) for r in R.get(b0, 4, c, e)])
    combos_used = sorted(set(R.best.values()), key=lambda c: -list(R.best.values()).count(c))
    for t in [
        f'**主包基线比平衡模型高得多。** B 系连刺每次斩击都算命中后，主包 B 系连打（含 SA、幻影剑）的每秒有效伤害是平衡模型基线 D 的 '
        f'{min(rb.values()):.1f}–{max(rb.values()):.1f} 倍，A1–A4 循环约 {min(ra.values()):.1f}–{max(ra.values()):.1f} 倍。'
        f'DLC 数值按 D 定额（份额 × 1 份，1 份 = T × D ÷ 可用份额），所以对真实的基线只剩约四成力度。',
        f'**成套配装远低于目标。** 每套配装取它每秒伤害最高的连招（主打连招，{"、".join(f"`{c}` {list(R.best.values()).count(c)} 套" for c in combos_used)}），'
        f'对主包同一套连招的输出提升中位数：' + '、'.join(f'{GN[g]} {p(sp[g][3])}（目标 {p(GROUP_T[g])}）' for g in G4)
        + '。落在目标 ±5 个百分点内的配装：' + '、'.join(f'{GN[g]} {passed[g]}／{total[g]}' for g in G4)
        + '；同一阶段组最高与最低相差 ' + '、'.join(f'{GN[g]} {p(sp[g][2])}' for g in G4) + '（验收要求不超过 15%）。',
        '**最强的打法都是 B 系。** 主包与几乎所有配装的最优连招都是 B 系连打（或 C 系接 B 系、站桩打 B 系）。'
        '风之力、幻影刃、渊海、石骨、援击掠空与突袭、猎首强斩与横扫的主力效果在 A 系收尾、EX、空中连段或迅冲斩上：打自己的连招时绝对伤害低于主包 B 系连打，'
        '打 B 系时体系效果几乎不触发，4.x 提升只有约 6%–25%。',
        f'**按比例的效果随基线放大，按 B 定额的效果不放大。** 暴击、全伤害加成、每击元素、每击护甲穿透在 B 系里每秒触发 '
        f'{er4["b_loop"]["E01"]:.0f} 次左右（E01 参考 4.0），每份实现 2.5–6；派生伤害按次数定额，对 2 倍多的基线只剩约四成。'
        '暴击体系因此最接近目标，同样的超出在其他体系的每击词条上也有（霜势、坚锋、蓄势等每份约 2.5–3）。',
        f'**行动力决定 SA 与特殊招式。** 自然每秒回 20，普通怪每次命中回（15 + 上限 0.5%）× 0.25，首领 × 1；行动力上限 {AP_MAX_RANGE[0]}–{AP_MAX_RANGE[1]} 时 SA 每次耗 '
        f'{200 + 0.2 * AP_MAX_RANGE[0]:.0f}–{200 + 0.2 * AP_MAX_RANGE[1]:.0f}。4.x 的 SA 频率：A 系循环约 {sa_rate("a4_loop", "bal"):.2f} 次／秒，B 系约 {sa_rate("b_loop", "bal"):.2f}，'
        f'打首领时 {sa_rate("a4_loop", "boss"):.2f}–{sa_rate("b_loop", "boss"):.2f}（入口表 0.2）。专精时迅冲斩（800）约 {max(er4[c]["E11"] for c in COMBOS):.2f} 次／秒、上挑（400）约 '
        f'{max(er4[c]["E08"] for c in COMBOS):.2f}（参考 0.25、0.2）；SA 优先时超 SA 放不出。依赖 E11、E14 的效果在实战中很难兑现，SA 入口的效果在普通战斗里只有设计的一半左右。'
        f'行动力上限在这个范围内变化，对输出提升几乎没有影响（第 3.10 节）。',
        f'**怪群。** 每次斩击都命中全部敌人，主包基线随怪数成倍增长（B 系对 3 只约 D 的 {ratio(4, "b_loop", "pack3"):.1f} 倍、5 只约 {ratio(4, "b_loop", "pack5"):.1f} 倍），'
        '单体派生伤害的相对提升再降一半；只作用于 SA 全体的贯虹在怪群里反而更高。',
        '**防御。** 补足空位后 4.x 有效生命提升多在目标 30% 附近；火焰、冰霜把防御份额放在按类型减伤上（耐热内衬、龙首证印只减火焰），对均衡怪只有约 16%。',
        '**建议。** 主因在基线：平衡模型的 D 按「每秒 4 击 × 0.637」估，B 系连刺全中时远低于实际。最直接的是把平衡模型的每秒命中数与 D 改为实测（需作者同意动这两个口径）；'
        f'只调 T、份额、k、参考频率时，按 B 定额的效果把参考频率按 ÷ 约 {div:.1f} 记，每击效果按主打风格的实测命中数定频率，按比例的效果不动；'
        '再把 E08、E11、E14 改为行动力允许的频率（第 4 节）。B 系比 A 系强一倍以上，主力在其他入口的体系打不过主包 B 系，需要作者定主打风格。']:
        w('- ' + t)
    w()

    w('## 1. 模型')
    w()
    w('四套模型共用同一份导出数据（`mod/src/generated/resources/data/sdbf_dlc3_tetra/dlc3/`：效果、平衡、入口、材料词条）。')
    w()
    for t in [
        '**模型一：参考频率复算。** 不做模拟，按平衡模型第 5 节的口径，用导出的数值乘入口参考频率（与冷却取小）、满层、条件成立，'
        '反推每个效果的设计输出和隐含 k。用来核对数值表与份额是否自洽，也是模型二「实测 ÷ 设计」的分母。',
        '**模型二：连招事件模拟。** 逐刻（每秒 20 刻）模拟 120 秒战斗，按引擎的规则结算：`LoadoutParser` 的同名按份额相加、并入、修正与上限组，'
        '`EffectRuntime` 的冷却、首个有效直击、条件、付费、上膛与 `after` 连锁，`EffectKinds` 的派生伤害（资源与标记缩放、分跳、延迟、范围、直线、分裂）、'
        '增益窗口、易伤、裂甲、下一击、护盾与标记（含叠满转化与持续掉血），`Settlement` 的单次上限与 3 秒超出窗口，'
        '`ChargeTracker` 的蓄力、回蓄、稳蓄保底与贯虹，以及直击上的易伤、增益窗口、条件加成、并入命中与暴击。'
        '主包基线用同一套连招、同一组随机数另跑一遍，提升 = DLC ÷ 基线 − 1。',
        '**模型三：承伤。** 与模型二同一场战斗：玩家每秒承受约 5% 最大生命（平衡模型第 6 节），按敌人场景的伤害类型占比抽样，'
        '经过减伤（含条件、按类型、付费）、格挡、一次性减伤、护盾、回复与最大生命加成，有效生命提升 = 原始承伤 ÷ 净失血 × (1 + 最大生命) − 1。',
        '**模型四：随机波动。** 主打连招对均衡怪另跑 10 个随机种子，给出 10%、50%、90% 分位，衡量暴击、概率条件与抽样带来的起伏。']:
        w('- ' + t)
    w()

    # ------------------------------------------------------------------ 2
    w('## 2. 假设')
    w()
    w('### 2.1 招式与连招')
    w()
    w('- 动作取拔刀剑 1.9.67 招式表（`ComboStateRegistry`，含 SenDims 对 A4 EX 的改写）：接下一招的帧数（30 帧折 20 刻）、各招 `doSlash` 的时间轴与伤害比例。'
      '**每次 `doSlash` 都算一次命中**（作者确认）：A1、A2 各 4 刻 1 击，A3 7 刻 2 击，A4 14 刻 2 击，EX 15 刻 2 击，C 10 刻 2 击，'
      'B1 15 刻 10 击，B2–B6 各 7 刻 7 击，B7 22 刻 10 击，空中连段 6–10 刻 1–2 击。')
    w('- 招式倍率 m = `doSlash` 比例 + 0.25（作者确认），与平衡模型一致：A 系 0.44 → 0.69、B 系 0.244 → 0.494、EX 0.75 → 1.0、C 0.88 → 1.13、空中连段 0.28 → 0.53；'
      '上挑、升龙、下劈落地、迅冲斩不走 `doSlash` 时间轴，沿用平衡模型的 0.85、0.85、1.0、0.69。')
    w(f'- **行动力**（作者确认 SA 占比由行动力回复决定）：Umapyoi 马魂每刻自然回 1；SenDims 拔刀剑每命中一个目标回（15 + 上限 × 0.5%）×（首领 1、其他 0.25）× 行动力恢复；'
      '闪避耗 100 + 上限 × 5%、成功回 50 + 上限 × 5%；迅冲斩 800、上挑 400；SA 默认 200 + 上限 × 20%，超 SA 400 + 上限 × 30%（主包 `sa_ap_cost.js`）。'
      f'行动力上限按 {AP_MAX_RANGE[0]}–{AP_MAX_RANGE[1]} 算、不分阶段（作者给定），主表取 {AP_MAX}，两端见第 3.10 节；主包材料的行动力恢复与消耗减免属性不计。'
      '开战时的行动力取半次 SA 的量（近似持续作战的平均）。行动力够就放 SA（围绕迅冲斩、上挑的连招先留出它们的消耗），没钱时迅冲斩、上挑改出 A1。')
    w(f'- SA：{len(SA["hits"])} 击 × {SA["hits"][0][1]}，按住多蓄的刻数决定蓄力 p；超 SA {len(SUPER["hits"])} 击 × 1.0，最多 20 秒一次；一轮幻影剑 {VOLLEY["swords"]} 把 × {VOLLEY["m"]}。'
      '主包暴击按暴击率 15%、暴伤 1.5 倍，只算普攻。')
    w('- 护甲按平衡模型折成每击固定扣 r × B，单击至少保留 20%；护甲穿透与撕裂按主包属性抵扣。每击元素属性（火焰、冰霜伤害）只算普攻命中。')
    w('- 受击、闪避、招架、击杀与进食按连招的节奏发生：受击每秒 0.3 次（站桩 0.6、闪避反击 0.15），闪避每 10 秒一次（闪避反击 3 秒），'
      '首领每 30 秒一次招架破防，进食每 40 秒一次。评分按连招给出达到 S、SS、SSS 的概率；生命按「15% 时间在半血以下」抽样（残血环境 60%）。')
    w()
    rows = []
    for c, (name, prof) in COMBOS.items():
        rs = er[c]
        rows.append([f'`{c}` {name}', ' '.join(prof['cycle'])] + [f2(rs[e]) if rs[e] > 0.005 else '' for e in entry_ids
                                                                   if e not in ('E18',)])
    w('各连招在 3.x 对均衡怪时实测的入口频率（次／秒；E01 按命中计，其余按动作计）：')
    w()
    d.table(['连招', '循环'] + [e for e in entry_ids if e != 'E18'],
            [[f'参考', '入口表'] + [f2(D.entries[e]['frequency']) for e in entry_ids if e != 'E18']] + rows,
            ['---', '---'] + ['---:'] * 18)
    w('### 2.2 敌人')
    w()
    d.table(['场景', '护甲比 r', '魔抗', '数量', '生命', '受到的伤害类型'],
            [[EN['bal'], '阶段表', '阶段表', '1', '基线约 5 秒一只，DLC 乘生命倍率', '近战 70%、弹射物 20%、魔法 10%'],
             [EN['heavy'], '阶段表 × 1.75', '阶段表', '1', '同上', '同上'],
             [EN['mres'], '阶段表', f'阶段表 + 25（上限 {MR_CAP}）', '1', '同上', '同上'],
             [EN['boss'], '阶段表', '阶段表', '1', '打不死；第 40 秒招架破防，记 6 秒破防窗', '近战 50%、魔法 30%、火焰 20%'],
             [EN['pack3'], '阶段表', '阶段表', '3', '每只同均衡怪；每次斩击与 SA 都命中全部敌人（作者确认）', '近战 70%、弹射物 20%、魔法 10%'],
             [EN['pack5'], '阶段表', '阶段表', '5', '同上', '同上']], ['---'] * 6)
    w('高魔抗怪与怪群是补充场景。阶段组的数值取组内子阶段的平均（护甲比、魔抗、目标 T、生命倍率），逐阶段的结果见第 3.5 节。')
    w()
    w('### 2.3 配装')
    w()
    w('每个体系按其文档第 7 节「验收」列出的部件配一套成套配装，主题明确的证印、锻核、咒戒一并装上；有二选一的部件另配一套。'
      '施工改造按阶段组定档，打磨线 1.x I 级、2.x II 级、3.x III 级、4.x V 级；纹饰 4 件；甲片 4 件。'
      '本体系没有内容的配装位按**预算标称值**补足：每份 1 份 × k 1.0，与连招、敌人无关（例如金属体系只有约 40 份自己的内容，其余约 60 份按标称计）。'
      '补足部分按 B／秒计（份额 × 1 份），与体系内容一样对实际基线折算。'
      '下表「份额」为本体系内容的输出份额，「主打连招」为这套配装 2.x–4.x 每秒伤害最高的一套。')
    w()
    rows = []
    for b in BUILDS:
        sh = []
        for g in G4:
            s = Loadout(b, g).offense_shares()
            sh.append(f'{s:.0f}' if s >= 20 else '—')
        rows.append([b.name, f'`{R.best[b.name]}` {CN[R.best[b.name]]}'] + sh)
    d.table(['配装', '主打连招'] + [f'{GN[g]} 份额' for g in G4], rows, ['---', '---', '---:', '---:', '---:', '---:'])
    w('### 2.4 局限')
    w()
    for t in ['主包材料的行动力恢复、消耗减免没有计入，二者都会让 SA、迅冲斩、上挑更频繁。',
              'SA 与幻影剑的伤害按「SA 约三成」估算；贯虹、忆念、超载等 SA 入口效果对它敏感。',
              '玩家生命、评分、远距命中、移动等按概率抽样，没有模拟走位与怪物 AI；首领的伤害免疫期、火焰免疫等未计。',
              '魔法穿透的收益记在魔法伤害效果上；功能类效果（移速、触及、特殊行动冷却）不计输出。',
              '预算标称值补足的空位不随连招和敌人变化；看体系本身的强弱以「每份实现率」为准。']:
        w('- ' + t)
    w()

    w('## 3. 结果')
    w()
    w('### 3.1 成套配装（主打连招，均衡怪）')
    w()
    w('主打连招下，对主包同一套连招的输出提升（含补足的空位）；括号内为与目标相差的百分点。主包自己的最优连招也是 B 系连打，所以这里也就是「最优对最优」。'
      '「每份实现率」只算本体系内容：实测输出 ÷（份额 × 1 份），设计值约等于 k（0.85–1.35）；按比例的效果会随基线放大。另列 4.x 在 A1–A4 循环、参考混合、普通玩家连招下的提升。')
    w()
    rows = []
    for b in R.full:
        r = [b]
        for g in G4:
            u = best_u(b, g)
            r.append('—' if u is None else f'{p(u)}（{pp(u - GROUP_T[g])}）')
        for g in (3, 4):
            r.append(f2(per_share(b, g)))
        r += [f'`{R.best[b]}`', p(R.m('uplift', b, 4, 'a4_loop')), p(R.m('uplift', b, 4, 'ref')), p(R.m('uplift', b, 4, 'casual'))]
        rows.append(r)
    d.table(['配装', '1.x（15%）', '2.x（35%）', '3.x（65%）', '4.x（100%）', '3.x 每份', '4.x 每份', '主打连招', '4.x A1–A4', '4.x 参考混合',
             '4.x 普通玩家'], rows)
    w('### 3.2 体系间差距')
    w()
    d.table(['阶段组', '目标', '最低', '中位', '最高', '最高 ÷ 最低 − 1', '目标 ±5 个百分点内'],
            [[GN[g], p(GROUP_T[g]), p(sp[g][0]), p(sp[g][3]), p(sp[g][1]), p(sp[g][2]), f'{passed[g]}／{total[g]}'] for g in G4])
    w('### 3.3 连招')
    w()
    w('4.x 对均衡怪的输出提升（含补足）。同一套配装换连招的差距往往比体系之间还大。')
    w()
    rows = []
    for b in R.full:
        rows.append([b] + [p(R.m('uplift', b, 4, c)) for c in COMBOS])
    d.table(['配装'] + [f'`{c}`' for c in COMBOS], rows)
    w('### 3.4 敌人、首领破防窗与击杀用时')
    w()
    w('4.x，主打连招。破防窗为第 40 秒招架破防后 6 秒内的伤害提升；击杀用时为相对主包基线打未加倍率怪的用时，'
      '= 生命倍率 ÷ (1 + 均衡怪提升)，设计值 0.9。')
    w()
    rows = []
    for b in R.full:
        r = [b] + [p(best_u(b, 4, e)) for e in ENEMIES]
        r.append(p(R.m('break', b, 4, R.best[b], 'boss')))
        u = best_u(b, 4)
        r.append(f2(R.health(R.get(b, 4, R.best[b])[0]) / (1 + u)) if u is not None else '—')
        rows.append(r)
    d.table(['配装'] + [EN[e] for e in ENEMIES] + ['破防窗', '击杀用时'], rows)
    w('### 3.5 逐阶段')
    w()
    w('主打连招对均衡怪，各子阶段的输出提升减目标（百分点）。数值按阶段组定档，组内目标递增，所以组内前段偏高、后段偏低是模型本身的结构。')
    w()
    rows = []
    for b in R.full:
        r = [b]
        for sk in STAGES:
            u = R.m('uplift', b, int(sk[0]), R.best[b], stage=sk)
            r.append(pp(None if u is None else u - D.stages[sk]['target']))
        rows.append(r)
    d.table(['配装'] + [f'`{s}`' for s in STAGES], rows)
    w('### 3.6 环境')
    w()
    w('4.x，主打连招，均衡怪。海之子要求雨天或水中，幽静纹样要求暗处，熔岩吸收、凶性等要求残血。')
    w()
    rows = [[b] + [p(R.m('uplift', b, 4, R.best[b], 'bal', env)) for env in ENVS] for b in R.full]
    d.table(['配装'] + [v[0].split('（')[0] for v in ENVS.values()], rows)
    w('### 3.7 普通混搭')
    w()
    w('刀的六个材料部件用本体系材料，再加一个刃形或鞘芯和打磨线，其余配装位用主包（不补足）。期望值按份额比例 = 目标 × 份额 ÷ 可用份额。')
    w()
    rows = []
    for b in MIXED:
        r = [b.name]
        for g in (2, 3, 4):
            lo = Loadout(b, g)
            if lo.offense_shares() < 20:
                r += ['—', '—', '—']
                continue
            exp = GROUP_T[g] * lo.offense_shares() / D.groups[g]['available_shares']
            r += [p(exp), p(R.m('uplift', b.name, g, 'ref')), p(R.m('uplift', b.name, g, 'casual'))]
        rows.append(r)
    d.table(['混搭', '2.x 期望', '2.x 参考混合', '2.x 普通玩家', '3.x 期望', '3.x 参考混合', '3.x 普通玩家', '4.x 期望',
             '4.x 参考混合', '4.x 普通玩家'], rows)
    w('### 3.8 单位行动力伤害、防御与波动')
    w()
    w('4.x，主打连招。单位行动力伤害为每放一次 SA（100 行动力）对应的总伤害，相对主包基线。有效生命提升含按通用防御补足的空位（每份 0.3%），'
      '目标 30%；承伤次数按主包约 9 次阵亡折算。波动为 10 个随机种子的 10%／50%／90% 分位。')
    w()
    rows = []
    for b in R.full:
        ic = R.best[b]
        e_bal = R.m('ehp_sys', b, 4, ic, 'bal')
        e_boss = R.m('ehp_sys', b, 4, ic, 'boss')
        fill = R.m('def_fill', b, 4, ic, 'bal')
        mc = [r['uplift'] for r in R.get(b, 4, ic, seeds=None)]
        rows.append([b, f2(R.m('per_sa', b, 4, ic)), p(e_bal), p(e_boss), p(None if e_bal is None else e_bal + fill),
                     f'{9 * (1 + e_bal + fill):.1f}' if e_bal is not None else '—',
                     f'{p(pct(mc, 0.1))}／{p(pct(mc, 0.5))}／{p(pct(mc, 0.9))}'])
    d.table(['配装', '单位行动力伤害', '体系防御（均衡怪）', '体系防御（首领）', '含补足', '承伤次数', '输出提升波动'], rows)
    w('### 3.9 效果实现率')
    w()
    w('3.x 与 4.x 每个效果在所属配装主打连招下的每份实现率（实测 ÷（份额 × 1 份）），以及 16 套连招里最好的一套。'
      '「设计」为模型一按参考频率、满层、条件成立复算的每份输出（即隐含 k）。只列偏离较大的效果（主打连招低于 0.6 或高于 1.5）。')
    w()
    for g in (3, 4):
        et = effect_table(g)
        sel = [x for x in et.values() if x['main'] is not None and (x['main'] < 0.6 or x['main'] > 1.5)
               and x['why'] != '功能或防御']
        sel.sort(key=lambda x: x['main'])
        w(f'**{GN[g]}**')
        w()
        d.table(['效果', '体系', '入口', '份额', '设计', '主打连招', '最好', '最好的连招'],
                [[f'{x["name"]}（`{x["effect"]}`）', x['system'], x['entry'] or '常驻', f'{x["shares"]:.0f}', f2(x['k'] or None),
                  f2(x['main']), f2(x['best']), f'`{x["best_combo"]}`' if x['best_combo'] else '—'] for x in sel],
                ['---', '---', '---', '---:', '---:', '---:', '---:', '---'])

    # ------------------------------------------------------------------ 4
    w('### 3.10 行动力上限')
    w()
    w(f'主打连招、均衡怪。行动力上限取 {AP_MAX_RANGE[0]}、{AP_MAX}、{AP_MAX_RANGE[1]} 各跑一遍全部矩阵：')
    w()
    rows = []
    for ap, path in ((AP_MAX_RANGE[0], f'results_ap{AP_MAX_RANGE[0]}.json'), (AP_MAX, 'results.json'),
                     (AP_MAX_RANGE[1], f'results_ap{AP_MAX_RANGE[1]}.json')):
        fp = os.path.join(HERE, 'out', path)
        if not os.path.exists(fp):
            continue
        Rx = Results(load(fp))
        bx = Rx.full[0]
        sa_x = lambda c, e: mean([r['entries'].get('E13', 0) for r in Rx.get(bx, 4, c, e)])
        meds = []
        for g in G4:
            us = [Rx.m('uplift', b, g, Rx.best[b]) for b in Rx.full]
            us = [u for u in us if u is not None]
            meds.append(p(statistics.median(us)))
        erx = Rx.entry_rates(4)
        rows.append([f'{ap}'] + meds + [f2(sa_x('a4_loop', 'bal')), f2(sa_x('b_loop', 'bal')), f2(sa_x('b_loop', 'boss')),
                                        f2(max(erx[c]['E11'] for c in COMBOS)), f2(max(erx[c]['E08'] for c in COMBOS))])
    d.table(['行动力上限', '1.x 中位数', '2.x 中位数', '3.x 中位数', '4.x 中位数', 'SA（A1–A4）', 'SA（B 系）', 'SA（B 系打首领）',
             '迅冲斩（专精）', '上挑（专精）'], rows)
    w('## 4. 偏离与调整建议')
    w()
    w('只调平衡模型的参数；数值表由生成脚本随参数重算。')
    w()
    w('### 4.1 基线')
    w()
    b0 = R.full[0]
    rows = []
    for g in G4:
        Dg = D.groups[g]['baseline_output']
        rows.append([GN[g], f2(Dg)] + [f2(mean([r['base_dps'] for r in R.get(b0, g, c, 'bal')]) / Dg)
                                       for c in ('b_loop', 'c_b', 'ab_full', 'casual', 'ref', 'ex_loop', 'a4_loop', 'aerial')])
    w('主包基线（不带 DLC）各连招对均衡怪的每秒有效伤害 ÷ 平衡模型的 D（D 按每秒 4 击 × (0.637 − r)）：')
    w()
    d.table(['阶段组', 'D（B／秒）', 'B 系连打', 'C 接 B', 'A＋B 整套', '普通玩家', '参考混合', 'A1–A3 接 EX', 'A1–A4', '空中连段'], rows)
    for t in [
        '平衡模型按「每秒 4 击」估基线；B 系连刺每段 7 击全部命中时，B 系连打每秒约 10 击，基线是 D 的两倍多。DLC 的数值都按 D 定额，'
        '所以对真实基线：按 B 定额的派生伤害、并入命中只剩约四成；按比例的效果（暴击、全伤害、增益窗口、条件加成）随基线放大，不受影响；'
        '每击属性（每击元素、护甲穿透）按每秒 4 击定值，在 B 系里反而多出约 1.5 倍。',
        '只调 T、份额、k、参考频率时没有一个参数能同时修正这三类。最直接的是改平衡模型的基线口径（每秒命中数与 D 取实测），需作者同意动这两个口径。'
        f'限定在四个参数内的近似做法：派生伤害、并入命中、下一击这类按 B 定额的效果，把参考频率按 ÷ 约 {div:.1f} 记（k 上限 1.35 不够）；'
        '每击属性与 E01 效果把参考频率改为主打风格的实测命中数；按比例的效果不动。',
        '主包 B 系连打比 A 系强一倍以上，DLC 里主力在 A 系收尾、EX、空中连段、迅冲斩上的体系（风之力、幻影刃、渊海、石骨、援击掠空与突袭、猎首强斩与横扫、暴击赌徒）'
        '打自己的连招时绝对伤害低于主包 B 系。这不是参数能解决的：要么接受 B 系为主流、把这些体系的主力效果挪到 B 系可触发的入口，要么调主包 B 系连刺（需作者定）。']:
        w('- ' + t)
    w()
    w('### 4.2 入口参考频率')
    w()
    w('4.x、均衡怪的实测频率（次／秒；E01 按命中计，其余按动作计）。「专精」为 16 套连招里该入口最高的一套。'
      '按平衡模型「效果数值 ∝ k ÷ 频率」，降低参考频率会按比例提高该入口全部效果的数值。')
    w()
    er4 = R.entry_rates(4)
    sa_rate = lambda c, e: mean([r['entries'].get('E13', 0) for r in R.get(b0, 4, c, e)])
    rows = []
    for e in entry_ids:
        if e == 'E18':
            continue
        ref = D.entries[e]['frequency']
        best = max(er4[c][e] for c in COMBOS)
        bc = max(COMBOS, key=lambda c: er4[c][e])
        if e == 'E01':
            sug = f'按主打风格：B 系约 {er4["b_loop"]["E01"]:.0f}、A 系约 {er4["a4_loop"]["E01"]:.1f}'
        elif e == 'E13':
            sug = (f'下调到约 {round(sa_rate("b_loop", "bal") * 20) / 20:.2f}（B 系；A 系约 {sa_rate("a4_loop", "bal"):.2f}，'
                   f'首领 {sa_rate("a4_loop", "boss"):.2f}–{sa_rate("b_loop", "boss"):.2f}）')
        elif e in ('E08', 'E11', 'E14'):
            sug = f'受行动力限制，下调到 {max(0.02, round(best * 0.9 * 50) / 50):.2f}'
        elif e in ('E16', 'E17', 'E19'):
            sug = '保持'
        elif best < 0.85 * ref:
            sug = f'下调到 {round(best * 0.9 * 20) / 20:.2f}'
        elif best > 1.3 * ref:
            sug = '保持（专精超出，见 4.3）'
        else:
            sug = '保持'
        rows.append([f'{e} {D.entries[e]["name"]}', f2(ref), f2(er4['b_loop'][e]), f2(er4['a4_loop'][e]), f'{f2(best)}（`{bc}`）',
                     f2(er4['ref'][e]), f2(er4['casual'][e]), sug])
    d.table(['入口', '参考', 'B 系连打', 'A1–A4', '专精', '参考混合', '普通玩家', '建议'], rows,
            ['---', '---:', '---:', '---:', '---:', '---:', '---:', '---'])
    w('E16 闪避、E17 受击、E19 击杀取决于怪物与走位，模拟里按固定节奏给出，不据此改参考频率。E18 招架破防只在首领场景出现。')
    w()
    w('### 4.3 单个效果')
    w()
    for t in [
        '**每击与按比例的效果（每份 2.5–6.2）。** 暴伤、精准、幸运暴击、纸符、霜势、坚锋、蓄势、焰势、冰霜证印：B 系每秒约 10 击，'
        '暴击率与暴伤还互相放大。若采纳 4.1 的基线口径，这些效果的数值会随之下调；否则建议按 B 系实测命中数定参考频率。',
        '**条件覆盖高于设计（每份 3.2–6.3）。** 凝滞、迷失、活化、战意、驱役：条件成立的比例高于设计取值（迷失按目标身上的状态种数计，实测接近上限）。建议按实测覆盖率下调 k 或改参考频率。',
        '**主打连招用不到的入口（每份 0）。** 剑气、风刃、碎冰、凶器刀式强斩与扩散、横扫、赌徒、掠空与突袭核心、狂击等：主力打 B 系时不触发，'
        '在自己的连招里每份 0.7–4.6，但那套连招整体打不过 B 系。见 4.1 第三条，需作者定。',
        '**受行动力限制。** 突进（物理刀条，迅冲斩，专精每份约 0.4）、突袭核心（迅冲斩，约 0.65）、稳蓄（超 SA，0）：迅冲斩 800、超 SA 2200–4000 行动力，SA 优先时超 SA 放不出。建议按 4.2 下调参考频率，或给这几条换入口（需作者定）。',
        '**融骸刃、焰形刃（熔火兑现，每份约 0.3）。** 熔火只在炙烤触发时叠层，炙烤冷却 3 秒，B 系收尾时平均约 1 层（满 4 层）。建议兑现的参考频率按「实测平均层数 ÷ 4」折算（约 × 0.3）。',
        '**赌徒（暴击鞘芯）与珍珠纹样。** 设计按触发率 20%，成套暴击配装的暴击率约 0.59，专精时每份约 4.6。建议参考频率按成套暴击率计（× 约 2.3）。',
        '**凶器刀式：破势（每份 2.0，C 系专精 3.3）。** 没有冷却，专精 C 系时入口频率约为参考的 2.5 倍。建议按专精连招的实测频率定参考频率，或加冷却（需作者定）。',
        '**游侠（金属刀条）、海之子。** 只在怪群、雨天或水中生效，均衡怪场景为 0；属于场景型效果，建议在体系文档里标明，并按目标场景的出现比例定 k。']:
        w('- ' + t)
    w()
    w('### 4.4 需要实测确认')
    w()
    for t in ['主包玩家常见的行动力恢复、消耗减免（决定 SA 频率与迅冲斩、上挑能否常用）。',
              'SA、超 SA、幻影剑的实际伤害占比（决定 E13–E15 与贯虹）。',
              '主包怪物受到的伤害类型占比（决定按类型减伤的防御）。']:
        w('- ' + t)
    w()
    w('### 4.5 重跑')
    w()
    w('```')
    w('python tools/balance_sim/run.py      # 跑矩阵（行动力上限 9000），约 2.5 分钟，结果写到 tools/balance_sim/out/')
    w('python tools/balance_sim/run.py --ap=6000')
    w('python tools/balance_sim/run.py --ap=12000   # 行动力上限两端，供第 3.10 节')
    w('python tools/balance_sim/report.py   # 生成本文与数据看板用的 CSV')
    w('```')
    path = os.path.join(DOCS, 'DLC3-理论平衡验证.md')
    open(path, 'w', encoding='utf-8').write('\n'.join(d.lines).rstrip() + '\n')
    print('wrote', path)
    dash_csv()


def dash_csv():
    out = os.path.join(HERE, 'out', 'dash')
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'uplift.csv'), 'w', newline='', encoding='utf-8') as f:
        wr = csv.writer(f)
        wr.writerow(['build', 'system', 'group', 'combo', 'combo_name', 'enemy', 'enemy_name', 'main', 'uplift', 'uplift_sys',
                     'target', 'per_share', 'break', 'per_sa', 'ehp'])
        for b in R.full:
            for g in G4:
                for c in COMBOS:
                    for e in ENEMIES:
                        rs = R.get(b, g, c, e)
                        if not rs:
                            continue
                        ehp = R.m('ehp_sys', b, g, c, e)
                        fill = R.m('def_fill', b, g, c, e)
                        wr.writerow([b, R.system[b], GN[g], c, CN[c], e, EN[e], int(c == R.best[b]),
                                     round(R.m('uplift', b, g, c, e), 4), round(R.m('uplift_sys', b, g, c, e), 4),
                                     GROUP_T[g], round(per_share(b, g, c) or 0, 3) if e == 'bal' else '',
                                     '' if R.m('break', b, g, c, e) is None else round(R.m('break', b, g, c, e), 4),
                                     round(R.m('per_sa', b, g, c, e), 3), round(ehp + fill, 4)])
    with open(os.path.join(out, 'effects.csv'), 'w', newline='', encoding='utf-8') as f:
        wr = csv.writer(f)
        wr.writerow(['group', 'effect', 'name', 'system', 'entry', 'shares', 'design_k', 'main', 'best', 'best_combo'])
        for g in G4:
            for x in effect_table(g).values():
                wr.writerow([GN[g], x['effect'], x['name'], x['system'], x['entry'] or '常驻', round(x['shares'], 1),
                             '' if x['k'] is None else round(x['k'], 3), '' if x['main'] is None else round(x['main'], 3),
                             round(x['best'], 3), x['best_combo'] or ''])
    with open(os.path.join(out, 'entries.csv'), 'w', newline='', encoding='utf-8') as f:
        wr = csv.writer(f)
        wr.writerow(['combo', 'combo_name', 'entry', 'entry_name', 'rate', 'reference'])
        er = R.entry_rates(3)
        for c in COMBOS:
            for e, v in er[c].items():
                if e == 'E18':
                    continue
                wr.writerow([c, CN[c], e, D.entries[e]['name'], round(v, 3), D.entries[e]['frequency']])
    with open(os.path.join(out, 'stages.csv'), 'w', newline='', encoding='utf-8') as f:
        wr = csv.writer(f)
        wr.writerow(['build', 'stage', 'uplift', 'target'])
        for b in R.full:
            for sk in STAGES:
                u = R.m('uplift', b, int(sk[0]), R.best[b], stage=sk)
                if u is not None:
                    wr.writerow([b, sk, round(u, 4), D.stages[sk]['target']])
    with open(os.path.join(out, 'summary.csv'), 'w', newline='', encoding='utf-8') as f:
        wr = csv.writer(f)
        wr.writerow(['key', 'group', 'mode', 'enemy', 'target', 'median', 'min', 'max', 'spread', 'passed', 'total'])
        for g in G4:
            for mode in ('main', 'ref', 'casual'):
                for e in ENEMIES:
                    us = [R.m('uplift', b, g, R.best[b] if mode == 'main' else mode, e) for b in R.full]
                    us = [u for u in us if u is not None]
                    if not us:
                        continue
                    ok = sum(1 for u in us if abs(u - GROUP_T[g]) <= TOL)
                    wr.writerow([f'{GN[g]}|{mode}|{e}', GN[g], mode, e, GROUP_T[g], round(statistics.median(us), 4),
                                 round(min(us), 4), round(max(us), 4), round((1 + max(us)) / (1 + min(us)) - 1, 4), ok,
                                 len(us)])
    print('wrote', out)


if __name__ == '__main__':
    main()

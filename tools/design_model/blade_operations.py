"""导出快捷查表、逐招条件和按效果 ID 检索的全量 CSV。操作文本按当前实例核实后维护。"""
from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / 'docs'
RES = ROOT / 'mod/src/generated/resources'
DB = RES / 'data/sdbf_dlc3_tetra/dlc3'


def read(path):
    return json.loads(path.read_text('utf8'))


entries = {e['id']: e for e in read(DB / 'entries.json')['entries']}
fx = {e['id']: dict(e, sys=f.stem) for f in sorted((DB / 'effects').glob('*.json')) for e in read(f)['effects']}
lang = read(RES / 'assets/sdbf_dlc3_tetra/lang/zh_cn.json')
traits = read(DB / 'material_traits.json')['traits']
moves = {
    'E01': '主手持刀，地面松开 Shift，短按右键命中。其他能产生拔刀剑命中事件的招式也可判定。',
    'E02': '地面快速点右键两次，让第一或第二刀命中。',
    'E03': '地面连点右键 4 次，第 2、3 刀后都不停顿。普通第 4 刀命中。',
    'E04': '进入刀的强化状态后连点右键 4 次，再接第 5 次。强化第 4、5 刀命中均可，普通 A4 不算。',
    'E05': '地面右键两下，稍停，再按右键。第三次输入打出两段重斩。',
    'E06': '地面右键三下，稍停再按，按节奏继续点右键。让连斩中段 B3 或 B4 命中。',
    'E07': '接上一步继续连斩，保持目标在范围内，让 B7 收尾命中。B7 是动作名，无需数七次按键。',
    'E08': '地面按住 Shift + S，再按右键上斩。保持右键可随刀跃起，两种上斩命中均可。',
    'E09': '空格起跳或上斩起跳。空中连点右键三下打 A3，或前两下后稍停，再接两下打 B4。需末段命中。',
    'E10': '人在空中时按住 Shift + S，点右键空坠斩。落地那一段必须打中。',
    'E11': '地面按住 Shift + W，点右键向目标突进。普通或快速迅冲斩命中均可。',
    'E12': 'Shift + W 发动迅冲斩，保持右键冲进目标，近身挑起后让升龙斩命中。单独上斩走 E08。',
    'E13': '多数刀长按右键蓄力，刀鞘亮起后松开。特殊 SA 按刀的说明释放。需要命中的效果请在 2 秒内补直击。',
    'E14': '站稳，松开方向键和 Shift，长按鼠标侧键 5 约 1 秒。原生超 SA 需妖刀、击杀至少 1000、满耐久且未封印，预留行动力。',
    'E15': '持有力量附魔且有耀魂的刀，点鼠标侧键 4 发剑，或用下文剑阵。第一把命中活体的幻影剑开启一轮。',
    'E16': '朝任意方向移动时点鼠标侧键 5，用无敌帧躲过来袭伤害。只位移、没有躲到攻击时不算。',
    'E17': '让非玩家生物实际打掉血。护甲、免伤与格挡结算后仍须有正伤害，自身派生伤害不计。',
    'E18': '首领出现可招架的红光时，用 Shift + S + 右键上斩，或 Shift + W + 右键迅冲斩。以首领进入破防判定为准。',
    'E19': '击杀非玩家生物，归属必须是你。DLC 派生伤害收尾也计入此项。',
    'E20': '按装备、环境和状态持续判定。没有统一按键，逐条条件在完整表中。',
    'J': '按默认 J，同时释放当前已装备、满足条件且冷却结束的主动技能。'
}
marks = dict(alch_spirit='灵蚀', frenzy_mark='狂痕', frost_chill='寒意', frost_frozen='冻态', hex_shadow='咒影',
             magnet_north='北极标记', ocean_wet='湿润', paper_wind='风压标记', paper_dusk='暮影刻痕',
             plague_blight='疫痕', scroll_hunter='猎手标记', shop_chalk='白垩标记', trim_spire='尖塔标记',
             wind_mark='风标', wind_mark_eye='风眼标记')
resources = dict(mech_power='动力', molten='熔火', bio_nutrient='营养', summon_reserve='援击储备', summon_token='招魂凭证')
slots = dict(blade_material='刀条', handle_material='刀柄', tsuba_material='刀镡', scabbard_material='刀鞘', wrap='裹柄', socket='镶嵌')
kinds = dict(attribute='常驻属性', modifier='调整数值', conditional_bonus='条件增伤', defense='减伤', heal_penalty='治疗削弱',
             buff_window='临时增益', mark='施加标记', resource='积累资源', shield='吸收护盾', merge_hit='本击增伤',
             guard='一次性减伤', attribute_window='限时属性', retaliate_heal='反击回血', armor_shred='削甲',
             heal='回复生命', vulnerable='施加易伤', cleanse='净化', hone_progress='增加打磨进度', next_hit='下一击增伤',
             sa_followup='同次 SA 追击', periodic_heal='定时回复', periodic_shield='定时护盾', night_vision='夜视',
             water_affinity='水下呼吸与夜视', periodic_block='格挡', mark_dot='标记持续伤害', gain_on_eat='进食获得资源',
             looting_chance='概率增加抢夺等级', xp_repair='用击杀经验修刀', scavenge='近战直杀拾取', piglin_neutral='猪灵中立',
             effect_shorten='缩短负面状态', active='主动技能', derived_damage='派生伤害')
damage = dict(cold='冰霜', fire='火焰', lightning='雷霆', physical='物理', magic='魔法', holy='神圣', poison='瘟疫',
              water='水流', wind='风属性', crystal='晶体', frenzy='癫火', true='真实')
family = dict(A='A 系', B='B 系', C='C 系', AIR='空中系', RUSH='突进系')


def join(items):
    return '、'.join(dict.fromkeys(items))


def source(e):
    src = e['source']
    key = src['key']
    if src['type'] == 'trait':
        return traits[key]['name'] + ' · ' + (join(slots[x] for x in e.get('slots', [])) or '材料')
    if src['type'] == 'improvement':
        return lang.get('tetra.improvement.' + key + '.name', key)
    if src['type'] == 'set':
        if key == '*':
            return f'同一纹样 {src["pieces"]} 件'
        return lang.get('tetra.improvement.armor/dlc3_trim/' + key + '.name', key) + ' ' + str(src['pieces']) + ' 件'
    item, _, variant = key.partition('#')
    label = lang.get('item.' + item.replace(':', '.'), item)
    return label + (' · ' + lang.get('tetra.variant.' + variant, variant) if variant else '')


def condition(c):
    k = c['type']
    t, n = c.get('seconds'), c.get('min', 1)
    if k == 'any':
        return '或'.join(condition(x) for x in c['conditions'])
    if k == 'combo_family':
        return (f'{t} 秒内用过' if t is not None else '当前') + join(family[f] for f in c['families'])
    if k == 'target_mark':
        return '目标有' + marks[c['id']] + (f'至少 {n} 层' if n > 1 else '')
    if k == 'player_resource':
        return resources[c['id']] + f'至少 {n} 层'
    if k == 'recent_entry':
        return f'{t} 秒内打中{entries[c["entry"]]["name"]}'
    if k == 'recent_effect':
        return f'{t} 秒内触发{fx[c["id"]]["name"]}'
    if k == 'rank':
        return f'评分至少 {n}'
    return dict(target_burning='目标正在燃烧', crouching='保持潜行', source_melee='近战受击',
                sa_recent=f'SA 后 {t} 秒内', recent_dodge=f'成功闪避后 {t} 秒内',
                recent_kill=f'击杀后 {t} 秒内', recent_hostile_hit=f'上次受敌对伤害后 {t} 秒内',
                target_within=f'目标距离不超过 {c.get("radius")} 格', food_level=f'饱食度至少 {n}',
                target_last_attacker=f'命中 {t} 秒内最后伤害你的敌人', has_shield='持有 DLC 护盾',
                nearby_enemies=f'{c.get("radius")} 格内至少 {n} 个敌人', solo_enemy=f'{c.get("radius")} 格内只有一个敌人',
                in_water_or_rain='在水中、气泡柱或雨中', target_airborne='目标离地',
                hp_after_hit_below=f'本击后生命值低于 {c.get("below", 0):.0%}', low_health=f'生命值低于 {c.get("below", 0):.0%}',
                health_above=f'生命值至少 {n:.0%}', target_effects=f'中毒、虚弱、凋零、重伤至少有 {n} 种',
                chance_attribute=f'按暴击率 × {c.get("scale", 1):g} 判定', moved_recently=f'{t} 秒内累计移动至少 {c.get("blocks")} 格',
                target_far='命中距离至少为触及的 2/3', durability_above=f'剩余耐久至少 {n:.0%}',
                light_below=f'玩家所在处光照低于 {c.get("level")}')[k]


def details(e, route=''):
    p, kind = e.get('params', {}), e['kind']
    notes = []
    if p.get('arm_seconds') and route in ('E13', 'E14'):
        notes.append(f'释放后 {p["arm_seconds"]} 秒内首次满足条件的直击')
    notes.extend(map(condition, e.get('conditions', [])))
    if p.get('form'):
        notes.append('选用' + dict(strike='强斩（默认）', chain='连斩', spread='扩散', **{'break': '破势'})[p['form']] + '刀式')
    if 'cost' in p:
        cost = p['cost']
        notes.append(('命中时' if cost.get('defer') else '') + f'消耗 {cost["amount"]} 点' + resources[cost['id']])
    for key, label in [('food_cost', '饱食度'), ('xp_cost', '经验值')]:
        if key in p:
            notes.append(f'消耗 {p[key]} 点{label}')
    if 'item_cost' in p:
        notes.append('消耗 1 个金粒')
    if p.get('consume_resource'):
        notes.append('消耗已有' + resources[p['consume_resource']])
    if p.get('consume_mark'):
        notes.append('兑现' + marks[p['consume_mark']])
    if 'apply_mark' in p:
        m = p['apply_mark']
        notes.append('施加' + marks[m['id']] + f'，持续 {m["duration"]} 秒')
    if 'once_per_sa' in p:
        notes.append('每次 SA 最多一次')
    if p.get('scale_by_charge'):
        notes.append('随蓄力提高')
    if 'self_damage' in p:
        d = p['self_damage']
        basis = '当前生命值' if d.get('of') == 'current' else '最大生命值'
        notes.append(f'自伤{basis}的 {d["percent"]:.0%}，生命值下限 {d["floor"]:.0%}')
    if kind == 'next_hit' and not targets(e):
        notes.append(f'{p["window"]} 秒内由本人下一次直接近战命中兑现')
    if kind == 'guard':
        notes.append(f'{p["window"]} 秒内下一次敌对直接伤害')
    if kind == 'retaliate_heal':
        notes.append('3 秒内反击上次近战攻击者')
    if kind == 'heal':
        notes.append('生命值未满')
    if kind == 'cleanse':
        notes.append('身上有可清除的负面状态')
    if kind == 'defense' and p.get('categories'):
        names = dict(all='所有', cold='冰', fire='火', projectile='投射物', lightning='雷', magic='魔法', holy='神圣',
                     melee='近战', hostile='敌对', dot='持续')
        notes.append(join(names.get(x, x) for x in p['categories']) + '伤害')
    if 'after_hit_seconds' in p:
        notes.append(f'上次受敌对伤害后 {p["after_hit_seconds"]} 秒内')
    if 'min_resource' in p:
        need = p['min_resource']
        notes.append(f'{resources[need["id"]]}至少 {need["min"]} 点')
    if 'no_damage_seconds' in p:
        notes.append(f'{p["no_damage_seconds"]} 秒未受伤')
    if 'light_below' in p:
        notes.append(f'玩家所在处光照低于 {p["light_below"]}')
    if p.get('direct_only'):
        notes.append('仅本人直击')
    if p.get('requires_items'):
        notes.append('还需装备 ' + join(p['requires_items']))
    if kind in ('periodic_heal', 'periodic_shield', 'mark_dot'):
        notes.append(f'每 {p["interval"]} 秒一次')
    if kind == 'mark_dot':
        notes.append('本人施加的' + marks[p['mark']] + '仍在')
    if kind == 'periodic_heal':
        notes.append('生命值未满')
    special = {
        'gain_on_eat': '实际进食，按食物营养值结算',
        'water_affinity': '玩家在水中',
        'effect_shorten': '受到对应的有限时长负面状态，仅取最大缩短量',
        'xp_repair': '刀有磨损且击杀掉落经验',
        'scavenge': '本人直接击杀非首领，背包有空位',
        'periodic_block': '格挡已就绪且仍有敌对伤害',
        'looting_chance': '击杀时判定抢夺等级',
        'attribute': '装备时生效，数值可能随连段切换',
        'modifier': '修正对应效果或资源，不单独触发',
        'piglin_neutral': '佩戴期间对猪灵生效',
        'heal_penalty': '玩家受到治疗时'
    }
    if kind in special and not targets(e):
        notes.append(special[kind])
    if e.get('cooldown'):
        notes.append(f'冷却 {e["cooldown"]} 秒')
    if e['id'] == 'charge_pierce':
        notes.append('同次 SA 首击后 8 刻内，仅后续命中增伤')
    if e['id'] == 'charge_recharge':
        notes.append('额外把本次部分蓄力保留给 8 秒内下一次 SA')
    if kind == 'active':
        notes.append(dict(petrify='石化减伤 4 秒，移速降低 25%', cleanse='清除一个负面状态', sands_of_time='记录接下来 4 秒的受击，结束时按伤害回复')[p['action']])
    if targets(e):
        notes.append('跟随并入目标的条件与冷却')
    return '，'.join(notes) or '满足通用条件即可'


def result(e):
    p = e.get('params', {})
    if e['kind'] == 'derived_damage':
        return '追加' + damage[p.get('damage_type', 'fire')] + '伤害'
    return kinds[e['kind']]



def targets(e):
    value = e.get('merge_into')
    return value.split(',') if isinstance(value, str) else (value or [])


def routes(e):
    p = e.get('params', {})
    parents = targets(e) or p.get('after')
    if parents:
        return list(dict.fromkeys(r for parent in parents for r in routes(fx[parent])))
    if e.get('active'):
        return ['J']
    if e['kind'] == 'sa_followup':
        return ['E13']
    if e.get('entry'):
        return [e['entry']] + p.get('also_entries', [])
    return ['E20']


def relation(e):
    p = e.get('params', {})
    if targets(e):
        return '并入' + join(fx[k]['name'] for k in targets(e)) + ('，缺主效果时可独立提供' if p.get('host_if_absent') else '')
    if p.get('after'):
        return '接在' + join(fx[k]['name'] for k in p['after']) + '成功后'
    if e.get('active'):
        return '主动'
    if e['kind'] == 'sa_followup':
        return '同次 SA 追击'
    if e.get('entry'):
        return '直接'
    return '被动或其他事件'


def family_info(e, field):
    return '，'.join(condition(c) for c in e.get(field, []))


def title(code):
    return entries[code]['name'] if code in entries else 'DLC 主动技能'


def generate():
    csv_path = DOC / 'DLC3-操作效果明细.csv'
    collected = set()
    with csv_path.open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['入口', '操作', '如何触发', '动作 ID', '关系', '效果名', '效果 ID', '来源示例', '来源键',
                         '结算类型', '附加条件与冷却', '基础连段加成条件', '窗口加成条件', '体系'])
        for code, action in moves.items():
            for e in fx.values():
                if code not in routes(e):
                    continue
                collected.add(e['id'])
                writer.writerow([code, title(code), action, ' / '.join(entries.get(code, {}).get('combos', [])),
                                 relation(e), e['name'], e['id'], source(e), e['source']['key'], result(e),
                                 details(e, code), family_info(e, 'family'), family_info(e, 'window_family'), e['sys']])
    assert collected == set(fx)
    direct = {k: [v for v in fx.values() if k in routes(v) and not targets(v) and not v.get('params', {}).get('after')]
              for k in moves}
    out = ['# 千界万锻：千机重构 · 拔刀剑操作与效果', '',
           '按当前主实例键位整理。右键指「使用物品」，Shift 指左 Shift。鼠标 4 是幻影剑，鼠标 5 是特殊行动。改过键时按控制设置中的功能名操作。', '',
           '先在刀、护甲或饰品上装备相应词条，留足行动力。表中列的是该动作可以触发的候选效果。实际触发还要满足下文的条件、消耗和冷却。', '',
           '## 一页速查', '', '| 操作 | 实战按法 | 可直接触发的效果 |', '|---|---|---|']
    for code in moves:
        if code == 'E20':
            continue
        out.append(f'| {code} · {title(code)} | {moves[code]} | {join(e["name"] for e in direct[code])} |')
    out.extend(['', '## 容易按错的地方', '',
        '- **同一次命中可以同时走通用入口和专属入口。** 例如 A1 会检查 E01 和 E02。没有专属入口的 A3、空中前两击等，只要产生有效的拔刀剑命中事件，也能走 E01。挥空不算。派生伤害不会再次引发通用普攻。多数 E01–E12 效果每个动作只判首个有效直击，明确允许多次判定的词条例外。',
        '- **停顿只改变分支。** 想打 B 却出了 A4，就把第 4 下稍放慢。想打 C 却出了纵斩，就把第 3 下稍放慢。若重新起手则停太久。强化判定以刀实际进入的招式为准，可用力量或饥饿状态练习 EX。普通 A4 和 EX 收尾不会同时计入。',
        '- **普通 SA 与超 SA 分开判定。** E13 读取成功的普通 SA 事件。E14 读取主包超 SA 的释放事件，该事件先于原生武器资格和招式优先级的最终检查。触发 E14 不代表刀已真正转入超 SA 动作。特殊刀还受各自规则限制。普通 SA 与超 SA 共用的两条火系效果均需目标着火。',
        '- **有两个不同的命中窗口。** 标有 2 秒的效果在释放后等待下一次符合条件的有效直击，可以补刀。贯虹要求首击属于本次 SA，且在释放后 100 刻内命中。它只加成从该首击起 8 刻内同一次 SA 的后续命中，首击本身不加成。',
        '- **幻影剑首中。** 点鼠标 4 发单剑，长按召唤环形剑阵。Shift + W 长按鼠标 4 后松开发急袭。Shift + S 长按在锁定目标周围生成剑环。Shift + S 后迅速换 W 并长按可出五月雨。首把剑命中活体才开一轮，距离上一轮首中超过 20 刻才重新判定。只生成剑或打空不算。',
        '- **闪避与幻影刃。** 方向键 + 鼠标 5 闪避。Shift + W + 鼠标 5 是另一种特殊移动，锁敌时瞬移、未锁敌时跃起。幻影刃或剑气没有单独的通用入口，移动本身也不触发 E15。看它实际产生的命中、SA 或成功闪避事件。',
        '- **J 一次释放全部可用技能。** 主包指南仍用 I。已保存过旧绑定时检查控制设置。主动技能没有可用目标、条件不足或仍在冷却时，不显示成功日志。',
        '- **如何核对。** 快捷栏左侧最多保留 4 条消息。高频同名提示会合并，不能据此统计打击次数。有 2 级命令权限时可用 `/dlc3 trace on` 查看招式与触发过程，结束后用 `/dlc3 trace off` 关闭。',
        '', '## 实战联动示例', '',
        '1. **闪避接反击**　成功闪避后 1.5 秒内用 A1 或 A2 触发刺击。也可在 1.75 秒内让新一轮幻影剑首中触发放逐，幻术迷灯的窗口为 3 秒。',
        '2. **施加标记后兑现**　用 B3/B4 施加灵蚀标记，继续到 B7 触发灵蚀血槽。也可用 C 施加北极标记，再由普通 SA 后的直击或幻影剑首中放电。',
        '3. **空中追击**　Shift + S 按住右键上斩起跳，接空中收尾兑现风标。装有暮影刻痕时，空中收尾施加标记，再用空坠斩落地段兑现。',
        '4. **暗处发动 SA**　穿齐幽静 4 件，释放普通 SA，2 秒内在光照低于 8 的位置打出有效直击。若敌人也在燃烧，可一并检查超载或烈阳引爆。',
        '', '## 逐项触发条件', '',
        '来源栏显示一个可识别的来源，附属变体、并入效果和所有内部 ID 见 [操作效果明细](DLC3-操作效果明细.csv)。冷却按效果分别计算。连段加成条件影响数值，只有明确写在附加条件里的限制才决定能否触发。', ''])
    for code, effects in direct.items():
        if code == 'E20':
            continue
        out.extend([f'### {code} · {title(code)}', '', moves[code], '',
                    '| 效果 | 来源示例 | 结算 | 附加条件与冷却 |', '|---|---|---|---|'])
        for e in effects:
            out.append(f'| {e["name"]} | {source(e)} | {result(e)} | {details(e, code)} |')
        out.append('')
    out += ['## 成功后继续触发的效果', '',
            '先让前置效果成功，再检查下表中的联动。多个前置满足其中一个即可。', '',
            '| 前置效果 | 联动 | 结算 | 附加条件与冷却 |', '|---|---|---|---|']
    for e in fx.values():
        after = e.get('params', {}).get('after')
        if after:
            out.append(f'| {join(fx[k]["name"] for k in after)} | {e["name"]} | {result(e)} | {details(e)} |')
    out.extend(['', '## 常驻、受击和其他事件', '',
        '- **闪避成功后**　轻甲衬与以太核心获得 3 秒判定窗口，分别在受到伤害和受到投射物伤害时判定。B 系中段命中后 2 秒内，战斗姿态纹样 2 件可抵挡部分近战伤害。',
        '- **击杀后**　经验修复卷轴需要本次击杀掉落经验且主手拔刀剑有磨损。拾遗要求本人直接击杀非首领，掠夺是概率增加抢夺等级。它们分别监听经验、物品掉落与抢夺等级，和 E19 的击杀判定有区别。',
        '- **其他联动**　疫痕仍在时，毒液按周期结算。回蓄保留部分蓄力给下一次 SA。带有营养词条时进食可补充营养。常驻属性、资源上限、全身加成和并入项通常不单列触发提示。',
        '', f'[全部 {len(fx)} 条效果定义与入口](DLC3-操作效果明细.csv) 包含同一效果的多入口、联动、并入项与被动。按效果 ID 去重统计。并入项只改变已有结算，个别允许补出主效果的条目另有标记。表中的 E20 是便于筛选的分类，包含没有招式按键的被动和其他事件。', '',
        '## 核对依据', '',
        '主实例 options.txt、主包 1.2.2 内置的拔刀剑实操指南、SlashBlade Resharped 1.9.68 的招式与输入判断，以及 DLC3 的 entries.json、effects、EventRouter、EffectRuntime、ChargeTracker 和 LoadoutParser。按键和战斗路径由本地文件核对，未逐招实机验证。', ''])
    (DOC / 'DLC3-拔刀剑操作与效果.md').write_text('\n'.join(out), encoding='utf8')
    print(len(fx), 'effects;', sum(bool(e.get('entry')) for e in fx.values()), 'direct;',
          sum(bool(targets(e)) for e in fx.values()), 'merged;', sum('after' in e.get('params', {}) for e in fx.values()), 'chained')


if __name__ == '__main__':
    generate()

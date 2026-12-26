"""把设计模型导出为 DLC 模组的数据文件。

用法：python3 export.py [--out <目录>] [--instance <整合包 minecraft 目录>]

默认写到仓库的 mod/src/generated/resources/，构建模组时一起打包。输出目录只放导出结果，这次没有写到的
旧文件会被删除。生成的文件不要手改：改数值改对应的 gen_*.py，改语言补充表改 lang/*.json，然后重新运行本脚本。

导出内容
- data/sdbf_dlc3_tetra/dlc3/balance.json         平衡模型的常数（1 份、单次上限、防御预算、配装位份额、阶段）
- data/sdbf_dlc3_tetra/dlc3/entries.json         入口 E01–E20 与招式，招式所属的连段族
- data/sdbf_dlc3_tetra/dlc3/material_traits.json 材料词条表（272 行合并后按材料 key 列出）
- data/tetra/materials/<类别>/<key>.json          DLC 单品材料与注册材料的 Tetra 定义
- data/tetra/improvements|schematics/...          DLC 镶嵌（与主包 socket 同组）、升格（dlc3_ascend 组）
- data/sdbf_dlc3_tetra/dlc3/effects/<体系>.json  体系脚本 EFFECTS 给出的效果表，套上平衡调整方案（plan_effects.json）
- data/tetra/improvements|schematics|modules/... 体系的施工改造、打磨线、模块化饰品的模块与原理图
- assets/sdbf_dlc3_tetra/lang/*.json              材料名称与 lang/ 下的补充条目

DLC 材料的基础属性按主包「数值设计-阶段数值与 Tetra 拔刀剑」第 5 节的检查清单计算：
取子档的攻击参考 A，按类别的硬度占比 r 解 2.0h + 0.5d + w(0.5h + 0.5d) = A；
其余参数取主包同阶段、同类别材料的中位数。参考数据见 main_tetra_reference.json。

平衡调整方案：plan_effects.json 由 tools/balance_sim/plan_export.py 生成，记每条效果调整前数值的倍数、连段外数值、
连段族与按关键部件分的变体（字段见 README）。导出时按「体系脚本的数值 × 倍数」写入；调整前的数值另存到
tools/balance_sim/out/base_values.json，供 balance_sim 按调整前的数值重算方案。
"""
import os, sys, re, json, io, contextlib, importlib, statistics, argparse, tempfile, math

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
NS = 'sdbf_dlc3_tetra'

ap = argparse.ArgumentParser()
ap.add_argument('--out', default=os.path.join(REPO, 'mod', 'src', 'generated', 'resources'))
ap.add_argument('--instance', default=os.path.normpath(os.path.join(REPO, '..')))
ARGS = ap.parse_args()

TMP = tempfile.mkdtemp(prefix='dlc3_export_')
os.environ['DLC3_DOCS'] = TMP          # 导入 gen_*.py 时生成的文档写到临时目录，不动仓库的 docs/
sys.path.insert(0, HERE)
import tpl
tpl.Doc.save = lambda s, p: 0          # 只取数据，不写文档
from entries import ENTRIES, RANK, FAMILIES
from model import G, SLOTS, AVAIL, S_DEF, unit, dunit, rows as STAGE_ROWS, GROUPS
from calc import CAP, REPB

WARN = []
def warn(msg): WARN.append(msg)

WRITTEN = set()

def write(rel, obj):
    path = os.path.join(ARGS.out, rel)
    WRITTEN.add(os.path.normpath(path))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')
    return path

# ---------------------------------------------------------------- 平衡常数
SLOT_IDS = {'刀条材料': 'blade_material', '刀柄材料': 'handle_material', '刀鞘材料': 'scabbard_material',
            '刀镡材料': 'tsuba_material', '缠带': 'wrap', '镶嵌': 'socket', '血槽': 'fuller', '刃形': 'edge',
            '鞘芯': 'core', '鞘符': 'charm', '打磨': 'hone', '证印（1 枚）': 'seal', '纹饰与套装（4 件）': 'trim',
            '甲片强化（4 件）': 'plate', '护甲镶嵌（4 件）': 'armor_socket', '锻核位': 'forge_heart',
            '咒戒位': 'hex_ring'}

def export_balance():
    groups = {}
    for g in '1234':
        groups[g] = {'unit': round(unit(g), 6), 'defense_unit': round(dunit(g), 6), 'cap': CAP[g],
                     'available_shares': AVAIL[g], 'defense_budget': S_DEF[g],
                     'baseline_output': round(G[g]['dbase'], 4), 'armor_ratio': round(G[g]['r'], 4),
                     'magic_resistance': round(G[g]['mr'], 2), 'reference_attack': REPB[g]}
    stages = {r['key']: {'group': r['key'][0], 'target': r['T'], 'monster_health': r['H'],
                         'armor_ratio': round(r['r'], 4), 'magic_resistance': r['mr'],
                         'baseline_output': round(r['dbase'], 4)} for r in STAGE_ROWS}
    slots = {SLOT_IDS[n]: {'offense': round(o * 100), 'defense': round(d * 100)} for n, o, d in SLOTS}
    obj = {'groups': groups, 'stages': stages, 'slots': slots,
           'overflow_window_seconds': 3, 'secondary_target_cap': 0.6,
           'k_range': [0.85, 1.35], 'rank_bonus': {r: b - 1 for r, b in RANK}}
    write(f'data/{NS}/dlc3/balance.json', obj)

def export_entries():
    out = []
    for eid, name, state, freq, k, note in ENTRIES:
        combos = re.findall(r'[a-z][a-z0-9_]+', state) if re.match(r'^[a-z_0-9、 ]+$', state) else []
        out.append({'id': eid, 'name': name, 'combos': combos, 'frequency': freq, 'k': k})
    write(f'data/{NS}/dlc3/entries.json', {'entries': out, 'families': FAMILIES})

# ---------------------------------------------------------------- 材料词条表
TRAIT_IDS = {
 '焰势': 'blaze', '霜势': 'frost_edge', '炙烤': 'scorch', '雷鸣': 'thunder', '锐势': 'keen', '凝霜': 'rime',
 '轻锋': 'light_edge', '碎岩': 'rock_shatter', '蓄势': 'momentum', '坚锋': 'hard_edge', '猛刺': 'lunge',
 '精准': 'precision', '寒核': 'frost_core', '浮空': 'airborne', '反震': 'recoil', '贯虹': 'rainbow_pierce',
 '暴伤': 'crit_damage', '灼核': 'blaze_core', '游侠': 'ranger', '剑势': 'sword_force', '疫强': 'plague_power',
 '坚壁': 'bulwark', '咒刻': 'hex_carve', '唤雷': 'call_lightning', '血肉': 'flesh', '幸运暴击': 'lucky_crit',
 '护持': 'ward', '剑气': 'sword_qi', '风之力': 'wind_force', '稳蓄': 'steady_charge', '癫狂': 'frenzy',
 '放电': 'discharge', '重击': 'heavy_blow', '驱役': 'command', '原初核心': 'primal_core', '凶势': 'ferocity',
 '磁吸': 'magnetism', '迷失': 'lost', '疫伤': 'plague_wound', '狂热': 'fervor', '刃缘': 'edge_rim',
 '招魂': 'soul_call', '增幅': 'amplify', '回风': 'return_wind', '护绒': 'padding', '凶器': 'weapon_form',
 '战意': 'battle_will', '咒蚀': 'hex_corrode', '传动': 'drive_train', '锯齿': 'serration',
 '海之子': 'child_of_sea', '多重': 'multi', '蔓延': 'spread', '混沌': 'chaos',
 '晶态': 'crystal_state', '回蓄': 'recharge', '磁流核': 'flux_core', '机械之星': 'mech_star',
 '奢侈打击': 'lavish_strike', '海洋之心': 'heart_of_sea', '潮涌': 'surge', '汲养': 'nourish_draw',
 '时之沙': 'sands_of_time', '疾风': 'gale', '嚣张': 'arrogance', '暴怒': 'rage',
 '拾遗': 'scavenge', '延锋': 'far_edge', '掠夺': 'plunder',
 '牵步': 'tether_step', '进身': 'close_in', '直觉': 'intuition',
}
SYSTEM_IDS = {'gen_alch': 'alchemy', 'gen_armor': 'armor', 'gen_bio': 'bio', 'gen_cata': 'cataclysm',
              'gen_charge': 'charge', 'gen_crit': 'crit', 'gen_curse': 'curse', 'gen_fire': 'fire',
              'gen_forge': 'forge', 'gen_frost': 'frost', 'gen_head': 'headhunt', 'gen_hex': 'hex',
              'gen_magnet': 'magnet', 'gen_mech': 'mech', 'gen_metal': 'metal', 'gen_ocean': 'ocean',
              'gen_paper': 'paper', 'gen_phantom': 'phantom', 'gen_phys': 'phys', 'gen_plague': 'plague',
              'gen_frenzy': 'frenzy', 'gen_scroll': 'scroll', 'gen_seal': 'seal', 'gen_shop': 'shop',
              'gen_socket': 'socket', 'gen_stone': 'stone', 'gen_summon': 'summon', 'gen_thunder': 'thunder',
              'gen_trim': 'trim', 'gen_wind': 'wind', 'gen_wood': 'wood', 'gen_rift': 'rift'}

# 部件接受的材料类别（主包 kubejs/data/tetra/modules|improvements/slashblade 的现值）
ACCEPTS = {
    'blade': {'metal', 'wood', 'bone', 'gem', 'stone'},
    'brittle_blade': {'gem', 'bone', 'stone', 'fibre', 'skin', 'fabric', 'scale', 'misc'},
    'handle': {'metal', 'wood', 'bone', 'rod'},
    'scabbard': {'fibre', 'skin', 'fabric', 'metal', 'wood', 'scale', 'misc'},
    'tsuba': {'metal', 'gem', 'bone', 'wood', 'fabric', 'fibre', 'skin', 'scale', 'misc'},
    'wrap': {'skin', 'fabric', 'fibre'},
    'socket': {'bone', 'gem', 'misc', 'scale', 'skin', 'stone', 'socket', 'dlc3_socket'},
}
PART_NAMES = {'柄': 'handle', '鞘': 'scabbard', '镡': 'tsuba'}

# 来源一栏写不出 key 的材料
SOURCE_OVERRIDES = {
    # Tetra uses the material key in generated socket improvements, not the file stem.
    '末影珍珠': ['socket_ender_pearl'],
    '金星石、炎狱尖塔块': ['venus_stone', 'infernal_spire_block'],
    '硅岩锭、武器级硅岩': ['naquadah_ingot', 'naquadah'],
    '龙锭、涅槃凤凰锭': ['draconium_ingot', 'alter_phoenix'],
    '安山岩、闪长岩、花岗岩': ['andesite', 'diorite', 'granite'],
    '橡木、白桦、云杉、丛林、金合欢、深色橡木、樱花木板': ['oak', 'birch', 'spruce', 'jungle', 'acacia', 'dark_oak', 'cherry'],
}
# 防御份额的词条（与同一部件上的输出词条可以并存）
DEFENSE_TRAITS = {'bulwark', 'ward', 'padding', 'sands_of_time', 'nourish_draw'}
# 不在材料词条表里、由体系文档正文给出参数的注册材料
EXTRA_MATERIALS = [
    {'key': 'dlc3_paper_core_rod', 'category': 'rod', 'origin': 'registered', 'item': f'{NS}:paper_core_rod',
     'name': '纸芯杆', 'stage': '1.1', 'group': '1', 'systems': ['paper'], 'traits': [],
     # 刀鞘书页文档：硬度和密度取 1.1 档攻击参考的 85%，完整度 +1，移速 +2%
     'params': {'attack_scale': 0.85, 'integrityGain': 1, 'attributes': {'**generic.movement_speed': 0.02}}},
]
# 新增物品规则第 3 节：注册的部件材料
REGISTERED = {'焦木板': 'scorched_planks', '纸芯杆': 'paper_core_rod',
              '绯赤磁钕锭': 'scarlet_neodymium_ingot', '蔚蓝磁钕锭': 'azure_neodymium_ingot'}

def load_rows():
    rows = []
    for f in sorted(os.listdir(HERE)):
        if not (f.startswith('gen_') and f.endswith('.py')):
            continue
        name = f[:-3]
        with contextlib.redirect_stdout(io.StringIO()):
            mod = importlib.import_module(name)
        M = getattr(mod, 'mats', None) if name == 'gen_fire' else getattr(mod, 'M', None)
        for r in M or []:
            if len(r) >= 7:
                rows.append((SYSTEM_IDS[name], r))
    return rows

def parse_cell(text, column, category):
    """把一格词条文字拆成 [(部件, 词条 id, 档, 标注)]。column: 0 刀条, 1 柄鞘镡, 2 镶嵌与缠带。"""
    out = []
    cell_has_wrap = '（缠带）' in text
    cell_has_socket = '（镶嵌）' in text
    for part in re.split(r'[；;]', text):
        part = part.strip()
        if part in ('', '—'):
            continue
        m = re.match(r'^(.+?)(?:\s*(\d)\s*档)?\s*(?:（(.+?)）)?$', part)
        name, tier, note = m.group(1).strip(), m.group(2), m.group(3) or ''
        name = re.sub(r'（.*$', '', name)
        if name not in TRAIT_IDS:
            warn(f'未登记的词条名：{name}（{part}）')
            continue
        trait = TRAIT_IDS[name]
        tier = int(tier) if tier else None
        tags = []
        if '功能' in note: tags.append('function')
        if '南极' in note: tags.append('south')
        if '北极' in note: tags.append('north')
        if column == 0:
            slots = ['brittle_blade'] if '易碎' in note else [s for s in ('blade', 'brittle_blade') if category in ACCEPTS[s]]
        elif column == 1:
            named = [PART_NAMES[c] for c in PART_NAMES if c in note]
            slots = named or ['handle', 'scabbard', 'tsuba']
            slots = [s for s in slots if category in ACCEPTS[s]] or named
        else:
            if '缠带' in note: slots = ['wrap']
            elif '镶嵌' in note: slots = ['socket']
            elif cell_has_wrap: slots = ['socket']
            elif cell_has_socket: slots = ['wrap']
            else: slots = ['socket', 'wrap']
            slots = [s for s in slots if category in ACCEPTS[s]]
            if not slots:
                continue      # 多类别材料：这一格的词条属于另一个类别
        if not slots:
            warn(f'{part}：类别 {category} 放不进任何部件')
        for s in slots:
            out.append((s, trait, tier, tags))
            if '附直觉' in note:
                out.append((s, 'intuition', tier, ['function']))     # 直觉：击杀加打磨进度（暴击体系）
    return out

def material_entries(system, r):
    """一行材料 → [(key, 类别, 来源, 物品 id 或 None, 名称)]"""
    name, source, stage, cats = r[0], r[1], r[2], r[3]
    item = None
    m = re.search(r'`([a-z0-9_.-]+:[a-z0-9_/.-]+)`', name)
    if m: item = m.group(1)
    plain = re.sub(r'\s*`[^`]*`', '', name).strip()
    plain_clean = re.sub(r'（.*?）', '', plain).strip()
    categories = [c.strip() for c in cats.split('、')]
    if plain_clean in REGISTERED:
        return [(f'dlc3_{REGISTERED[plain_clean]}', c, 'registered', f'{NS}:{REGISTERED[plain_clean]}', plain_clean)
                for c in categories]
    if source.startswith('DLC'):
        if not item:
            warn(f'DLC 材料缺物品 id：{name}')
            return []
        key = 'dlc3_' + re.sub(r'[^a-z0-9_]', '_', item.split(':', 1)[1])
        return [(key, c, 'dlc', item, plain_clean) for c in categories]
    names = [n.strip() for n in plain_clean.split('、')]
    if plain_clean in SOURCE_OVERRIDES:
        keys = SOURCE_OVERRIDES[plain_clean]
    else:
        keys = re.findall(r'`([^`]+)`', source)
        keys = [k for k in keys if not k.startswith('forge:')]
        if not keys:
            warn(f'找不到材料 key：{name}｜{source}')
            return []
        keys = [k.split('/')[-1] for k in keys]
    origin = 'tetra' if source.startswith('Tetra') and '主包' not in source else 'main'
    out = []
    for i, k in enumerate(keys):
        nm = names[i] if len(names) == len(keys) else plain_clean
        out.extend((k, c, origin, None, nm) for c in categories)
    return out

def export_material_traits():
    mats = {}
    for system, r in load_rows():
        stage = r[2].split('／')[0].strip()
        group = stage[0]
        for key, cat, origin, item, nm in material_entries(system, r):
            ent = mats.setdefault((key, cat), {'key': key, 'category': cat, 'origin': origin, 'item': item,
                                               'name': nm, 'stage': stage, 'group': group,
                                               'systems': [], 'traits': []})
            if system not in ent['systems']:
                ent['systems'].append(system)
            if ent['stage'] != stage:
                warn(f'{key}：两处阶段不同（{ent["stage"]}、{stage}）')
            for col in range(3):
                for slot, trait, tier, tags in parse_cell(r[4 + col], col, cat):
                    if tier is None:
                        tier = int(group)
                    share = 'function' if 'function' in tags else ('defense' if trait in DEFENSE_TRAITS else 'offense')
                    clash = [t for t in ent['traits'] if t['slot'] == slot and t['trait'] != trait
                             and t['share'] == share and share != 'function']
                    if clash:
                        warn(f'{key}：{slot} 位有两个词条（{clash[0]["trait"]}、{trait}）')
                    if not any(t['slot'] == slot and t['trait'] == trait for t in ent['traits']):
                        ent['traits'].append({'slot': slot, 'trait': trait, 'tier': tier, 'share': share,
                                              'tags': tags, 'system': system})
    for extra in EXTRA_MATERIALS:
        mats[(extra['key'], extra['category'])] = {k: v for k, v in extra.items() if k != 'params'}
    out = sorted(mats.values(), key=lambda e: (e['category'], e['key']))
    write(f'data/{NS}/dlc3/material_traits.json',
          {'traits': {t: {'name': n} for n, t in sorted(TRAIT_IDS.items(), key=lambda x: x[1])},
           'materials': out})
    return out

# ---------------------------------------------------------------- DLC 材料的 Tetra 定义
def read_main_materials():
    base = os.path.join(ARGS.instance, 'kubejs', 'server_scripts', 'tetra')
    mats = {}
    if not os.path.isdir(base):
        warn(f'找不到主包 Tetra 脚本目录 {base}，DLC 材料只能用默认参数')
        return mats
    num = lambda s: float(s) if s and re.match(r'^-?[\d.]+$', s) else None
    for f in sorted(os.listdir(base)):
        if not f.endswith('.js'):
            continue
        s = open(os.path.join(base, f), encoding='utf-8').read()
        for m in re.finditer(r'tetraMaterialBuilder\(event,\s*["\']([^"\']+)["\'](?:\s*,\s*\d+)?\)([\s\S]*?)\.build\(\)', s):
            key, body = m.groups()
            g = lambda pat: (re.search(pat, body) or [None, None])[1]
            mats[key] = {
                'category': g(r'setCategory\("([^"]+)"\)'),
                'primary': num(g(r'setPrimary\(([-\d.]+)\)')), 'secondary': num(g(r'setSecondary\(([-\d.]+)\)')),
                'tertiary': num(g(r'setTertiary\(([-\d.]+)\)')), 'durability': num(g(r'setDurability\(([-\d.]+)\)')),
                'integrityCost': num(g(r'setIntegrityCost\(([-\d.]+)\)')),
                'integrityGain': num(g(r'setIntegrityGain\(([-\d.]+)\)')),
                'magicCapacity': num(g(r'setMagicCapacity\(([-\d.]+)\)')),
                'toolLevel': num(g(r'setToolLevel\(([-\d.]+)\)')),
                'toolEfficiency': num(g(r'setToolEfficiency\(([-\d.]+)\)')),
                'items': re.findall(r"addItemMaterial\(['\"]([^'\"]+)['\"]\)", body),
                'tag': g(r"setTagMaterial\(['\"]([^'\"]+)['\"]\)"),
                'textures': re.findall(r'addTexture\("([^"]+)"\)', body),
                'attributes': [(a, float(x)) for a, x in re.findall(r'addAttributes\("([^"]+)",\s*([-\d.]+)\)', body)],
            }
    return mats

def round_stat(x):
    return int(round(x)) if x >= 10 else round(x, 1)

def export_dlc_materials(entries):
    ref = json.load(open(os.path.join(HERE, 'main_tetra_reference.json'), encoding='utf-8'))
    main = read_main_materials()
    tints = {}
    tint_path = os.path.join(HERE, 'dlc_material_tints.json')
    if os.path.exists(tint_path):
        tints = json.load(open(tint_path, encoding='utf-8'))
    # 主包材料的子档：按物品或标签对上参考表
    sub_of = {}
    for r in ref['materials']:
        sub_of[str(r['id']).lstrip('#')] = r['substage']
    for k, d in main.items():
        for it in d['items'] + ([d['tag']] if d['tag'] else []):
            if it in sub_of:
                d['substage'] = sub_of[it]
    def stage_of(sub):
        m = re.match(r'^(\d\.\d)', sub or '')
        return m.group(1) if m else None
    def pick(field, category, stage, group):
        pools = [[d for d in main.values() if d['category'] == category and stage_of(d.get('substage')) == stage],
                 [d for d in main.values() if d['category'] == category and (stage_of(d.get('substage')) or 'x')[0] == group],
                 [d for d in main.values() if stage_of(d.get('substage')) == stage],
                 [d for d in main.values() if (stage_of(d.get('substage')) or 'x')[0] == group],
                 [d for d in main.values() if d['category'] == category]]
        for p in pools:
            vals = [d[field] for d in p if d.get(field) is not None]
            if len(vals) >= 2:
                return statistics.median(vals)
        return None
    def ratio(category, a, b):
        vals = [d[a] / (d[a] + d[b]) for d in main.values()
                if d['category'] == category and d.get(a) and d.get(b)]
        return statistics.median(vals) if vals else 0.6
    def tert_ratio(category):
        vals = [d['tertiary'] / (d['primary'] + d['secondary']) for d in main.values()
                if d['category'] == category and d.get('tertiary') and d.get('primary') and d.get('secondary')]
        return statistics.median(vals) if vals else 0.3
    def textures(category):
        from collections import Counter
        c = Counter(tuple(d['textures']) for d in main.values() if d['category'] == category and d['textures'])
        return list(c.most_common(1)[0][0]) if c else ['default']
    attack_ref = ref['attack_reference']
    def attack_for(sub):
        if sub in attack_ref:
            return attack_ref[sub], ''
        st = stage_of(sub) or sub
        same = sorted((k for k in attack_ref if k.startswith(st + '.')), key=lambda s: [int(x) for x in s.split('.')])
        if same:
            return attack_ref[same[0]], f'用 {same[0]} 的参考'
        if st == '4.2':
            return round(attack_ref['4.1.4'] * 1.1), '4.2 无主包参考，按 4.1.4 × 1.1 估'
        return None, '无参考'
    rows = []
    lang = {}
    stats = {}
    for e in entries:
        if e['origin'] not in ('dlc', 'registered'):
            continue
        key, cat, sub, group = e['key'], e['category'], e['stage'], e['group']
        stage = stage_of(sub) or (sub + '.0' if re.match(r'^\d\.\d$', sub) else None) or sub
        stage = stage if re.match(r'^\d\.\d$', stage) else sub[:3]
        tint = tints.get(e['item'], '9a9a9a')
        mat = {'key': key, 'category': cat, 'material': {'items': [e['item']], 'count': 1},
               'tints': {'glyph': tint, 'texture': tint}, 'requiredTools': {'hammer_dig': 1}, 'replace': True}
        note = ''
        if cat == 'dlc3_socket':
            mat.update({'primary': 0, 'secondary': 0, 'tertiary': 0, 'durability': 0, 'integrityCost': 0,
                        'integrityGain': 0, 'magicCapacity': 0, 'textures': ['default']})
        else:
            A, note = attack_for(sub)
            params = next((x['params'] for x in EXTRA_MATERIALS if x['key'] == key), {})
            if params.get('attack_scale'):
                A = A * params['attack_scale']
                note = (note + '；' if note else '') + f'攻击参考 × {params["attack_scale"]}'
            cap = ref['refine_cap'].get(stage, 10)
            w = 1 - 1 / (1 + ref['k'] * cap)
            r = ratio(cat, 'primary', 'secondary')
            S = A / (1.5 * r + 0.5 + 0.5 * w)
            mat.update({
                'primary': round_stat(r * S), 'secondary': round_stat((1 - r) * S),
                'tertiary': round_stat(tert_ratio(cat) * S),
                'durability': int(round(pick('durability', cat, stage, group) or 100)),
                'integrityCost': int(round(pick('integrityCost', cat, stage, group) or 1)),
                'integrityGain': int(round(pick('integrityGain', cat, stage, group) or 2)),
                'magicCapacity': int(round(pick('magicCapacity', cat, stage, group) or 60)),
                'toolLevel': int(round(pick('toolLevel', cat, stage, group) or 1)),
                'toolEfficiency': round(pick('toolEfficiency', cat, stage, group) or 4, 1),
                'textures': textures(cat)})
            if params.get('integrityGain') is not None:
                mat['integrityGain'] = params['integrityGain']
            if params.get('attributes'):
                mat['attributes'] = params['attributes']
            stats.setdefault(key, (mat['primary'], mat['secondary'], params.get('attack_scale', 1)))
            rows.append((key, cat, sub, A, round(w, 3), mat['primary'], mat['secondary'], mat['tertiary'],
                         mat['durability'], mat['integrityCost'], mat['integrityGain'], note))
        write(f'data/tetra/materials/{cat}/{key}.json', mat)
        lang[f'tetra.material.{key}'] = e['name']
        lang[f'tetra.material.{key}.prefix'] = e['name']
    # 保留改造键和互斥组。WorkbenchRules.mergeSocket 在主包覆盖原理图后将材料接入普通镶嵌。
    write('data/tetra/improvements/slashblade/tsuba/dlc3_socket.json',
          [{'materials': ['tetra:dlc3_socket/'], 'key': 'slashblade/dlc3_socket/', 'level': 0, 'group': 'socket'}])
    return rows, lang, stats

# ---------------------------------------------------------------- 施工门槛（P2-06）
# 主包唯一要求锤等级的 Tetra 改造是注魂 I–VII（锤等级 = 档），耀魂媒介依次为耀魂碎片 ×2/×4、
# 耀魂铁锭 ×1/×2/×3、耀魂宝珠 ×1/×2。DLC 按施工所在阶段对应的耀魂媒介，取主包同一媒介段的最高锤等级：
# 2.1–2.2（耀魂碎片）2，2.3（耀魂铁锭）5，3.1 起（耀魂宝珠及以上）7。7 也是主包材料工具等级上限 6
# 加锤头打磨 +1 能到的最高值，所以 3.2 以后不再升高。1.x 与材料自身的门槛相同，为 1。
def hammer_level(sub):
    st = (sub or '1.1')[:3]
    if st[0] in '01':
        return 1
    if st in ('2.1', '2.2'):
        return 2
    if st == '2.3':
        return 5
    return 7

# ---------------------------------------------------------------- 升格（P2-05）
# 规则见 docs/DLC3-材料获取与阶段分布.md 第 4 节。实现上的取法（2026-12-02 作者确认，记在 docs/DLC3-实装计划.md 第 7 节）：
# - 目标子档取催化材料在主包的子档（催化表里同一主题的材料分属不同子档）；
# - 耀魂媒介：3.1 宝珠 ×2，3.2–3.3 结晶 ×1，4.1.1–4.1.2 冰晶合金锭 ×1，4.1.3 星浆 ×1，4.1.4 起三八面魂 ×1
#   （2026-12-02 作者定）；同一种媒介的目标合成一张原理图；
# - 部件攻击：按目标子档的攻击参考 × ASCEND_ATTACK（0.9，略低于目标阶段，作为升格的代价；2026-12-02 作者定）、
#   目标阶段的刀魂预期系数 w、材料自身的硬度占比重解硬度和密度，
#   差值按主包模块的 extract 系数折成改造的攻击伤害与刀魂强化（DLC 材料），或全部折成攻击伤害（主包与
#   Tetra 自带材料，刀魂部分按 w 折算）；重算后低于现值时不降；
# - 刀镡不给攻击，只升词条档；镶嵌、缠带的升格是挂在刀镡、刀柄上的改造，只升该镶嵌或缠带材料的词条档；
# - 同一模块的升格（含镶嵌、缠带升格）同属 dlc3_ascend 组，只能有一档。
ASCEND_CATALYSTS = {          # 主题：(三阶催化, 四阶催化)，名称对 main_tetra_reference.json
    'fire': (['龙锭', '混沌真理', '硅岩锭', '武器级硅岩'], ['虹移之熵']),
    'frost': (['风暴精华', '蜂王浆', '锚之碎片'], ['星浆晶体', '冰晶合金锭', '不融冰']),
    'storm': (['星空循环组件', '凯金锭', '风暴精华'], ['风暴氢晶']),
    'phys': (['泪宝石', '算力锭', '硅岩铁合金', '神龙核心'], ['陨铁锭']),
    'crit': (['δ尘', '飞龙核心', '辐射零件组'], ['ε尘']),
    'magic': (['泰拉钢', '古代灵魂', '合一碎片'], ['氮质体膜片']),
    'madfire': (['奇异物质尘', '混沌核心'], ['神门残片']),
    'action': (['富硅小行星岩', 'α尘', '高级控制水晶', '大型控制水晶'], ['强韧神经腺']),
    'defense': (['压缩铁锭', '奇点合金', '遗弃青铜锭', '补天合金锭'], ['泰坦二型复合锭', '托林纤维']),
    'general': (['多面仙馔密酒'], ['神门残片']),
}
# 体系 → 主题（咒印体系已改为魔法体系；行动力对应贯虹蓄力；癫火体系由辐射体系改造）。
# 不在表里的体系只用通用催化
ASCEND_SYSTEM_THEME = {'fire': 'fire', 'frost': 'frost', 'thunder': 'storm', 'wind': 'storm',
                       'phys': 'phys', 'crit': 'crit', 'hex': 'magic', 'frenzy': 'madfire',
                       'charge': 'action', 'armor': 'defense'}
ASCEND_ATTACK = 0.9           # 升格后攻击 = 目标子档的攻击参考 × 0.9
SPHERE, CRYSTAL, TRAPEZOHEDRON = ('slashblade:proudsoul_sphere', 'slashblade:proudsoul_crystal',
                                  'slashblade:proudsoul_trapezohedron')
CRYO_ALLOY, STAR_SLURRY = 'titan_moon:cryo_alloy_ingot', 'deeprealm_4th:star_slurry'
ASCEND_GROUPS = {             # 媒介分组：(媒介, 数量, 中文名, 英文名)
    'iii_sphere': (SPHERE, 2, '升格 III · 耀魂宝珠', 'Ascension III · Proudsoul Sphere'),
    'iii': (CRYSTAL, 1, '升格 III · 耀魂结晶', 'Ascension III · Proudsoul Crystal'),
    'iv_cryo': (CRYO_ALLOY, 1, '升格 IV · 冰晶合金锭', 'Ascension IV · Cryo Alloy Ingot'),
    'iv_star': (STAR_SLURRY, 1, '升格 IV · 星浆', 'Ascension IV · Star Slurry'),
    'iv_trapezohedron': (TRAPEZOHEDRON, 1, '升格 IV · 耀偏方三八面魂', 'Ascension IV · Proudsoul Trapezohedron'),
}
def ascend_group(sub):
    if sub.startswith('3.1'): return 'iii_sphere'
    if sub[:3] in ('3.2', '3.3'): return 'iii'
    if sub in ('4.1.1', '4.1.2'): return 'iv_cryo'
    if sub == '4.1.3': return 'iv_star'
    return 'iv_trapezohedron'
# 升格的种类：模块（材料在部件本体上）与改造（镶嵌、缠带）
ASCEND_KINDS = {
    #  词条位: (原理图槽位, 模块的 variant 前缀, 改造文件所在前缀, 改造 key 前缀, 主包模块文件)
    'blade': ('slashblade/blade', 'blade', 'blade', 'slashblade/dlc3_ascend', 'blade/blade.json'),
    'brittle_blade': ('slashblade/blade', 'brittle_blade', 'blade', 'slashblade/dlc3_ascend_brittle',
                      'blade/brittle_blade.json'),
    'handle': ('slashblade/handle', 'handle', 'handle', 'slashblade/dlc3_ascend', 'handle/handle.json'),
    'scabbard': ('slashblade/scabbard', 'scabbard', 'scabbard', 'slashblade/dlc3_ascend', 'scabbard/scabbard.json'),
    'tsuba': ('slashblade/tsuba', 'tsuba', 'tsuba', 'slashblade/dlc3_ascend', 'tsuba/tsuba.json'),
    'socket': ('slashblade/tsuba', None, 'tsuba', 'slashblade/dlc3_ascend_socket', None),
    'wrap': ('slashblade/handle', None, 'handle', 'slashblade/dlc3_ascend_wrap', None),
}

def read_module_extracts():
    """主包拔刀剑模块的 extract：攻击伤害与刀魂强化对硬度、密度的系数。"""
    base = os.path.join(ARGS.instance, 'kubejs', 'data', 'tetra', 'modules', 'slashblade')
    out = {}
    for slot, kind in ASCEND_KINDS.items():
        if not kind[4]:
            continue
        path = os.path.join(base, kind[4])
        if not os.path.exists(path):
            warn(f'找不到主包模块 {path}，{slot} 的升格只升词条档')
            continue
        d = json.load(open(path, encoding='utf-8'))
        v = next((v for v in d.get('variants', []) if 'materials' in v), None)
        ex = (v or {}).get('extract') or {}
        get = lambda grp, name: float((ex.get(grp) or {}).get(name, 0) or 0)
        out[slot] = {'atk': (get('primaryAttributes', 'generic.attack_damage'),
                             get('secondaryAttributes', 'generic.attack_damage')),
                     'rs': (get('primaryEffects', 'RefineStrengthening'),
                            get('secondaryEffects', 'RefineStrengthening'))}
    return out

def read_tetra_material_stats(main):
    """主包与 Tetra 自带材料的硬度、密度：主包脚本 > 主包数据覆盖 > Tetra 自带。"""
    import zipfile, glob
    stats = {}
    def take(d):
        for x in (d if isinstance(d, list) else [d]):
            if isinstance(x, dict) and x.get('key') and x.get('primary') is not None:
                stats[x['key']] = (float(x['primary']), float(x.get('secondary') or 0))
    for jar in sorted(glob.glob(os.path.join(ARGS.instance, 'mods', 'tetra-*.jar'))):
        z = zipfile.ZipFile(jar)
        for n in z.namelist():
            if n.startswith('data/tetra/materials/') and n.endswith('.json'):
                try:
                    take(json.loads(z.read(n)))
                except ValueError:
                    pass
    for f in sorted(glob.glob(os.path.join(ARGS.instance, 'kubejs', 'data', 'tetra', 'materials', '**', '*.json'),
                              recursive=True)):
        take(json.load(open(f, encoding='utf-8')))
    for k, d in main.items():
        if d.get('primary') is not None:
            stats[k] = (d['primary'], d.get('secondary') or 0)
    return stats

def write_ascend_improvements(folder, improvements):
    # mutil 把每个 JSON 作为字符串同步，Minecraft 的上限是 32,767 个 UTF-16 代码单元。
    # mutil 载入时会给每条改造附加 sources 字段，当前模组显示名使每条增加 33 个字符。
    # 为该字段预留 48 个字符。同一部件目录下的各文件由 Tetra 一起加载。
    limit = 30_000
    source_overhead = 48
    parts = [[]]
    size = 2  # 数组的方括号
    for improvement in sorted(improvements, key=lambda i: i['key']):
        entry_size = len(json.dumps(improvement, ensure_ascii=True, separators=(',', ':'))) + source_overhead
        if entry_size + 2 > limit:
            raise ValueError(f'升格改造超出 Tetra 同步长度预算：{folder}/{improvement["key"]}')
        part = parts[-1]
        if part and size + 1 + entry_size > limit:
            part = []
            parts.append(part)
            size = 2
        size += entry_size + (1 if part else 0)
        part.append(improvement)
    for index, part in enumerate(parts, start=1):
        suffix = '' if index == 1 else f'_{index:02d}'
        write(f'data/tetra/improvements/slashblade/{folder}/dlc3_ascend{suffix}.json', part)


def any_requirement(options):
    if not options:
        raise ValueError('原理图的候选前置不能为空')
    return options[0] if len(options) == 1 else {'type': 'tetra:or', 'requirements': options}


def step_requirement(key, level, first):
    """首档只在本部位未装同项时出现。后续档按同一改造的精确等级匹配。"""
    has = {'type': 'tetra:improvement', 'improvement': key}
    if level == first:
        return {'type': 'tetra:not', 'requirement': has}
    return {**has, 'level': level - 1}


def ascend_requirement(by_group, group):
    """同一材料、同一部位的各催化配方。不同子阶段生成不同的改造 key。"""
    by_tier = {}
    for recipes in by_group.values():
        for outcome in recipes:
            for key, tier in outcome['improvements'].items():
                by_tier.setdefault(tier, set()).add(key)
    tier, = {level for outcome in by_group[group] for level in outcome['improvements'].values()}
    first = tier == min(by_tier)
    # 首档排除已经做过的所有档（含更高档），避免降级。IV 接受本材料的任一 III 催化。
    choices = [{'type': 'tetra:improvement', 'improvement': key, 'level': level}
               for level, keys in sorted(by_tier.items()) if first or level == tier - 1
               for key in sorted(keys)]
    has = any_requirement(choices)
    return {'type': 'tetra:not', 'requirement': has} if first else has


def export_ascend(entries, dlc_stats):
    ref = json.load(open(os.path.join(HERE, 'main_tetra_reference.json'), encoding='utf-8'))
    by_name = {r['name'].replace(' ', ''): r for r in ref['materials']}
    catalysts = {}
    for theme, tiers in ASCEND_CATALYSTS.items():
        for tier_names in tiers:
            for n in tier_names:
                r = by_name.get(n.replace(' ', ''))
                if not r:
                    warn(f'升格催化 {n} 不在主包参考表里')
                    continue
                catalysts.setdefault(theme, []).append(r)
    extracts = read_module_extracts()
    base_stats = read_tetra_material_stats(read_main_materials())
    k, caps, attack_ref = ref['k'], ref['refine_cap'], ref['attack_reference']
    improvements = {}          # 改造文件前缀 → [改造]
    imp_keys = set()           # (前缀, key)
    schematics = 0
    lang_targets = set()       # (key 前缀, 目标子档)
    seen = set()
    rows = []
    for e in entries:
        group = e['stage'][0]
        allowed = {'0': '4', '1': '4', '2': '34', '3': '4'}.get(group, '')
        if not allowed:
            continue
        themes = {ASCEND_SYSTEM_THEME[s] for s in e['systems'] if s in ASCEND_SYSTEM_THEME} | {'general'}
        cats = {}
        for th in sorted(themes):
            for r in catalysts.get(th, []):
                if r['substage'][0] in allowed:
                    cats.setdefault(str(r['id']), r)
        if not cats:
            continue
        slots = []
        for t in e['traits']:
            if t['slot'] not in slots:
                slots.append(t['slot'])
        for slot in slots:
            if (e['key'], slot) in seen:
                continue
            seen.add((e['key'], slot))
            schematic_slot, prefix, folder, key_prefix, _ = ASCEND_KINDS[slot]
            if e['origin'] in ('dlc', 'registered'):
                hd = dlc_stats.get(e['key'])
            else:
                hd = base_stats.get(e['key'])
                hd = hd + (1,) if hd else None
            ex = extracts.get(slot)
            if ex and not hd:
                warn(f'升格：{e["key"]} 没有硬度、密度，{slot} 只升词条档')
            by_group = {}
            for cid, r in sorted(cats.items(), key=lambda x: [int(n) for n in x[1]['substage'].split('.')]):
                sub = r['substage']
                tier = int(sub[0])
                key = f'{key_prefix}/{sub.replace(".", "_")}/{e["key"]}'
                imp = {'key': key, 'level': tier, 'group': 'dlc3_ascend'}
                if ex and hd and (folder, key) not in imp_keys:
                    h, d, scale = hd
                    w = 1 - 1 / (1 + k * caps.get(sub[:3], 100))
                    target = attack_ref[sub] * ASCEND_ATTACK * scale
                    r_h = h / (h + d) if h + d > 0 else 0.6
                    S1 = target / (1.5 * r_h + 0.5 + 0.5 * w)
                    S0 = h + d
                    dh, dd = (r_h * S1 - h, (1 - r_h) * S1 - d) if S1 > S0 else (0, 0)
                    atk = ex['atk'][0] * dh + ex['atk'][1] * dd
                    rs = ex['rs'][0] * dh + ex['rs'][1] * dd
                    if e['origin'] not in ('dlc', 'registered'):
                        atk, rs = atk + w * rs, 0
                    if abs(atk) >= 0.005:
                        imp['attributes'] = {'generic.attack_damage': nice(round(atk, 2))}
                    if abs(rs) >= 0.005:
                        imp['effects'] = {'RefineStrengthening': nice(round(rs, 2))}
                    rows.append((e['key'], slot, e['stage'], sub, round(h, 2), round(d, 2),
                                 imp.get('attributes', {}).get('generic.attack_damage', 0),
                                 imp.get('effects', {}).get('RefineStrengthening', 0)))
                if (folder, key) not in imp_keys:
                    imp_keys.add((folder, key))
                    improvements.setdefault(folder, []).append(imp)
                lang_targets.add((key_prefix, sub))
                mat = {'tag': r['id'][1:], 'count': 1} if str(r['id']).startswith('#') else {'items': [r['id']], 'count': 1}
                by_group.setdefault(ascend_group(sub), []).append(
                    {'materialSlot': 0, 'material': mat, 'requiredTools': {'hammer_dig': hammer_level(sub)},
                     'improvements': {key: tier}})
            for grp, outs in by_group.items():
                medium, count = ASCEND_GROUPS[grp][:2]
                if prefix:
                    # Tetra 6.9 的 material 会补斜线并当正则用，完整变体键应使用 variant。
                    req = {'type': 'tetra:module', 'variant': f'{prefix}/{e["key"]}'}
                elif slot == 'socket':
                    base = 'slashblade/dlc3_socket/' if e['category'] == 'dlc3_socket' else 'slashblade/socket/'
                    req = {'type': 'tetra:improvement', 'improvement': base + e['key']}
                else:
                    req = {'type': 'tetra:improvement', 'improvement': 'handle/wrap/' + e['key']}
                # Keep existing schematic IDs stable when a Tetra material key differs from its file name.
                file_key = 'ender_pearl' if slot == 'socket' and e['key'] == 'socket_ender_pearl' else e['key']
                write(f'data/tetra/schematics/slashblade/dlc3_ascend/{slot}/{file_key}_{grp}.json',
                      {'localizationKey': f'{NS}/ascend_{grp}', 'slots': [schematic_slot], 'materialSlotCount': 2,
                       'displayType': 'improvement', 'glyph': {'textureX': 112, 'textureY': 240},
                       'preview': 'applicable',
                       'requirement': {'type': 'tetra:and', 'requirements': [req, ascend_requirement(by_group, grp)]},
                       'outcomes': outs + [{'materialSlot': 1, 'material': {'items': [medium], 'count': count}}]})
                schematics += 1
    for folder, imps in improvements.items():
        write_ascend_improvements(folder, imps)
    lang = {'zh_cn': {}, 'en_us': {}}
    kind_name = {'slashblade/dlc3_ascend': ('部件', 'part'), 'slashblade/dlc3_ascend_brittle': ('部件', 'part'),
                 'slashblade/dlc3_ascend_socket': ('镶嵌', 'socket'), 'slashblade/dlc3_ascend_wrap': ('裹柄', 'wrap')}
    for key_prefix, sub in sorted(lang_targets):
        base = f'tetra.improvement.{key_prefix}/{sub.replace(".", "_")}'
        zh, en = kind_name[key_prefix]
        lang['zh_cn'][base + '.name'] = f'升格·{sub} [ %s ]'
        lang['en_us'][base + '.name'] = f'Ascended to {sub} [ %s ]'
        # 说明只写机制（2026-12-02 作者定）
        lang['zh_cn'][base + '.description'] = f'{zh}材料升格后，可以拥有更高的数值。'
        lang['en_us'][base + '.description'] = f'Ascended {en} materials can reach higher stats.'
    for grp, (medium, count, zh, en) in ASCEND_GROUPS.items():
        base = f'tetra/schematic/{NS}/ascend_{grp}'
        lang['zh_cn'].update({base + '.name': zh, base + '.slot1': '催化材料', base + '.slot2': '耀魂媒介',
                              base + '.description': '使用同主题的高阶材料作催化，搭配耀魂媒介，将部件材料升格至催化材料对应的子档。'
                                                     '同一部件仅保留一档升格，新升格会替换旧升格。'})
        lang['en_us'].update({base + '.name': en, base + '.slot1': 'Catalyst', base + '.slot2': 'Proudsoul Medium',
                              base + '.description': 'Ascends this part\'s material to the catalyst\'s stage, '
                                                     'using a themed catalyst and proudsoul medium. A part holds one '
                                                     'ascension; a new one replaces the old.'})
    n_imp = sum(len(v) for v in improvements.values())
    return {'improvements': n_imp, 'schematics': schematics, 'rows': rows}, lang

# ---------------------------------------------------------------- 体系效果、施工改造与饰品（P3 起）
# 体系脚本里写了 EFFECTS（效果表）的就导出 effects/<体系>.json；CONSTRUCTIONS（施工改造，每档一张原理图）、
# HONES 与 HONE_LEVELS（打磨线，I–V 级逐级施工）、ACCESSORY（模块化饰品的模块与原理图）同样按脚本导出。
# 用料写中文名，经脚本的 ITEMS 换成物品 ID；英文名称与说明在脚本的 EN 里。
ARMOR_BASE = ['head/base', 'chest/base', 'legs/belt', 'feet/left', 'feet/right']
CONSTRUCTION_SLOTS = {
    # 配装位: (原理图槽位, 改造文件, 改造组, 完整度)，完整度按槽位与饰品总表
    'edge': (['slashblade/blade'], 'slashblade/blade/dlc3_edge', 'dlc3_edge', -2),
    'core': (['slashblade/scabbard'], 'slashblade/scabbard/dlc3_core', 'dlc3_core', -1),
    'fuller': (['slashblade/blade'], 'slashblade/blade/dlc3_fuller', 'dlc3_fuller', -1),
    'hone': (['slashblade/blade'], 'slashblade/blade/dlc3_hone', 'dlc3_hone', 0),
    'charm': (['slashblade/scabbard'], 'slashblade/scabbard/dlc3_charm', 'dlc3_charm', 0),
    'form': (['slashblade/blade'], 'slashblade/blade/dlc3_form', 'dlc3_form', 0),
    'seal': (['head/base'], 'armor/shared/dlc3_seal', 'dlc3_seal', -1),
    'trim': (ARMOR_BASE, 'armor/shared/dlc3_trim', 'dlc3_trim', 0),
    'plate': (ARMOR_BASE, 'armor/shared/dlc3_plate', 'dlc3_plate', -1),
    'armor_socket': (ARMOR_BASE, 'armor/shared/dlc3_armor_socket', 'dlc3_armor_socket', -1),
}
ROMAN = ['', 'I', 'II', 'III', 'IV', 'V']
ROMAN_INDEX = {r: i for i, r in enumerate(ROMAN) if r}
# 施工表「配装位」一栏 → 配装位 id
SLOT_NAMES = {'刃形': 'edge', '鞘芯': 'core', '血槽': 'fuller', '纹饰与套装': 'trim', '护甲镶嵌': 'armor_socket',
              '甲片强化': 'plate', '鞘符': 'charm', '证印': 'seal'}

def parse_parts(text):
    """施工表的一格 → 每个材料格的可选用料 [[(名称, 数量, 是否着色)], ...]。
    「A ＋ B」分格；「X或Y」是同一格的两种用料；「……，或……」是整组替换（按位置合并成每格的可选用料）。
    名称里的 `物品 ID` 直接当作 ID；（2.1.2）之类的阶段注记去掉。"""
    groups = [g for g in re.split(r'，或', text) if g.strip()]
    parsed = []
    for g in groups:
        cells = []
        for part in [p.strip() for p in g.split('＋') if p.strip()]:
            options = []
            for opt in re.split(r'或', part):
                opt = opt.strip()
                m = re.search(r'`([a-z0-9_.-]+:[a-z0-9_./-]+)`', opt)
                coloring = opt.endswith('着色')
                opt = re.sub(r'着色$', '', opt).strip()
                count = 1
                mc = re.search(r'×\s*(\d+)', opt)
                if mc:
                    count = int(mc.group(1))
                    opt = opt[:mc.start()].strip()
                name = m.group(1) if m else re.sub(r'（[^）]*）', '', re.sub(r'`[^`]*`', '', opt)).strip()
                options.append((name, count, coloring))
            cells.append(options)
        parsed.append(cells)
    if len(parsed) == 1:
        return parsed[0]
    width = max(len(p) for p in parsed)
    merged = [[] for _ in range(width)]
    for p in parsed:
        for i, cell in enumerate(p):
            for o in cell:
                if o not in merged[i]:
                    merged[i].append(o)
    return merged

def constructions_from_table(mod):
    """体系脚本的施工表 C（改造、配装位、I–IV、可用档）＋ CONS（key、说明等）→ CONSTRUCTIONS 的写法。
    纹样：「同 II ＋ X」= II 档的施工料 ＋ X 作着色；没写着色的档用 gen_trim.COLORING 的同档着色。"""
    out = []
    cons = getattr(mod, 'CONS', {})
    for row in getattr(mod, 'C', []):
        meta = cons.get(row[0])
        if meta is None:
            continue
        slot = SLOT_NAMES[re.sub(r'（.*?）', '', row[1])]      # 「甲片强化（胸甲）」之类的注记去掉
        entry = dict(meta, slot=slot, name=meta.get('name', re.sub(r'（.*?）', '', row[0])))
        tiers = {}
        templates = {}
        for tier in row[6]:
            text = row[1 + tier]
            if 'cells' in meta and tier in meta['cells']:
                tiers[tier] = meta['cells'][tier]
                continue
            if text in ('同左',):
                ref = max(t for t in templates if t < tier)
                tiers[tier] = templates[ref] + [generic_coloring(tier)]
                templates[tier] = templates[ref]
                continue
            m = re.match(r'^同\s*(I{1,3}|IV)\s*，\s*\S+\s*档着色$', text)
            if m:
                # 「同 I，II 档着色」：I 档的纹样料 ＋ 本档通用着色
                tiers[tier] = templates[ROMAN_INDEX[m.group(1)]] + [generic_coloring(tier)]
                templates[tier] = templates[ROMAN_INDEX[m.group(1)]]
                continue
            m = re.match(r'^同\s*(I{1,3}|IV)\s*(?:＋\s*(.*))?$', text)
            if m:
                ref_cells = templates[ROMAN_INDEX[m.group(1)]]
                extra = parse_parts(m.group(2)) if m.group(2) else []
                coloring = [[(n, c) for n, c, _ in cell] for cell in extra]
                if slot == 'trim':
                    tiers[tier] = ref_cells + (coloring if coloring else [generic_coloring(tier)])
                else:
                    # 非纹样的「同 II ＋ X」：II 档用料加 X；超过 3 格时 X 顶替最后一格（胸针的升档料）
                    tiers[tier] = ref_cells[:max(0, 3 - len(coloring))] + coloring
                templates[tier] = ref_cells
                continue
            cells = parse_parts(text)
            if slot == 'trim':
                # 「I 档着色」之类的格是本档通用着色
                generic = [cell for cell in cells if re.match(r'^[IV]+ 档着色$', cell[0][0])]
                cells = [cell for cell in cells if cell not in generic]
                template = [[(n, c) for n, c, col in cell] for cell in cells if not any(col for _, _, col in cell)]
                coloring = [[(n, c) for n, c, col in cell] for cell in cells if any(col for _, _, col in cell)]
                templates[tier] = template
                tiers[tier] = template + (coloring if coloring else [generic_coloring(tier)])
            else:
                tiers[tier] = [[(n, c) for n, c, _ in cell] for cell in cells]
                templates[tier] = tiers[tier]
        entry['tiers'] = tiers
        if 'variants' in meta:
            # 同一改造的几种配方：每种一个改造，配方物品放在最后一格（例如撒毒的四种毒）
            for v in meta['variants']:
                e = {k: x for k, x in entry.items() if k != 'variants'}
                e.update(key=f"{meta['key']}_{v['suffix']}", name=f"{entry['name']}（{v['name']}）", desc=v['desc'],
                         tiers={t: cells + [[(v['item'], 1)]] for t, cells in tiers.items()})
                out.append(e)
            continue
        out.append(entry)
    return out

_COLORING = None
def generic_coloring(tier):
    global _COLORING
    if _COLORING is None:
        with contextlib.redirect_stdout(io.StringIO()):
            _COLORING = importlib.import_module('gen_trim').COLORING
    return [(n, 1) for n in _COLORING[tier]]

_ITEMS = None
def global_items(entries=None):
    """用料名 → 物品 ID：材料词条表的材料名（DLC 物品与主包材料的物品或标签）、items.py 的共用表、
    全部体系脚本 ITEMS 的合集，后者覆盖前者。"""
    global _ITEMS
    if _ITEMS is None:
        _ITEMS = {}
        main = read_main_materials()
        for e in entries or []:
            if e.get('item'):
                _ITEMS.setdefault(e['name'], e['item'])
            elif e['key'] in main:
                d = main[e['key']]
                if d['items']:
                    _ITEMS.setdefault(e['name'], d['items'][0])
                elif d['tag']:
                    _ITEMS.setdefault(e['name'], '#' + d['tag'])
        from items import ITEMS as COMMON
        _ITEMS.update(COMMON)
        for f in sorted(os.listdir(HERE)):
            if f.startswith('gen_') and f.endswith('.py'):
                with contextlib.redirect_stdout(io.StringIO()):
                    m = importlib.import_module(f[:-3])
                _ITEMS.update(getattr(m, 'ITEMS', {}))
    return _ITEMS
GLYPH = {'improvement': {'textureX': 95, 'textureY': 32}, 'hone': {'textureX': 112, 'textureY': 240}}

def substage_index(entries):
    """物品 ID → 主包子档：主包参考表优先，其次材料词条表里的 DLC 材料。"""
    ref = json.load(open(os.path.join(HERE, 'main_tetra_reference.json'), encoding='utf-8'))
    out = {}
    for e in entries:
        if e.get('item'):
            out.setdefault(e['item'], e['stage'])
    for r in ref['materials']:
        out[str(r['id'])] = r['substage']
    return out

def stage_key(sub):
    return [int(x) for x in re.findall(r'\d+', sub or '0')]

def construction_hammer(items, tier, subs):
    """档的锤等级：用料在主包的最高子档；没有子档的用料按档的首段（如 II 档按 2.1）。"""
    stages = [subs.get(i) or f'{tier}.1' for i in items] or [f'{tier}.1']
    return hammer_level(max(stages, key=stage_key))

def values_json(d):
    return {g: round(x, 6) for g, x in sorted(d.items())}

# ---------------------------------------------------------------- 数值取整（作者 2026-12-09）
# 每个数值取整到 100、10、5、1、0.5、0.1、0.05、0.01 的倍数里最粗、改动不超过 5% 的一级，都超过 5% 时保持原值。
# 百分数类（增伤、减伤、护盾、回复、按比例的属性等）按百分数取整，倍数（× B）与点数按原值取整。
# 只改导出给模组的数值；调整前的数值（base_values.json）不取整。
ROUND_STEPS = (100, 10, 5, 1, 0.5, 0.1, 0.05, 0.01)
ROUND_TOL = 0.05
# 取再细一级的效果（作者 2026-12-09）：按上面的规则取整后，渊海 4.x、冰霜·凝滞 4.x 的主打手法偏离方案超过 5%。
# 这几条里改动超过 1% 的数值再细一级
ROUND_FINER = {'ocean_column', 'ocean_tide', 'frost_shatter', 'frost_stasis'}
ROUND_FINER_TOL = 0.01
PCT_KINDS = {'conditional_bonus', 'buff_window', 'vulnerable', 'armor_shred', 'merge_hit', 'next_hit', 'defense', 'guard',
             'periodic_shield', 'periodic_heal', 'heal', 'shield', 'effect_shorten', 'heal_penalty', 'retaliate_heal',
             'hone_progress'}
PCT_ATTRS = ('crit_chance', 'crit_damage', 'slashblade_damage', 'armor_shred', 'ap_gain_percentage')

def nice(x, finer=False):
    """取整到改动不超过 5% 的最粗一级。finer 时，改动超过 1% 的再细一级：往更细的倍数找第一个取整结果不同的
    （例如 9.56 → 10 改为 9.5，6.69 → 7 改为 6.5）。"""
    if x == 0:
        return x
    ok = lambda r: r != 0 and abs(r - x) <= ROUND_TOL * abs(x) + 1e-12
    for i, step in enumerate(ROUND_STEPS):
        r = round(x / step) * step
        if ok(r):
            if finer and abs(r - x) > ROUND_FINER_TOL * abs(x):
                for f in ROUND_STEPS[i + 1:]:
                    rf = round(x / f) * f
                    if abs(rf - r) > 1e-9:
                        r = rf if ok(rf) else r
                        break
            return round(r, 2)
    return x

def is_percent(e):
    """这条效果的数值是不是按百分数写（同体系文档与数据看板的写法）。"""
    k = e['kind']
    p = e.get('params', {})
    attr = (p.get('attribute') or '').split(':')[-1]
    if k in PCT_KINDS or attr in PCT_ATTRS:
        return True
    if k in ('attribute', 'attribute_window') and p.get('operation', '').startswith('multiply'):
        return True
    return k == 'active' and p.get('action') in ('petrify', 'sands_of_time')

def nice_values(d, pct, finer=False):
    return {g: round(nice(x * 100, finer) / 100, 6) if pct else nice(x, finer) for g, x in d.items()}

def round_effect(e, out):
    """导出的数值、连段外数值与变体按上面的规则取整。"""
    pct = is_percent(e)
    finer = e['id'] in ROUND_FINER
    for o in [out] + out.get('variants', []):
        for k in ('values', 'values_out'):
            if k in o:
                o[k] = nice_values(o[k], pct, finer)

# ---------------------------------------------------------------- 平衡调整方案
PLAN_PATH = os.path.join(HERE, 'plan_effects.json')
PLAN = json.load(open(PLAN_PATH, encoding='utf-8'))['effects'] if os.path.exists(PLAN_PATH) else {}
PLAN_USED = set()
BASE_VALUES = {}            # 效果 id → 调整前的数值（给 balance_sim）
PLAN_KEYS = ('family', 'window_family', 'window_out', 'overflow_base')
REQUIRE_KEYS = ('form', 'requires_traits', 'requires_improvements')

def scaled(base, factors):
    """调整前的数值 × 方案的倍数（倍数缺的档保持原值）。"""
    return {g: x * factors.get(g, 1.0) for g, x in base.items()}

def plan_fields(base, f):
    out = {'values': values_json(scaled(base, f.get('values', {})))}
    if 'values_out' in f:
        out['values_out'] = values_json(scaled({g: x for g, x in base.items() if g in f['values_out']}, f['values_out']))
    for k in PLAN_KEYS:
        if k in f:
            out[k] = f[k]
    return out

def apply_plan(e, out):
    """按方案改写效果的数值，加上连段外数值、连段族与变体。"""
    base = {g: float(x) for g, x in e['values'].items()}
    BASE_VALUES[e['id']] = values_json(base)
    f = PLAN.get(e['id'])
    if f is None:
        return
    PLAN_USED.add(e['id'])
    out.update(plan_fields(base, f))
    if f.get('variants'):
        out['variants'] = [dict({k: v[k] for k in REQUIRE_KEYS if k in v}, **plan_fields(base, v)) for v in f['variants']]

def effect_json(e):
    src = e['source']
    source = {'type': src[0]}
    if isinstance(src[1], (list, tuple)):
        source['key'], source['keys'] = src[1][0], list(src[1])
    else:
        source['key'] = src[1]
    if len(src) > 2:
        source['pieces'] = src[2]
    out = {'id': e['id'], 'name': e['name'], 'source': source}
    for k in ('slots', 'share', 'defensive', 'entry', 'cooldown', 'first_hit_only', 'kind', 'params', 'merge_into',
              'conditions', 'active'):
        if k in e:
            out[k] = e[k]
    out['values'] = values_json(e['values'])
    apply_plan(e, out)
    round_effect(e, out)
    return out

def material_json(item, count):
    return {'tag': item[1:], 'count': count} if item.startswith('#') else {'items': [item], 'count': count}

def export_systems(entries):
    subs = substage_index(entries)
    improvements = {}           # 改造文件 → [改造]
    tribulation = {}            # 渡劫数据原理图 → 成功率
    lang = {'zh_cn': {}, 'en_us': {}}
    counts = {'effects': 0, 'improvements': 0, 'schematics': 0}
    for name in sorted(SYSTEM_IDS):
        with contextlib.redirect_stdout(io.StringIO()):
            mod = importlib.import_module(name)
        system = SYSTEM_IDS[name]
        effects = getattr(mod, 'EFFECTS', None)
        if effects:
            write(f'data/{NS}/dlc3/effects/{system}.json', {'system': system, 'effects': [effect_json(e) for e in effects]})
            counts['effects'] += len(effects)
        items = dict(global_items(entries))
        items.update(getattr(mod, 'ITEMS', {}))
        en = getattr(mod, 'EN', {})
        def item_of(n):
            if ':' in n:
                return n
            if n not in items:
                warn(f'{name}：用料 {n} 没有物品 ID')
            return items.get(n, n)
        def add_improvement(slot, key, level, zh, zh_desc, extra=None):
            schematic_slots, file, group, integrity = CONSTRUCTION_SLOTS[slot]
            imp = {'key': key, 'level': level, 'group': group}
            if integrity:
                imp['integrity'] = integrity
            if extra:
                imp.update(extra)          # 改造自带的部件属性（例如书页的耐久倍率、完整度）
            lst = improvements.setdefault(file, [])
            if not any(i['key'] == key and i['level'] == level for i in lst):
                lst.append(imp)
            e_name, e_desc = en.get(key, (zh, ''))
            lang['zh_cn'][f'tetra.improvement.{key}.name'] = zh
            lang['zh_cn'][f'tetra.improvement.{key}.description'] = zh_desc
            lang['en_us'][f'tetra.improvement.{key}.name'] = e_name
            lang['en_us'][f'tetra.improvement.{key}.description'] = e_desc
        def schematic(path, loc, slots, cells, imp_key, level, hammer, zh, e_name, zh_desc, e_desc, labels,
                      hone=False, requirement=None):
            outcomes = []
            for i, cell in enumerate(cells):
                for n, count in cell:
                    o = {'materialSlot': i, 'material': material_json(item_of(n), count)}
                    if i == 0:
                        o['requiredTools'] = {'hammer_dig': hammer}
                        o['improvements'] = {imp_key: level}
                    outcomes.append(o)
            obj = {'localizationKey': f'{NS}/{loc}', 'slots': slots, 'materialSlotCount': len(cells),
                   'displayType': 'improvement', 'glyph': GLYPH['hone' if hone else 'improvement']}
            if hone:
                obj.update({'hone': True, 'rarity': 'hone'})
            if requirement:
                obj['preview'] = 'applicable'
                obj['requirement'] = requirement
            obj['outcomes'] = outcomes
            write(path, obj)
            counts['schematics'] += 1
            base = f'tetra/schematic/{NS}/{loc}'
            lang['zh_cn'].update({base + '.name': zh, base + '.description': zh_desc})
            lang['en_us'].update({base + '.name': e_name, base + '.description': e_desc})
            for i, (lz, le) in enumerate(labels[:len(cells)]):
                lang['zh_cn'][f'{base}.slot{i + 1}'] = lz
                lang['en_us'][f'{base}.slot{i + 1}'] = le
        for c in list(getattr(mod, 'CONSTRUCTIONS', [])) + constructions_from_table(mod):
            key, slot = c['key'], c['slot']
            schematic_slots, file, group, _ = CONSTRUCTION_SLOTS[slot]
            schematic_slots = c.get('schematic_slots', schematic_slots)      # 只限某些模块（护心镜只装胸甲）
            short = key.split('/')[-1]
            e_name, e_desc = en.get(key, (c['name'], ''))
            if slot == 'trim' and 'template' in c:
                tiers = {t: [[c['template']], [col]] for t, col in c['coloring'].items()}
            else:
                tiers = c['tiers']
            if sorted(tiers) != list(range(min(tiers), max(tiers) + 1)):
                raise ValueError(f'{key} 的改造等级不连续：{sorted(tiers)}')
            for tier, cells in sorted(tiers.items()):
                if len(cells) > 3:
                    warn(f'{name}：{c["name"]} {ROMAN[tier]} 有 {len(cells)} 个材料格，Tetra 工作台最多 3 格')
                if slot == 'trim':
                    labels = [('纹样材料', 'Trim Material')] * (len(cells) - 1) + [('着色', 'Coloring')]
                    if 'template' in c:
                        labels = [('纹样模板', 'Trim Template'), ('着色', 'Coloring')]
                else:
                    labels = [('主料', 'Main Material'), ('辅料', 'Secondary Material'), ('辅料', 'Secondary Material')]
                used = [item_of(n) for cell in cells for n, _ in cell]
                loc = f'{group}/{short}_{tier}'
                desc, desc_en = c['desc'], e_desc
                requirement = step_requirement(key, tier, min(tiers))
                if c.get('tribulation'):
                    # 渡劫：数据原理图不单独出现，由模组的 TribulationSchematic 包装并按成功率判定
                    rate = c['tribulation'][tier]
                    tribulation[f'{file.split("/")[0]}/{group}/{short}_{tier}'] = rate
                    requirement = {'type': 'tetra:never'}
                    desc = f'{desc}渡劫施工：成功率 {rate:.0%}，失败时{c["name"]}退一档，材料仍会消耗。'
                    desc_en = f'{desc_en} Tribulation: {rate:.0%} success; on failure, {e_name} drops one tier and materials are consumed.'
                schematic(f'data/tetra/schematics/{file.split("/")[0]}/{group}/{short}_{tier}.json', loc,
                          schematic_slots, cells, key, tier, construction_hammer(used, tier, subs),
                          f'{c["name"]} {ROMAN[tier]}', f'{e_name} {ROMAN[tier]}', desc, desc_en, labels,
                          requirement=requirement)
                add_improvement(slot, key, tier, c['name'], c['desc'], c.get('improvement'))
        hones = getattr(mod, 'HONES', [])
        for h in hones:
            key = h['key']
            short = key.split('/')[-1]
            e_name, e_desc = en.get(key, (h['name'], ''))
            first = min(mod.HONE_LEVELS)          # 没有 I 级的打磨线（渊海从 II 级起）从最低一级开始
            for level, material in sorted(mod.HONE_LEVELS.items()):
                tier = min(level, 4)
                cells = [[(material[0], material[1])]] if isinstance(material, tuple) else material
                req = step_requirement(key, level, first)
                if h.get('requires'):
                    # 打磨线要求刀上已有某项改造（例如神怒打磨要求刃形装神怒长槊）
                    req = {'type': 'tetra:and', 'requirements': [req, {'type': 'tetra:improvement', 'improvement': h['requires']}]}
                schematic(f'data/tetra/schematics/slashblade/dlc3_hone/{short}_{level}.json', f'dlc3_hone/{short}_{level}',
                          CONSTRUCTION_SLOTS['hone'][0], cells, key, level,
                          construction_hammer([item_of(n) for cell in cells for n, _ in cell], tier, subs),
                          f'{h["name"]} {ROMAN[level]}',
                          f'{e_name} {ROMAN[level]}', h['desc'], e_desc, [('打磨材料', 'Honing Material')],
                          hone=True, requirement=req)
                add_improvement('hone', key, level, h['name'], h['desc'])
        forms = getattr(mod, 'FORMS', None)
        if forms:
            # 刀式（猎首的凶器）：刀条上的一组改造，四选一，不分档；只在刀条材料带 FORM_TRAIT 词条时出现
            keys = sorted({(t['slot'], e['key']) for e in entries for t in e['traits']
                           if t['trait'] == mod.FORM_TRAIT and t['slot'] in ('blade', 'brittle_blade')})
            req = any_requirement([{'type': 'tetra:module', 'variant': f'{slot}/{k}'} for slot, k in keys])
            for f in forms:
                key = f['key']
                short = key.split('/')[-1]
                e_name, e_desc = en.get(key, (f['name'], ''))
                cells = [[mod.FORM_ITEM]]
                schematic(f'data/tetra/schematics/slashblade/dlc3_form/{short}.json', f'dlc3_form/{short}',
                          CONSTRUCTION_SLOTS['form'][0], cells, key, 0,
                          construction_hammer([item_of(n) for cell in cells for n, _ in cell], 1, subs),
                          f['name'], e_name, f['desc'], e_desc, [('刀式材料', 'Form Material')], requirement=req)
                add_improvement('form', key, 0, f['name'], f['desc'])
        acc = getattr(mod, 'ACCESSORY', None)
        for a in ([acc] if isinstance(acc, dict) else acc or []):
            export_accessory(a, item_of, en, subs, lang, counts)
        rift = getattr(mod, 'RIFT', None)
        if rift:
            export_rift(rift, item_of, en, subs, lang, counts)
    for file, imps in sorted(improvements.items()):
        write(f'data/tetra/improvements/{file}.json', sorted(imps, key=lambda i: (i['key'], i['level'])))
        counts['improvements'] += len(imps)
    if tribulation:
        write(f'data/{NS}/dlc3/tribulation.json', dict(sorted(tribulation.items())))
    return counts, lang

SOCKET_CATEGORIES = ('bone', 'gem', 'misc', 'scale', 'skin', 'stone')      # 主包刀镡镶嵌接受的材料类别
SOCKET_ZH_FIXES = {'紫菘玻璃': '紫颂玻璃', 'ε尘': 'ε 尘'}
_INSTANCE_LANG = None

def read_instance_lang():
    """读取主实例 mods、resourcepacks、kubejs 的语言文件（tetra.material.* 与物品/方块名），优先级依次递增。"""
    global _INSTANCE_LANG
    if _INSTANCE_LANG is not None:
        return _INSTANCE_LANG
    import zipfile, glob
    data = {code: ({}, {}) for code in ('zh_cn', 'en_us')}
    def ingest(code, mapping):
        tm, it = data[code]
        for k, v in mapping.items():
            if not isinstance(v, str) or not v:
                continue
            if k.startswith('tetra.material.') and not k.endswith('.prefix'):
                tm[k.removeprefix('tetra.material.')] = v
            elif k.startswith('item.') or k.startswith('block.'):
                it[k] = v
    def scan_archive(path):
        try:
            with zipfile.ZipFile(path) as z:
                for n in z.namelist():
                    if not n.startswith('assets/'):
                        continue
                    for code in ('zh_cn', 'en_us'):
                        if n.endswith(f'/lang/{code}.json'):
                            try:
                                ingest(code, json.loads(z.read(n).decode('utf-8-sig')))
                            except ValueError:
                                pass
        except (OSError, zipfile.BadZipFile):
            pass
    for folder, pattern in (('mods', '*.jar'), ('resourcepacks', '*.zip')):
        for p in sorted(glob.glob(os.path.join(ARGS.instance, folder, pattern))):
            scan_archive(p)
    for code in ('zh_cn', 'en_us'):
        for p in sorted(glob.glob(os.path.join(ARGS.instance, 'kubejs', 'assets', '*', 'lang', f'{code}.json'))):
            try:
                ingest(code, json.load(open(p, encoding='utf-8-sig')))
            except (OSError, ValueError):
                pass
    _INSTANCE_LANG = data
    return data

def main_socket_variants(ratio):
    """手镯的镶嵌：主包刀镡镶嵌材料（主包 Tetra 脚本里这几类、带属性的材料）各一个变体，属性 × ratio，不带附魔与 DLC 词条。"""
    ref = json.load(open(os.path.join(HERE, 'main_tetra_reference.json'), encoding='utf-8'))
    ref_names = {str(r['id']).lstrip('#'): r['name'] for r in ref['materials']}
    zh_tm, zh_it = read_instance_lang()['zh_cn']
    en_tm, en_it = read_instance_lang()['en_us']
    def item_lang(mapping, item_ids):
        for i in item_ids:
            k = i.replace(':', '.')
            v = mapping.get('item.' + k) or mapping.get('block.' + k)
            if v:
                return v
        return None
    out = []
    for key, d in sorted(read_main_materials().items()):
        if d['category'] not in SOCKET_CATEGORIES or not d['attributes']:
            continue
        item = d['items'][0] if d['items'] else ('#' + d['tag'] if d['tag'] else None)
        if not item:
            continue
        attrs = {}
        for a, x in d['attributes']:
            attrs[a] = round(attrs.get(a, 0) + x * ratio, 6)
        name = (zh_tm.get(key)
                or item_lang(zh_it, d['items'])
                or next((ref_names[i] for i in d['items'] + ([d['tag']] if d['tag'] else []) if i in ref_names), None))
        if not name:
            warn(f'手镯镶嵌材料 {key}（{item}）缺少中文名，回退使用材料键')
            name = key
        name = SOCKET_ZH_FIXES.get(name, name)
        en_name = (en_tm.get(key)
                   or item_lang(en_it, d['items'])
                   or ' '.join(w.capitalize() for w in key.split('_')))
        out.append(dict(key=key, name=name, en_name=en_name, items=[(item, 1)], attributes=attrs, stage=1))
    return out

def export_accessory(acc, item_of, en, subs, lang, counts):
    """模块化饰品（Tetra JS 注册物品与模块槽，见内容包 startup_scripts）：模块与原理图。
    模块写 per_variant 时每个变体一张原理图（插件、试剂、咒魂这类同一首料分几档的），否则整个模块一张、按第一格用料区分变体。
    变体可带 attributes（Tetra 属性，独立饰品由 Tetra JS 直接给）、effects（Tetra 效果，例如阻力靴的水上行走）。"""
    item_ns, item_path = acc['item'].split(':')
    zh_item, en_item = acc['name'], en.get(acc['item'], (acc['name'], ''))[0]
    lang['zh_cn'][f'item.{item_ns}.{item_path}'] = zh_item
    lang['en_us'][f'item.{item_ns}.{item_path}'] = en_item
    # Tetra 物品显示的名称取自模块的 item_name，不读 item.*；写在必装的底座（第一个模块）上，换任何变体都是这个名称
    lang['zh_cn'][f'tetra.module.{acc["modules"][0]["slot"]}.item_name'] = zh_item
    lang['en_us'][f'tetra.module.{acc["modules"][0]["slot"]}.item_name'] = en_item
    for m in acc['modules']:
        slot = m['slot']
        part = slot.split('/')[-1]
        if m.get('from_main_sockets'):
            m = dict(m, variants=main_socket_variants(m['from_main_sockets']))
        prefix = f'{item_path.split("_")[0]}_{part}'          # 变体 key 前缀，如 molten_core
        e_name = en.get(slot, (m['name'], ''))[0]
        variants, outcomes = [], []
        cells = max(len(v['items']) for v in m['variants'])
        for v in m['variants']:
            vk = f'{prefix}/{v["key"]}'
            var = {'key': vk, 'glyph': {'textureX': 0, 'textureY': 0, 'tint': 'ffffff'},
                   'models': [{'location': f'{NS}:item/{item_path}/{part}'}]}
            effects = dict(v.get('effects', {}))
            if v.get('tier'):
                effects['dlc3_tier'] = v['tier']
            if effects:
                var['effects'] = effects
            if v.get('attributes'):
                var['attributes'] = v['attributes']
            variants.append(var)
            used = [item_of(n) for n, _ in v['items']]
            tier = v.get('tier') or v.get('stage', 2)          # stage：只定锤等级、不定饰品档的变体（例如动力源）
            v_outcomes = []
            for i, (n, count) in enumerate(v['items']):
                o = {'materialSlot': i, 'material': material_json(item_of(n), count)}
                if i == 0:
                    o.update({'requiredTools': {'hammer_dig': construction_hammer(used, tier, subs)},
                              'moduleKey': slot, 'moduleVariant': vk})
                v_outcomes.append(o)
            lang['zh_cn'][f'tetra.variant.{vk}'] = v['name']
            lang['en_us'][f'tetra.variant.{vk}'] = en.get(
                vk, (v.get('en_name') or ' '.join(w.capitalize() for w in v['key'].split('_')), ''))[0]
            if m.get('per_variant'):
                loc = f'{item_path}_{part}_{v["key"]}'
                e_v = en.get(vk, (v['key'], ''))[0]
                write(f'data/tetra/schematics/{slot}/{v["key"]}.json',
                      {'localizationKey': f'{NS}/{loc}', 'slots': [slot], 'materialSlotCount': len(v['items']),
                       'displayType': 'major', 'glyph': GLYPH['improvement'], 'outcomes': v_outcomes})
                counts['schematics'] += 1
                base = f'tetra/schematic/{NS}/{loc}'
                desc_zh = v.get('desc', acc['desc'])
                desc_en = en.get(vk, ('', en.get(acc['item'], ('', ''))[1]))[1]
                lang['zh_cn'].update({base + '.name': f'{zh_item}：{v["name"]}', base + '.description': desc_zh})
                lang['en_us'].update({base + '.name': f'{en_item}: {e_v}', base + '.description': desc_en})
                for i in range(len(v['items'])):
                    lang['zh_cn'][f'{base}.slot{i + 1}'] = m['name'] if i == 0 else '辅料'
                    lang['en_us'][f'{base}.slot{i + 1}'] = e_name if i == 0 else 'Secondary Material'
            else:
                outcomes.extend(v_outcomes)
        write(f'data/tetra/modules/{slot}.json', {'replace': True, 'type': 'tetra:basic_major_module',
                                                   'slots': [slot], 'variants': variants})
        lang['zh_cn'].update({f'tetra.slot.{slot}': m['name'], f'tetra.module.{slot}.name': m['name'],
                              f'tetra.module.{slot}.description': acc['desc']})
        lang['en_us'].update({f'tetra.slot.{slot}': e_name, f'tetra.module.{slot}.name': e_name,
                              f'tetra.module.{slot}.description': en.get(acc['item'], ('', ''))[1]})
        if m.get('per_variant'):
            continue
        loc = f'{item_path}_{part}'
        write(f'data/tetra/schematics/{slot}.json',
              {'localizationKey': f'{NS}/{loc}', 'slots': [slot], 'materialSlotCount': cells, 'displayType': 'major',
               'glyph': GLYPH['improvement'], 'outcomes': outcomes})
        counts['schematics'] += 1
        base = f'tetra/schematic/{NS}/{loc}'
        lang['zh_cn'].update({base + '.name': f'{zh_item}：{m["name"]}', base + '.description': acc['desc'],
                              f'tetra.slot.{slot}': m['name'], f'tetra.module.{slot}.name': m['name'],
                              f'tetra.module.{slot}.description': acc['desc']})
        lang['en_us'].update({base + '.name': f'{en_item}: {e_name}', base + '.description': en.get(acc['item'], ('', ''))[1],
                              f'tetra.slot.{slot}': e_name, f'tetra.module.{slot}.name': e_name,
                              f'tetra.module.{slot}.description': en.get(acc['item'], ('', ''))[1]})
        for i in range(cells):
            lang['zh_cn'][f'{base}.slot{i + 1}'] = m['name'] if i == 0 else '辅料'
            lang['en_us'][f'{base}.slot{i + 1}'] = e_name if i == 0 else 'Secondary Material'

# ---------------------------------------------------------------- 裂隙珍珠
def material_hardness():
    """物品 ID 或 #标签 → 硬度（主包参考表、主包 Tetra 脚本、主包数据覆盖、Tetra 自带材料）。"""
    import zipfile, glob
    out = {}
    def take(d):
        for x in (d if isinstance(d, list) else [d]):
            if not (isinstance(x, dict) and x.get('primary') is not None):
                continue
            m = x.get('material') or {}
            for i in m.get('items') or []:
                out[i] = float(x['primary'])
            if m.get('tag'):
                out['#' + m['tag']] = float(x['primary'])
    for jar in sorted(glob.glob(os.path.join(ARGS.instance, 'mods', 'tetra-*.jar'))):
        z = zipfile.ZipFile(jar)
        for n in z.namelist():
            if n.startswith('data/tetra/materials/') and n.endswith('.json'):
                try:
                    take(json.loads(z.read(n)))
                except ValueError:
                    pass
    for f in sorted(glob.glob(os.path.join(ARGS.instance, 'kubejs', 'data', 'tetra', 'materials', '**', '*.json'),
                              recursive=True)):
        take(json.load(open(f, encoding='utf-8')))
    for d in read_main_materials().values():
        if d.get('primary') is not None:
            for i in d['items']:
                out[i] = d['primary']
            if d['tag']:
                out['#' + d['tag']] = d['primary']
    ref = json.load(open(os.path.join(HERE, 'main_tetra_reference.json'), encoding='utf-8'))
    for r in ref['materials']:
        if r.get('hardness') is not None:
            out[str(r['id'])] = float(r['hardness'])
    return out

INGOT_TAGS = {'minecraft:iron_ingot': '#forge:ingots/iron', 'minecraft:copper_ingot': '#forge:ingots/copper',
              'minecraft:gold_ingot': '#forge:ingots/gold'}

def extend_waves(values, n=6):
    """主包网关的逐波加成不够 n 波时，按最后两波的差值延伸。"""
    v = list(values)
    while len(v) < n:
        step = v[-1] - v[-2] if len(v) >= 2 else 0
        v.append(round(v[-1] + step, 6))
    return v[:n]

def export_rift(R, item_of, en, subs, lang, counts):
    """裂隙珍珠（Tetra JS 注册物品与模块槽，见内容包 startup_scripts/rift.js）：核心、稳定器、探针、坚冰之炬的模块与原理图，
    超频改造，以及模组读取的 data/sdbf_dlc3_tetra/dlc3/rift.json。"""
    zh, en_lang = lang['zh_cn'], lang['en_us']
    ns, path = R['pearl'].split(':')
    # 核心必装，物品显示的名称取自它的 item_name（见 export_accessory）
    zh[f'item.{ns}.{path}'] = zh['tetra.module.rift_pearl/core.item_name'] = '裂隙珍珠'
    en_lang[f'item.{ns}.{path}'] = en_lang['tetra.module.rift_pearl/core.item_name'] = en.get(R['pearl'], ('Rift Pearl', ''))[0]
    glyph = {'textureX': 0, 'textureY': 0, 'tint': 'ffffff'}
    model = lambda part: [{'location': f'{NS}:item/rift_pearl/{part}'}]

    def module(slot, variants, improvements=None):
        obj = {'replace': True, 'type': 'tetra:basic_major_module', 'slots': [slot.split('#')[0]]}
        if improvements:
            obj['improvements'] = improvements
        obj['variants'] = variants
        write(f'data/tetra/modules/{slot.split("#")[-1]}.json', obj)

    def names(slot, zh_name, en_name, desc_zh, desc_en):
        zh.update({f'tetra.slot.{slot}': zh_name, f'tetra.module.{slot}.name': zh_name,
                   f'tetra.module.{slot}.description': desc_zh})
        en_lang.update({f'tetra.slot.{slot}': en_name, f'tetra.module.{slot}.name': en_name,
                        f'tetra.module.{slot}.description': desc_en})

    def schematic(rel, loc, slots, cells, outcomes, zh_name, en_name, desc_zh, desc_en, labels, display='major',
                  requirement=None):
        obj = {'localizationKey': f'{NS}/{loc}', 'slots': slots, 'materialSlotCount': cells, 'displayType': display,
               'glyph': GLYPH['improvement']}
        if requirement:
            obj['preview'] = 'applicable'
            obj['requirement'] = requirement
        obj['outcomes'] = outcomes
        write(f'data/tetra/schematics/{rel}.json', obj)
        counts['schematics'] += 1
        base = f'tetra/schematic/{NS}/{loc}'
        zh.update({base + '.name': zh_name, base + '.description': desc_zh})
        en_lang.update({base + '.name': en_name, base + '.description': desc_en})
        for i, (lz, le) in enumerate(labels[:cells]):
            zh[f'{base}.slot{i + 1}'] = lz
            en_lang[f'{base}.slot{i + 1}'] = le

    def fixed_outcomes(items, module_key, variant, hammer):
        out = []
        for i, (n, count) in enumerate(items):
            o = {'materialSlot': i, 'material': material_json(item_of(n), count)}
            if i == 0:
                o.update({'requiredTools': {'hammer_dig': hammer}, 'moduleKey': module_key, 'moduleVariant': variant})
            out.append(o)
        return out

    labels = [('主料', 'Main Material'), ('辅料', 'Secondary Material'), ('辅料', 'Secondary Material')]

    # 核心：每档一张原理图，变体带档与次数上限（客户端的物品提示也从这里读）
    core_variants = []
    for c in R['cores']:
        vk = f'rift_core/{c["key"]}'
        core_variants.append({'key': vk, 'glyph': glyph, 'models': model('core'),
                              'effects': {'dlc3_tier': c['tier'], 'dlc3_rift_cap': c['cap']}})
        used = [item_of(n) for n, _ in c['items']]
        e_name = f'Rift Core {ROMAN[c["tier"]]}'
        zh[f'tetra.variant.{vk}'] = c['name']
        en_lang[f'tetra.variant.{vk}'] = e_name
        schematic(f'rift_pearl/core/{c["key"]}', f'rift_core_{c["tier"]}', ['rift_pearl/core'], len(c['items']),
                  fixed_outcomes(c['items'], 'rift_pearl/core', vk, construction_hammer(used, c['tier'], subs)),
                  f'裂隙珍珠：{c["name"]}', f'Rift Pearl: {e_name}', '安装此档核心；各档核心的充能次数分别记录。',
                  'Installs this core tier; each tier tracks its own charges.', labels)
    module('rift_pearl/core', core_variants, ['tetra:rift_pearl/core/'])
    names('rift_pearl/core', '核心', 'Rift Core', '决定裂隙的波数与每波怪物数量。', 'Sets the wave count and mobs per wave.')

    # 超频 I–V：核心上的改造，逐级施工
    imps = []
    for level, o in sorted(R['overclock'].items()):
        imps.append({'key': 'rift_pearl/overclock', 'level': level, 'group': 'rift_overclock'})
        req = step_requirement('rift_pearl/overclock', level, 1)
        outcomes = []
        for i, (n, count) in enumerate(o['items']):
            oc = {'materialSlot': i, 'material': material_json(item_of(n), count)}
            if i == 0:
                oc.update({'requiredTools': {'hammer_dig': hammer_level(o['stage'])},
                           'improvements': {'rift_pearl/overclock': level}})
            outcomes.append(oc)
        schematic(f'rift_pearl/overclock_{level}', f'rift_overclock_{level}', ['rift_pearl/core'], len(o['items']),
                  outcomes, f'超频 {ROMAN[level]}', f'Overclock {ROMAN[level]}', '提高裂隙难度，完成时获得更多裂隙残片。',
                  'Increases rift difficulty for more rift shards on completion.',
                  [('主料', 'Main Material'), ('辅料', 'Secondary Material'), ('裂隙残片', 'Rift Shards')],
                  display='improvement', requirement=req)
    write('data/tetra/improvements/rift_pearl/core/overclock.json', imps)
    counts['improvements'] += len(imps)
    zh.update({'tetra.improvement.rift_pearl/overclock.name': '超频',
               'tetra.improvement.rift_pearl/overclock.description': '提高裂隙难度，完成时获得更多裂隙残片。'})
    en_lang.update({'tetra.improvement.rift_pearl/overclock.name': 'Overclock',
                    'tetra.improvement.rift_pearl/overclock.description': 'Increases rift difficulty for more rift shards on completion.'})

    # 稳定器：三类各一张原理图，用料组决定数值（按用料的平均硬度换算）
    fit = R['stab_fit']
    hard = material_hardness()
    def group_hardness(g):
        hs = [hard.get(item_of(n), hard.get(INGOT_TAGS.get(item_of(n), ''))) for n, _ in g['items']]
        if any(h is None for h in hs):
            warn(f'裂隙稳定器：{g["name"]} 的用料缺硬度')
            hs = [h or 1.0 for h in hs]
        return sum(hs) / len(hs)
    h_first, h_last = group_hardness(R['stab_groups'][0]), group_hardness(R['stab_groups'][-1])
    b = math.log(fit['v_last'] / fit['v_first']) / math.log(h_last / h_first)
    stab_variants, stabilizers = [], {}
    for t, t_zh in R['stab_types']:
        outcomes = []
        for g in R['stab_groups']:
            used = [item_of(n) for n, _ in g['items']]
            value = min(fit['cap'], fit['v_first'] * (group_hardness(g) / h_first) ** b)
            vk = f'rift_stabilizer/{t}_{g["key"]}'
            level = round(value * fit['seconds_per_unit']) if t == 'time' else round(value * 1000)
            stab_variants.append({'key': vk, 'glyph': glyph, 'models': model('stabilizer'),
                                  'effects': {f'dlc3_rift_stab_{t}': level}})
            stabilizers[vk] = {'type': t, 'value': level / (1 if t == 'time' else 1000)}
            zh[f'tetra.variant.{vk}'] = f'{t_zh}稳定器（{g["name"]}）'
            en_lang[f'tetra.variant.{vk}'] = f'{t.capitalize()} Stabilizer ({g["key"].replace("_", " ").title()})'
            outcomes += fixed_outcomes(g['items'], 'rift_pearl/stabilizer', vk, construction_hammer(used, 1, subs))
        desc_zh = {'health': '降低裂隙怪物的生命值。', 'attack': '降低裂隙怪物的直接攻击。', 'time': '延长每波的战斗时限。'}[t]
        desc_en = {'health': 'Lowers rift mob health.', 'attack': 'Lowers rift mob direct attack.',
                   'time': 'Extends each wave time limit.'}[t]
        schematic(f'rift_pearl/stabilizer_{t}', f'rift_stabilizer_{t}', ['rift_pearl/stabilizer'],
                  max(len(g['items']) for g in R['stab_groups']), outcomes, f'裂隙珍珠：{t_zh}稳定器',
                  f'Rift Pearl: {t.capitalize()} Stabilizer', desc_zh, desc_en, labels)
    module('rift_pearl/stabilizer', stab_variants)
    names('rift_pearl/stabilizer', '稳定器', 'Stabilizer', '降低裂隙战斗压力，三类任选其一。',
          'Eases rift difficulty; choose one of three types.')

    # 深度探针：材料类别定类型
    probe_en = {'wave': 'Extra Wave', 'count': 'Extra Mob', 'swap': 'Mob Swap'}
    probe_variants, probe_outcomes = [], []
    for i, p in enumerate(R['probes']):
        vk = f'rift_probe_{p["type"]}/'
        probe_variants.append({'materials': [f'tetra:{p["category"]}/'], 'key': vk, 'effects': {'dlc3_rift_probe': i + 1},
                               'extract': {'glyph': glyph, 'availableTextures': ['default'],
                                           'models': [{'location': f'{NS}:item/rift_pearl/probe/'}]}})
        probe_outcomes.append({'materials': [f'tetra:{p["category"]}/'], 'countFactor': 1,
                               'moduleKey': 'rift_pearl/probe', 'moduleVariant': vk})
        zh[f'tetra.variant.{vk}'] = f'深度探针（{p["name"]}）'
        en_lang[f'tetra.variant.{vk}'] = f'Depth Probe ({probe_en[p["type"]]})'
    module('rift_pearl/probe', probe_variants)
    names('rift_pearl/probe', '探针', 'Depth Probe', '增加一项战斗压力，完成时额外获得 1 个裂隙残片：金属为多一波，石材为每波多一名，宝石为每波替换一名别类怪物。',
          'Adds pressure for +1 rift shard: metal adds a wave, stone adds a mob per wave, gem swaps in another kind of mob.')
    schematic('rift_pearl/probe', 'rift_probe', ['rift_pearl/probe'], 1, probe_outcomes, '裂隙珍珠：深度探针',
              'Rift Pearl: Depth Probe', '金属多一波，石材每波多一名，宝石每波替换一名别类怪物；完成时额外获得 1 个裂隙残片。',
              'Metal adds a wave, stone adds a mob per wave, gem swaps in another kind of mob; +1 rift shard on completion.',
              [('探针材料', 'Probe Material')])

    # 坚冰之炬：占探针位
    t = R['torch']
    module('rift_pearl/probe#rift_pearl/torch', [{'key': 'rift_torch/frost', 'glyph': glyph, 'models': model('torch')}])
    zh['tetra.variant.rift_torch/frost'] = '坚冰之炬'
    en_lang['tetra.variant.rift_torch/frost'] = 'Frost Torch'
    zh.update({'tetra.module.rift_pearl/torch.name': '坚冰之炬',
               'tetra.module.rift_pearl/torch.description': 'II 阶及以上核心生效：开启神话首领复战，两波后迎战该地区的一名神话首领。'})
    en_lang.update({'tetra.module.rift_pearl/torch.name': 'Frost Torch',
                    'tetra.module.rift_pearl/torch.description': 'Requires a tier II or higher core: opens a two-wave rematch culminating in a regional mythic boss.'})
    schematic('rift_pearl/torch', 'rift_torch', ['rift_pearl/probe'], 1,
              fixed_outcomes([('坚冰之炬', 1)], 'rift_pearl/torch', 'rift_torch/frost',
                             construction_hammer([item_of('坚冰之炬')], 2, subs)),
              '裂隙珍珠：坚冰之炬', 'Rift Pearl: Frost Torch', '占用探针位；安装后裂隙珍珠改为开启神话首领复战。',
              'Takes the probe slot; the Rift Pearl opens mythic boss rematches instead.', [('坚冰之炬', 'Frost Torch')])

    # 模组读取的配置
    regions = []
    for r in R['regions']:
        w = r['waves']
        regions.append({'id': r['id'], 'dims': r['dims'], 'tier': r['tier'], 'requires_tag': r.get('requires_tag'),
                        'pools': r['pools'], 'bosses': r['bosses'], 'materials': r['materials'],
                        'health': extend_waves(w['health']), 'attack': extend_waves(w['attack']),
                        'attack_op': w['attack_op'], 'speed': w['speed'], 'knockback': w['knockback']})
    write(f'data/{NS}/dlc3/rift.json', {
        'cores': {f'rift_core/{c["key"]}': {'tier': c['tier'], 'cap': c['cap']} for c in R['cores']},
        'stabilizers': stabilizers,
        'probes': {f'rift_probe_{p["type"]}/': p['type'] for p in R['probes']},
        'overclock_pressure': R['overclock_pressure'],
        'waves': {str(k): v for k, v in R['waves'].items()}, 'counts': {str(k): v for k, v in R['counts'].items()},
        'wave_time': R['wave_time'], 'setup_ticks': R['setup_ticks'],
        'shard_base': {str(k): v for k, v in R['shard_base'].items()},
        'completion': {str(k): [{'item': i, 'count': n} for i, n in v] for k, v in R['completion'].items()},
        'leave_distance': R['leave_distance'], 'spawn_radius': R['spawn_radius'],
        'mob_return_distance': R['mob_return_distance'], 'join_radius': R['join_radius'],
        'charge_shards': R['charge_shards'], 'torch': R['torch'], 'regions': regions})

# ---------------------------------------------------------------- 语言
def export_lang(material_lang, generated):
    for code in ('zh_cn', 'en_us'):
        merged = {}
        extra = os.path.join(HERE, 'lang', f'{code}.json')
        if os.path.exists(extra):
            merged.update(json.load(open(extra, encoding='utf-8')))
        merged.update(generated.get(code, {}))
        if code == 'zh_cn':
            merged.update(material_lang)
        else:
            for k, v in material_lang.items():
                key = k.split('.')[2]
                merged.setdefault(k, ' '.join(w.capitalize() for w in key.removeprefix('dlc3_').split('_')))
        write(f'assets/{NS}/lang/{code}.json', dict(sorted(merged.items())))

def main():
    export_balance()
    export_entries()
    entries = export_material_traits()
    rows, lang, dlc_stats = export_dlc_materials(entries)
    ascend, ascend_lang = export_ascend(entries, dlc_stats)
    systems, system_lang = export_systems(entries)
    for code in ascend_lang:
        ascend_lang[code].update(system_lang.get(code, {}))
    export_lang(lang, ascend_lang)
    report = os.path.join(TMP, 'dlc_materials.tsv')
    with open(report, 'w', encoding='utf-8') as f:
        f.write('key\tcategory\tsubstage\tA\tw\tprimary\tsecondary\ttertiary\tdurability\tintCost\tintGain\tnote\n')
        for r in rows:
            f.write('\t'.join(str(x) for x in r) + '\n')
    ascend_report = os.path.join(TMP, 'ascend.tsv')
    with open(ascend_report, 'w', encoding='utf-8') as f:
        f.write('key\tslot\tstage\ttarget\thardness\tdensity\tattack\trefine\n')
        for r in ascend['rows']:
            f.write('\t'.join(str(x) for x in r) + '\n')
    # 输出目录只放导出结果：这次没有写到的旧文件（改名或删掉的材料、升格）一并删除
    removed = 0
    for root, dirs, files in os.walk(ARGS.out, topdown=False):
        for f in files:
            path = os.path.normpath(os.path.join(root, f))
            if path not in WRITTEN:
                os.remove(path)
                removed += 1
        if root != ARGS.out and not os.listdir(root):
            os.rmdir(root)
    base_path = os.path.normpath(os.path.join(REPO, 'tools', 'balance_sim', 'out', 'base_values.json'))
    os.makedirs(os.path.dirname(base_path), exist_ok=True)
    with open(base_path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(dict(sorted(BASE_VALUES.items())), f, ensure_ascii=False, indent=0)
        f.write('\n')
    for eid in sorted(set(PLAN) - PLAN_USED):
        warn(f'平衡调整方案里的效果 {eid} 已不在体系脚本里，重跑 tools/balance_sim 的 plan_run.py 与 plan_export.py')
    n_dlc = sum(1 for e in entries if e['origin'] in ('dlc', 'registered'))
    print(f'材料 {len(entries)} 项（其中 DLC 定义 {n_dlc} 项），写入 {ARGS.out}；DLC 材料参数表 {report}')
    print(f'升格：改造 {ascend["improvements"]} 项，原理图 {ascend["schematics"]} 张；数值表 {ascend_report}')
    print(f'体系：效果 {systems["effects"]} 条，施工与打磨改造 {systems["improvements"]} 项，原理图 {systems["schematics"]} 张')
    print(f'平衡调整：{len(PLAN_USED)} 条效果按方案调整；调整前的数值 {base_path}')
    if removed:
        print(f'删除旧文件 {removed} 个')
    for w in WARN:
        print('警告：' + w)

if __name__ == '__main__':
    main()

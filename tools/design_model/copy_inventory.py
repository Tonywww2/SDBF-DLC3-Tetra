"""从本次发布数据提取文案。只刷新索引，不调用 export.main，不回写模组、任务或设计源。"""
import csv
import io
import json
import re
from collections import Counter
from contextlib import redirect_stdout
from pathlib import Path

import export

ROOT = Path(__file__).resolve().parents[2]
TOOLS = Path(__file__).resolve().parent
PACK = ROOT / 'pack'
MOD = ROOT / 'mod/src'
JAVA = MOD / 'main/java/com/tonywww/sdbf_dlc3_tetra'
RES = MOD / 'generated/resources'
DB = RES / 'data/sdbf_dlc3_tetra/dlc3'
LANG = RES / 'assets/sdbf_dlc3_tetra/lang'
DOC = ROOT / 'docs'
SYSTEMS = {v: k for k, v in export.SYSTEM_IDS.items()}
TABLE = DOC / 'DLC3-文案表.csv'


def read(p):
    return json.loads(p.read_text('utf8'))


def path(p):
    return p.relative_to(ROOT).as_posix()


def owners(materials):
    # 逐体系收集生成器实际发出的语言键，避免按中文名称反推来源。禁用数据文件写入。
    result = {}
    original, writer = export.SYSTEM_IDS, export.write
    try:
        export.write = lambda *args: None
        for module, system in sorted(original.items()):
            export.SYSTEM_IDS = {module: system}
            with redirect_stdout(io.StringIO()):
                _, strings = export.export_systems(materials)
            for key in strings['zh_cn']:
                result[key] = system
    finally:
        export.SYSTEM_IDS, export.write = original, writer
    return result


def category(key):
    for prefix, name in (
        ('hud.', '战斗日志'), ('itemGroup.', '正式名称'), ('key.categories.', '正式名称'),
        ('key.', '按键'), ('message.', '交互提示'), ('item.', '物品'), ('jei.', 'JEI 信息'),
        ('sdbf_dlc3_tetra.rift.', '裂隙提示'), ('death.', '死亡消息'), ('curios.', '饰品槽'),
        ('tooltip.', '物品提示'), ('effect.', '状态名'), ('tetra.material.', '材料显示名'),
        ('tetra.slot.', '工作台部位'), ('tetra.variant.', '部件变体'), ('tetra.module.', '模块'),
        ('tetra.improvement.', '改造'), ('tetra/schematic/', '工作台配方')):
        if key.startswith(prefix):
            if key.endswith('.item_name'):
                return '物品'
            if name in ('工作台配方', '改造', '模块'):
                name += '说明' if key.endswith('.description') else '名称' if key.endswith('.name') else '用料栏'
            return name
    raise ValueError(key)


def collect():
    rows = []

    def add(group, key, zh, source, note='', system='', en=''):
        placeholders = ' '.join(re.findall(r'%(?:\d+\$)?[-+.\d]*[dfs%]|§.|\\n|\{[0-9]*\}', zh))
        rows.append((group, system, key, zh, en, placeholders, source, note))

    pack = PACK / 'metadata/pack.dc'
    for section, title in [('DisplayName', '正式名称'), ('description', '扩展包简介')]:
        text = pack.read_text('utf8').split('[' + section + ']')[1].split('\n[')[0]
        fields = dict(re.findall(r'(\w+) = "(.*)"', text))
        add(title, 'pack.' + section, fields['zh_cn'], path(pack), section, en=fields['en_us'])
    toml = MOD / 'main/resources/META-INF/mods.toml'
    text = toml.read_text('utf8')
    add('正式名称', 'mods.displayName', re.search(r'displayName = "(.*)"', text)[1], path(toml))
    add('扩展包简介', 'mods.description', text.split("'''")[1].strip(), path(toml))
    content = PACK / 'kubejs/contentpacks/sdbf_dlc3_tetra/contentpack.json'
    add('正式名称', 'contentpack.name', read(content)['name'], path(content))

    quest = PACK / 'config/ftbquests/quests/chapters/sdbf_dlc3_tetra.snbt'
    text = quest.read_text('utf8')
    add('正式名称', 'chapter.title', re.search(r'^\ttitle: "(.*)"', text, re.M)[1], path(quest))
    blocks = re.findall(r'^\t\t\{\n(.*?)^\t\t\}', text, re.M | re.S)
    assert blocks and len(blocks) == text.count('\n\t\t\ttitle:')
    for block in blocks:
        qid = re.search(r'^\t\t\tid: "(\w+)"', block, re.M)[1]
        title = re.search(r'^\t\t\ttitle: "(.*)"', block, re.M)[1]
        add('任务标题', 'quest.' + qid + '.title', title, path(quest), '保留任务 ID 与依赖')
        desc = re.search(r'description: \[(.*?)\n\t\t\t\]', block, re.S)
        if desc:
            for i, literal in enumerate(re.findall(r'"(?:\\.|[^"\\])*"', desc[1])):
                add('任务说明', f'quest.{qid}.description[{i}]', json.loads(literal), path(quest), title)

    catalogue = read(DB / 'material_traits.json')
    materials = catalogue['materials']
    generated = owners(materials)
    zh, en = [read(LANG / (code + '.json')) for code in ('zh_cn', 'en_us')]
    hand = read(TOOLS / 'lang/zh_cn.json')
    assert zh.keys() == en.keys()
    for key, val in zh.items():
        system = generated.get(key, '')
        if system:
            source = path(TOOLS / (SYSTEMS[system] + '.py'))
            note = '同一源可能生成多级配方。通用格式、材料栏和罗马数字见 export.py'
        elif key in hand:
            source = path(TOOLS / 'lang/zh_cn.json')
            note = '手写语言键，英文见同目录 en_us.json'
        elif 'ascend' in key:
            source = path(TOOLS / 'export.py')
            note = 'export_ascend 共享模板，保留阶级、阶段及占位符'
        elif key.startswith('tetra.material.'):
            source = path(TOOLS / 'export.py')
            note = 'export_dlc_materials，按材料键关联材料原名'
        else:
            raise ValueError('未归类的语言键 ' + key)
        add(category(key), key, val, source, note, system, en[key])

    for p in sorted((DB / 'effects').glob('*.json')):
        data = read(p)
        system = data['system']
        for fx in data['effects']:
            how = fx.get('entry') or ('主动技能' if fx.get('active') else '被动')
            if fx.get('merge_into'):
                how = '并入 ' + str(fx['merge_into'])
            elif fx.get('params', {}).get('after'):
                how = '联动 ' + ' / '.join(fx['params']['after'])
            add('效果名', 'effectDef.' + fx['id'], fx['name'], path(TOOLS / (SYSTEMS[system] + '.py')),
                how + ' · ' + fx['kind'] + ' · ' + fx['source'].get('key', '') + '。提示与日志共用，保留 id', system)
    for key, obj in catalogue['traits'].items():
        add('材料词条名', 'trait.' + key, obj['name'], path(TOOLS / 'export.py'),
            'TRAIT_IDS 同时用于解析材料表。更名需同步体系表，保留内部键')
    for mat in materials:
        systems = mat['systems']
        source = ' | '.join(path(TOOLS / (SYSTEMS[s] + '.py')) for s in systems if s in SYSTEMS)
        if any(item['key'] == mat['key'] for item in export.EXTRA_MATERIALS) or not source:
            source = path(TOOLS / 'export.py')
        add('材料原名', 'material.' + mat['category'] + '/' + mat['key'], mat['name'], source,
            mat['origin'] + ' · ' + (mat['item'] or '沿用已有材料') + '。用于词条表与检查，物品注册名保持原样',
            ' / '.join(systems))
    for e in read(DB / 'entries.json')['entries']:
        add('触发入口名', 'entry.' + e['id'], e['name'], path(TOOLS / 'entries.py'), '同步 tooltip 对应入口键')
    for file in ('command/Dlc3Command', 'data/MaterialCheck', 'engine/EffectRuntime', 'engine/EventRouter'):
        p = JAVA / (file + '.java')
        for n, line in enumerate(p.read_text('utf8').splitlines(), 1):
            if line.strip().startswith(('/', '*')) or 'LOGGER.' in line:
                continue
            if file.startswith('engine/') and 'trace(' not in line:
                continue
            for i, literal in enumerate(re.findall(r'"((?:\\.|[^"\\])*)"', line)):
                if re.search('[一-龥]', literal):
                    add('指令与调试', f'{p.stem}.L{n}.{i}', literal, path(p), 'Java 拼接片段，按整句修改。行号随代码变化')
    assert len({r[2] for r in rows}) == len(rows)
    return rows


if __name__ == '__main__':
    rows = collect()
    with TABLE.open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(['类别', '体系', '定位键', '当前中文', '现有英文', '保留符号', '编辑源文件', '上下文与约束'])
        writer.writerows(rows)
    print(len(rows), dict(Counter(r[0] for r in rows)))

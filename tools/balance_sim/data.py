"""读取 DLC3 导出的效果、平衡与入口数据（mod/src/generated/.../dlc3/）。"""
import glob
import json
import os

HERE = os.path.dirname(os.path.realpath(__file__))
DATA_DIR = os.environ.get('DLC3_DATA') or os.path.normpath(
    os.path.join(HERE, '..', '..', 'mod', 'src', 'generated', 'resources', 'data', 'sdbf_dlc3_tetra', 'dlc3'))

PART_SLOT = {'blade': 'blade_material', 'brittle_blade': 'blade_material', 'handle': 'handle_material',
             'scabbard': 'scabbard_material', 'tsuba': 'tsuba_material', 'wrap': 'wrap', 'socket': 'socket'}
# 打磨线等级：1.x I 级、2.x II 级、3.x III 级、4.x V 级（平衡模型第 2 节的打磨份额 2／4／6／10）
HONE_LEVEL = {1: 1, 2: 2, 3: 3, 4: 5}
STAGES = ['1_1', '1_2', '1_3', '1_4', '2_1', '2_2', '2_3', '3_1', '3_2', '3_3', '4_1', '4_2']


class Data:
    def __init__(self, root=DATA_DIR):
        self.root = root
        self.effects = []
        self.system_of = {}
        for f in sorted(glob.glob(os.path.join(root, 'effects', '*.json'))):
            d = json.load(open(f, encoding='utf-8'))
            for e in d['effects']:
                e.setdefault('params', {})
                e.setdefault('conditions', [])
                e['merge_targets'] = [t for t in (e.get('merge_into') or '').split(',') if t]
                self.effects.append(e)
                self.system_of[e['id']] = d['system']
        self.by_id = {e['id']: e for e in self.effects}
        self.by_trait, self.by_imp, self.by_item, self.by_set = {}, {}, {}, {}
        for e in self.effects:
            s = e['source']
            idx = {'trait': self.by_trait, 'improvement': self.by_imp, 'item': self.by_item, 'set': self.by_set}[s['type']]
            for key in s.get('keys') or [s['key']]:
                idx.setdefault(key, []).append(e)
        b = json.load(open(os.path.join(root, 'balance.json'), encoding='utf-8'))
        self.groups = {int(k): v for k, v in b['groups'].items()}
        self.stages = b['stages']
        self.slot_shares = b['slots']
        self.window_seconds = b.get('overflow_window_seconds', 3)
        self.secondary_cap = b.get('secondary_target_cap', 0.6)
        self.rank_bonus = b.get('rank_bonus', {})
        ent = json.load(open(os.path.join(root, 'entries.json'), encoding='utf-8'))
        self.entries = {e['id']: e for e in ent['entries']}
        self.combo_entry = {}
        for e in ent['entries']:
            for c in e['combos']:
                self.combo_entry[c] = e['id']

    PLAN_FIELDS = ('values_out', 'family', 'window_family', 'window_out', 'overflow_base', 'variants')

    def use_base(self):
        """平衡调整方案按调整前的数值计算：换回 design_model 导出时另存的调整前数值（out/base_values.json），
        去掉方案写进导出数据的字段。导出数据里还没有方案字段时什么也不做。"""
        if getattr(self, 'base', False):
            return
        path = os.path.join(HERE, 'out', 'base_values.json')
        planned = any(k in e for e in self.effects for k in self.PLAN_FIELDS)
        if os.path.exists(path):
            base = json.load(open(path, encoding='utf-8'))
            for e in self.effects:
                if e['id'] in base:
                    e['values'] = base[e['id']]
                for k in self.PLAN_FIELDS:
                    e.pop(k, None)
        elif planned:
            raise SystemExit('导出数据已含平衡调整，缺少调整前的数值 out/base_values.json：先运行 tools/design_model/export.py')
        # 怪物生命倍率也回到调整前的公式 max(1, (1 + T) × 0.9)（方案按它实测；新倍率由方案第 1.8 节给出）
        for st in self.stages.values():
            st['monster_health'] = max(1.0, round((1 + st['target']) * 0.9 + 1e-9, 2))
        self.base = True

    def stage(self, key):
        s = dict(self.stages[key])
        s['key'] = key
        s['g'] = int(s['group'])
        return s

    def value(self, e, tier):
        v = e['values'].get(str(tier))
        return None if v is None else float(v)


_DATA = None


def get():
    global _DATA
    if _DATA is None:
        _DATA = Data()
    return _DATA

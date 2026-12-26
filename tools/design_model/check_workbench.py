"""逐条核验导出的工作台原理图。运行 python tools/design_model/check_workbench.py。"""
import json
from collections import Counter, defaultdict
from pathlib import Path

TETRA = Path(__file__).resolve().parents[2] / 'mod/src/generated/resources/data/tetra'


def accepted(req, variant, installed):
    """installed 仅包含当前工作台部位上的改造。Tetra 的数值 level 是精确匹配。"""
    kind = req['type']
    if kind == 'tetra:and':
        return all(accepted(r, variant, installed) for r in req['requirements'])
    if kind == 'tetra:or':
        return any(accepted(r, variant, installed) for r in req['requirements'])
    if kind == 'tetra:not':
        return not accepted(req['requirement'], variant, installed)
    if kind == 'tetra:module':
        return req['variant'] == variant
    if kind == 'tetra:improvement':
        key = req['improvement']
        return key in installed and ('level' not in req or installed[key] == req['level'])
    if kind == 'tetra:never':
        return False
    raise AssertionError(f'未识别的施工前置 {kind}')


def read(p):
    return json.loads(p.read_text(encoding='utf8'))


def check():
    recipes = TETRA / 'schematics'
    chains = defaultdict(dict)
    ascents = defaultdict(list)
    counts = Counter()
    materials = read(TETRA.parent / 'sdbf_dlc3_tetra/dlc3/material_traits.json')['materials']
    sockets = {m['key'] for m in materials if m['category'] == 'dlc3_socket'}
    assert not (recipes / 'slashblade/tsuba/dlc3_socket.json').exists(), '刀镡镶嵌应共用主包入口'
    socket, = read(TETRA / 'improvements/slashblade/tsuba/dlc3_socket.json')
    assert socket == dict(materials=['tetra:dlc3_socket/'], key='slashblade/dlc3_socket/', level=0, group='socket')
    assert sockets == {read(f)['key'] for f in (TETRA / 'materials/dlc3_socket').glob('*.json')}
    for f in recipes.rglob('*.json'):
        assert read(f).get('localizationKey', '').startswith('sdbf_dlc3_tetra/'), f'缺少 DLC 工作台颜色标识 {f}'
    for parent in ['slashblade', 'armor', 'rift_pearl']:
        for f in sorted((recipes / parent).rglob('*.json')):
            name = f.relative_to(recipes / parent).parts[0]
            if not name.startswith(('dlc3_', 'overclock_')):
                continue
            obj = read(f)
            req = obj['requirement']
            assert obj['preview'] == 'applicable', f
            outputs = {(key, level) for o in obj['outcomes'] for key, level in o.get('improvements', {}).items()}
            assert outputs, f
            if name == 'dlc3_ascend':
                # 同一原理图中，主料有多种可选催化，但升格材料、部位和大档唯一。
                material, = {key.split('/')[-1] for key, _ in outputs}
                tier, = {level for _, level in outputs}
                ascents[f.parent.name, material].append((tier, outputs, req))
                continue
            key_level, = outputs
            key, level = key_level
            if name == 'dlc3_form':
                assert accepted(req, 'blade/steeleaf', {}) and not accepted(req, 'blade/titanium', {}), f
                continue
            assert level not in chains[key], f
            chains[key][level] = req
            counts[name] += 1

    assert set(chains['slashblade/dlc3_edge/armor_killer']) >= {1, 2, 3, 4}
    assert set(chains['rift_pearl/overclock']) == {1, 2, 3, 4, 5}
    assert set(chains['slashblade/dlc3_edge/tribulation']) == {1, 2, 3, 4}
    for key, steps in chains.items():
        if key == 'slashblade/dlc3_edge/tribulation':
            # 玩家使用 Java 包装的渡劫原理图，原始数据图始终隐藏。
            assert all(r == {'type': 'tetra:never'} for r in steps.values())
            continue
        first, last = min(steps), max(steps)
        assert set(steps) == set(range(first, last + 1)), key
        for level, req in steps.items():
            extra = {}
            if req['type'] == 'tetra:and':
                # 打磨保留指定刃形等额外条件。
                for r in req['requirements'][1:]:
                    extra[r['improvement']] = 1
            for before in [None, *steps]:
                equipped = {'other/improvement': level - 1}
                if before is not None:
                    equipped[key] = before
                expected = level == (first if before is None else before + 1)
                assert accepted(req, None, equipped | extra) == expected, (key, before, level)
                if extra:
                    assert not accepted(req, None, equipped), (key, before, '缺少附加前置')

    routes = Counter()
    for (slot, material), recipes_for_mat in ascents.items():
        levels = {level for level, _, _ in recipes_for_mat}
        assert levels in ({3, 4}, {4}), (slot, material, levels)
        routes[tuple(sorted(levels))] += 1
        variant, installed = f'{slot}/{material}', {}
        if slot == 'wrap':
            installed['handle/wrap/' + material] = 0
        elif slot == 'socket':
            base = 'slashblade/dlc3_socket/' if material in sockets else 'slashblade/socket/'
            installed[base + material] = 0
        states = [({}, None)]
        for prior, outcomes, _ in recipes_for_mat:
            states.extend(({key: old}, prior) for key, old in outcomes)
        for level, _, req in recipes_for_mat:
            for current, prior in states:
                valid = level == (min(levels) if prior is None else prior + 1)
                assert accepted(req, variant, installed | current) == valid, (slot, material, prior, level)
                assert not accepted(req, 'other/material', current), (slot, material, '错部件')
            wrong = installed | {'slashblade/dlc3_ascend/3_1_1/other': 3}
            assert accepted(req, variant, wrong) == (level == min(levels)), (slot, material, '其他材料串档')
    assert routes[(3, 4)] and routes[(4,)]
    for group, cost in [('edge', -2), ('fuller', -1), ('core', -1)]:
        folder = 'scabbard' if group == 'core' else 'blade'
        defs = read(TETRA / f'improvements/slashblade/{folder}/dlc3_{group}.json')
        assert defs and all(i['integrity'] == cost for i in defs), group
    print(f'PASS {len(chains)} 条改造线，{sum(counts.values())} 张分级原理图。'
          f'升格 III → IV {routes[(3, 4)]} 组，直升 IV {routes[(4,)]} 组。')
    print(f'刀条刃形与血槽初始候选数 {counts["dlc3_edge"] + counts["dlc3_fuller"]} → '
          f'{sum(k.startswith(("slashblade/dlc3_edge/", "slashblade/dlc3_fuller/")) for k in chains)}')


if __name__ == '__main__':
    check()

"""取 DLC 材料物品贴图的平均色，作为 Tetra 材料的着色。

用法：python3 tints.py <jar、jar 所在目录或含 assets/ 的资源目录> [...]
读取 export.py 生成的 material_traits.json，在给出的来源里找物品贴图：
先找 assets/<命名空间>/textures/item/<路径>.png，再沿物品模型（含父模型）找 layer0 或方块贴图。
结果与已有的 dlc_material_tints.json 合并（只更新找到的条目）。需要 Pillow。
原版物品的贴图在 Minecraft 客户端 jar 里，一并传入即可。
"""
import io, json, os, sys, zipfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'dlc_material_tints.json')
TRAITS = os.path.join(HERE, '..', '..', 'mod', 'src', 'generated', 'resources', 'data', 'sdbf_dlc3_tetra', 'dlc3', 'material_traits.json')


class DirSource:
    """含 assets/ 的资源目录（例如 kubejs/），接口与 ZipFile 相同。"""
    def __init__(self, root):
        self.root = root
        self._names = None

    def namelist(self):
        if self._names is None:
            self._names = []
            base = os.path.join(self.root, 'assets')
            for d, _, files in os.walk(base):
                for f in files:
                    self._names.append(os.path.relpath(os.path.join(d, f), self.root).replace(os.sep, '/'))
        return self._names

    def read(self, name):
        with open(os.path.join(self.root, name), 'rb') as f:
            return f.read()


def sources(paths):
    for p in paths:
        if os.path.isdir(os.path.join(p, 'assets')):
            yield DirSource(p)
        elif os.path.isdir(p):
            for f in sorted(os.listdir(p)):
                if f.endswith('.jar'):
                    try:
                        yield zipfile.ZipFile(os.path.join(p, f))
                    except zipfile.BadZipFile:
                        pass
        else:
            yield zipfile.ZipFile(p)


def average(png):
    img = Image.open(io.BytesIO(png)).convert('RGBA')
    px = [(r, g, b) for r, g, b, a in img.get_flattened_data() if a > 128] if hasattr(img, 'get_flattened_data') \
        else [(r, g, b) for r, g, b, a in img.getdata() if a > 128]
    if not px:
        return None
    n = len(px)
    return '%02x%02x%02x' % tuple(sum(c[i] for c in px) // n for i in range(3))


def texture_from_model(z, names, ns, path):
    """沿模型和父模型找贴图（最多 4 层）。"""
    model_ref = f'{ns}:item/{path}'
    for _ in range(4):
        mns, mpath = model_ref.split(':', 1) if ':' in model_ref else ('minecraft', model_ref)
        name = f'assets/{mns}/models/{mpath}.json'
        if name not in names:
            return None
        model = json.loads(z.read(name))
        tex = {k: v for k, v in model.get('textures', {}).items() if not str(v).startswith('#')}
        ref = tex.get('layer0') or tex.get('all') or tex.get('side') or tex.get('top') or tex.get('end') \
            or next(iter(tex.values()), None)
        if ref:
            tns, tpath = ref.split(':', 1) if ':' in ref else ('minecraft', ref)
            png = f'assets/{tns}/textures/{tpath}.png'
            return z.read(png) if png in names else None
        if 'parent' not in model:
            return None
        model_ref = model['parent']
    return None


def main():
    items = sorted({m['item'] for m in json.load(open(TRAITS, encoding='utf-8'))['materials']
                    if m.get('item') and m['origin'] == 'dlc'})
    result = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    pending = set(items)
    for z in sources(sys.argv[1:]):
        if not pending:
            break
        names = set(z.namelist())
        for item in sorted(pending):
            ns, path = item.split(':', 1)
            png = None
            for cand in (f'assets/{ns}/textures/item/{path}.png', f'assets/{ns}/textures/block/{path}.png'):
                if cand in names:
                    png = z.read(cand)
                    break
            if png is None and f'assets/{ns}/models/item/{path}.json' in names:
                png = texture_from_model(z, names, ns, path)
            if png is not None:
                color = average(png)
                if color:
                    result[item] = color
                    pending.discard(item)
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(dict(sorted(result.items())), f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f'找到 {len(items) - len(pending)} / {len(items)}')
    for item in sorted(pending):
        print('未找到贴图：' + item)


if __name__ == '__main__':
    main()

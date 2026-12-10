import os, sys, json
from calc import *
# docs 目录：默认是仓库的 docs/，设置环境变量 DLC3_DOCS 可改写到别处（用来比对生成结果）
DOCS=os.environ.get('DLC3_DOCS') or os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','docs'))
import io
fq=lambda tau,rate: min(rate,20/tau)
def only(d,t): return {g:x for g,x in d.items() if g in t}
def cell(x,g,kind):
    if kind=='pct': return f'{x:.1%}'
    if kind=='attr': return f'{x:.2g}' if x<10 else f'{x:.0f}'
    if kind=='B':
        return f'{CAP[g]:g} B＋窗口' if x>CAP[g]+1e-9 else f'{x:.2f} B'
    if kind=='Bnc': return f'{x:.2f} B'
    if kind=='Bm':
        eff=x*(1-G[g]['mr']/100)
        return f'{x*CAP[g]/eff:.2f} B＋窗口' if eff>CAP[g]+1e-9 else f'{x:.2f} B'
    if kind=='Bp':
        eff=x-G[g]['r']
        return f'{CAP[g]+G[g]["r"]:.2f} B＋窗口' if eff>CAP[g]+1e-9 else f'{x:.2f} B'
def v(d,kind='B'): return ' | '.join(cell(d[g],g,kind) if g in d else '—' for g in '1234')
def scale(d,m): return {g:x*m for g,x in d.items()}
class Doc:
    def __init__(s):
        s.o=io.StringIO()
        # 生成文档的体系脚本（gen_wind 等），用来在第 2 节末插入平衡调整后的数值
        s.module=os.path.splitext(os.path.basename(sys._getframe(1).f_globals.get('__file__') or ''))[0]
    def w(s,t=''): s.o.write(t+'\n')
    def table(s,head,rows,align=None):
        s.w('| '+' | '.join(head)+' |')
        s.w('| '+' | '.join(align or ['---']*len(head))+' |')
        for r in rows: s.w('| '+' | '.join(r)+' |')
    def text(s): return plan_section(s.o.getvalue(), SYSTEM_IDS.get(s.module))
    def save(s,path): t=s.text(); open(path,'w',encoding='utf-8').write(t); return len(t)

# 体系脚本 → 效果文件的体系 id（与 export.py 的 SYSTEM_IDS 相同）
SYSTEM_IDS = {'gen_alch': 'alchemy', 'gen_armor': 'armor', 'gen_bio': 'bio', 'gen_cata': 'cataclysm',
              'gen_charge': 'charge', 'gen_crit': 'crit', 'gen_curse': 'curse', 'gen_fire': 'fire',
              'gen_forge': 'forge', 'gen_frost': 'frost', 'gen_head': 'headhunt', 'gen_hex': 'hex',
              'gen_magnet': 'magnet', 'gen_mech': 'mech', 'gen_metal': 'metal', 'gen_ocean': 'ocean',
              'gen_paper': 'paper', 'gen_phantom': 'phantom', 'gen_phys': 'phys', 'gen_plague': 'plague',
              'gen_frenzy': 'frenzy', 'gen_scroll': 'scroll', 'gen_seal': 'seal', 'gen_shop': 'shop',
              'gen_socket': 'socket', 'gen_stone': 'stone', 'gen_summon': 'summon', 'gen_thunder': 'thunder',
              'gen_trim': 'trim', 'gen_wind': 'wind', 'gen_wood': 'wood', 'gen_rift': 'rift'}

# ---------------------------------------------------------------- 平衡调整方案（2026-12-09）
_HERE=os.path.dirname(os.path.abspath(__file__))
# 导出结果的目录：默认是仓库的 mod/src/generated/resources/，设置环境变量 DLC3_GENERATED 可改读别处
_GEN=os.environ.get('DLC3_GENERATED') or os.path.normpath(os.path.join(_HERE,'..','..','mod','src','generated','resources'))
_EFFECTS_DIR=os.path.join(_GEN,'data','sdbf_dlc3_tetra','dlc3','effects')
_PLAN_PATH=os.path.join(_HERE,'plan_effects.json')
_B_KINDS={'derived_damage','sa_followup','mark_dot'}
# 按百分数写的效果（同 export.py 的 is_percent）
_PCT_KINDS={'conditional_bonus','buff_window','vulnerable','armor_shred','merge_hit','next_hit','defense','guard',
            'periodic_shield','periodic_heal','heal','shield','effect_shorten','heal_penalty','retaliate_heal','hone_progress'}
_PCT_ATTRS=('crit_chance','crit_damage','slashblade_damage','armor_shred','ap_gain_percentage')
_FAM_CN={'A':'A 系','B':'B 系','C':'C 系','AIR':'空中','RUSH':'迅冲'}

_PLAN_BASE=os.path.join(_HERE,'..','balance_sim','out','base_values.json')

def _num(x,small):
    """导出的数值已取整（export.py 的 nice），写到小数点后两位并去掉多余的 0；没能取整的小数取两位有效数字。"""
    if abs(x)<small and x!=0: return f'{x:.2g}'
    return f'{x:.2f}'.rstrip('0').rstrip('.')

def _is_pct(e):
    p=e.get('params',{}); k=e['kind']; attr=(p.get('attribute') or '').split(':')[-1]
    if k in _PCT_KINDS or attr in _PCT_ATTRS: return True
    if k in ('attribute','attribute_window') and p.get('operation','').startswith('multiply'): return True
    return k=='active' and p.get('action') in ('petrify','sands_of_time')

def _fmt(x,e):
    if e['kind'] in _B_KINDS: return _num(x,0.1)+' B'
    if _is_pct(e): return _num(x*100,1)+'%'
    return f'{x:.3g}'

def _cond_text(c):
    from entries import ENTRIES
    names={e[0]:e[1] for e in ENTRIES}
    t=c['type']; sec=c.get('seconds')
    if t=='combo_family':
        f='、'.join(_FAM_CN.get(x,x) for x in c['families'])
        return f'{f}之后 {sec:g} 秒内' if sec else ('当前招式属于 ' if f[0].isascii() else '当前招式属于')+f
    if t=='recent_entry':
        n=names.get(c['entry'],c['entry'])
        return f'{sec:g} 秒内打到'+(' ' if n[0].isascii() else '')+n
    if t=='recent_dodge': return f'{sec:g} 秒内闪避成功'
    return t

_NAMES={}
def _req_text(v):
    """变体条件的显示名：刀式、改造取导出的语言表，刀条词条取对应效果的名称。"""
    if not _NAMES:
        lang=os.path.join(_GEN,'assets','sdbf_dlc3_tetra','lang','zh_cn.json')
        _NAMES['lang']=json.load(open(lang,encoding='utf-8')) if os.path.exists(lang) else {}
        _NAMES['trait']={}
        if os.path.isdir(_EFFECTS_DIR):
            for f in sorted(os.listdir(_EFFECTS_DIR)):
                for e in json.load(open(os.path.join(_EFFECTS_DIR,f),encoding='utf-8'))['effects']:
                    if e['source']['type']=='trait': _NAMES['trait'].setdefault(e['source']['key'],e['name'])
    lang=_NAMES['lang']
    if 'form' in v: return lang.get(f'tetra.improvement.slashblade/dlc3_form/{v["form"]}.name',v['form'])+'刀式'
    if 'requires_traits' in v: return '、'.join(_NAMES['trait'].get(k,k)+'词条' for k in v['requires_traits'])
    return '、'.join(lang.get(f'tetra.improvement.{k}.name',k) for k in v.get('requires_improvements',[]))

def plan_section(text,system):
    """在体系文档第 2 节末插入平衡调整后的数值（取导出结果，先运行 export.py）。没有调整的体系原样返回。"""
    if not system or not os.path.exists(_PLAN_PATH):
        return text
    plan=json.load(open(_PLAN_PATH,encoding='utf-8'))['effects']
    path=os.path.join(_EFFECTS_DIR,system+'.json')
    if not os.path.exists(path):
        return text
    base=json.load(open(_PLAN_BASE,encoding='utf-8')) if os.path.exists(_PLAN_BASE) else {}
    def changed(e):
        # 方案调整过的，或只因取整与上面基准不同的效果
        b=base.get(e['id'])
        return b is not None and any(abs(float(b.get(g,x))-x)>1e-9 for g,x in e['values'].items())
    effs=[e for e in json.load(open(path,encoding='utf-8'))['effects'] if e['id'] in plan or changed(e)]
    if not effs:
        return text
    rows=[]
    def row(name,e,v):
        cells=[]
        for g in '1234':
            if g not in v['values']: cells.append('—'); continue
            c=_fmt(v['values'][g],e)
            if 'values_out' in v and g in v['values_out'] and abs(v['values_out'][g]-v['values'][g])>1e-9:
                c+='／'+_fmt(v['values_out'][g],e)
            cells.append(c)
        fam='；'.join(_cond_text(c) for c in v.get('family') or []) or ('随所并入的效果' if e.get('merge_into') and 'values_out' in v else '—')
        rows.append([name]+cells+[fam])
    for e in effs:
        row(e['name'],e,e)
        for v in e.get('variants') or []:
            row(f'{e["name"]}（{_req_text(v)}）',e,v)
    out=io.StringIO()
    out.write('### 平衡调整后的数值\n\n')
    out.write('按[平衡调整方案](DLC3-平衡调整方案.md)（作者 2026-12-09 审定）调整：上面各表是平衡模型第 5 节的基准数值，'
              '模组按下表结算。「a／b」为连段内／连段外：「连段内的判定」全部成立时取 a，否则取 b。带括号的行是按关键部件分的变体，'
              '装着括号里的部件时取这一行。数值已取整（作者 2026-12-09）：取 100、10、5、1、0.5、0.1、0.05、0.01 的倍数里'
              '改动不超过 5% 的最粗一级，百分数按百分数取整；只因取整与上面基准不同的效果也列在下表。'
              '下表由 tools/balance_sim/plan_export.py 与 export.py 生成。\n\n')
    out.write('| 效果 | 1 档 | 2 档 | 3 档 | 4 档 | 连段内的判定 |\n| --- | ---: | ---: | ---: | ---: | --- |\n')
    for r in rows: out.write('| '+' | '.join(r)+' |\n')
    out.write('\n')
    sec=out.getvalue()
    i=text.find('\n## 3.')
    if i<0:
        j=text.find('\n## 2.')
        i=text.find('\n## ',j+1) if j>=0 else -1
    if i<0: return text.rstrip('\n')+'\n\n'+sec
    return text[:i+1]+sec+text[i+1:]
def effects(d,rows):
    d.table(['效果','配装位','份额','入口与冷却','结算','k','1 档','2 档','3 档','4 档'],
            [list(r[:6])+[r[6]] for r in rows],['---','---','---:','---','---','---:','---:','---:','---:','---:'])
def count_options(mats,cons,hones):
    # mats: list of (group,int dlc_part); cons: list of tier-strings 'I..IV' availability lists; hones: list of first-tier ints
    c={'1':0,'2':0,'3':0,'4':0}
    for g,dlc in mats:
        c[str(g)]+=1
        if g==1: c['4']+=1
        if g==2: c['3']+=1; c['4']+=1
        if g==3: c['4']+=1
    for tiers in cons:
        for t in tiers: c[str(t)]+=1
    for first in hones:
        for t in range(first,5): c[str(t)]+=1
    return c
# attribute conversions (output fraction F = s*unit*k/dbase)
def frac(s,k,tiers='1234'): return {g:s*unit(g)*k/G[g]['dbase'] for g in tiers}
PCRIT=0.15; MCRIT=1.5
def crit_p(s,k=0.85,tiers='1234'): return {g:x*(1+PCRIT*(MCRIT-1))/(MCRIT-1) for g,x in frac(s,k,tiers).items()}
def crit_m(s,k=0.85,tiers='1234'): return {g:x*(1+PCRIT*(MCRIT-1))/PCRIT for g,x in frac(s,k,tiers).items()}
def apierce(s,k=0.85,tiers='1234'): return {g:x*(0.637-G[g]['r'])*REPB[g] for g,x in frac(s,k,tiers).items()}
def ashred(s,k,uptime,tiers='1234'): return {g:min(0.5,x/uptime*(0.637-G[g]['r'])/G[g]['r']) for g,x in frac(s,k,tiers).items()}
def disp_table(d,X):
    d.table(['编号','原定义或原物品','新阶段','落点'],[[str(a),(f'`{b}`' if '（' not in b else b),c,e] for a,b,c,e in X],['---:','---','---','---'])
def mats_table(d,M,last='镶嵌、缠带'):
    d.table(['材料','来源','阶段','类别','刀条','刀柄、刀鞘、刀镡',last],[list(m[:7]) for m in M])
def cons_table(d,C,hone):
    d.table(['改造','配装位','I（1.x）','II（2.x）','III（3.x）','IV（4.x）'],[list(c[:6]) for c in C]+([hone] if hone else []))
def bullets(d,L):
    for t in L: d.w('- '+t)
# 饰品模块（插件、试剂、咒魂）的分档用料：首档用料，II–IV 档加该档催化（同战术卷轴）。
# 催化已在首档用料里时只加数量；超过工作台 3 格时催化顶替最后一格。
CATALYST = {2: ('熔核炽铁', 1), 3: ('奇点合金', 1), 4: ('托林纤维', 1)}
def catalyst_items(first, t):
    items = [list(x) for x in first]
    if t > 1:
        name, n = CATALYST[t]
        for it in items:
            if it[0] == name:
                it[1] += n
                break
        else:
            items = items[:2] + [[name, n]] if len(items) >= 3 else items + [[name, n]]
    return [tuple(x) for x in items]
ROMAN4 = ['I', 'II', 'III', 'IV']

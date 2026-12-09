import os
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
    def __init__(s): s.o=io.StringIO()
    def w(s,t=''): s.o.write(t+'\n')
    def table(s,head,rows,align=None):
        s.w('| '+' | '.join(head)+' |')
        s.w('| '+' | '.join(align or ['---']*len(head))+' |')
        for r in rows: s.w('| '+' | '.join(r)+' |')
    def save(s,path): open(path,'w',encoding='utf-8').write(s.o.getvalue()); return len(s.o.getvalue())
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

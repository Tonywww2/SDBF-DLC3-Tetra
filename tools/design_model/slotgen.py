import glob,re,collections,os
import tempfile,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tpl import DOCS
os.chdir(DOCS)
order=['火焰','冰霜','雷霆','磁场','风之力','贯虹蓄力','瘟疫','癫火','幻影刃与剑气','物理破甲与猛刺','暴击幸运与横扫','机械','活体与血肉重铸','召唤援击','猎首与战斗姿态','渊海与潮汐','金属刀身与刀鞘重芯','通用刀镡镶嵌','石骨易碎刃与矿晶镶嵌','木柄刀鞘与织带','刀鞘书页','轻重护甲与反击','护甲纹饰与升格','模块化锻锤与装甲板','工坊部件与护心行装','咒印与特殊部件','战术卷轴与法术石','炼金戒指与强化血槽','诅咒戒指与咒魂','灾变之心与独立饰品']
mods=['血槽','刃形','鞘芯','鞘符','纹饰与套装','甲片强化','护甲镶嵌','锻核','咒戒']
seal={'火焰':'火焰、龙首','冰霜':'冰霜','风之力':'风锻','瘟疫':'自然、传染','雷霆':'风行','幻影刃与剑气':'骑士、裂隙'}
def clean(n):
    n=re.sub(r'（.*?）','',n); n=n.split('：')[0]; n=re.sub(r' \d 件$','',n); return n.strip()
rows=[]; allm=collections.defaultdict(list)
for s in order:
    t=open(f'DLC3-{s}体系设计.md',encoding='utf-8').read(); L=t.split('\n')
    used=collections.OrderedDict()
    parts=set(); last=set()
    i=0
    while i<len(L):
        if L[i].startswith('| 材料 | 来源 |'):
            i+=2
            while i<len(L) and L[i].startswith('|'):
                c=[x.strip() for x in L[i].strip().strip('|').split('|')]
                if c[4] not in ('—',''): parts.add('刀条')
                h=c[5]
                if h not in ('—',''):
                    segs=re.findall(r'（([^）]*)）',h)
                    marks=''.join(x for x in segs if re.search('[柄鞘镡]',x))
                    if marks:
                        for ch,nm in (('柄','刀柄'),('鞘','刀鞘'),('镡','刀镡')):
                            if ch in marks: parts.add(nm)
                    else: parts.update(['刀柄','刀鞘','刀镡'])
                lc=c[6] if len(c)>6 else '—'
                if lc not in ('—',''):
                    if '缠带' in lc or (c[3] in ('fibre','skin','fabric') and '镶嵌' not in lc): last.add('缠带')
                    else: last.add('镶嵌')
                i+=1
        i+=1
    for l in L:
        if not l.startswith('| '): continue
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)<2: continue
        for m in mods:
            if c[1].startswith(m) or (m in ('甲片强化','护甲镶嵌') and m in c[1] and not c[1].startswith('—')):
                if m=='鞘符' and c[1].startswith('鞘符') is False: continue
                n=clean(c[0])
                if n in ('打磨',) or not n: continue
                used.setdefault(m,[])
                if n not in used[m]: used[m].append(n)
                if n not in allm[m]: allm[m].append(n)
            if c[1].startswith('镶嵌'): last.add('镶嵌')
            if c[1].startswith('缠带'): last.add('缠带')
    hone=('**打磨**' in t) or ('| 打磨' in t)
    seg=[]
    mp=[p for p in ['刀条','刀柄','刀鞘','刀镡'] if p in parts]
    if mp: seg.append('、'.join(mp)+'材料')
    for x in ['缠带','镶嵌']:
        if x in last: seg.append(x)
    for m in mods:
        if m in used:
            seg.append(f"{'纹饰' if m=='纹饰与套装' else m}（{'、'.join(used[m])}）")
    if hone: seg.append('打磨')
    if s in seal: seg.append(f'证印（{seal[s]}）')
    rows.append((s,'；'.join(seg)))
extra=[('荣耀之证头盔','证印（护佑证印八种；体系证印见各体系）'),('裂隙挑战、可换采集工具','不占配装位')]
import json; json.dump({'rows':rows+extra,'allm':allm},open(os.path.join(tempfile.gettempdir(),'dlc3_slots.json'),'w'),ensure_ascii=False)
for r in rows+extra: print(r[0],'|',r[1])
for m,v in allm.items(): print('##',m,'、'.join(v))

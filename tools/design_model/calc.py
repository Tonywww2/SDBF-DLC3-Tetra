from model import *
REPB={'1':29,'2':203,'3':728,'4':1868}   # representative B per group (mean player attack)
CAP={'1':0.6,'2':1.0,'3':1.6,'4':2.4}
def per_proc(s,f,k,typ='elem',m=None,tiers='1234'):
    return {g:coef(s,g,f,k,typ,m) for g in tiers}
def per_hit_attr(s,k=0.85,tiers='1234'):
    # flat per-hit elemental attribute points (every hit, 4 hits/s), at representative B
    return {g:s*unit(g)*k/4*REPB[g] for g in tiers}
def buff(s,k,uptime,tiers='1234'):
    return {g:s*unit(g)*k/(G[g]['dbase']*uptime) for g in tiers}
def defense(s,tiers='1234'):
    return {g:s*dunit(g) for g in tiers}
def fmt(d,pct=False,unitB=True,tiers='1234',cap=True,nd=3):
    out=[]
    for g in '1234':
        if g not in d: out.append('—'); continue
        v=d[g]
        if pct: out.append(f'{v:.1%}')
        else:
            s=f'{v:.{nd}g}'
            if unitB and cap and v>CAP[g]+1e-9: s=f'{CAP[g]:g}（+窗口）'
            out.append(s)
    return ' | '.join(out)

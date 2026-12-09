import importlib, sys, io, contextlib
import tpl
tpl.Doc.save=lambda s,p: 0
H={'gen_frost':[1,1],'gen_thunder':[1,1,1],'gen_magnet':[3],'gen_wind':[1,1,1],'gen_charge':[1,1],'gen_plague':[1,1],'gen_frenzy':[2,2],'gen_phantom':[1,1],'gen_phys':[1,1],'gen_crit':[1,1,1],'gen_mech':[1,1],'gen_bio':[1,1],'gen_summon':[1,1],'gen_head':[1,1],'gen_ocean':[2,2]}
def cnt(mats,cons,hones,rule):
    c={'1':0,'2':0,'3':0,'4':0}
    for g,dlc in mats:
        c[str(g)]+=1
        if rule=='A' or (rule=='dlc' and dlc):
            if g==1: c['4']+=1
            if g==2: c['3']+=1; c['4']+=1
            if g==3: c['4']+=1
        if rule=='B':
            if g in (1,2): c['3']+=1; c['4']+=1
            if g==3: c['4']+=1
    for tiers in cons:
        for t in tiers: c[str(t)]+=1
    for f in hones:
        for t in range(f,5): c[str(t)]+=1
    return c
out={}
with contextlib.redirect_stdout(io.StringIO()):
    for name,h in H.items():
        m=importlib.import_module(name); out[name]=([(x[7],x[8]) for x in m.M],[x[6] for x in m.C],h)
    fm=importlib.import_module('gen_fire')
fmats=[]
for x in fm.mats:
    g=int(x[2][0]); dlc=('DLC' in x[1]); fmats.append((g,int(dlc)))
fcons=[]
for i in fm.imps:
    if i[1]=='打磨': continue
    fcons.append([t+1 for t in range(4) if i[2+t]!='—'])
out['gen_fire']=(fmats,fcons,[1,1,1])
paper=([(1,1)],[[1],[1],[1,2,3,4],[1],[2,3,4],[2],[2,3,4],[2,3,4],[3,4],[3,4],[4],[4]],[])
out['gen_paper']=paper
for rule in ['A']:
    T={'1':0,'2':0,'3':0,'4':0}; rows=[]
    for n,(m,c,h) in out.items():
        r=cnt(m,c,h,rule); rows.append((n,r))
        for k in T: T[k]+=r[k]
    S=sum(T.values())
    print(rule,T,'1x%.0f%%'%(100*T['1']/S),'2:%.2f:%.2f'%(2*T['3']/T['2'],2*T['4']/T['2']))
    if rule!='dlc':
        for n,r in rows: print('  ',n,r)

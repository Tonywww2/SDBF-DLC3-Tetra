import os,tempfile
import importlib, io, contextlib, json
import tpl
tpl.Doc.save=lambda s,p: 0
G=['gen_fire','gen_paper','gen_frost','gen_thunder','gen_magnet','gen_wind','gen_charge','gen_plague','gen_frenzy','gen_phantom','gen_phys','gen_crit','gen_mech','gen_bio','gen_summon','gen_head','gen_ocean',
   'gen_metal','gen_socket','gen_stone','gen_wood','gen_armor','gen_trim','gen_seal','gen_forge','gen_shop','gen_hex','gen_scroll','gen_alch','gen_curse','gen_cata']
out={}
for n in G:
    with contextlib.redirect_stdout(io.StringIO()):
        m=importlib.import_module(n)
    out[n]=getattr(m,'cnt',None)
T={'1':0,'2':0,'3':0,'4':0}
for n,c in out.items():
    print(n,c)
    if c:
        for k in T: T[k]+=c[k]
S=sum(T.values())
print('TOTAL',T,'ratio 2:%.2f:%.2f'%(2*T['3']/T['2'],2*T['4']/T['2']), '1x share %.0f%%'%(100*T['1']/S))
json.dump(out,open(os.path.join(tempfile.gettempdir(),'dlc3_counts.json'),'w'))

import sys,importlib,io,contextlib,os,difflib
import tpl
name=sys.argv[1]; doc=sys.argv[2]
out={}
def save(s,p): out['t']=s.text() if hasattr(s,'text') else s.o.getvalue(); out['p']=p; return len(out['t'])
tpl.Doc.save=save
with contextlib.redirect_stdout(io.StringIO()):
    m=importlib.import_module(name)
D=os.path.join(tpl.DOCS,doc)
cur=open(D,encoding='utf-8').read()
diff=list(difflib.unified_diff(cur.split('\n'),out['t'].split('\n'),lineterm='',n=0))
print(name,'difflines',len(diff), getattr(m,'cnt',None))
for l in diff[:40]: print(l[:200])
if len(sys.argv)>3 and sys.argv[3]=='write': open(D,'w',encoding='utf-8').write(out['t']); print('written')

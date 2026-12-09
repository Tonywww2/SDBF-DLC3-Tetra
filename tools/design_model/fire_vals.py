from calc import *
f=lambda tau,rate: min(rate,20/tau)
R={}
R['炙烤']=per_proc(10,f(60,0.25),0.95)
R['焰势4']=per_hit_attr(4); R['焰势3']=per_hit_attr(3); R['焰势2']=per_hit_attr(2)
R['兑现1']=per_proc(1,0.2,1.15)
R['焰形']=per_proc(10,0.2,1.15); R['灼核']=per_proc(8,0.2,1.15); R['炼狱']=per_proc(4,0.2,1.15)
R['兑现满']=per_proc(10+8+4,0.2,1.15)
R['兑现重芯满']=per_proc(10+8+4+10,0.2,1.15)
R['融骸']={g:v*0.85 for g,v in R['焰形'].items()}
R['炎葬']=buff(10,1.35,8/60)
R['超载']=per_proc(10,0.2,1.25); R['超载级']=per_proc(2,0.2,1.25)
R['烈阳']=per_proc(10,0.2,1.15)
R['重芯']=per_proc(10,0.2,1.15)
R['兑现级']=per_proc(2,0.2,1.15)
R['余烬']=per_proc(7,0.2,1.15)
R['法术石']=per_proc(3,f(100,0.3),1.0)
R['耐热']={g:v*3 for g,v in defense(6.25).items()}
R['法术石防']={g:v*3 for g,v in defense(2).items()}
if __name__=='__main__':
    for k,v in R.items():
        pct=k in('炎葬','耐热','法术石防')
        print(k.ljust(6,'　'), fmt(v,pct=pct,unitB=not k.startswith('焰势'),cap=not k.startswith('焰势')))

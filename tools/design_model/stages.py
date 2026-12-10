# stage data from pack 数值设计 2.2/2.3 and enemy_attributes_patterns (均衡模板)
STAGES=[
# key, A_mean, armor, MR, playerHP_mean, monsterHP, T
('0_1',5,2,0,21,20,0.00),
('1_1',10,2,0,32,45,0.10),('1_2',19,2,10,70,140,0.13),('1_3',32,6,10,150,210,0.16),('1_4',55,10,20,230,300,0.20),
('2_1',103,20,35,420,800,0.30),('2_2',168,40,35,620,1100,0.35),('2_3',339,60,40,850,4000,0.40),
('3_1',467,80,45,1150,4500,0.55),('3_2',706,110,45,1450,8000,0.65),('3_3',1012,145,50,1750,13000,0.75),
('4_1',1504,180,50,1960,19000,0.90),('4_2',2231,220,55,2450,38000,1.10),
]
MBAR=(4*0.69+4*0.494+1.0)/9   # 0.637
HPS=4.0                       # hits per second
SPEEDUP=0.9                   # full build kills ~10% faster
# 平衡调整方案（作者 2026-12-09 审定）：B 系流派成套后只比主包 B 系连打高 T 的一半，怪物生命倍率随之按 (1 + T/2) 反推
B_UPLIFT=0.5
def derive():
    out=[]
    for k,A,ar,mr,php,mh,T in STAGES:
        r=ar/A
        dbase=HPS*(MBAR-r)          # effective baseline output per second, in units of B
        H=max(1.0,(1+T*B_UPLIFT)*SPEEDUP)
        out.append(dict(key=k,A=A,armor=ar,mr=mr,php=php,mh=mh,T=T,r=r,dbase=dbase,H=round(H,2),E=T*dbase,rh=1.75*ar/A))
    return out
GROUPS={'1':['1_1','1_2','1_3','1_4'],'2':['2_1','2_2','2_3'],'3':['3_1','3_2','3_3'],'4':['4_1','4_2']}
def group_avg(rows):
    by={r['key']:r for r in rows}; g={}
    for n,ks in GROUPS.items():
        g[n]={f:sum(by[k][f] for k in ks)/len(ks) for f in ('T','r','dbase','E','mr','rh')}
    return g

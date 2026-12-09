from stages import *
rows=derive(); G=group_avg(rows)
S_DEF={'1':0.05,'2':0.10,'3':0.20,'4':0.30}   # defensive eHP budget per group
INCOMING=0.05                                  # reference incoming damage, fraction of max HP per second
SLOTS=[ # name, offense share, defense share
('刀条材料',0.10,0.00),('刀柄材料',0.04,0.00),('刀鞘材料',0.04,0.02),('刀镡材料',0.03,0.02),
('缠带',0.04,0.02),('镶嵌',0.08,0.04),('血槽',0.10,0.00),('刃形',0.10,0.00),('鞘芯',0.10,0.06),('鞘符',0.05,0.04),('打磨',0.10,0.00),
('证印（1 枚）',0.06,0.20),('纹饰与套装（4 件）',0.04,0.12),('甲片强化（4 件）',0.00,0.25),('护甲镶嵌（4 件）',0.03,0.08),
('锻核位',0.07,0.10),('咒戒位',0.02,0.05)]
assert abs(sum(s[1] for s in SLOTS)-1)<1e-9 and abs(sum(s[2] for s in SLOTS)-1)<1e-9
AVAIL={'1':81,'2':90,'3':96,'4':100}           # offense 份 that can actually be filled in each group
def unit(g): return G[g]['E']/AVAIL[g]       # B per second per 份 (offense)
def dunit(g): return 0.01*S_DEF[g]            # eHP fraction per 份 (defense)
def coef(share,g,f,k=1.0,typ='elem',m=None,uptime=1.0):
    e=share*unit(g)*k
    if typ=='elem': return e/f
    if typ=='true': return e/f*0.85
    if typ=='phys': return e/f+G[g]['r']
    if typ=='magic': return e/f/(1-G[g]['mr']/100)
    if typ=='merge': return e/(f*m)
    if typ=='buff': return e/(G[g]['dbase']*uptime)

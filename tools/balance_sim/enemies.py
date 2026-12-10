"""敌人场景：按验收口径（均衡怪、重甲怪、首领破防窗）并补充高魔抗怪与 3／5 只怪群。"""

# hp_seconds：主包基线配装打这只（未加 DLC 生命倍率的）怪约需几秒，用来定怪物生命；None 为打不死的首领。
# cleave：怪群里每次斩击同时砍到其余每只怪的概率（取 1，每次斩击都命中全部敌人）；SA 视为范围招式，全部命中。
# incoming：受到的伤害类型占比（防御模型用）。
STD_IN = {'melee': 0.7, 'projectile': 0.2, 'magic': 0.1}
ENEMIES = {
    'bal': ('均衡怪', dict(count=1, r_mult=1.0, mr_add=0, boss=False, hp_seconds=5.0, incoming=STD_IN)),
    'heavy': ('重甲怪', dict(count=1, r_mult=1.75, mr_add=0, boss=False, hp_seconds=5.0, incoming=STD_IN)),
    'mres': ('高魔抗怪', dict(count=1, r_mult=1.0, mr_add=25, boss=False, hp_seconds=5.0, incoming=STD_IN)),
    'boss': ('首领', dict(count=1, r_mult=1.0, mr_add=0, boss=True, hp_seconds=None, parry_every=30.0,
                         incoming={'melee': 0.5, 'magic': 0.3, 'fire': 0.2})),
    'pack3': ('3 只怪群', dict(count=3, r_mult=1.0, mr_add=0, boss=False, hp_seconds=5.0, cleave=1.0, incoming=STD_IN)),
    'pack5': ('5 只怪群', dict(count=5, r_mult=1.0, mr_add=0, boss=False, hp_seconds=5.0, cleave=1.0, incoming=STD_IN)),
}
MR_CAP = 75

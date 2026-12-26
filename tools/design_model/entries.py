# entry id, name, state ids / event, reference rate per second, base k, note
ENTRIES=[
('E01','任意有效普攻','A／B／C 及空中连段的每一击',4.0,0.85,'只用于小额常驻效果'),
('E02','A 系起手','combo_a1、combo_a2',0.6,0.90,'每轮 A 系必经'),
('E03','A 系收尾','combo_a4',0.5,1.00,'完整打完 A 系'),
('E04','A 系 EX 收尾','combo_a4_ex、combo_a5ex',0.25,1.10,'需要 EX 时机'),
('E05','C 系','combo_c',0.25,1.05,''),
('E06','B 系中段','combo_b3、combo_b4',0.25,0.95,''),
('E07','B 系收尾','combo_b7',0.2,1.05,'B 系约 4 秒一轮'),
('E08','上斩','upperslash、upperslash_jump',0.2,1.05,'起空中连段'),
('E09','空中连段收尾','aerial_rave_a3、aerial_rave_b4',0.15,1.15,'需要先上斩或跳跃'),
('E10','空坠斩落地','aerial_cleave_landing',0.1,1.15,''),
('E11','迅冲斩','rapid_slash、rapid_slash_quick',0.25,1.00,'也是主包招架的提交动作之一'),
('E12','升龙斩','rising_star',0.15,1.10,''),
('E13','SA','PerformSlashArtEvent（通过行动力校验后）',0.2,1.05,'消耗行动力'),
('E14','超 SA','SuperSlashArtsReleaseEvent',0.05,1.20,''),
('E15','一轮幻影剑','SummonedSwordOnHitEntityEvent，按一轮计',0.2,1.05,'刀上需要力量附魔，每把耗 2 耀魂'),
('E16','闪避成功','SprintDodgeSuccessEvent（SenDims 1.1.6 起）',0.1,1.10,''),
('E17','受到敌对伤害','玩家实际扣血后',0.3,1.00,''),
('E18','招架破防','LeaderParriedEvent',0.03,1.30,'只给首领向词条'),
('E19','击杀','有效击杀敌对生物',0.2,1.00,''),
('E20','常驻与环境条件','装备即生效，或水中、低血、夜晚等',None,0.85,'按生效时间折算'),
]
RANK=[('S',1.05),('SS',1.10),('SSS',1.20)]
# 招式 → 连段族（平衡调整方案的「连段内」判定）。收招的 _end、_end2 等子状态归到所属招式；
# SA 等不在表里的招式不改变当前连段族。迅冲族在迅冲斩、升龙斩之后若干秒内算「迅冲中」，由条件的 seconds 给出。
FAMILIES = {
 'A': ['combo_a1', 'combo_a2', 'combo_a3', 'combo_a4', 'combo_a4_ex', 'combo_a5ex'],
 'B': ['combo_b', 'combo_b1', 'combo_b2', 'combo_b3', 'combo_b4', 'combo_b5', 'combo_b6', 'combo_b7'],
 'C': ['combo_c'],
 'AIR': ['upperslash', 'upperslash_jump', 'aerial_rave_a1', 'aerial_rave_a2', 'aerial_rave_a3', 'aerial_rave_b3',
         'aerial_rave_b4', 'aerial_cleave', 'aerial_cleave_loop', 'aerial_cleave_landing'],
 'RUSH': ['rapid_slash', 'rapid_slash_quick', 'rising_star'],
}

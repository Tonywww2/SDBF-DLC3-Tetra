import os
from tpl import DOCS
from calc import *
from fire_vals import R
import io
def v(key,nd=3,pct=False,attr=False):
    d=R[key] if isinstance(key,str) else key
    cells=[]
    for g in '1234':
        if g not in d: cells.append('—'); continue
        x=d[g]
        if pct: cells.append(f'{x:.1%}')
        elif attr: cells.append(f'{x:.2g}' if x<10 else f'{x:.0f}')
        else:
            if x>CAP[g]+1e-9: cells.append(f'{CAP[g]:g} B＋窗口')
            else: cells.append(f'{x:.2f} B')
    return ' | '.join(cells)
def only(d,tiers):
    return {g:x for g,x in d.items() if g in tiers}
R['熔核重芯']=per_proc(10,0.5,0.95)
R['熔岩吸收']=buff(2,1.05,0.7)
o=io.StringIO(); w=lambda s='': o.write(s+'\n')
w('# DLC3 火焰体系设计')
w()
w('2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。B 系连段点燃并积累熔火，B 系收尾一次兑现；SA 命中着火目标时超载引爆。主包已有的火系 Tetra 材料直接带 DLC 火焰词条，DLC 只补少量单品材料和施工改造。')
w()
w('**与修订前的主要变化**')
w()
w('- 主入口从 B3 点燃、A3 兑现改为 B 系中段（`combo_b3`、`combo_b4`）点燃、B 系收尾（`combo_b7`）兑现。超载保留「任意 SA 命中已着火目标」。')
w('- 全部伤害改为按配装位份额计算，同名效果按份额相加；数值分 1–4 档，对应 1.x–4.x。')
w('- 自伤直接扣生命，不走伤害结算，不受难度倍率、护甲和保护影响。')
w('- 原「火苗」「焰势」「炙烤」三级小词条合并：刀条给**炙烤**，刀柄、刀鞘、刀镡和缠带给**焰势**（主包属性 `attributeslib:fire_damage`）。')
w('- 主包的炽铁锭、炎阳锭、熔渣锭、腾炎锭、龙锭、虹移之熵等火系材料按材料词条表直接带火焰词条。')
w()
w('## 1. 循环')
w()
w('1. **点燃与积热。** 刀条材料带炙烤时，B 系中段的首个有效直击点燃目标 4 秒，追加一次火伤，并给玩家叠 1 层**熔火**（最多 4 层，10 秒，再次叠层刷新）。')
w('2. **兑现。** 刃形装焰形刃（或融骸刃）时，B 系收尾的首个有效直击消耗全部熔火，按层数造成火伤：每层 25%，满 4 层为全额。镶嵌的灼核、炼狱套装 4 件的加成并入这次兑现。')
w('3. **超载。** 鞘芯装超载时，任意 SA 或超 SA 首个命中的、命中前已着火的敌人成为爆心，对爆心造成火伤，并按范围规则波及 3 格内最多 3 个敌人。')
w('4. **魂焰（2.x 末起）。** 满 4 层熔火时蹲下释放 SA，消耗全部熔火开启 8 秒魂焰：全伤害提高，期间持续扣生命。冷却 60 秒。')
w()
w('所有火焰派生伤害的结算方式为**元素**：DLC 火焰伤害类型，无视护甲，与主包 Apothic 火焰伤害同一规则（火焰免疫不挡伤害，但挡点燃）。派生伤害不发攻击事件，不触发主包火焰伤害属性和命中类 SE，也不能叠熔火。')
w()
w('## 2. 效果与数值')
w()
w('数值按平衡模型第 5 节计算。「× B」为单次伤害相对本体刀具攻击面板的倍数；超出单次上限的部分转为「余焰窗口」（见第 5 节）。焰势为每次普攻附带的火焰伤害点数（主包属性），按各阶段组的平均玩家攻击换算。')
w()
w('| 效果 | 配装位 | 份额 | 入口与冷却 | 结算 | k | 1 档 | 2 档 | 3 档 | 4 档 |')
w('| --- | --- | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: |')
rows=[
('炙烤','刀条材料','10','E06 B 系中段，3 秒','元素','0.95',v('炙烤')),
('焰势（每件）','刀柄、刀鞘材料；缠带','各 4','E01 每击','`fire_damage` 点数','0.85',v('焰势4',attr=True)),
('焰势（每件）','刀镡材料','3','E01 每击','`fire_damage` 点数','0.85',v('焰势3',attr=True)),
('焰形刃：熔火兑现','刃形','10','E07 B 系收尾，4 秒','元素','1.15',v('焰形')),
('融骸刃：熔火兑现','刃形（二选一）','10','同上','元素，主目标 85%，4 格内另两个目标各 30%','1.15',v(only(R['融骸'],'234'))),
('灼核','镶嵌','8','并入熔火兑现','元素','1.15',v('灼核')),
('炼狱 4 件','纹饰与套装','4','并入熔火兑现','元素','1.15',v(only(R['炼狱'],'34'))),
('熔火兑现合计','—','18／22','1.x–2.x 为焰形＋灼核，3.x 起加炼狱','—','—',v({'1':per_proc(18,0.2,1.15)['1'],'2':per_proc(18,0.2,1.15)['2'],'3':R['兑现满']['3'],'4':R['兑现满']['4']})),
('超载','鞘芯','10','E13 SA 命中已着火目标，1 秒','元素，范围','1.25',v('超载')),
('烈阳引爆（无自伤）','鞘芯（三选一）','10','同上','元素，范围','1.15',v(only(R['烈阳'],'234'))),
('熔核重芯','鞘芯（三选一）','10','B 系中段每击，1 秒','元素','0.95',v(only(R['熔核重芯'],'234'))),
('魂焰','刃形或鞘芯','10','E13 蹲下 SA，满 4 层，60 秒','增益窗口 8 秒，全伤害','1.35',v(only(R['炎葬'],'234'),pct=True)),
('余烬','锻核：熔火之心','7','熔火兑现后 3 秒内分 3 跳','元素','1.15',v(only(R['余烬'],'234'))),
('火焰法术石','护甲镶嵌','3','E17 受击，5 秒','元素，对攻击者','1.00',v(only(R['法术石'],'234'))),
]
for r in rows: w('| '+' | '.join(r[:6])+' | '+r[6]+' |')
w()
w('**打磨**（每把刀一条 DLC 打磨线，三条火系线选一；I 级 1.x、II 级 2.x、III 级 3.x、IV–V 级 4.x 开放，每级 2 份，按打磨线最高一级所在阶段定档）：')
w()
w('| 打磨线 | 每级效果 | 1 档 | 2 档 | 3 档 | 4 档 |')
w('| --- | --- | ---: | ---: | ---: | ---: |')
w(f"| 火焰增幅 I–V | 焰势 +（每级，火焰伤害点数） | {v('焰势2',attr=True)} |")
w(f"| 超载 I–V | 超载伤害 +（每级） | {v('超载级')} |")
w(f"| 熔岩吸收 I–V | 持有熔火时全伤害 +（每级）；熔火持续 +2 秒（每级） | {v('熔岩吸收',pct=True)} |")
w()
w('**防御**（防御份额，换算见平衡模型第 6 节；只对火焰伤害生效的减免按 3 倍折算）：')
w()
w('| 效果 | 配装位 | 份额 | 效果 | 1 档 | 2 档 | 3 档 | 4 档 |')
w('| --- | --- | ---: | --- | ---: | ---: | ---: | ---: |')
w(f"| 耐热内衬 | 甲片强化（每件） | 防御 6 | 受到的火焰伤害 − | {v('耐热',pct=True)} |")
w(f"| 火焰法术石 | 护甲镶嵌（一枚生效） | 防御 2 | 受到的火焰伤害 − | {v('法术石防',pct=True)} |")
w()
w('1 档焰势只有零点几点，1.x 的火焰收益主要来自炙烤和熔火兑现。')
w()
w('**癫火材料。** 耐热金属、悲哀线圈、Xenorium 298、奇异物质尘、混沌核心做刀柄、刀鞘或刀镡时的词条（原焚心）2026-12-02 转到[癫火体系](DLC3-癫火体系设计.md)，这几种材料在本体系只保留刀条、镶嵌上的火焰词条。')
w()
w('## 3. 材料词条表')
w()
w('部件的火焰词条按材料查表。主包材料不改属性和配方，只在装了 DLC 后多出词条，档位按主包材料阶段。DLC 材料是单个物品，新定义为 Tetra 材料。')
w()
w('| 材料 | 来源 | 阶段 | 类别 | 刀条 | 刀柄、刀鞘、刀镡 | 镶嵌、缠带 |')
w('| --- | --- | --- | --- | --- | --- | --- |')
mats=[
('焦木板（DLC 注册）','橡木板 ×4 ＋ 木炭 → 4','1.1','wood','—','焰势 1 档（柄、鞘）','—'),
('炽铁锭','主包 `fiery_ingot`','1.2.4','metal','炙烤 1 档','焰势 1 档','—'),
('炽热的血液 `twilightforest:fiery_blood`','DLC 镶嵌材料','1.2.4','dlc3_socket','—','—','灼核 1 档'),
('炎阳锭','主包 `phoenix`','1.2.7','metal','炙烤 1 档','焰势 1 档','—'),
('烈焰棒','主包 `rod/blaze_rod`','1.3','rod','—','焰势 1 档（柄）','—'),
('垂泪藤','主包 `fibre/weeping_vine`','1.3','fibre','—','焰势 1 档（鞘）','焰势 1 档（缠带）'),
('金星石、炎狱尖塔块','主包','2.1.0','stone','炙烤 2 档','—','灼核 2 档'),
('将熄余烬 `cataclysm:dying_ember`','DLC 镶嵌材料','2.1','dlc3_socket','—','—','灼核 2 档'),
('熔核炽铁','主包异格 `alter_fiery`','2.1.2','metal','炙烤 2 档','焰势 2 档','—'),
('易燃锭','主包 `flammable_ingot`','2.2.1','metal','炙烤 2 档','焰势 2 档','—'),
('炎狱玄武岩','主包异格 `alter_basalz`','2.2.1','stone','炙烤 2 档','—','灼核 2 档'),
('飞龙之骨 `block_factorys_bosses:dragon_bone`','DLC 刀条材料','2.2','bone','炙烤 2 档','焰势 2 档（柄、镡）','—'),
('摇蜿木板 `undergarden:wigglewood_planks`','DLC 刀柄材料','2.2','wood','—','焰势 2 档（柄、鞘）','—'),
('熔渣锭','主包 `scoria`','2.2.2','metal','炙烤 2 档','焰势 2 档','—'),
('腾炎锭','主包 `ignitium_ingot`','2.2.3','metal','炙烤 2 档','焰势 2 档','—'),
('Xenorium 298','主包 `xenorium_298`（柄、鞘、镡见癫火）','2.2.3','metal','炙烤 2 档','—','—'),
('奇异物质尘','主包 `bizarre_matter_dust`（易碎刀条、鞘、镡见癫火）','3.1.2','scale','—','—','灼核 3 档'),
('暴怒精华 `the_bumblezone:essence_raging`','DLC 缠带材料','3.2','fibre','—','焰势 3 档（鞘、镡）','焰势 3 档（缠带）'),
('光辉精华 `the_bumblezone:essence_radiance`','DLC 镶嵌材料','3.2','dlc3_socket','—','—','灼核 3 档'),
('龙锭、涅槃凤凰锭','主包 `draconium_ingot`、异格 `alter_phoenix`','3.3.2','metal','炙烤 3 档','焰势 3 档','—'),
('龙核心 `draconicevolution:draconium_core`','DLC 刀条材料','3.3','metal','炙烤 3 档','焰势 3 档','—'),
('蓝紫色刚玉簇 `quark:violet_corundum_cluster`','DLC 刀条材料（主世界 3.3 解锁后可采）','3.3','gem','炙烤 3 档','焰势 3 档（镡）','—'),
('硫沙 `sgjourney:sulfur_sand`','DLC 镶嵌材料','3.3','dlc3_socket','—','—','灼核 3 档'),
('混沌真理','主包 `chaotic_truth`','3.3.3','fabric','炙烤 3 档（易碎）','焰势 3 档（鞘、镡）','焰势 3 档（缠带）'),
('硅岩锭、武器级硅岩','主包','3.3.3／3.3.5','metal','炙烤 3 档','焰势 3 档','—'),
('混沌核心','主包 `chaotic_core`（刀镡见癫火）','3.3.9','gem','炙烤 3 档','—','灼核 3 档'),
('凝乙炔 `titan_moon:condensed_acetylene`','DLC 缠带与镶嵌材料','4.1','fibre、dlc3_socket','—','焰势 4 档（鞘、镡）','焰势 4 档（缠带）；灼核 4 档'),
('虹移之熵','主包 `rainbowshift_entropy`（刀鞘、刀镡见冰霜）','4.1.3','fabric','炙烤 4 档（易碎）','—','焰势 4 档（缠带）'),
('星之源 `deeprealm_4th:star_source`','DLC 镶嵌材料','4.2','dlc3_socket','—','—','灼核 4 档'),
('缠根浮雕石 `elder_bosses:root_relief_stone`','DLC 刀条材料','4.2','stone','炙烤 4 档（易碎）','—','—'),
]
for m in mats: w('| '+' | '.join(m)+' |')
w()
w('DLC 材料的硬度、密度按主包材料规则取该子档的攻击参考（数值设计文档第 5 节），火焰伤害等常规属性按主包同档取值。表中的材料都可升格：DLC 材料按目标阶段重算硬度、密度，主包与 Tetra 自带材料只提高词条档（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。')
w()
w('## 4. 施工改造')
w()
w('改造用多格原理图直接消耗原料。同一改造按施工所用材料分 I–IV 档，档位即强度档；重新施工可以换到更高档。')
w()
w('| 改造 | 配装位 | I（1.x） | II（2.x） | III（3.x） | IV（4.x） |')
w('| --- | --- | --- | --- | --- | --- |')
imps=[
('焰形刃','刃形','炽铁锭 ×2 ＋ 炽热的血液','熔渣锭 ×2 ＋ 将熄余烬','龙锭 ×2 ＋ 暴怒精华','虹移之熵 ＋ 凝乙炔 ×2'),
('融骸刃','刃形','—','腾炎锭 ×2 ＋ 骸龙之骨','武器级硅岩 ＋ 硫沙','虹移之熵 ＋ 黑钢锭'),
('魂焰（刀刃版）','刃形','—','腾炎锭 ×2 ＋ 腾炎块','混沌真理 ＋ 腾炎块','虹移之熵 ＋ 神门残片'),
('魂焰（刀鞘版，原腾炎重芯）','鞘芯','—','腾炎块 ＋ 熔渣锭 ×2','混沌真理 ＋ 腾炎块','虹移之熵 ＋ 腾炎块'),
('超载','鞘芯','炎阳锭 ×2','熔核炽铁 ×2 ＋ 将熄余烬','龙锭 ＋ 暴怒精华','虹移之熵 ＋ 凝乙炔'),
('烈阳引爆（原炎阳重芯）','鞘芯','—','炎阳锭 ×4 ＋ 熔渣锭','涅槃凤凰锭 ×2','虹移之熵 ×2'),
('熔核重芯','鞘芯','—','熔核炽铁 ×4','龙锭 ×2 ＋ 熔核炽铁 ×2','虹移之熵 ＋ 熔核炽铁 ×2'),
('打磨（三条线共用用料）','打磨','I：炽铁锭','II：熔渣锭','III：龙锭','IV：虹移之熵；V：神门残片'),
('炼狱纹样','纹饰与套装','—','—','腾炎锻造模板 `cataclysm:ignitium_upgrade_smithing_template` ＋ 腾炎锭','同 III ＋ 虹移之熵着色'),
('火焰法术石','护甲镶嵌','—','熔渣锭 ＋ 狱石锭','硫沙 ＋ 烈焰粉','凝乙炔 ＋ 烈焰粉'),
('耐热内衬','甲片强化','线 ＋ 白色羊毛，或皮革 ＋ 白色羊毛','岩浆膏 ＋ 熔核炽铁','岩浆膏 ＋ 暴怒精华','凝乙炔 ＋ 托林纤维'),
]
for i in imps: w('| '+' | '.join(i)+' |')
w()
w('**熔火之心**（锻核位的模块化饰品，需要 Tetra JS，见[新增物品规则](DLC3-新增物品规则.md)第 4 节）：外壳熔核炽铁、导管火焰弹 ＋ 黏液球、火芯按档取熔渣锭（II）、龙锭（III）、虹移之熵（IV）。效果为余烬，另使熔火持续 +5 秒。')
w()
w('**炼狱套装**（3.x 起）：2 件时点燃 +2 秒；4 件时熔火兑现 +4 份。套装件数按纹样计。')
w()
w('## 5. 规则与上限')
w()
w('- **熔火。** 只有带炙烤的刀条在 B 系中段叠层，每个动作最多 1 层。换刀、死亡、跨维度清空。')
w('- **兑现。** 每次 B 系收尾只兑现一次，层数不足 4 时按比例。同一动作多段命中共用这次兑现。')
w('- **超载。** 每次 SA 最多引爆一次，SA 的多段、幻影刃和投射物共用。成功引爆后扣除最大生命的 5%：生命高于 30% 时最多扣到 30%，已低于 30% 不扣。')
w('- **魂焰。** 每 2 秒扣除最大生命的 2%，生命降到 35% 时结束；结束时不再结算剩余扣除。与超载的自伤分别计算。')
w('- **余焰窗口。** 单次火伤超过上限（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）时，超出部分转为 3 秒全伤害加成：3.x 满配约 +1%，4.x 满配约 +4%。成套配装在 4.x 会触到上限，这是有意让熔火兑现不至于一刀过大。')
w('- **首领。** 首领保留本体护盾、锁血和免控。超载的范围部分对首领无额外效果。')
w('- **与冰霜。** 超载不消耗冻态，两个体系同时装备时各自结算（见[冰霜体系](DLC3-冰霜体系设计.md)）。')
w()
w('## 6. 原材料定义的去向')
w()
w('原包 38 项火系材料定义按下表落地。「归并」表示落到主包已有材料或同效果条目，不再单独定义。阶段按实际取得来源，与[阶段分布明细](DLC3-阶段分布明细.md)的初分不同时以本表为准。')
w()
w('| 编号 | 原定义 | 新阶段 | 落点 |')
w('| ---: | --- | --- | --- |')
defs=[
(20,'bone/dragon_bone','2.2','DLC 刀条材料：飞龙之骨（原物品，主包已有）'),
(41,'fabric/cotton','1.1','耐热内衬 I（线 ＋ 白色羊毛）'),
(42,'fabric/fabric','1.1','归并耐热内衬 I（皮革 ＋ 白色羊毛）'),
(57,'fibre/weeping_ivy','3.2','DLC 缠带材料：暴怒精华'),
(58,'fibre/weeping_vine','1.3','归并主包垂泪藤材料（纤维），焰势 1 档'),
(63,'fibre/filalux','4.1','DLC 缠带材料：凝乙炔'),
(81,'gem/violet_corundum_cluster','3.3','DLC 刀条材料：蓝紫色刚玉簇'),
(91,'gem/flawless_violet_corundum_cluster','4.x','归并蓝紫色刚玉簇的四阶升格'),
(129,'heavy_core/hellstone_block','2.1.2','熔核重芯 II'),
(130,'heavy_core/ignitium_block','2.2.3','魂焰（刀鞘版）II'),
(132,'heavy_core/moltengold_block','2.2.2','烈阳引爆 II'),
(188,'metal/blazeite_ingot','1.2.7','归并主包炎阳锭'),
(204,'metal/forged_steel_ingot','1.2.4','归并主包炽铁锭'),
(237,'metal/hellstone_ingot','3.3','DLC 刀条材料：龙核心'),
(238,'metal/ignitium_ingot','2.2.3','归并主包腾炎锭；魂焰（刀刃版）II'),
(239,'metal/moltengold','1.2.7','归并主包炎阳锭'),
(261,'metal/creat_rainbow_compound','4.1.3','归并主包虹移之熵'),
(292,'misc/fire_secretor_adhesive','2.2.2','打磨 II 用料（熔渣锭）'),
(336,'reagent/magma_cream','3.2','耐热内衬 III'),
(364,'reinforced_fuller/astral_dust','4.x','归并焰形刃 IV（火系不占血槽）'),
(379,'rod/blaze_rod','1.3','归并主包烈焰棒'),
(380,'rod/moltengold_rod','1.2.7','归并主包炎阳锭（刀柄）'),
(395,'rong_yao_zhi_zheng/azazel_trophy','1.3','头盔火焰证印，见荣耀之证头盔'),
(460,'skin/lava_eaters_skin','3.2','归并暴怒精华'),
(482,'smithing_template_materials/ignitium_ingot','3.x','炼狱纹样着色'),
(526,'socket/piglin_golden_fire','1.2.4','DLC 镶嵌材料：炽热的血液'),
(545,'socket/wrath_gem_ex','2.1','DLC 镶嵌材料：将熄余烬'),
(559,'socket/magma_cream','3.3','DLC 镶嵌材料：硫沙'),
(574,'socket/will_o_wisp','3.2','DLC 镶嵌材料：光辉精华'),
(588,'socket/citrine_chunk','4.2','DLC 镶嵌材料：星之源'),
(601,'socket/rainbow_core','4.1','DLC 镶嵌材料：凝乙炔（与风、雷共用）'),
(602,'socket/shiny_crystal','4.1','归并凝乙炔'),
(646,'stone/altered_entropite','4.2','DLC 刀条材料：缠根浮雕石'),
(649,'stone/firelight_stone','2.2.1','归并主包炎狱玄武岩'),
(651,'stone/primal_magma','4.2','归并缠根浮雕石'),
(737,'upgrade_templates/ignitium_upgrade_smithing_template','3.x','炼狱纹样（原模板物品，主包已有）'),
(755,'wood/scorched_planks','1.1','DLC 刀柄材料：焦木板（注册物品）'),
(766,'wood/undergarden_wigglewood','2.2','DLC 刀柄材料：摇蜿木板'),
]
for d in defs: w(f'| {d[0]} | `{d[1]}` | {d[2]} | {d[3]} |')
w()
w('火焰体系的配装选项（材料词条表的材料、材料的升格、施工改造的各档、打磨线）：1.x 12 项、2.x 22 项、3.x 33 项、4.x 43 项。4.x 的主包火系材料只有虹移之熵，主要靠升格和改造 IV 档延续。原熔岩吸收、火焰增幅、超载三条五级打磨保留为三条打磨线；灼狱之斥、炽热之握不再单独设计（前者并入融骸刃，后者是普通饰品手套的一种用法，不占预算）。')
w()
w('## 7. 验收')
w()
w('- 2.x、3.x、4.x 各配一套火焰成套配装（炙烤刀条、焰势柄鞘镡、灼核镶嵌、焰形刃、超载、对应打磨、熔火之心），对照主包同档配装，输出提升应在 35%、65%、100% ±5 个百分点内。')
w('- 分别测均衡怪、重甲怪和首领：火伤无视护甲，重甲怪上的提升应高于均衡怪。')
w('- 测超载与魂焰的自伤线（30%、35%）在高难度下不会因难度倍率放大。')
w('- 测火焰免疫敌人：派生火伤照常，点燃无效，熔火仍可通过命中叠层。')
open(os.path.join(DOCS,'DLC3-火焰体系设计.md'),'w',encoding='utf-8').write(o.getvalue()); print(len(o.getvalue()))

# ---------------------------------------------------------------- 导出（P3-01，export.py 读取）
# 效果：id、名称、来源、配装位、份额、入口、冷却、结算原语与参数、1–4 档数值（同文档第 2 节）。
# 改造：key、名称、配装位、各档用料（物品 ID 与数量），与第 4 节的施工表一一对应。
MOLTEN = {'id': 'molten', 'max': 4, 'duration': 10, 'clear': ['death', 'dimension', 'blade'],
          'display': 'sdbf_dlc3_tetra:molten'}
CASHOUT = 'fire_flame_edge,fire_bone_melt'
EFFECTS = [
 dict(id='fire_scorch', name='炙烤', source=('trait', 'scorch'), slots=['blade_material'], share=10, entry='E06',
      cooldown=3, kind='derived_damage',
      params={'damage_type': 'fire', 'ignite_seconds': 4, 'gain_resource': dict(MOLTEN, amount=1)}, values=R['炙烤']),
 dict(id='fire_blaze', name='焰势', source=('trait', 'blaze'), slots=['handle_material', 'scabbard_material', 'tsuba_material', 'wrap'],
      share=4, kind='attribute', params={'attribute': 'attributeslib:fire_damage', 'operation': 'addition'}, values=R['焰势4']),
 dict(id='fire_flame_edge', name='焰形刃：熔火兑现', source=('improvement', 'slashblade/dlc3_edge/flame_edge'), share=10,
      entry='E07', cooldown=4, kind='derived_damage',
      params={'damage_type': 'fire', 'consume_resource': 'molten', 'resource_max': 4}, values=R['焰形']),
 dict(id='fire_bone_melt', name='融骸刃：熔火兑现', source=('improvement', 'slashblade/dlc3_edge/bone_melt'), share=10,
      entry='E07', cooldown=4, kind='derived_damage',
      params={'damage_type': 'fire', 'consume_resource': 'molten', 'resource_max': 4, 'aoe_radius': 4, 'aoe_max': 2,
              'aoe_ratio': 0.3}, values=only(R['融骸'], '234')),
 dict(id='fire_blaze_core', name='灼核', source=('trait', 'blaze_core'), slots=['socket'], share=8, kind='derived_damage',
      merge_into=CASHOUT, values=R['灼核']),
 dict(id='fire_inferno_4', name='炼狱纹样 4 件', source=('set', 'inferno', 4), share=4, kind='derived_damage',
      merge_into=CASHOUT, values=only(R['炼狱'], '34')),
 dict(id='fire_inferno_2', name='炼狱纹样 2 件', source=('set', 'inferno', 2), share=0, kind='modifier',
      params={'target': 'fire_scorch', 'param': 'ignite_seconds', 'add': 2}, values={'3': 1, '4': 1}),
 dict(id='fire_overload', name='超载', source=('improvement', 'slashblade/dlc3_core/overload'), share=10, entry='E13',
      cooldown=1, kind='derived_damage', conditions=[{'type': 'target_burning'}],
      params={'damage_type': 'fire', 'arm_seconds': 2, 'also_entries': ['E14'], 'aoe_radius': 3, 'aoe_max': 3,
              'self_damage': {'percent': 0.05, 'floor': 0.3}}, values=R['超载']),
 dict(id='fire_hone_overload', name='超载打磨', source=('improvement', 'slashblade/dlc3_hone/overload'), share=2,
      kind='derived_damage', merge_into='fire_overload', params={'per_level': True}, values=R['超载级']),
 dict(id='fire_sun_burst', name='烈阳引爆', source=('improvement', 'slashblade/dlc3_core/sun_burst'), share=10, entry='E13',
      cooldown=1, kind='derived_damage', conditions=[{'type': 'target_burning'}],
      params={'damage_type': 'fire', 'arm_seconds': 2, 'also_entries': ['E14'], 'aoe_radius': 3, 'aoe_max': 3},
      values=only(R['烈阳'], '234')),
 dict(id='fire_molten_core', name='熔核重芯', source=('improvement', 'slashblade/dlc3_core/molten_core'), share=10,
      entry='E06', cooldown=1, first_hit_only=False, kind='derived_damage', params={'damage_type': 'fire'},
      values=only(R['熔核重芯'], '234')),
 dict(id='fire_soul_flame', name='魂焰', source=('improvement', ['slashblade/dlc3_edge/soul_flame', 'slashblade/dlc3_core/soul_flame']),
      share=10, entry='E13', cooldown=60, kind='buff_window',
      conditions=[{'type': 'crouching'}, {'type': 'player_resource', 'id': 'molten', 'min': 4}],
      params={'duration': 8, 'consume_resource': 'molten', 'display': 'sdbf_dlc3_tetra:soul_flame',
              'drain': {'percent': 0.02, 'interval': 2, 'floor': 0.35}}, values=only(R['炎葬'], '234')),
 dict(id='fire_ember', name='余烬', source=('item', 'sdbf_dlc3_tetra:molten_heart'), share=7, kind='derived_damage',
      params={'damage_type': 'fire', 'after': ['fire_flame_edge', 'fire_bone_melt'], 'ticks': 3, 'interval': 20},
      values=only(R['余烬'], '234')),
 dict(id='fire_molten_heart_duration', name='熔火之心：熔火持续', source=('item', 'sdbf_dlc3_tetra:molten_heart'), share=0,
      kind='modifier', params={'target': 'molten', 'param': 'resource_duration', 'add': 5}, values={'2': 1, '3': 1, '4': 1}),
 dict(id='fire_hone_blaze', name='火焰增幅', source=('improvement', 'slashblade/dlc3_hone/blaze_amp'), share=2,
      kind='attribute', params={'attribute': 'attributeslib:fire_damage', 'operation': 'addition', 'per_level': True},
      values=R['焰势2']),
 dict(id='fire_hone_lava', name='熔岩吸收', source=('improvement', 'slashblade/dlc3_hone/lava_absorb'), share=2,
      kind='conditional_bonus', conditions=[{'type': 'player_resource', 'id': 'molten', 'min': 1}],
      params={'per_level': True}, values=R['熔岩吸收']),
 dict(id='fire_hone_lava_duration', name='熔岩吸收：熔火持续', source=('improvement', 'slashblade/dlc3_hone/lava_absorb'), share=0,
      kind='modifier', params={'target': 'molten', 'param': 'resource_duration', 'add': 2, 'per_level': True},
      values={'1': 1, '2': 1, '3': 1, '4': 1}),
 dict(id='fire_spellstone', name='火焰法术石', source=('improvement', 'armor/dlc3_armor_socket/fire_spellstone'), share=3,
      entry='E17', cooldown=5, kind='derived_damage', params={'damage_type': 'fire', 'single_per_body': True},
      values=only(R['法术石'], '234')),
 dict(id='fire_spellstone_guard', name='火焰法术石：防御', source=('improvement', 'armor/dlc3_armor_socket/fire_spellstone'),
      share=2, defensive=True, kind='defense', params={'categories': ['fire'], 'single_per_body': True},
      values=only(R['法术石防'], '234')),
 dict(id='fire_heat_lining', name='耐热内衬', source=('improvement', 'armor/dlc3_plate/heat_lining'), share=6.25,
      defensive=True, kind='defense', params={'categories': ['fire']}, values=R['耐热']),
]
ITEMS = {'炽铁锭': 'twilightforest:fiery_ingot', '炽热的血液': 'twilightforest:fiery_blood', '熔渣锭': 'kubejs:scoria_ingot',
 '将熄余烬': 'cataclysm:dying_ember', '龙锭': 'draconicevolution:draconium_ingot', '暴怒精华': 'the_bumblezone:essence_raging',
 '虹移之熵': 'kubejs:rainbowshift_entropy', '凝乙炔': 'titan_moon:condensed_acetylene', '腾炎锭': 'cataclysm:ignitium_ingot',
 '骸龙之骨': 'cataclysm:koboleton_bone', '武器级硅岩': 'sgjourney:naquadah', '硫沙': 'sgjourney:sulfur_sand',
 '黑钢锭': 'cataclysm:black_steel_ingot', '腾炎块': 'cataclysm:ignitium_block', '混沌真理': 'kubejs:chaotic_truth',
 '神门残片': 'elder_bosses:gate_fragment', '炎阳锭': 'aether_treasure_reforging:pyral_ingot', '熔核炽铁': 'kubejs:alter_fiery',
 '涅槃凤凰锭': 'kubejs:alter_phoenix', '烈焰粉': 'minecraft:blaze_powder', '岩浆膏': 'minecraft:magma_cream',
 '托林纤维': 'titan_moon:tholin_fibre', '线': 'minecraft:string', '白色羊毛': 'minecraft:white_wool', '皮革': 'minecraft:leather',
 '火焰弹': 'minecraft:fire_charge', '黏液球': 'minecraft:slime_ball',
 '腾炎锻造模板': 'cataclysm:ignitium_upgrade_smithing_template'}
# 用料：每档一组「格」，每格是一个或几个可选的（名称, 数量）；None 表示该档没有
CONSTRUCTIONS = [
 dict(key='slashblade/dlc3_edge/flame_edge', name='焰形刃', slot='edge', desc='B 系收尾时消耗全部熔火，按层数造成火焰伤害。',
      tiers={1: [[('炽铁锭', 2)], [('炽热的血液', 1)]], 2: [[('熔渣锭', 2)], [('将熄余烬', 1)]],
             3: [[('龙锭', 2)], [('暴怒精华', 1)]], 4: [[('虹移之熵', 1)], [('凝乙炔', 2)]]}),
 dict(key='slashblade/dlc3_edge/bone_melt', name='融骸刃', slot='edge',
      desc='B 系收尾时消耗全部熔火，按层数造成火焰伤害，并波及附近两个敌人。',
      tiers={2: [[('腾炎锭', 2)], [('骸龙之骨', 1)]], 3: [[('武器级硅岩', 1)], [('硫沙', 1)]], 4: [[('虹移之熵', 1)], [('黑钢锭', 1)]]}),
 dict(key='slashblade/dlc3_edge/soul_flame', name='魂焰', slot='edge',
      desc='熔火满层时潜行释放 SA，消耗全部熔火开启魂焰：伤害提高，期间持续消耗生命值。',
      tiers={2: [[('腾炎锭', 2)], [('腾炎块', 1)]], 3: [[('混沌真理', 1)], [('腾炎块', 1)]], 4: [[('虹移之熵', 1)], [('神门残片', 1)]]}),
 dict(key='slashblade/dlc3_core/soul_flame', name='魂焰', slot='core',
      desc='熔火满层时潜行释放 SA，消耗全部熔火开启魂焰：伤害提高，期间持续消耗生命值。',
      tiers={2: [[('腾炎块', 1)], [('熔渣锭', 2)]], 3: [[('混沌真理', 1)], [('腾炎块', 1)]], 4: [[('虹移之熵', 1)], [('腾炎块', 1)]]}),
 dict(key='slashblade/dlc3_core/overload', name='超载', slot='core',
      desc='SA 命中已着火的敌人时引爆，波及周围敌人；引爆后消耗少量生命值。',
      tiers={1: [[('炎阳锭', 2)]], 2: [[('熔核炽铁', 2)], [('将熄余烬', 1)]], 3: [[('龙锭', 1)], [('暴怒精华', 1)]],
             4: [[('虹移之熵', 1)], [('凝乙炔', 1)]]}),
 dict(key='slashblade/dlc3_core/sun_burst', name='烈阳引爆', slot='core', desc='SA 命中已着火的敌人时引爆，波及周围敌人。',
      tiers={2: [[('炎阳锭', 4)], [('熔渣锭', 1)]], 3: [[('涅槃凤凰锭', 2)]], 4: [[('虹移之熵', 2)]]}),
 dict(key='slashblade/dlc3_core/molten_core', name='熔核重芯', slot='core', desc='B 系中段的每次命中追加火焰伤害。',
      tiers={2: [[('熔核炽铁', 4)]], 3: [[('龙锭', 2)], [('熔核炽铁', 2)]], 4: [[('虹移之熵', 1)], [('熔核炽铁', 2)]]}),
 dict(key='armor/dlc3_trim/inferno', name='炼狱纹样', slot='trim',
      desc='炼狱纹样的纹饰。2 件时点燃时间延长，4 件时加强熔火兑现。',
      template=('腾炎锻造模板', 1), coloring={3: ('腾炎锭', 1), 4: ('虹移之熵', 1)}),
 dict(key='armor/dlc3_armor_socket/fire_spellstone', name='火焰法术石', slot='armor_socket',
      desc='受到伤害时对攻击者造成火焰伤害；受到的火焰伤害降低。护甲镶嵌的输出效果全身仅一枚生效。',
      tiers={2: [[('熔渣锭', 1)], [('狱石锭', 1)]], 3: [[('硫沙', 1)], [('烈焰粉', 1)]], 4: [[('凝乙炔', 1)], [('烈焰粉', 1)]]}),
 dict(key='armor/dlc3_plate/heat_lining', name='耐热内衬', slot='plate', desc='受到的火焰伤害降低。',
      tiers={1: [[('线', 1), ('皮革', 1)], [('白色羊毛', 1)]], 2: [[('岩浆膏', 1)], [('熔核炽铁', 1)]],
             3: [[('岩浆膏', 1)], [('暴怒精华', 1)]], 4: [[('凝乙炔', 1)], [('托林纤维', 1)]]}),
]
# 打磨：三条线共用用料，I–V 级各一种
HONES = [
 dict(key='slashblade/dlc3_hone/blaze_amp', name='火焰增幅', desc='焰势的火焰伤害提高。'),
 dict(key='slashblade/dlc3_hone/overload', name='超载打磨', desc='超载的伤害提高。'),
 dict(key='slashblade/dlc3_hone/lava_absorb', name='熔岩吸收', desc='持有熔火时伤害提高，熔火持续时间延长。'),
]
HONE_LEVELS = {1: ('炽铁锭', 1), 2: ('熔渣锭', 1), 3: ('龙锭', 1), 4: ('虹移之熵', 1), 5: ('神门残片', 1)}
# 熔火之心（锻核位的模块化饰品）
ACCESSORY = dict(item='sdbf_dlc3_tetra:molten_heart', name='熔火之心', curios_slot='forge_heart',
 desc='锻核饰品。熔火兑现后追加余烬；熔火持续时间延长。',
 modules=[
  dict(slot='molten_heart/shell', name='外壳', x=3, y=-1, variants=[dict(key='alter_fiery', name='熔核炽铁', items=[('熔核炽铁', 1)])]),
  dict(slot='molten_heart/conduit', name='导管', x=-13, y=-1, variants=[dict(key='fire_charge', name='火焰弹', items=[('火焰弹', 1), ('黏液球', 1)])]),
  dict(slot='molten_heart/core', name='火芯', x=3, y=19, variants=[
      dict(key='scoria', name='熔渣锭', items=[('熔渣锭', 1)], tier=2),
      dict(key='draconium', name='龙锭', items=[('龙锭', 1)], tier=3),
      dict(key='rainbowshift', name='虹移之熵', items=[('虹移之熵', 1)], tier=4)]),
 ])
# 英文名称与说明（语言文件 en_us），key 同上
EN = {
 'slashblade/dlc3_edge/flame_edge': ('Flame Edge', 'B-combo finishers consume all Molten stacks to deal fire damage by stack count.'),
 'slashblade/dlc3_edge/bone_melt': ('Bonemelt Edge', 'B-combo finishers consume all Molten stacks to deal fire damage by stack count, also hitting two nearby enemies.'),
 'slashblade/dlc3_edge/soul_flame': ('Soulflame', 'Sneak and use a Slash Art at full Molten to consume it and ignite Soulflame: raises damage while draining health.'),
 'slashblade/dlc3_core/soul_flame': ('Soulflame', 'Sneak and use a Slash Art at full Molten to consume it and ignite Soulflame: raises damage while draining health.'),
 'slashblade/dlc3_core/overload': ('Overload', 'Slash Arts detonate on burning enemies, hitting enemies around them; costs a little health after detonating.'),
 'slashblade/dlc3_core/sun_burst': ('Sunburst', 'Slash Arts detonate on burning enemies, hitting enemies around them.'),
 'slashblade/dlc3_core/molten_core': ('Molten Core', 'Each hit of the B-combo middle adds fire damage.'),
 'armor/dlc3_trim/inferno': ('Inferno Trim', 'Inferno trim. Two pieces lengthen ignition; four pieces strengthen Molten cash-outs.'),
 'armor/dlc3_armor_socket/fire_spellstone': ('Fire Spellstone', 'Deals fire damage to attackers when hit; reduces fire damage taken. Only one armor socket offense effect takes effect at a time.'),
 'armor/dlc3_plate/heat_lining': ('Heatproof Lining', 'Reduces fire damage taken.'),
 'slashblade/dlc3_hone/blaze_amp': ('Blaze Amplifier', 'Raises the fire damage of Blaze.'),
 'slashblade/dlc3_hone/overload': ('Overload Honing', 'Raises Overload damage.'),
 'slashblade/dlc3_hone/lava_absorb': ('Lava Absorption', 'Raises damage while holding Molten stacks and extends their duration.'),
 'sdbf_dlc3_tetra:molten_heart': ('Molten Heart', 'Forge-heart accessory. Adds Embers after Molten cash-outs and extends Molten.'),
 'molten_heart/shell': ('Shell', ''), 'molten_heart/conduit': ('Conduit', ''), 'molten_heart/core': ('Core', ''),
}

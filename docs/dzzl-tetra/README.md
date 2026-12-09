# 锻造之旅 Tetra 内容调查

调查对象是桌面上的 `dzzl_kubejs-main` 快照。它以 Minecraft 1.20.1、Tetra 6.9.0 为基础，主要通过三阶段材料、模块与改造、装备词条事件和 FTB 任务书组成玩法。基础 Tetra 的通用资源用于比对同路径覆盖。

| 范围 | 本地内容 | 索引 |
| --- | --- | --- |
| Effect | 本地材料绑定 **470 个不同 Effect ID**。合并改造、附属数据、事件、目录和汉化后共 **1,138 个 ID**，其中 **838 个**有数据绑定、注册或事件实现证据 | [特效索引](01-特效索引.md) |
| 材料 | **804 条**脚本定义，其中 **669 条**带 Effect，另有 **23 个**材料 JSON 和 3 个参考文本 | [材料索引](02-材料索引.md) |
| 改进与原理图 | **407 条**改进定义、**1,073 张**脚本原理图，其中 **407 张**带打磨标记或路径；另有 **64 个**改进 JSON 和 **102 个**原理图 JSON | [改造与装备索引](03-改造与装备索引.md) |
| 模块、协同和卷轴 | **351 条**脚本模块定义及 **15 个**模块 JSON。启动脚本注册 **35 种**模块化物品。协同有 **3 组**脚本数据和 **6 个**本地 JSON。卷轴提示列出 **147 条** | [模块、协同和卷轴](03-改造与装备索引.md) |
| 附属及其他资源 | **9 个**附属 JAR 提供 **420 条**Tetra 数据，另列出字节码扩展、任务节点、标签、替换、配方、补丁与配置 | [附属与关联文件索引](04-附属与关联文件索引.md) |
| DLC3 依赖核对 | 按主实例的模组、标签和脚本证据标记材料与关联词条 | [依赖暂缓清单](05-依赖暂缓清单.md) |

数量按静态定义和生成循环展开计，同一个 ID 可以在多个阶段、装备池或数据来源中出现。词条目录和汉化保留原始证据类型。任务书用于确认玩法入口，具体阈值和条件按相应脚本核对。

## 流派指南里的配装

| 流派 | 触发与成长 | 装备和改造 |
| --- | --- | --- |
| 火焰 | 火伤面板、点燃、熔火层数和魂焰形态相互联动。超载可用唤雷等级和火伤面板结算爆炸 | 焰形剑的灼狱之斥、熔岩吸收；炼狱盔甲的炼狱加持；炎葬、炽热之握、熔火之心。炎葬用腾炎锭、腾炎模板和卷轴解锁 |
| 雷霆 | `call_thunder` 将雷数与单道倍率分开。天雷锻兵提升雷伤，任务注明渡劫存在毁坏风险；渡劫 III 后可接蕴灵 | 雷劫剑、无畏弓、闪电之斧、神怒长槊、大气之靴。雷劫剑内置磁化分支 |
| 磁场 | 雷霆支线。武器上的南北磁极改写唤雷计算，指南公式为南极 × 北极 × 武器攻击面板。雷霆增幅仍适用 | 磁化雷劫剑、磁场套装、南北极材料、阻尼盾牌。常规唤雷和磁场计算由独立分支处理 |
| 瘟疫 | 面板瘟疫伤害和负面效果数量是两种增伤入口。远古狩刃的永恒疯狂以瘟疫面板为基础压低目标生命上限 | 音调剑的迷失、瘟疫盔甲的混合毒素、远古狩刃、远古狩刃·西格斯 |
| 辐射 | 瘟疫支线。辐射等级及效率控制持续伤害，撼地斯拉、裂变等可以补强，核废料还读取机械应力占用 | 撼地斯拉套装、射线枪与机械供能。炎系狱岩、伽马射线附魔也有接入 |
| 浮空 | 风之力击飞后追加多段斩击；风控、风眼、凝风、回风分别改写伤害、触发或冷却；海洋之心走另一条击飞伤害链 | 渊海套装、潮汐、大气之靴、蔚蓝之盾。浮空的伤害加成可读取敌人当前滞空状态 |
| 冰霜 | 水中、雨中或潮湿时可触发冻结；冰与雷触发超导并提高物理承伤；先冰后火可触发带冷却的融化 | 千夜寒的碎冰暴击、止水融冰；丝柯克武装和蛇之七变。后者有蛇之狡谋和极恶技的独立技能链 |
| 机械 | 应力上限、应力占用、转速与电量共同约束装备。提高转速能增强部件，也提高应力消耗；电机按电量补应力 | 微型蒸汽引擎、链锯剑与动力锯、机械护甲、推进器、喷火器、电磁炮、射线枪。任务书有三阶段成装样例 |
| 血肉／活体 | 活体剑刃、活体盔甲与营养值相连。食物、糖果、金属、血清和药剂各有改造或主动效果，原初温床联动活化与营养 | 第三只眼、喂食、软糖鱼／冰糖／拐杖糖全收集、火雷金属全收集、活化金属、原初气息。指南示例的原初气息由锻锤提供，消耗 500 营养值 |

任务书另给出三阶段雷霆、瘟疫、机械、血肉成装，焰形剑参考配装，以及以紫水晶块开出改造的千变万化之刃。完整节点的位置在关联文件索引。 [流派指南](<C:/Users/Tony/Desktop/dzzl_kubejs-main/config/ftbquests/quests/chapters/43B718F43F7F7BC6.snbt:13407>) · [血肉重铸](<C:/Users/Tony/Desktop/dzzl_kubejs-main/config/ftbquests/quests/chapters/xuerou.snbt:1165>) · [词条计算](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/common_scripts/utils/get_spcial_effect.js>) · [元素反应](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/event/element_event.js>)

## 可与多个流派组合的体系

| 体系 | 已找到的内容 |
| --- | --- |
| 剑气与投射物 | 剑气 `underworld_ingot` 读攻击面板与攻速冷却。裂隙剑气、日暮精粹、昏光精粹、骑士之剑／唯快不破、多重射击和大地之刃影响数量、范围、倍率或触发。贯虹按蓄力时长平方加成，回蓄把一部分前次蓄力计入下一次。另有弩的散射抑制器、投掷弱点及投掷二级改造 |
| 暴击、幸运与横扫 | 自定义暴击率与暴击倍率、幸运暴击、赌徒、暴击转化、塑造、洞悉、珠光套装、武器暴击和横扫打磨。横扫增强含空中／水中／奔跑兼容，相关词条也被武器与纹饰读取 |
| 装备、饰品与套装 | 四套独立护甲槽位和多种饰品。手套、护心镜、项链、戒指、皇冠、阻力肩、灾变之心、毒素瓶、召唤器等可用部件或镶嵌调节。渊海、瘟疫、炼狱、浮空、磁场、撼地斯拉与活体等护甲模块可组合 |
| 特殊武装与主动技 | 《锻造之旅》额外脚本含丝柯克、玉璋护盾／金璋皇极及贯虹之槊和无工之剑、信物／血契、杀人犯武器箱等独立配装机制。部分模块有自己的计量条、切换键、消耗、冷却和改造 |
| 盾、法术、召唤与采集 | 盾面与握把分开打磨，支持格挡触发雷霆、海洋之心或反伤；有模块化法术方块与法术石、召唤核心、驱役与仆从增幅；瑞士军刀保存替换工具的 NBT 并聚合选定附魔和属性，另有动力锯、扳手、回旋镖等分支 |
| 挑战、存储与工作台 | 裂隙珍珠可改造三级核心、深度、稳定器、超频、双生裂隙、地脉涌现和能量供应。Refined Storage 磁盘通过外壳与核心模块改造。全息球扩展材料、属性和改进展示，以及敲击扫描和自动搜寻遗迹 |

相关入口见 [装备注册](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/startup_scripts/zhu_ce/tetra_item_registry.js>) · [特殊装备事件](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/sodomronin>) · [投掷改进数据](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/improvements/shared>) · [裂隙改造](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/gateways>) · [瑞士军刀锻造事件](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/common_scripts/before_forge.js:17>)

## 改造、打磨与锻造流程

| 功能 | 实现 |
| --- | --- |
| 打磨消耗、保留与溢出 | 基础打磨吃使用进度，直觉可用掉落经验补进度。常规五级改进常在 II 和 IV 增加完整度消耗，不过不同路线有各自的数据。磨刀石可提高打磨进度，磨刀 II 的原理图说明还有后续九次补满。TetraOverHoning 配置默认溢出转换率 0.7、上限 1.0 |
| 通用和部件专属打磨 | 武器、斧锤、弓弩、盾、扳手、护甲的伤害、攻速、耐久、横扫、格挡、拉弓、穿刺、锤／斧等级、护甲、韧性、生命、移速等；其上叠加灼狱之斥、熔岩吸收、雷劫、冻伤、瘟疫和具体武器的专属改造 |
| 三阶段词条打磨 | 24 种词条卷轴路线，各有两种指定材料和 I–V 级，例如剑气每级 +30、辐射每级 `[3, 3]`、贯虹每级 +10、转速每级 +15、火焰增幅每级 +10。冰伤改动写入属性；其余按配置写入 Effect。本组改进的总完整度消耗由第 I 级的 1 点增到第 V 级的 5 点 |
| 模块化锻造锤 | 平面稳定器提供高质量，震荡室提供稳固，并有易加工、精密锻锤、原初气息和元素锻锤。元素锻锤支持浮空、火焰、瘟疫、雷霆。淬火和回火分别提高一部分金属数据并降低另一部分，调质可同时提升主属性、第三属性、工具效率和耐久各 10% |
| 镶嵌、裹柄、拼接和强化 | 武器、工具、饰品和护甲有独立槽位材料池。包括多级镶嵌、裹柄 II、拼接、强化复层、护手、配重、盾钉、动力部件、重锤核心等。工作台联动处理退还旧部件、保存部分模块 NBT、附魔继承以及时装外观 |
| 盔甲纹饰及锻造升级 | 纹饰模板和纹饰材料是两个独立槽位来源，锻造回调注入颜色。升级模板有 2／4 件条件，如天顶给贯虹／回蓄、珠光给暴伤／赌徒、幻翼四件给鞘翅飞行，另有咒魂、暗金属、合金、薄荷、奴役监督者、莫厄等 |
| 进度与解锁 | 材料分一、二、三阶段。原理图还能要求卷轴、工具等级、槽中模块、前置改进、背包材料、阶段或事件；任务书和 Shift+Z 材料查询补充取得方式 |

三级打磨的 24 条路线为破甲、神怒长槊、闪电之斧、凝风、迷失、回蓄、风暴精华、赌徒、贯虹、狱岩、多重射击、核能熔炉、猛刺、裂隙剑气、辐射、回风、塑造、翼龙灵魂、超载、剑气、风之力、转速、火焰增幅、冰伤。 [三级打磨生成器](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_improvement/shared/stage_hone/stage3_effect_hone.js:3>) · [过量打磨配置](<C:/Users/Tony/Desktop/dzzl_kubejs-main/config/tetra_over_honing-common.toml>) · [模块化锻锤效果](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/forgeing_event/modular_hammer/realized_effect.js>) · [淬火与回火](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/common_scripts/before_forge.js:159>) · [纹饰处理](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/common_scripts/before_forge.js:8>) · [升级模板](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_improvement/armor/upgrade_templates.js>)

## 实现入口与版本差异

- **Effect 主动能力**。CloudyTetraEvents 注册食用、焚灭、喷火器、电磁炮、射线枪，另挂钩 `wa_quan` 格挡释放。被动词条按主手、护甲、饰品或全装备读取，再分派到攻击、受击、属性、Tick、按键、死亡、进食和生成等事件。 [主动注册](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/startup_scripts/zhu_ce/tetra_effect_register.js>) · [主分派入口](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/event/event.js>)
- **附属实现**。TetraData KubeJS 提供数据构建器，Tetra JS 和 Cloudy 系提供物品与事件桥接；GeoTetraArmor／GeoTetraItem 处理模型与护甲；Material Overhaul、Attribute Rebalancing、TetraInherit Enchant、TetraOverHoning 和 TetraWhetstone 分别接管材料、属性、附魔继承、溢出打磨和磨刀。Holomodify、JEI Tetra、Jade、Tetra View 提供检查界面，FluxOfTetra、RS Tetra、Tetra Gateways 负责各自的联动。本快照的 FluxOfTetra 配置中，胸甲、电磁炮、射线枪列入普通电能耐久替代排除项。 [附属配置](<C:/Users/Tony/Desktop/dzzl_kubejs-main/config/fluxoftetra-common.toml>) · [附属与关联文件索引](04-附属与关联文件索引.md)
- **版本差异**。锻造师等级、按等级赋予高质量与易加工、换盔甲模块保留打磨等脚本段被注释。模块化锻造锤另有活跃定义和事件入口。材料池同时保留了以结构方块为输入的 `test_material`；它在数据中存在，常规生存材料目录不应据此认定玩家可取得。 `global.all_effect1` 也保留为独立生成目录。 [等级脚本](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/forgeing_event/forgeing_grade.js:1>) · [测试材料](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/test_material.json>) · [生成目录](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/startup_scripts/global/auto/all_effect.js>)

结果覆盖该快照中可静态读取、索引的脚本、数据、任务与二进制附属资源。闭源 JAR 中仅在字节码内实现的机制按可识别入口登记。覆盖优先级、条件分支与生存可获得性还需游戏内确认。

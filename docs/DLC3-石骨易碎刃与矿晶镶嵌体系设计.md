# DLC3 石骨易碎刃与矿晶镶嵌体系设计

2026-12-01 按[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)修订。石材与骨材做的易碎刀条给**碎岩**：A 系收尾时崩出碎片，打主目标并溅到身边两个敌人；骨柄与晶石刀镡的份额并入碎岩。刀鞘的晶柱改造在空中连段收尾时放出晶柱。

**与修订前的主要变化**

- 原包 41 项定义里大半是「面板目标 9x%、耐久、完整度」的侧向替换，归并为 Tetra 与主包石材、宝石的材料属性，不另设词条。
- 有特效的收拢为碎岩（刀条、刀柄、刀镡）和晶柱（鞘芯）。震手、汲养、枯骨、虚隙、余烬淘金分别取消或转给通用镶嵌、瘟疫；入梦转给刀鞘书页；矿脉辨识与横扫半径改为功能类。
- 剩余的三色刚玉（黄、蓝、靛蓝）归入本体系；刚玉只在主世界生成，3.3 起。
- 原包的石骨物品多来自 Born in Chaos、Alex's Caves、Legendary Monsters、Outer End 等主包没有安装的模组。

## 1. 词条

- **碎岩。** A 系收尾的首个有效直击崩出碎片，对主目标造成一段物理伤害，并按范围规则溅到 3 格内最多 2 个敌人（各 30%），4 秒一次。刀条、刀柄（骨）、刀镡（晶石）与碎岩打磨的份额相加。
- **晶柱（鞘芯）。** 空中连段收尾的首个有效直击在目标处立起晶柱，1 秒后碎裂，造成一次晶伤（元素）。6 秒一次。
- **功能类（不占份额）。** 掠夺（蓝色刚玉簇镶嵌，原矿脉辨识）：击杀时 30% 概率按抢夺等级 +1 算掉落；延锋（黄色刚玉簇刀镡，原横扫半径）：触及 +0.2，计入触及的全身上限 +0.3（2026-12-03 作者定；SlashBlade 没有横扫半径属性）。原定义去向表中的「矿脉辨识」「横扫半径」分别指掠夺、延锋。

## 2. 效果与数值

| 效果 | 配装位 | 份额 | 入口与冷却 | 结算 | k | 1 档 | 2 档 | 3 档 | 4 档 |
| --- | --- | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 碎岩 | 刀条材料 | 10 | E03 A 系收尾，4 秒 | 独立物理段；副目标 2 个各 30% | 1.00 | 0.30 B | 0.47 B | 0.68 B | 0.96 B |
| 碎岩（骨柄） | 刀柄材料 | 4 | 并入碎岩 | — | 1.00 | 0.05 B | 0.11 B | 0.21 B | 0.34 B |
| 碎岩（晶石） | 刀镡材料 | 3 | 并入碎岩 | — | 1.00 | 0.04 B | 0.08 B | 0.16 B | 0.25 B |
| 碎岩合计 | — | 17 | 刀条＋骨柄＋晶石刀镡 | 独立物理段 | — | 0.40 B | 0.66 B | 1.04 B | 1.55 B |
| 晶柱 | 鞘芯 | 10 | E09 空中连段收尾，6 秒 | 元素 | 1.15 | 0.26 B | 0.52 B | 1.00 B | 1.62 B |

**打磨**（碎岩 I–V，每级 2 份）：每级碎岩 +0.03 B／0.05 B／0.10 B／0.17 B。

## 3. 材料词条表

| 材料 | 来源 | 阶段 | 类别 | 刀条 | 刀柄、刀鞘、刀镡 | 镶嵌 |
| --- | --- | --- | --- | --- | --- | --- |
| 骨头 | Tetra `bone` | 1.1 | bone | 碎岩 1 档（易碎） | 碎岩 1 档（柄） | — |
| 燧石 | Tetra `stone/flint` | 1.1 | stone | 碎岩 1 档（易碎） | — | — |
| 安山岩、闪长岩、花岗岩 | Tetra `stone/andesite`、`diorite`、`granite` | 1.1 | stone | 碎岩 1 档（易碎） | — | — |
| 黑石 | Tetra `stone/blackstone` | 1.3 | stone | 碎岩 1 档（易碎） | — | — |
| 下界砖 `minecraft:nether_brick` | DLC 刀条材料 | 1.3 | stone | 碎岩 1 档（易碎） | — | — |
| 渊邃石 `undergarden:depthrock` | DLC 刀条材料（地下花园） | 2.2 | stone | 碎岩 2 档（易碎） | — | — |
| 寒栗石 `undergarden:shiverstone` | DLC 刀条材料（地下花园） | 2.2 | stone | 碎岩 2 档（易碎） | — | — |
| 虚空石 | 主包 `void_stone` | 2.2.2 | stone | 碎岩 2 档（易碎） | — | — |
| 小行星岩 `kubejs:asteroid_rock` | DLC 刀条材料 | 3.1 | stone | 碎岩 3 档（易碎） | — | — |
| 土星岩圆石 `slashblade_sendims:saturn_cobblestone` | DLC 刀条材料 | 3.3 | stone | 碎岩 3 档（易碎） | — | — |
| 黄色刚玉簇 `quark:yellow_corundum_cluster` | DLC 刀条、刀镡材料（主世界 3.3） | 3.3 | gem | 碎岩 3 档 | 碎岩 3 档（镡）；延锋（功能） | — |
| 靛蓝色刚玉簇 `quark:indigo_corundum_cluster` | DLC 刀镡材料（主世界 3.3） | 3.3 | gem | — | 碎岩 3 档（镡） | — |
| 蓝色刚玉簇 `quark:blue_corundum_cluster` | DLC 镶嵌材料（主世界 3.3） | 3.3 | dlc3_socket | — | — | 掠夺（功能） |

安山岩、闪长岩、花岗岩在主包里最早何时能稳定取得没有核实，按 1.1 给 1 档：取得更晚只会推迟，不会让词条超出阶段。表中的材料都可升格（见[材料获取与阶段分布](DLC3-材料获取与阶段分布.md)第 4 节）。

## 4. 施工改造

| 改造 | 配装位 | I（1.x） | II（2.x） | III（3.x） | IV（4.x） |
| --- | --- | --- | --- | --- | --- |
| 晶柱 | 鞘芯 | 紫水晶块 ×2 ＋ 紫晶石 | 幽光紫水晶 ×2 ＋ 紫水晶块 | 蓝色刚玉簇 ×2 ＋ 幽光紫水晶 | 星浆晶体 ＋ 蓝色刚玉簇 |
| 打磨（碎岩） | 打磨 | I：燧石 | II：渊邃石 | III：小行星岩 | IV：冻土；V：缠根浮雕石 |

## 5. 规则与上限

- **碎岩。** 每次 A 系收尾最多一次；溅射副目标不再溅射。易碎刀条照 Tetra 原规则损耗。
- **晶柱。** 每个玩家同时只有一根晶柱；目标在 1 秒内死亡时晶柱照常碎裂，打附近最近的一个敌人。与风之力的凝风刃、刀鞘书页的风压在同一次空中收尾上各自结算。
- **单次上限。** 碎岩按扣护甲后的伤害判断，晶柱按元素伤害判断（1.x 0.6 B、2.x 1.0 B、3.x 1.6 B、4.x 2.4 B）。

## 6. 原材料定义的去向

原包 41 项石骨材料定义按下表落地。

| 编号 | 原定义或原物品 | 新阶段 | 落点 |
| ---: | --- | --- | --- |
| 21 | `bone/fangofthe_hound_leader` | 1.1 | 归并 Tetra 骨头（刀柄：碎岩） |
| 22 | `cataclysm:koboleton_bone` | 2.1 | 转给猎首体系：骸龙之骨（刀条：凶器） |
| 23 | `bone/lifestealer_bone` | — | 取消：汲养见通用镶嵌 |
| 24 | `bone/nightmare_claw` | — | 取消：短时移速不另设 |
| 28 | `bone/corrodent_teeth` | — | 改为功能类：横扫半径（并入黄色刚玉簇） |
| 29 | `bone/dinosaur_bone` | 1.1 | 归并 Tetra 骨头（侧向替换） |
| 30 | `bone/withered_bone` | — | 取消：枯骨与瘟疫重复 |
| 35 | `bone/giant_monster_horn` | 1.1 | 归并 Tetra 骨头（侧向替换） |
| 38 | `bone/rust_beetle_mandible` | — | 转给物理体系：裂甲 |
| 39 | `bone/sinker_tooth` | — | 取消：抢夺 +1 不另设 |
| 66 | `minecraft:amethyst_shard` | 1.1.3 | 转给雷霆体系：Tetra 紫水晶 |
| 67 | `quark:black_corundum_cluster` | 3.3 | 转给幻影刃体系：黑色刚玉簇 |
| 68 | `quark:blue_corundum_cluster` | 3.3 | DLC 镶嵌材料：蓝色刚玉簇（矿脉辨识） |
| 70 | `minecraft:coal` | — | 取消：固定火伤见火焰体系 |
| 71 | `minecraft:diamond_block` | — | 改为功能类：横扫半径（钻石块，见金属体系） |
| 72 | `gem/diamond_termite_shard` | 1.1.4 | 归并 Tetra 钻石（侧向替换） |
| 73 | `minecraft:diamond` | 1.1.4 | 转给通用镶嵌：Tetra 钻石（晶态） |
| 77 | `quark:indigo_corundum_cluster` | 3.3 | DLC 刀镡材料：靛蓝色刚玉簇 |
| 78 | `cataclysm:lacrima` | 3.1.2 | 转给物理体系：主包泪宝石 |
| 84 | `quark:yellow_corundum_cluster` | 3.3 | DLC 刀条、刀镡材料：黄色刚玉簇 |
| 86 | `gem/flawless_blue_corundum_cluster` | 4.x | 归并蓝色刚玉簇的四阶升格 |
| 88 | `gem/flawless_indigo_corundum_cluster` | 4.x | 归并靛蓝色刚玉簇的四阶升格 |
| 93 | `gem/flawless_yellow_corundum_cluster` | 4.x | 归并黄色刚玉簇的四阶升格 |
| 97 | `gem/charged_amethyst_block` | 1.2.1 | 晶柱 I |
| 98 | `gem/charged_amethyst` | — | 取消：进身改为木柄体系的功能类 |
| 99 | `gem/cobalt_crystal_shard` | 3.3 | 归并靛蓝色刚玉簇 |
| 101 | `quark:myalite_crystal` | 2.3.0 | 转给幻影刃体系：主包幻境石水晶 |
| 624 | `minecraft:andesite` | 1.1 | 归并 Tetra 安山岩（刀条：碎岩） |
| 626 | `minecraft:diorite` | 1.1 | 归并 Tetra 闪长岩 |
| 630 | `minecraft:flint` | 1.1 | 归并 Tetra 燧石 |
| 631 | `minecraft:granite` | 1.1 | 归并 Tetra 花岗岩 |
| 634 | `minecraft:redstone_block` | 2.1 | 转给金属体系：红石护心 |
| 635 | `undergarden:depthrock` | 2.2 | DLC 刀条材料：渊邃石 |
| 636 | `undergarden:shiverstone` | 2.2 | DLC 刀条材料：寒栗石 |
| 637 | `stone/earth_heart_fragment` | 1.1 | 归并 Tetra 安山岩（侧向替换） |
| 640 | `stone/crimson_obsidian` | — | 取消：汲养见通用镶嵌 |
| 641 | `minecraft:nether_brick` | 1.3 | DLC 刀条材料：下界砖 |
| 644 | `stone/shadow_stone` | 3.x | 转给刀鞘书页：暮影刻痕 |
| 648 | `stone/corrode_stone` | — | 转给物理体系：裂甲 |
| 655 | `stone/violite` | 3.3 | 归并黄色刚玉簇（横扫半径） |
| 656 | `cataclysm:void_stone` | 2.2.2 | 归并主包虚空石（刀条：碎岩） |

石骨与矿晶体系的配装选项：1.x 7 项、2.x 5 项、3.x 10 项、4.x 15 项。

## 7. 验收

- 用碎岩刀条＋骨柄＋晶石刀镡＋晶柱＋碎岩打磨配一套，均衡怪与群战各测一轮，对照同份额的其他体系。
- 测易碎刀条的损耗与碎岩触发互不影响。

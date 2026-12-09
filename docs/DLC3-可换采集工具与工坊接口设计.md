# DLC3 可换采集工具与工坊接口设计

2026-12-01 审查：本页内容不占配装位，不受[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)的份额约束。原三级打磨的迁移表删除，改由各体系的打磨线承接（见下文）。

将原瑞士军刀归为可换头采集工具，支持采掘、伐木、清挖、剪切、耕作和工作台校验。沿用主包普通工具和 Tetra 工作台权限。使用、调整和回收均以工具实际用途为准。玩家战斗能力只由拔刀剑与已设计的配装承载。 [原工具定义](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/hand_item/swiss_army_knife/tool.js:2>) · [原锻造与拆装](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/common_scripts/before_forge.js:20>)

## 可换头工具

| 原定义 | 建议档位 | 包内底座或部件 | 用途 |
| --- | --- | --- | --- |
| [`tool/tool_double`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:248>) | 1.1 | 铜锭＋铁锭＋木棍 | 切换已装采掘头与伐木头，使用各自原工具效率和耐久。 |
| [`tool/tool_single`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:256>) | 1.2 | 铁块＋感应砖 | 单头采集或工作台锤的有效载体，按所选角色计算等级。 |
| [`tool/tool_knife`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:264>) | 1.2.3 | 剪刀＋铁木锭＋皮革 | 切割片输入，合规剪切、处理皮革或维修。兼容原配方意图，存档保留该片的修复与功效。 |

1.1 给采掘和伐木两个载位，玩家使用菜单选择一项当前动作。1.2.3 经铁木锭和皮革开放剪切／清挖位。2.1.2 以魔力钢锭和震动合金锭允许在主包工作台上选择单独夹具。镐、斧、锤、铲、剪、锄按活动头实际的耐久、效率、适用方块和阶段决定。只认同种工具的有效附魔，不聚合多个头部的时运、效率或耐久。

入槽是在工作台消耗该原料组合或接收具备资格的实际头件。头件保留已有标签所需的部件、耐久和可继承信息，切换时由服务器核对实际归属。工具卸下后按其最新状态返回，背包装不下时保留工作台结果供领取。预览与取消无副作用。入口在先做受支持的槽位与消耗校验后结算，防止同一工件重复领取。 [原工具柄](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/hand_item/swiss_army_knife/handle.js:3>) · [原拆除与属性处理](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/common_scripts/before_forge.js:32>) · [锻锤与精密施工](DLC3-模块化锻锤与装甲板体系设计.md)

## 磨刀、施工和展示

| 档位 | 建议用料 | 放行及收益 |
| --- | --- | --- |
| 磨刀 I，1.1 | 燧石＋安山岩＋铁粒 | 给一个已开启的允许部件补 25 个百分点的普通打磨进度，至多 100%。每次消耗一份施工件，覆盖近战以外的合法工具和甲片。 |
| 磨刀 II，1.2.5 | 磨刀石＋感应砖＋骑士金属锭 | 给当前指定部件补 50 个百分点。2.1.2 可追加存量，每次合法完成打磨可从存量消耗一份、再补 25 个百分点，最多两份。 |
| 溢出打磨，2.2.2 | 魔力钢锭＋遗忆锭＋石英 | 可把一个当前阶段、允许继承且已满的普通部件进度溢出至预先选定的同组合法部件。同一进度只转一次，转移效率首测 50%，目标最多到 100%。攻击和防御收益仍按已选原理图的最终级处理。 |

磨刀计算优先沿本体有权限的普通打磨。变更的只是当前部件施工进度，等级许可、完整度、已装专有改进和材料上限照原规则。溢出只选择合法工件和合法载位，保留关卡解锁。初期展示优先复用工作台、JEI Tetra 与主包已有配方查询。 [原磨刀石](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_improvement/shared/hpwhetstone.js:2>) · [原磨刀 II](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_improvement/shared/overwhetstone.js:10>) · [主包材料模板](<C:/Users/Tony/AppData/Roaming/PrismLauncher/instances/SenDimsBanForges/minecraft/docs/development/Tetra材料生成模板.md>)

## 实装取法（2026-12-03 实装时拟定，验收时调整）

- **可换头工具**是一件工具 `sdbf_dlc3_tetra:swap_tool`，装的是实际的采集工具（镐、斧、铲、锄、剪，或主包、Tetra 的同类工具），拔刀剑与剑类近战武器不能装。拿着工具在物品栏里右键点它装入，空手右键点它取出当前头件，按最新状态返回；潜行对空气右键切换当前头件。采掘速度、适用方块、耐久、附魔与右键动作（削皮、开路、耕地、剪羊毛）只取当前头件，不聚合几个头件。
- 载位：铜锭 ＋ 铁锭 ＋ 木棍合成得 2 个（1.1）；加剪刀、铁木锭、皮革开第 3 个（1.2.3）；再加魔力钢锭、震动合金锭开第 4 个（2.1.2）。加铁块、感应砖（1.2）成为锤载体：当前头件是 Tetra 工作台锤时，工具在工作台按它的锤等级算。原表的三种载件并为这一件工具的升级。
- **磨刀石**：主手拿磨刀石、副手拿要打磨的 Tetra 工具或护甲（近战武器除外），右键补打磨进度。磨刀石 I（燧石 ＋ 安山岩 ＋ 铁粒）补上限的 25%，磨刀石 II（磨刀石 I ＋ 感应砖 ＋ 骑士金属锭）补 50%。2.1.2 的「追加存量」做成储能磨刀石（磨刀石 II ＋ 魔力钢锭）：补 50%，并给那件物品存 2 份，之后它每完成一次打磨（进度回到 0）自动用 1 份再补 25%。
- **溢出磨石**（魔力钢锭 ＋ 遗忆锭 ＋ 石英）：先对副手上打磨进度已满的物品右键，存下它上限的 50%（同一份已满的进度只转一次）；再换另一件物品右键，补给它，不超过它的上限。
- 工坊用品：材料与改造的分类显示并入 P8 的 JEI 信息；法术石收纳立方取消（2026-12-03 作者定）。

## 原三级打磨的去向

原包三级打磨的 24 条线已由各体系文档的 DLC 打磨线承接：每把刀一条 DLC 打磨线（`dlc3_hone` 组），I–V 级逐级施工，每级 2 份输出，数值见各体系文档的「打磨」一行。本页的磨刀只补普通打磨进度，不给战斗数值。

## 工坊用品、展示与联动

- 原模块化书本的封面、纸页、强化血槽分别并入刀鞘纸页和强化血槽。原非欧立方（法术石收纳立方）2026-12-03 取消，法术石只作护甲镶嵌位的施工项。 [原立方](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/non_euclidean_cube/cube.js:2>) · [原符位](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/non_euclidean_cube/spellstone.js:7>) · [刀鞘书页](DLC3-刀鞘书页体系设计.md) · [法术石](DLC3-战术卷轴与法术石体系设计.md)
- 原全息球的材料展示合并为 DLC3 已解锁材料、改造和阶段的工作台分类显示。用户无需持有全息球才能查同档来源。遗迹查询保护原位置权限，与现有探测器限额相同。 [原全息与附属索引](dzzl-tetra/04-附属与关联文件索引.md) · [工坊探测](DLC3-工坊部件与护心行装体系设计.md)
- Refined Storage 的外壳和核心是独立的附属功能。本轮在主实例 mods 清单中确认 FluxOfTetra 已存在，未找到 Refined Storage 与 RS-Tetra。设计把外壳耐久、核心缓存容量和电力消耗留作对应体系的联动登记，若以后启用相关模组，用实际接口和本体存储进度审核。探索与材料主流程采用主包已有基础存储。 [附属依赖](dzzl-tetra/05-依赖暂缓清单.md)
- 工具验收按装入、切头、采掘、回收、重载和多人同时操作依次核对。使用主包现有合法镐、剪和工作台锤对照。稿件内的新增材料阶段和工具许可在实装时用代表性存档验证。 [设计进度](DLC3-设计进度.md)

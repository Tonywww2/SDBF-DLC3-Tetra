# DLC3 设计模型脚本

工作台原理图导出后运行 `python tools/design_model/check_workbench.py`。这项检查覆盖各改造的起始档、升档、满档、附加前置、分材料升格与完整度成本。拔刀剑部件的完整度、渡劫和工作台检查范围由 Gradle 的 `checkDlc3Effects` 验证。

生成 `docs/` 下平衡模型、触发入口分配表和各体系文档的数值表，并把同一份模型导出为 DLC 模组的数据。所有数值都从 `stages.py`（阶段参数）、`model.py`（份额与防御预算）、`calc.py`（结算公式）算出，体系文档的数值不要手改，改对应的 `gen_*.py` 再重新生成。

| 脚本或文件 | 用途 |
| --- | --- |
| `gen_*.py` | 生成一份文档，直接写回 `docs/` |
| `regen.py <gen_名> <文档名> [write]` | 先比对生成结果与现有文档的差异，加 `write` 才写回 |
| `recount2.py` | 汇总各体系的配装选项数和阶段比例 |
| `slotgen.py` | 从体系文档整理槽位与饰品总表第 5 节的占用 |
| `export.py [--out <目录>] [--instance <实例 minecraft 目录>]` | 导出模组数据到 `mod/src/generated/resources/`：数值表、入口、材料词条表、DLC 材料的 Tetra 定义、DLC 镶嵌、升格（改造与原理图）、各体系的效果表、施工改造与打磨线（改造与原理图）、模块化饰品的模块与原理图、语言文件。读取实例的 `kubejs/server_scripts/tetra/`、`kubejs/data/tetra/`（主包材料、模块与改造）和 `mods/tetra-*.jar`；文档生成在临时目录里运行，不改 `docs/`。输出目录只放导出结果，这次没有写到的旧文件会被删除。导出给模组的效果数值（连段内、连段外、变体）与升格的攻击修饰、刀魂强化按 `nice` 取整：100、10、5、1、0.5、0.1、0.05、0.01 的倍数里改动不超过 5% 的最粗一级，百分数类按百分数取整；`ROUND_FINER` 里的效果，改动超过 1% 的数值再细一级（作者 2026-12-09） |
| `plan_effects.json` | [平衡调整方案](../../docs/DLC3-平衡调整方案.md)的结果，由 `tools/balance_sim/plan_export.py` 生成，不要手改。每条效果记调整前数值的倍数与连段族（字段见下文「平衡调整方案」），`export.py` 导出时乘到体系脚本的数值上；体系文档第 2 节末的「平衡调整后的数值」也按它生成 |
| `tints.py` | 从实例的模组 jar 与资源目录取 DLC 材料物品贴图的主色，写进 `dlc_material_tints.json`（材料的 Tetra 着色）；需要 Pillow |
| `main_tetra_reference.json` | 主包「刀魂重平衡」表的快照：刀魂预期系数 k、各阶段精炼上限、各子档攻击参考、主包材料的子档与硬度、密度 |
| `dlc_material_tints.json` | DLC 材料物品 → 着色。`kubejs:astral_gem_badge`、`kubejs:capacitor`、`kubejs:corrupted_crystalotus` 在实例里没有找到贴图，导出时用灰色 `9a9a9a` |
| `lang/zh_cn.json`、`lang/en_us.json` | 导出时并入模组语言文件的手写条目（物品、饰品位、按键、消息、伤害类型、状态效果、物品提示、DLC 镶嵌）；材料名、升格名与体系的改造名由导出生成 |

运行环境：Python 3；`tints.py` 另需 Pillow，其余无第三方依赖。设置环境变量 `DLC3_DOCS` 可把文档输出写到别的目录，用来比对全部生成结果是否与仓库文档一致。导出结果是确定的，同一输入两次导出逐字节相同。

体系文档第 2 节末的「平衡调整后的数值」读取导出结果（默认 `mod/src/generated/resources/`，环境变量 `DLC3_GENERATED` 可改读别处），所以先运行 `export.py` 再生成文档。`export.py` 另把调整前的数值写到 `tools/balance_sim/out/base_values.json`，平衡调整方案按它重算。

## 平衡调整方案

`plan_effects.json` 的 `effects` 按效果 id 给出下列字段，导出时写进效果表（倍数乘到体系脚本的数值上，其余照抄）：

| 字段 | 含义 |
| --- | --- |
| `values` | 连段内（不分内外的效果就是数值本身）的倍数，按档 |
| `values_out` | 连段外的倍数；导出为连段外数值 `values_out`。并入项按所并入效果的连段内外比例 |
| `family` | 「连段内」的判定：`combo_family`、`recent_entry`、`recent_dodge` 全部成立时取 `values`，否则取 `values_out` |
| `window_family`、`window_out` | 这条效果给的增益窗口只在该连段族里全额生效，族外 × `window_out`；溢出窗口族外为 0 |
| `overflow_base` | 溢出按定值手法的主包基线折算（× 平衡模型的基线输出）；带这个字段的效果溢出时只加成直击，每次单独计时、可以叠加 |
| `variants` | 按关键部件分的变体：`form`（刀式）、`requires_traits`（刀条词条）或 `requires_improvements`（改造 key 前缀，装着其中之一）加上同样的字段。配装装着变体的部件时用变体，都不符合时用效果本身（体系第一套配装） |

模组按玩家的当前连段族切换连段内外的数值（`engine/Families`），属性类的同时改写属性修饰。

## 体系脚本的导出数据

体系脚本在文档生成代码之后定义下列变量，`export.py` 读取它们；没有定义的体系不导出。火焰（`gen_fire.py`）是第一个完整的样板，纹饰（`gen_trim.py`）目前只导出通用防御。

| 变量 | 内容 |
| --- | --- |
| `EFFECTS` | 效果表，导出为 `data/sdbf_dlc3_tetra/dlc3/effects/<体系>.json`，字段见下 |
| `CONS` | 施工表 `C` 每一行的改造 key、`desc`（只写机制）、可选的 `name`、`cells`（某档手写用料）、`tribulation`（渡劫成功率）、`variants`（同一改造的几种配方：每种一个改造，key 加 `_后缀`，配方物品放在最后一格）、`schematic_slots`（原理图只开在这些模块槽，例如护心镜只装胸甲）。配装位一栏的括注（例如「甲片强化（胸甲）」）导出时去掉。`export.py` 直接解析 `C` 的用料文字：「＋」分格，「X或Y」同一格可选，「……，或……」整组替换；纹样「同 II ＋ X」为 II 档施工料加 X 作着色，没写着色的档用 `gen_trim.COLORING` 的同档着色；其他改造的「同 II ＋ X」为 II 档用料加 X，超过 3 格时 X 顶替最后一格。一张原理图最多 3 格（Tetra 工作台的上限） |
| `CONSTRUCTIONS` | 不在 `C` 表里或一行写了两种改造时手写（`improvement` 另写改造自带的部件属性，例如 `durabilityMultiplier`、`integrity`）：`key`、`name`、`slot`（`edge`、`core`、`fuller`、`hone`、`charm`、`form`、`trim`、`plate`、`armor_socket`、`seal`）、`desc`、`tiers`（档 → 每格可选的 `(用料, 数量)`）。每档一张原理图，锤等级按用料的最高子档取 `hammer_level` |
| `HONES`、`HONE_LEVELS` | 打磨线（Tetra 打磨机制，`hone: true`）与 I–V 级用料（一种料写 `(名称, 数量)`，几格写格的列表）；每级要求上一级，最低一级（通常为 I 级，渊海从 II 级起）要求还没有这条线；`requires` 另要求刀上已有某项改造 |
| `FORMS`、`FORM_TRAIT`、`FORM_ITEM` | 刀式（猎首的凶器）：刀条上的一组改造（`dlc3_form`），不分档，原理图只放 `FORM_ITEM`，只在刀条材料带 `FORM_TRAIT` 词条时出现；效果用 `params.form` 认选定的刀式，`default_form` 为没选时的刀式 |
| `ACCESSORY` | 模块化饰品（一件或几件的列表）：物品 ID、饰品位、模块槽与变体；变体的 `tier` 写成 Tetra 效果 `dlc3_tier`，`stage` 只定锤等级（不定饰品档），另可带 `attributes`（Tetra 属性，独立饰品由 Tetra JS 直接给）、`effects`（Tetra 效果）、`desc`。模块写 `per_variant` 时每个变体一张原理图（同一首料分几档的插件、试剂、咒魂），`from_main_sockets`（比例）按主包刀镡镶嵌材料生成变体、属性乘比例（手镯）。变体自带档时按自己的档结算，否则按饰品的档。`modules` 的第一项是必装的底座，`name`（英文取 `EN`）另写成它的 `item_name`，即游戏里显示的物品名。物品、模块槽与默认模块由内容包 `startup_scripts` 用 Tetra JS 注册，成品配方取物品的默认实例 |
| `RIFT` | 裂隙挑战（`gen_rift.py`）：裂隙珍珠的核心（变体带 `dlc3_tier` 与次数上限 `dlc3_rift_cap`）、稳定器（按用料平均硬度换算，写成 `dlc3_rift_stab_*`）、深度探针（按材料类别的材料模块，`dlc3_rift_probe`）、坚冰之炬（占探针位）与超频 I–V（核心上的改造，逐级要求上一级）；地区、怪池、逐波加成与奖励写进 `data/sdbf_dlc3_tetra/dlc3/rift.json`，由模组的 `rift` 包读取。珍珠由内容包 `startup_scripts/rift.js` 用 Tetra JS 注册 |
| `ITEMS` | 用料中文名 → 物品 ID（`#` 开头为标签）。导出先按材料词条表与主包材料自动对上名称，再用 `items.py` 的共用表与各体系的 `ITEMS` 补齐 |
| `EN` | 改造、饰品与模块的英文名称和说明 |

条件（`conditions`）：target_burning、target_mark、player_resource、crouching、rank、in_water_or_rain、target_airborne、player_airborne、low_health、night、boss、not_boss、on_cooldown、any、source_melee、sa_recent、target_effects（目标身上至少几种列出的状态）、health_above（玩家生命不低于最大生命的比例）、chance_attribute（按玩家属性值 × `scale` 的概率成立，例如暴击率）、recent_kill、recent_dodge（上一次击杀、闪避成功在 `seconds` 秒内）、recent_entry（本玩家上一次在 `entry` 入口命中在 `seconds` 秒内）、food_level（饥饿值不低于 `min`）、nearby_enemies（目标 `radius` 格内的敌人含目标不少于 `min`）、target_far（命中距离不小于触及 × `fraction`）、durability_above（主手刀耐久比例）、moved_recently（前 `seconds` 秒内移动过 `blocks` 格）、target_last_attacker（目标是 `seconds` 秒内最近打过本玩家的敌人）、recent_hostile_hit、has_shield（DLC 吸收护盾还在）、hp_after_hit_below（这次受伤后生命低于 `below`，E17 用）、target_within（目标在 `radius` 格内）、light_below（玩家所在位置的光照低于 `level`）、solo_enemy（玩家 `radius` 格内恰好只有一个敌人，每秒判一次）、combo_family（当前连段族属于 `families` 之一；带 `seconds` 时为这些族的招式在 `seconds` 秒内出过，连段族见触发入口分配表第 1 节）、recent_effect（效果 `id` 在 `seconds` 秒内生效过）。并入项带条件时，条件在生效时判定，不满足就不计它的数值和 `merge_params`。

材料词条表里写「附直觉」的词条，导出时在同一部件多一个功能词条 `intuition`（直觉）。

**效果字段。** `id`、`name`；`source`：`(类型, key[, 件数])`，类型为 `trait`（材料词条）、`improvement`（改造 key 前缀，可给几个 key）、`item`（饰品物品；`物品#变体 key` 为装着某个模块变体时，例如动力核心的电机）、`set`（纹样，`*` 为任何纹样）；`slots`（材料词条限定配装位）；`share`；`defensive`；`entry`（入口，没有时为常驻）；`cooldown`（秒）；`first_hit_only`（默认是）；`kind`；`params`；`conditions`；`merge_into`（并入的效果 id，几个时用逗号分隔，并入配装里有的那一个）；`values`（1–4 档的数值，单位同文档：× B、比例或属性点数）。

**原语（`kind`）与常用参数。**

| 原语 | 作用与参数 |
| --- | --- |
| `derived_damage` | 派生伤害。`damage_type`、`settle`、`aoe_radius`／`aoe_max`／`aoe_ratio`、`ticks`／`interval`、`consume_resource`／`resource_max`、`consume_mark`／`mark_max`、`scale_by_mark`（`id`、`max`：按标记层数缩放、不消耗）、`line`（`length`、`max`、`falloff`：沿视线穿透）、`side_blades`／`parallel_blades`／`side_ratio`（前方的副刃）、`madness`（给目标叠 SenDims 发狂值） |
| `mark_dot` | 带标记期间的持续掉血：`mark`、`interval`、`damage_type`、`first_effects`（第一跳施加的状态效果） |
| `hone_progress` | 主手 Tetra 物品的打磨进度 + 上限 × 数值，不超过上限 |
| `next_hit` | 下一击加成：`window` 秒内的下一次有效近战直击 ×(1 + 数值)，用后即失；`lift`（空中时向上速度）、`capped` |
| `guard` | `window` 秒内只减下一次敌对直接伤害 × 数值；不同效果的各自独立 |
| `periodic_shield` | 每 `interval` 秒一次吸收护盾（最大生命 × 数值），持续到下一次 |
| `scavenge`、`xp_repair`、`looting_chance` | 功能类：本人直击击杀的普通掉落进背包；击杀掉落经验时取最多 2 点修主手刀；击杀时按 `chance` 抢夺 + 数值 |
| `active` | 主动技能键：`active: true`，`params.action` 选处理器（`sands_of_time`：记录 `window` 秒受到的敌对伤害，结束时回复一半，最多最大生命 × 数值；`cleanse`：同下；`petrify`：石化 `window` 秒，受到的伤害 × (1 − 数值)，移速降低 `slow_percent`%） |
| `cleanse` | 清除玩家一种有害状态（等级最高的，同级取剩余时间最长的）；没有可清的不生效 |
| `attribute_window` | 临时属性：`attribute`、`operation`、`duration`；最大生命变小时当前生命按比例截断 |
| `retaliate_heal` | 命中最近一次敌对近战伤害的攻击者时，回复那次伤害 × 数值（`window` 秒内） |
| `gain_on_eat` | 进食时按恢复的饥饿值 × 数值加资源（`gain_resource`），配装的「资源.eat_bonus」修正再乘 (1 + 修正) |
| `periodic_heal` | 每 `interval` 秒回复最大生命 × 数值；`min_resource`（资源不少于）、`cost`、`no_damage_seconds`（这么多秒内没受过伤才回复） |
| `night_vision` | 功能类：常驻夜视；`light_below` 时只在光照低于它时给 |
| `periodic_block` | 每隔数值（秒）完全格挡一次敌对直接伤害 |
| `heal_penalty` | 受到的治疗 × (1 − 数值) |
| `effect_shorten` | 有害状态 `effect` 加到玩家身上之前，持续时间 × (1 − 数值)（十字吊坠） |
| `piglin_neutral` | 功能类：猪灵视作穿着金甲（不把玩家选作目标，已被激怒的除外） |
| `water_affinity` | 玩家在水中时续水下呼吸与夜视 |
| `buff_window` | 全伤害增益窗口。`duration`、`display`、`consume_resource`（开启时耗尽该资源）、`drain`（`percent`、`interval`、`floor`：期间扣生命，降到下限时结束）、`charge_floor`（下一次 SA 的蓄力下限） |
| `mark` | 只施加标记（`apply_mark`） |
| `sa_followup` | 贯虹：同一次 SA 首个命中之后的命中增伤 × c²（见模组 `ChargeTracker`） |
| `attribute` | 属性修饰。`attribute`、`operation` |
| `defense` | 承伤减免。`categories`：fire、cold、lightning、poison（中毒、凋零与 DLC 毒素）、physical（近战、投射物与爆炸）、magic、holy、projectile、melee、fall、dot、hostile、all；`after_hit_seconds` 只在受击后这么多秒内生效；`per_attacker_effect`（按攻击者身上的状态种数计）；`per_resource`（`id`、`max`：按玩家资源层数计）；也可带 `conditions` 与 `cost` |
| `conditional_bonus` | 条件满足时的全伤害加成（例如持有熔火、目标在冻态）；`direct_only` 只加直击；`per_effect`（`effects`、`max`：按目标身上的状态种数计）；`scale_by_enchant`（`id`、`max`：按主手刀某附魔等级折算）、`scale_by_curse_count`（按诅咒附魔种数折算）、`scale_by_enchant_count`（按普通附魔种数折算的满值种数） |
| `modifier` | 改别的效果或资源的参数：`target`、`param`（`ignite_seconds`、`resource_duration`、`resource_max`、`eat_bonus`、`fe_cost`、`duration`、`keep_on_consume`）、`add`（× 数值） |
| `armor_shred` | 目标护甲 − 数值：`duration`、`interval`（同一目标多久刷新一次）、`cap`、`overflow_ratio`（超上限的部分折成直击增伤） |
| `merge_hit` | 并入命中：这一击 ×(1 + 数值)；`capped` 时超出单次上限的部分转为全伤害窗口；`random_range`（增伤乘区间内随机数）、`self_vulnerable`（`value`、`seconds`：之后自己受到的敌对直接伤害提高，不叠加）；可带 `cost` |
| `shield`、`heal`、`self_damage`、`vulnerable`、`mark`、`resource` | 见 `mod` 的 `effect/EffectKinds.java` |

通用参数：`item_cost`（`item`、`amount`：从背包扣物品）、`slow`（`percent`、`seconds`：DLC 状态效果「移速降低」，每级 −1%，首领不吃）、`knockback_target`（只击退主目标）、`delay`（第一跳推迟的刻数）、`retarget`（延迟期间目标死亡时改打这么多格内最近的敌人）、`visual`（`crystal`：晶柱粒子）、`cap_group` 与 `group_cap`（功能类全身上限：同组合计超出时按比例压回）、`cost`（`id`、`amount`：付玩家资源的固定层数，付不起不生效；`defer` 推迟到下一击再付；配装有「资源.fe_cost」时另扣刀上的 FE）、`food_cost`（扣饥饿值）、`split`（`damage_type`、`ratio`：一部分换成另一种伤害类型）、`visual`（`sword`：剑影粒子；`vex`：恼鬼）、`ignore_iframes`（命中前清掉目标的受击无敌时间，首领除外）、`xp_cost`（扣经验点，不够不生效）、`cap_value`（并入后的数值上限）、`gain_resource`（`id`、`amount`、`max`、`duration`、`interval`（tick，两次加层的最短间隔，间隔内只续时间）、`persistent`、`clear`、`display`）、`apply_mark`（`id`、`stacks`、`max`、`duration`、`interval` 按目标限速、`exclusive` 同一玩家最多标几个目标、`clear`、`on_full` 叠满转成另一标记并可定身、`apply_effects` 施加时附带状态效果）、`ignite_seconds`、`self_damage`（`percent`、`floor`、`of`：`current` 按当前生命）、`apply_effects`（施加状态效果：`effect`、`amplifier`、`seconds`、`interval` 同一目标限速）、`spray_effects`（`radius`、`count`、`effects`：主目标和周围敌人）、`spread_mark`（`apply_mark` 的写法加 `radius`、`count`：把标记传给附近敌人）、`gain_action_power`（`percent_max`、`interval`）、`levitate`、`knockback`、`visual`（`lightning`）、`scale_by_charge`、`once_per_sa`、`merge_params`（并入时合进目标效果的参数）、`host_if_absent`（目标效果不在时顺位成目标）、`requires_traits`（这些词条都在配装里才生效）、`requires_improvements`（装着这些改造之一才生效，按 key 前缀）、`arm_seconds`（入口时上膛，时限内满足条件的下一次直击生效）、`also_entries`（另挂到这些入口）、`after`（这些效果生效后接着触发）、`per_level`（打磨线：档取 min(等级, 4)，数值 × 等级）、`requires_items`（饰品位上戴着这些物品或「物品#变体」之一时才生效，末尾 `*` 为前缀）、`curse_layer`（诅咒层：每个来源算一层）、`curse_scale`（`base`、`per`：数值与份额 ×（base ＋ per × 诅咒层数）÷ base）、`single_per_body`（护甲镶嵌的「一枚生效」：输出项不分种类共用一个位置，只认头盔、胸甲、护腿、靴子顺序的第一件；防御项只是同一种不叠加）。靴子两只合算一件，每只的数值、份额与套装件数按一半计。

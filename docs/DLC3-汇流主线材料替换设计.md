# DLC3 汇流主线材料替换设计

**状态　已审核并实装。** 本轮采用 6 处部件材料替换、7 张 Tetra 原理图换料、2 张工作台配方换料。按首次能做成部件或改造的难度计，1.x 有 5 项，2.x 有 7 项，3.x 有 3 项。材料名称、部位和旧配方取自主包 `489a11ec` 与 DLC3 `79b8548` 所在工作区。配方数量按每次施工或合成计算。[主包 28 种材料的子档、属性与来源](https://github.com/Tonywww2/SenDims-BanForges-ModPack/blob/489a11ec305581da0bc8e7d9efa44ed5b2902eb0/docs/development/Confluence-Tetra材料-2026-12-09.md) · [DLC3 现行部件词条表](../mod/src/generated/resources/data/sdbf_dlc3_tetra/dlc3/material_traits.json)

## 金属、雷霆与贯虹的部件材料

每行只迁移一个部位的一条 DLC 词条。新材料沿用主包的硬度、密度、完整度与原生属性。比如铂金做刀条有游侠 I，做刀柄时仍按主包的铂金刀柄处理。下表列出实装后的分工。

| 难度 | 原材料 → 建议的新材料 | 部位与词条 | 配装取舍 |
| --- | --- | --- | --- |
| 1.1.2 | 镍 `nickel` → 钨 `tungsten` | 刀柄 · 坚锋 I | 钨柄自带 0.25 护甲，适合早期近战。镍的刀鞘、刀镡仍提供坚锋 I。钨按主包的 `#forge:ingots/tungsten` 识别。 |
| 1.1.3 | 青铜 `bronze` → 铂金 `platinum` | 刀条 · 游侠 I | 深境一层的铂金让探索玩家用 A 系收尾打群怪，同时获得材料自带的经验收益。铜刀条已能取得游侠 I，玩家开局就有这条路线。青铜的柄、鞘、镡继续承担坚锋。 |
| 1.2.4 | 辉蓝晶锭 `veridium` → 月球陨铁 `meteorite` | 刀镡 · 坚锋 I | 月球陨石坑给近战与魔法混搭多一种刀镡选择。陨铁本身有 1 点魔法穿透，坚锋只计刀镡的一份。辉蓝晶的刀柄、刀鞘仍可选。用料为 `confluence:meteorite_ingot`，4.1 的异化陨铁继续用于后期磁场施工。 |
| 2.1.0 | 震动合金 `vibrant_alloy_ingot` → 钴 `cobalt` | 刀镡 · 雷鸣 II | 砸祭坛后可走采矿路线。钴镡给行动力恢复，雷鸣在现有唤雷结算中贡献刀镡的一份。震动合金刀条仍能提供唤雷 II，刀柄和刀鞘仍有雷鸣 II。 |
| 2.1.2 | 耐热金属 `calorite` → 精金 `adamantite` | 刀条 · 游侠 II | 精金的 1 点护甲配合 A 系群战，给偏好站场的玩家一条矿物路线。耐热金属的柄、鞘、镡继续服务火焰配装。 |
| 2.1.2 | 逻辑导向零件 `logic_director` → 钛金 `titanium` | 刀条 · 贯虹 II | 钛金自带 1% 闪避，适合喜欢闪避与多段 SA 的玩家。贯虹仍从 SA 首次有效命中计，闪避本身不触发贯虹。逻辑导向的柄、鞘、镡仍有蓄势 II。 |

这三条 2.x 路线可以分别成型。钴镡可以配震动合金刀条走雷系，也能和精金或钛金刀条混搭。精金与钛金竞争同一刀条位，玩家需要在 A 系群战和多段 SA 之间取舍。所有词条均沿用原档位和部位份额。贯虹在首次有效命中后开启 8 tick 窗口，只加成同一次 SA 的后续有效命中。[金属体系](DLC3-金属刀身与刀鞘重芯体系设计.md) · [雷霆体系](DLC3-雷霆体系设计.md) · [贯虹体系](DLC3-贯虹蓄力体系设计.md) · [主包汇流材料注册](https://github.com/Tonywww2/SenDims-BanForges-ModPack/blob/489a11ec305581da0bc8e7d9efa44ed5b2902eb0/kubejs/server_scripts/tetra/confluence_tetras.js)

## 物理、活体与晶石

| 改造 | 原料替换 | 拟定完整配方 | 玩家从哪里取得 |
| --- | --- | --- | --- |
| 重甲杀手 I · 刃形 | 骨头 ×1 → 坚固化石 ×1 | 坚固化石 ×1 ＋ 线 ×1 ＋ 铁木锭 ×2 | 用提炼机处理沙漠化石，暮色拿到铁木后装配。适合想尽早针对重甲怪的玩家。 |
| 活体刃 I · 刃形 | 骨头 ×1 → 组织样本 ×1 | 生牛头人肉 ×2 ＋ 组织样本 ×1 ＋ 线 ×1 | 1.1.4 克苏鲁之脑的战利品搭配暮色肉材。想用活体刃的玩家有理由去猩红挑战首领，另一条重甲路线可以靠采集完成。 |
| 晶柱 II · 鞘芯 | 紫水晶块 ×1 → 水晶碎块 ×2 | 幽光紫水晶 ×2 ＋ 水晶碎块 ×2 | 2.1.0 在深境二层神圣之地收集碎块，2.2 取得幽光紫水晶后装配。让深境的采集物用于空中连段收尾。 |

坚固化石和水晶碎块在这里都只作施工消耗。拿化石做重甲杀手，成品只获得原改造的升龙斩效果。想取得化石的护甲和韧性，玩家仍要把化石用作实际部件。物品分别为 `confluence:sturdy_fossil`、`confluence:tissue_sample`、`confluence:crystal_shards`。[重甲杀手 I 原图](../mod/src/generated/resources/data/tetra/schematics/slashblade/dlc3_edge/armor_killer_1.json) · [活体刃 I 原图](../mod/src/generated/resources/data/tetra/schematics/slashblade/dlc3_edge/living_blade_1.json) · [晶柱 II 原图](../mod/src/generated/resources/data/tetra/schematics/slashblade/dlc3_core/crystal_pillar_2.json)

## 机械与火焰

| 改造 | 原料替换 | 拟定完整配方 | 玩家为什么选它 |
| --- | --- | --- | --- |
| 链锯刃 II · 刃形 | 钢齿轮 ×2 → 力量之魂 ×1 | 墨丘利耐火结构组件 ×1 ＋ 力量之魂 ×1 | 毁灭者的魂用于 C 系链锯。钢齿轮在链锯刃 I 仍有用途。 |
| 推进器 II · 鞘芯 | 下界合金锭 ×1 → 视域之魂 ×1 | 墨丘利耐火结构组件 ×1 ＋ 视域之魂 ×1 ＋ 天蓝境云 ×1 | 双子魔眼的魂用于闪避后追击。只做推进器的玩家只需这一种魂。 |
| 火焰法术石 II · 护甲镶嵌 | 烈焰粉 ×1 → 狱石锭 ×1 | 熔渣锭 ×1 ＋ 狱石锭 ×1 | 1.3.2 在下界用地狱熔炉炼狱石，2.2.2 取得熔渣锭后装配。把狱石用于防具，避免给高频刀击再叠一层固定火伤。 |

两种机械魂均为 2.1.2 材料，机械改造 II 仍需 2.2.4 的墨丘利耐火结构组件。只做一件消耗一枚魂，同时做刀刃和刀鞘才需要各一枚。两种魂和狱石只在施工时扣除。物品分别为 `confluence:soul_of_might`、`confluence:soul_of_sight`、`confluence:hellstone_ingot`。[链锯刃 II 原图](../mod/src/generated/resources/data/tetra/schematics/slashblade/dlc3_edge/chain_edge_2.json) · [推进器 II 原图](../mod/src/generated/resources/data/tetra/schematics/slashblade/dlc3_core/thruster_2.json) · [火焰法术石 II 原图](../mod/src/generated/resources/data/tetra/schematics/armor/dlc3_armor_socket/fire_spellstone_2.json)

## 磁场双极与风之力

| 成品 | 原料替换 | 拟定完整配方 | 阶段与数量 |
| --- | --- | --- | --- |
| 绯赤磁钕锭 · 北极 | 铜锭 ×4 → 猩红矿锭 ×2 | 铌钛合金电磁铁 ×1 ＋ 猩红矿锭 ×2 ＋ 红石块 ×1 → 绯赤磁钕锭 ×4 | 1.1.4 深境一层的猩红矿，在 3.1 有第二个用途。 |
| 蔚蓝磁钕锭 · 南极 | 铁锭 ×4 → 魔矿锭 ×2 | 铌钛合金电磁铁 ×1 ＋ 魔矿锭 ×2 ＋ 紫晶石 ×2 → 蔚蓝磁钕锭 ×4 | 同取 1.1.4 深境一层腐化区的矿。紫晶石指天境的 `aether:zanite_gemstone`。 |
| 风控 III · 鞘芯 | 风锻板 ×2 → 飞翔之魂 ×2 | 怒涛海皇锭 ×1 ＋ 飞翔之魂 ×2 | 3.1.1 小行星带飞龙掉魂，黄蜂领域也能取得。保留 3.1.3 怒涛海皇锭，先拿到魂的玩家可为风控预留两枚。 |

磁场两极都由 3.1 铌钛合金电磁铁决定成形时间。新矿用量定为每炉 2 锭、产出 4 锭，兼修两极各做一炉就有各 4 锭，不必为大量早期矿石折返深境。风控只取两枚魂，让本轮掉落还能留给翅膀。三种原料分别为 `confluence:crimtane_ingot`、`confluence:demonite_ingot`、`confluence:soul_of_flight`。[磁钕锭现行配方](../pack/kubejs/contentpacks/sdbf_dlc3_tetra/server_scripts/recipes/registered_items.js) · [风控 III 原图](../mod/src/generated/resources/data/tetra/schematics/slashblade/dlc3_core/wind_control_3.json) · [主包飞翔之魂来源与翅膀用途](https://github.com/Tonywww2/SenDims-BanForges-ModPack/blob/489a11ec305581da0bc8e7d9efa44ed5b2902eb0/docs/development/Confluence-饰品与掉落-2026-12-09.md)

## 实装验收

- **材料切换。** 预发布版本直接替换六个部位的材料映射与对应升格原理图。七张 Tetra 原理图和两张工作台配方沿用现有标识，按表消耗新原料。
- **主要平衡风险来自新材料的原生属性。** 优先对照同子档的辉蓝晶镡与陨铁镡、震动合金镡与钴镡、逻辑导向刀条与钛金刀条。用相同精炼与改造，分别比较直接近战、A 系收尾唤雷、多段 SA 的首击与后续命中。每项应只出现表列部位的一份词条。用魂装配的改造还应单独验证不会把魂的部件属性计入成品。
- **早期配装优先。** 首领魂集中在自选机械改造，1.x 的通用刀条、刀柄和 2.x 的矿物刀条可以靠采矿成型。红蓝宝石已由主包统一，且各自带固定元素伤害，本轮把元素材料的用量放在原理图里。幽灵锭、蘑菇矿锭、恐惧之魂等来源未接通的材料继续留待主线开放。[深境一层任务](https://github.com/Tonywww2/SenDims-BanForges-ModPack/blob/489a11ec305581da0bc8e7d9efa44ed5b2902eb0/config/ftbquests/quests/chapters/deep_1.snbt) · [深境二层任务](https://github.com/Tonywww2/SenDims-BanForges-ModPack/blob/489a11ec305581da0bc8e7d9efa44ed5b2902eb0/config/ftbquests/quests/chapters/deep_2.snbt)

**本轮进度　15/15 项实装。**

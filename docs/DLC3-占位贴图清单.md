# DLC3 贴图清单

2026-12-11 更新。DLC3 共 60 张原生像素贴图，其中独立物品 15 张、Tetra 模块 36 张、状态图标 9 张。下表中的路径相对于 `mod/src/main/resources/assets/sdbf_dlc3_tetra/textures/`。

## 独立物品（15 张，16×16）

绯赤和蔚蓝磁钕锭共用锭形，分别使用暖红和冷蓝色。四级能量供应同时通过颜色和液位区分。

| 贴图 | 用途 |
| --- | --- |
| `item/azure_neodymium_ingot.png` | 蔚蓝磁钕锭 |
| `item/charged_whetstone.png` | 储能磨刀石 |
| `item/energy_supply_1.png` | 能量供应 I |
| `item/energy_supply_2.png` | 能量供应 II |
| `item/energy_supply_3.png` | 能量供应 III |
| `item/energy_supply_4.png` | 能量供应 IV |
| `item/frost_torch.png` | 坚冰之炬 |
| `item/overflow_stone.png` | 溢出磨石 |
| `item/paper_core_rod.png` | 纸芯杆 |
| `item/rift_shard.png` | 裂隙残片 |
| `item/scarlet_neodymium_ingot.png` | 绯赤磁钕锭 |
| `item/scorched_planks.png` | 焦木板 |
| `item/swap_tool.png` | 可换头工具 |
| `item/whetstone_1.png` | 磨刀石 I |
| `item/whetstone_2.png` | 磨刀石 II |

## 模块化饰品与裂隙珍珠（36 张，16×16）

12 件饰品和裂隙珍珠采用分层绘制，所有模块都按成品坐标对齐。各材料变体共用对应的模块纹理。裂隙珍珠的深度探针与坚冰之炬共用一个槽位，探针使用灰阶贴图，供 Tetra 按材料着色。

DLC 材料沿用 Tetra 自带的材料纹理和染色机制。饰品位 `forge_heart` 和 `hex_ring` 分别使用 Curios 的 `empty_charm_slot` 和 `empty_ring_slot`。

| 贴图 | 用途 |
| --- | --- |
| `item/alchemy_ring/band.png` | 炼金戒指：戒坯 |
| `item/alchemy_ring/defense.png` | 炼金戒指：防御试剂 |
| `item/alchemy_ring/offense.png` | 炼金戒指：输出试剂 |
| `item/bracelet/band.png` | 手镯：镯身 |
| `item/bracelet/gem.png` | 手镯：镶嵌 |
| `item/cataclysm_heart/base.png` | 灾变之心：基座 |
| `item/cataclysm_heart/defense.png` | 灾变之心：防御插件 |
| `item/cataclysm_heart/offense.png` | 灾变之心：输出插件 |
| `item/crown/band.png` | 皇冠：冠圈 |
| `item/crown/jewel.png` | 皇冠：冠饰 |
| `item/cursed_ring/band.png` | 诅咒戒指：戒坯 |
| `item/cursed_ring/curse_a.png` | 诅咒戒指：诅咒 |
| `item/cursed_ring/curse_b.png` | 诅咒戒指：诅咒 |
| `item/cursed_ring/soul.png` | 诅咒戒指：咒魂 |
| `item/glove/knuckle.png` | 模块化手套：指节 |
| `item/glove/palm.png` | 模块化手套：手掌 |
| `item/living_core/digester.png` | 活体核心：消化器 |
| `item/living_core/serum.png` | 活体核心：血清槽 |
| `item/living_core/shell.png` | 活体核心：外壳 |
| `item/molten_heart/conduit.png` | 熔火之心：导管 |
| `item/molten_heart/core.png` | 熔火之心：火芯 |
| `item/molten_heart/shell.png` | 熔火之心：外壳 |
| `item/necklace/cord.png` | 项链：绳 |
| `item/necklace/pendant.png` | 项链：吊坠 |
| `item/necklace/plate.png` | 项链：章片 |
| `item/power_core/shell.png` | 动力核心：外壳 |
| `item/power_core/source.png` | 动力核心：动力源 |
| `item/rift_pearl/core.png` | 裂隙珍珠：核心 |
| `item/rift_pearl/probe/default.png` | 裂隙珍珠：深度探针（按材料着色） |
| `item/rift_pearl/stabilizer.png` | 裂隙珍珠：稳定器 |
| `item/rift_pearl/torch.png` | 裂隙珍珠：坚冰之炬 |
| `item/toxin_vial/bottle.png` | 毒素瓶：瓶身 |
| `item/toxin_vial/core.png` | 毒素瓶：毒芯 |
| `item/toxin_vial/stopper.png` | 毒素瓶：瓶塞 |
| `item/wader_boots/shell.png` | 阻力靴：靴身 |
| `item/wader_boots/sole.png` | 阻力靴：靴底 |

## 状态效果图标（9 张，18×18）

| 贴图 | 用途 |
| --- | --- |
| `mob_effect/assist_reserve.png` | 援击储备 |
| `mob_effect/molten.png` | 熔火 |
| `mob_effect/nutrient.png` | 营养 |
| `mob_effect/overflow_window.png` | 余焰窗口 |
| `mob_effect/power.png` | 动力 |
| `mob_effect/slowdown.png` | 移速降低 |
| `mob_effect/soul_flame.png` | 魂焰 |
| `mob_effect/soul_token.png` | 招魂凭证 |
| `mob_effect/vitalize.png` | 活化 |

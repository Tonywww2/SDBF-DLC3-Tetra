# DLC3 材料迁移总表

逐条对照《锻造之旅》本地材料索引的 804 个脚本定义和 23 个 JSON，共 827 项。表中编号按原索引顺序。首列链接到原脚本或数据。末列给出实际的 DLC3 设计归属。相同物品在多个槽位或文件中出现时，各来源单独登记，游戏端同一成品和同类效果按相应体系统一结算。 [原材料索引](dzzl-tetra/02-材料索引.md) · [设计进度](DLC3-设计进度.md)

2026-12-02：体系修订完成后，各项的最终处理（保留、归并、转给其他体系、取消）见末列所链文档的「原材料定义的去向」表。

| 处置 | 数量 | 说明 |
| --- | ---: | --- |
| 沿用 | 776 | 在原槽位或明确的 DLC3 替代位已有设计 |
| 补设计 | 44 | 本轮补齐独立部件、同源改造或插件落点 |
| 原效果部分待核 | 1 | 明路巨兽证印的材料和减伤已有方案，额外状态等待原版定义 |
| 排除生存 | 6 | 原包隐藏定义或测试工件，保留来源说明 |

## 原包隐藏定义和测试工件

结构方块脚本与 JSON 的测试材料沿独立验收环境使用。三个基岩覆盖属于原包禁用项，实际下界之星合金依独立生存配方。隐藏村民输入缺少玩法定义。以下材料表以原源码来源区分这些覆盖项。 [原基岩覆盖](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/disabled.js:1>) · [独立工作台工序](DLC3-可换采集工具与工坊接口设计.md)


## armor_socket

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 1 | [`armor_socket/dark_atrium_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_1.js:2>) | `born_in_chaos_v1:dark_atrium` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 2 | [`armor_socket/bone_heart_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_1.js:15>) | `born_in_chaos_v1:bone_heart` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 3 | [`armor_socket/phantom_powder_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_1.js:28>) | `born_in_chaos_v1:phantom_powder` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 4 | [`armor_socket/sea_terror_eye_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_1.js:41>) | `born_in_chaos_v1:sea_terror_eye` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 5 | [`armor_socket/life_crystal_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_2.js:2>) | `pasterdream:life_crystal` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 6 | [`armor_socket/duke_coin_curio_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_2.js:15>) | `pasterdream:duke_coin_curio` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 7 | [`armor_socket/heart_crystal_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_3.js:2>) | `thermal_shock:heart_crystal` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 8 | [`armor_socket/envy_gem_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_3.js:15>) | `sodom_expansion:envy_gem` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |

## armor_socket_special

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 9 | [`armor_socket_special/pristine_emerald_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_1.js:54>) | `tetra:pristine_emerald` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 10 | [`armor_socket_special/adventure_charm_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_1.js:67>) | `enigmaticaddons:adventure_charm` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 11 | [`armor_socket_special/berserk_charm_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_2.js:28>) | `enigmaticlegacy:berserk_charm` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 12 | [`armor_socket_special/telecore_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_2.js:41>) | `alexscaves:telecore` | 沿用 | [磁场体系设计](DLC3-磁场体系设计.md) |
| 13 | [`armor_socket_special/monster_charm_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_2.js:54>) | `enigmaticlegacy:monster_charm` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 14 | [`armor_socket_special/bloodstone_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_3.js:29>) | `thermal_shock:bloodstone` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 15 | [`armor_socket_special/bismuth_armor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/socket_3.js:42>) | `thermal_shock:bismuth` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |

## bone

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 16 | [雪人的角](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage1_bone.js:3>) | `kubejs:frost_eehemothhorn` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 17 | [不朽之骨](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage1_bone.js:22>) | `eeeabsmobs:immortal_bone` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 18 | [`bone/kraken_tooth`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage1_bone.js:40>) | `block_factorys_bosses:kraken_tooth` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 19 | [`bone/chimera_claw`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage1_bone.js:61>) | `dodosmobs:chimera_claw` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 20 | [`bone/dragon_bone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage1_bone.js:80>) | `block_factorys_bosses:dragon_bone` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 21 | [`bone/fangofthe_hound_leader`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage1_bone.js:99>) | `born_in_chaos_v1:fangofthe_hound_leader` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 22 | [`bone/koboleton_bone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage1_bone.js:118>) | `cataclysm:koboleton_bone` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 23 | [`bone/lifestealer_bone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage1_bone.js:137>) | `born_in_chaos_v1:lifestealer_bone` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 24 | [`bone/nightmare_claw`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage1_bone.js:159>) | `born_in_chaos_v1:nightmare_claw` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 25 | [`bone/sea_terror_eye`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage1_bone.js:182>) | `born_in_chaos_v1:sea_terror_eye` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 26 | [`bone/spider_mandible`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage1_bone.js:200>) | `born_in_chaos_v1:spider_mandible` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 27 | [`bone/brute_tusk`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage2_bone.js:3>) | `undergarden:brute_tusk` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 28 | [`bone/corrodent_teeth`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage2_bone.js:23>) | `alexscaves:corrodent_teeth` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 29 | [`bone/dinosaur_bone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage2_bone.js:43>) | `legendary_monsters:dinosaur_bone` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 30 | [`bone/withered_bone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage2_bone.js:62>) | `legendary_monsters:withered_bone` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 31 | [`bone/withered_horn`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage2_bone.js:81>) | `legendary_monsters:withered_horn` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 32 | [污浊骨头](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage3_bone.js:3>) | `radiation_zone_reborn:radiated_bone` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 33 | [鼠牙](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage3_bone.js:21>) | `radiation_zone_reborn:rat_tooth` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 34 | [`bone/arc_fang`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage3_bone.js:40>) | `jerotesvillage:arc_fang` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 35 | [`bone/giant_monster_horn`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage3_bone.js:62>) | `jerotesvillage:giant_monster_horn` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 36 | [`bone/heavy_bone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage3_bone.js:82>) | `alexscaves:heavy_bone` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 37 | [`bone/lurker_spine`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage3_bone.js:104>) | `unusualend:lurker_spine` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 38 | [`bone/rust_beetle_mandible`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage3_bone.js:125>) | `jerotesvillage:rust_beetle_mandible` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 39 | [`bone/sinker_tooth`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage3_bone.js:144>) | `outer_end:sinker_tooth` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 40 | [`bone/beetle_claw`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/bone/stage3_bone.js:165>) | `thermal_shock:beetle_claw` | 沿用 | [贯虹蓄力体系设计](DLC3-贯虹蓄力体系设计.md) |

## fabric

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 41 | [`fabric/cotton`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fabric/stage1_fabric.js:3>) | `pasterdream:cotton` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 42 | [`fabric/fabric`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fabric/stage1_fabric.js:25>) | `pasterdream:fabric` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 43 | [`fabric/dark_tatters`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fabric/stage2_fabric.js:3>) | `alexscaves:dark_tatters` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 44 | [`fabric/shadow_silk`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fabric/stage2_fabric.js:23>) | `alexscaves:shadow_silk` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 45 | [`fabric/spectral_cloth`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fabric/stage3_fabric.js:3>) | `unusualend:spectral_cloth` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |

## fibre

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 46 | [`fibre/dragon_sinew`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage1_fibre.js:3>) | `tetra:dragon_sinew` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 47 | [`fibre/malignant_flesh_veins`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage1_fibre.js:39>) | `biomancy:malignant_flesh_veins` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 48 | [`fibre/phantom_membrane`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage1_fibre.js:58>) | `minecraft:phantom_membrane` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 49 | [`fibre/vine`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage1_fibre.js:77>) | `minecraft:vine` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 50 | [`fibre/warped_muscle`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage1_fibre.js:96>) | `alexsmobs:warped_muscle` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 51 | [`fibre/life_fiber`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage1_fibre.js:115>) | `art_of_forging:life_fiber` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 52 | [`fibre/black_beetle_vocalcord`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage2_fibre.js:3>) | `pasterdream:black_beetle_vocalcord` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 53 | [`fibre/fig_vine`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage2_fibre.js:24>) | `pasterdream:fig_vine` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 54 | [`fibre/twisting_ivy`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage2_fibre.js:44>) | `netherexp:twisting_ivy` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 55 | [`fibre/twisting_vine`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage2_fibre.js:69>) | `minecraft:twisting_vines` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 56 | [`fibre/vine_0`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage2_fibre.js:91>) | `pasterdream:vine_0` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 57 | [`fibre/weeping_ivy`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage2_fibre.js:113>) | `netherexp:weeping_ivy` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 58 | [`fibre/weeping_vine`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage2_fibre.js:135>) | `minecraft:weeping_vines` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 59 | [荒原纤维](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage3_fibre.js:3>) | `radiation_zone_reborn:wastefiber` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 60 | [`fibre/azure_vines`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage3_fibre.js:22>) | `outer_end:azure_vines` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 61 | [`fibre/end_vine`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage3_fibre.js:39>) | `echovoids:end_vine` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 62 | [`fibre/filalux_wings`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage3_fibre.js:60>) | `betterend:filalux_wings` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 63 | [`fibre/filalux`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage3_fibre.js:79>) | `betterend:filalux` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 64 | [`fibre/high_strength_string`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage3_fibre.js:101>) | `jerotes:high_strength_string` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 65 | [`fibre/warped_moss`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage3_fibre.js:120>) | `unusualend:warped_moss` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |

## gem

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 66 | [`gem/amethyst`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:3>) | `minecraft:amethyst_shard` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 67 | [`gem/black_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:19>) | `quark:black_corundum_cluster` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 68 | [`gem/blue_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:39>) | `quark:blue_corundum_cluster` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 69 | [`gem/blue_ice`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:59>) | `minecraft:blue_ice` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 70 | [`gem/coal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:78>) | `minecraft:coal` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 71 | [`gem/diamond_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:97>) | `minecraft:diamond_block` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 72 | [`gem/diamond_termite_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:123>) | `born_in_chaos_v1:diamond_termite_shard` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 73 | [`gem/diamond`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:145>) | `minecraft:diamond` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 74 | [`gem/emerald_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:168>) | `minecraft:emerald_block` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 75 | [`gem/emerald`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:187>) | `minecraft:emerald` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 76 | [`gem/ice`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:206>) | `minecraft:ice` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 77 | [`gem/indigo_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:227>) | `quark:indigo_corundum_cluster` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 78 | [`gem/lacrima`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:247>) | `cataclysm:lacrima` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 79 | [`gem/orange_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:269>) | `quark:orange_corundum_cluster` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 80 | [`gem/red_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:289>) | `quark:red_corundum_cluster` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 81 | [`gem/violet_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:314>) | `quark:violet_corundum_cluster` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 82 | [`gem/vobrite_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:337>) | `art_of_forging:vobrite_crystal` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 83 | [`gem/white_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:363>) | `quark:white_corundum_cluster` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 84 | [`gem/yellow_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage1_gem.js:383>) | `quark:yellow_corundum_cluster` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 85 | [`gem/flawless_black_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage2_gem.js:3>) | `kubejs:flawless_black_corundum_cluster` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 86 | [`gem/flawless_blue_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage2_gem.js:24>) | `kubejs:flawless_blue_corundum_cluster` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 87 | [`gem/flawless_green_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage2_gem.js:42>) | `kubejs:flawless_green_corundum_cluster` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 88 | [`gem/flawless_indigo_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage2_gem.js:61>) | `kubejs:flawless_indigo_corundum_cluster` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 89 | [`gem/flawless_orange_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage2_gem.js:79>) | `kubejs:flawless_orange_corundum_cluster` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 90 | [`gem/flawless_red_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage2_gem.js:98>) | `kubejs:flawless_red_corundum_cluster` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 91 | [`gem/flawless_violet_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage2_gem.js:119>) | `kubejs:flawless_violet_corundum_cluster` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 92 | [`gem/flawless_white_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage2_gem.js:138>) | `kubejs:flawless_white_corundum_cluster` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 93 | [`gem/flawless_yellow_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage2_gem.js:156>) | `kubejs:flawless_yellow_corundum_cluster` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 94 | [`gem/undergarden_utherium`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage2_gem.js:175>) | `undergarden:utherium_crystal` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 95 | [`gem/uranium_spurs`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage2_gem.js:207>) | `kubejs:uranium_spurs` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 96 | [`gem/bitter_cold_firm_ice`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:3>) | `jerotesvillage:bitter_cold_firm_ice` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 97 | [`gem/charged_amethyst_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:26>) | `pasterdream:charged_amethyst_block` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 98 | [`gem/charged_amethyst`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:45>) | `pasterdream:charged_amethyst` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 99 | [`gem/cobalt_crystal_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:67>) | `outer_end:cobalt_crystal_shard` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 100 | [`gem/mint_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:87>) | `outer_end:mint_crystal` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 101 | [`gem/myalite_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:106>) | `quark:myalite_crystal` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 102 | [`gem/ocean_gemstone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:128>) | `jerotesvillage:ocean_gemstone` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 103 | [`gem/prismalite_gem`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:147>) | `unusualend:prismalite_gem` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 104 | [`gem/rose_crystal_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:168>) | `outer_end:rose_crystal_shard` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 105 | [`gem/rose_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:186>) | `outer_end:rose_crystal` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 106 | [`gem/eye_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:206>) | `legendary_monsters:eye_crystal` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 107 | [`gem/malachite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:228>) | `thermal_shock:malachite` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 108 | [`gem/phobotite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/gem/stage3_gem.js:248>) | `thermal_shock:phobotite` | 沿用 | [癫火体系设计](DLC3-癫火体系设计.md) |
| 109 | [`heavy_core/sapphire_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:535>) | `iceandfire:sapphire_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 110 | [`misc/glass`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:126>) | `minecraft:glass` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 111 | [`socket/green_corundum_cluster`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:468>) | `quark:green_corundum_cluster` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 112 | [`socket/memory_gem_0`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:240>) | `pasterdream:memory_gem_0` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 113 | [`socket/mint_crystal_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:267>) | `outer_end:mint_crystal_shard` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |

## heavy_core

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 114 | [`heavy_core/ancient_metal_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:3>) | `cataclysm:ancient_metal_block` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 115 | [`heavy_core/andesite_alloy_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:26>) | `create:andesite_alloy_block` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 116 | [`heavy_core/azure_neodymium_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:47>) | `alexscaves:block_of_azure_neodymium` | 沿用 | [磁场体系设计](DLC3-磁场体系设计.md) |
| 117 | [`heavy_core/black_steel_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:70>) | `cataclysm:black_steel_block` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 118 | [`heavy_core/brass_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:92>) | `create:brass_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 119 | [`heavy_core/cloggrum_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:113>) | `undergarden:cloggrum_block` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 120 | [`heavy_core/cursium_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:142>) | `cataclysm:cursium_block` | 沿用 | [诅咒戒指与咒魂体系设计](DLC3-诅咒戒指与咒魂体系设计.md) |
| 121 | [`heavy_core/dark_metal_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:162>) | `born_in_chaos_v1:dark_metal_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 122 | [`heavy_core/diamond_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:182>) | `minecraft:diamond_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 123 | [`heavy_core/dyedream_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:208>) | `pasterdream:dyedream_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 124 | [`heavy_core/emerald_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:233>) | `minecraft:emerald_block` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 125 | [`heavy_core/experience_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:253>) | `create:experience_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 126 | [`heavy_core/forgotten_metal_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:269>) | `undergarden:forgotten_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 127 | [`heavy_core/froststeel_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:298>) | `undergarden:froststeel_block` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 128 | [`heavy_core/gold_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:334>) | `minecraft:gold_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 129 | [`heavy_core/hellstone_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:356>) | `hellstone_golem:hellstone_block` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 130 | [`heavy_core/ignitium_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:379>) | `cataclysm:ignitium_block` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 131 | [`heavy_core/iron_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:406>) | `minecraft:iron_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 132 | [`heavy_core/moltengold_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:423>) | `pasterdream:moltengold_block` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 133 | [`heavy_core/pearlescent_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:450>) | `unusualend:pearlescent_block` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 134 | [`heavy_core/prismalite_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:470>) | `unusualend:prismalite_block` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 135 | [`heavy_core/redstone_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:492>) | `minecraft:redstone_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 136 | [`heavy_core/refine_meror_metal_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:512>) | `jerotesvillage:refine_meror_metal_block` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 137 | [`heavy_core/scarlet_neodymium_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:552>) | `alexscaves:block_of_scarlet_neodymium` | 沿用 | [磁场体系设计](DLC3-磁场体系设计.md) |
| 138 | [`heavy_core/serpon_alloy_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:575>) | `jerotesvillage:serpon_alloy_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 139 | [`heavy_core/titanium_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:595>) | `pasterdream:titanium_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 140 | [`heavy_core/uranium_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:616>) | `alexscaves:block_of_uranium` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 141 | [`heavy_core/utherium_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:645>) | `undergarden:utherium_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 142 | [`heavy_core/villager_metal_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:678>) | `jerotesvillage:villager_metal_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 143 | [`heavy_core/zinc_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage1_heavy_core.js:698>) | `create:zinc_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 144 | [`heavy_core/blackmetal_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage2_heavy_core.js:3>) | `pasterdream:blackmetal_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 145 | [`heavy_core/netherite_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage2_heavy_core.js:23>) | `minecraft:netherite_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 146 | [`heavy_core/wind_iron_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage2_heavy_core.js:48>) | `pasterdream:wind_iron_block` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 147 | [`heavy_core/witherite_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage2_heavy_core.js:69>) | `cataclysm:witherite_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 148 | [`heavy_core/charged_amethyst_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage3_heavy_core.js:3>) | `pasterdream:charged_amethyst_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 149 | [`heavy_core/meror_metal_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage3_heavy_core.js:24>) | `jerotesvillage:meror_metal_block` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 150 | [`heavy_core/etherium_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/heavy_core/stage3_heavy_core.js:43>) | `enigmaticlegacy:etherium_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |

## jixie

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 151 | [`jixie/blooddialysisdevice`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:3>) | `protection_pixel:blooddialysisdevice` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 152 | [`jixie/dong_li_ju`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:22>) | `kubejs:dong_li_ju` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 153 | [`jixie/jetpack`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:44>) | `create_jetpack:jetpack` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 154 | [`jixie/jia_su_qi`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:62>) | `kubejs:jia_su_qi` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 155 | [`jixie/netherite_jetpack`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:80>) | `create_jetpack:netherite_jetpack` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 156 | [`jixie/precision_mechanism`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:98>) | `create:precision_mechanism` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 157 | [`jixie/steam_engine`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:116>) | `create:steam_engine` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 158 | [`jixie/tui_jin_qi`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:131>) | `kubejs:tui_jin_qi` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 159 | [`jixie/copper_casing`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:152>) | `create:copper_casing` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 160 | [`jixie/andesite_casing`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:162>) | `create:andesite_casing` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 161 | [`jixie/brass_casing`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:172>) | `create:brass_casing` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 162 | [`jixie/railway_casing`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:182>) | `create:railway_casing` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 163 | [`jixie/chain_gear`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage2_jixie.js:4>) | `eeeabsmobs:chain_gear` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 164 | [`jixie/aegis`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage2_jixie.js:20>) | `kubejs:aegis` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 165 | [`jixie/harbinger_exhaust_vents`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage2_jixie.js:34>) | `kubejs:harbinger_exhaust_vents` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 166 | [`jixie/radiance_mechanism`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage2_jixie.js:49>) | `rainbowcompound:radiance_mechanism` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 167 | [`jixie/shadow_mechanism`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage2_jixie.js:68>) | `rainbowcompound:shadow_mechanism` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 168 | [`jixie/refined_radiance_casing`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage2_jixie.js:86>) | `create:refined_radiance_casing` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 169 | [`jixie/shadow_steel_casing`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage2_jixie.js:96>) | `create:shadow_steel_casing` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 170 | [`jixie/radiance_resonant_assembly`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage3_jixie.js:3>) | `rainbowcompound:radiance_resonant_assembly` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 171 | [`jixie/shadow_resonant_assembly`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage3_jixie.js:22>) | `rainbowcompound:shadow_resonant_assembly` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 172 | [`misc/extendo_grip`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:107>) | `create:extendo_grip` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |

## lord_soul

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 173 | [`lord_soul/lord_soul_dark`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/lord_soul/stage1_lord_soul.js:3>) | `soulsweapons:lord_soul_dark` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 174 | [`lord_soul/lord_soul_purple`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/lord_soul/stage1_lord_soul.js:20>) | `soulsweapons:lord_soul_purple` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 175 | [`lord_soul/lord_soul_red`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/lord_soul/stage2_lord_soul.js:3>) | `soulsweapons:lord_soul_red` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 176 | [`lord_soul/lord_soul_rose`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/lord_soul/stage2_lord_soul.js:20>) | `soulsweapons:lord_soul_rose` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 177 | [`lord_soul/lord_soul_void`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/lord_soul/stage2_lord_soul.js:37>) | `soulsweapons:lord_soul_void` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 178 | [`lord_soul/lord_soul_white`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/lord_soul/stage2_lord_soul.js:54>) | `soulsweapons:lord_soul_white` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 179 | [`lord_soul/lord_soul_day_stalker`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/lord_soul/stage3_lord_soul.js:3>) | `soulsweapons:lord_soul_day_stalker` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 180 | [`lord_soul/lord_soul_night_prowler`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/lord_soul/stage3_lord_soul.js:21>) | `soulsweapons:lord_soul_night_prowler` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |

## metal

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 181 | [`metal/creat_netherstar_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/disabled.js:17>) | `minecraft:bedrock` | 基岩隐藏覆盖。生存重做走有效材料定义 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 182 | [不朽锭](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:3>) | `eeeabsmobs:immortal_ingot` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 183 | [`metal/ancient_metal_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:25>) | `cataclysm:ancient_metal_ingot` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 184 | [`metal/andesite_alloy`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:47>) | `create:andesite_alloy` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 185 | [`metal/anthony_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:67>) | `sodom_expansion:anthony_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 186 | [`metal/armor_plate_from_dark_metal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:91>) | `born_in_chaos_v1:armor_plate_from_dark_metal` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 187 | [`metal/black_steel_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:110>) | `cataclysm:black_steel_ingot` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 188 | [`metal/blazeite_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:131>) | `rainbowcompound:blazeite_ingot` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 189 | [`metal/boed_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:153>) | `sodom_expansion:boed_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 190 | [`metal/bokuka_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:172>) | `sodom_expansion:bokuka_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 191 | [`metal/bokushuu_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:195>) | `sodom_expansion:bokushuu_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 192 | [`metal/brass_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:216>) | `create:brass_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 193 | [`metal/chorusite_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:236>) | `rainbowcompound:chorusite_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 194 | [`metal/citlali_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:258>) | `kubejs:citlali_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 195 | [`metal/copper`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:277>) | `minecraft:copper_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 196 | [`metal/cursium_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:299>) | `cataclysm:cursium_block` | 沿用 | [诅咒戒指与咒魂体系设计](DLC3-诅咒戒指与咒魂体系设计.md) |
| 197 | [`metal/cursium_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:318>) | `cataclysm:cursium_ingot` | 沿用 | [诅咒戒指与咒魂体系设计](DLC3-诅咒戒指与咒魂体系设计.md) |
| 198 | [`metal/dark_metal_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:337>) | `born_in_chaos_v1:dark_metal_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 199 | [`metal/diabolium`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:357>) | `fromtheshadows:diabolium_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 200 | [`metal/enderite_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:376>) | `rainbowcompound:enderite_ingot` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 201 | [`metal/endsteel_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:398>) | `art_of_forging:endsteel_ingot` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 202 | [`metal/experience_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:418>) | `create:experience_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 203 | [`metal/experience_steel`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:434>) | `sodom_expansion:experience_steel_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 204 | [`metal/forged_steel_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:458>) | `art_of_forging:forged_steel_ingot` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 205 | [`metal/frostite_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:478>) | `rainbowcompound:frostite_ingot` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 206 | [`metal/glowstoneite_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:498>) | `rainbowcompound:glowstoneite_ingot` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 207 | [`metal/gold`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:520>) | `minecraft:gold_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 208 | [`metal/iron_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:541>) | `minecraft:iron_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 209 | [`metal/iron`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:556>) | `minecraft:iron_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 210 | [`metal/jing_jin`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:576>) | `kubejs:jing_jin` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 211 | [`metal/jing_tie`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:595>) | `kubejs:jing_tie` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 212 | [`metal/kleve_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:620>) | `sodom_expansion:kleve_ingot` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 213 | [`metal/molten_metal_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:645>) | `legendary_monsters:molten_metal_ingot` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 214 | [`metal/netherwartite_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:669>) | `rainbowcompound:netherwartite_ingot` | 沿用 | [贯虹蓄力体系设计](DLC3-贯虹蓄力体系设计.md) |
| 215 | [`metal/obsidianite_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:688>) | `rainbowcompound:obsidianite_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 216 | [`metal/senn_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:710>) | `sodom_expansion:senn_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 217 | [`metal/slimeite_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:731>) | `rainbowcompound:slimeite_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 218 | [`metal/soul_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:751>) | `soulsweapons:soul_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 219 | [`metal/test_material`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:770>) | `minecraft:structure_block` | 结构方块测试材料，开发验收专用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 220 | [`metal/titanium_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:791>) | `pasterdream:titanium_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 221 | [`metal/titanium`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:811>) | `pasterdream:titanium_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 222 | [`metal/villager_metal_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:830>) | `jerotesvillage:villager_metal_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 223 | [`metal/villager_metal_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:849>) | `jerotesvillage:villager_metal_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 224 | [`metal/vobrivium_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:868>) | `art_of_forging:vobrivium_ingot` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 225 | [`metal/warpedite_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:892>) | `rainbowcompound:warpedite_ingot` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 226 | [`metal/zap_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:911>) | `sodom_expansion:zap_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 227 | [`metal/zinc_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:930>) | `create:zinc_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 228 | [`metal/adam_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:950>) | `sodom_expansion:adam_ingot` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 229 | [`metal/saizuki_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage1_metal.js:969>) | `sodom_expansion:saizuki_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 230 | [`metal/essence_of_the_storm_metal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:3>) | `kubejs:essence_of_the_storm_metal` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 231 | [`metal/azure_neodymium_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:23>) | `alexscaves:azure_neodymium_ingot` | 沿用 | [磁场体系设计](DLC3-磁场体系设计.md) |
| 232 | [`metal/blackmetal_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:45>) | `pasterdream:blackmetal_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 233 | [`metal/blackmetal_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:64>) | `pasterdream:blackmetal_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 234 | [`metal/crimson_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:86>) | `soulsweapons:crimson_ingot` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 235 | [`metal/dyedream`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:111>) | `pasterdream:dyedream_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 236 | [`metal/ghost_steel_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:135>) | `eeeabsmobs:ghost_steel_ingot` | 沿用 | [诅咒戒指与咒魂体系设计](DLC3-诅咒戒指与咒魂体系设计.md) |
| 237 | [`metal/hellstone_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:157>) | `hellstone_golem:hellstone_ingot` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 238 | [`metal/ignitium_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:179>) | `cataclysm:ignitium_ingot` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 239 | [`metal/moltengold`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:205>) | `pasterdream:moltengold_ingot` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 240 | [`metal/netherite_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:230>) | `minecraft:netherite_block` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 241 | [`metal/netherite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:254>) | `minecraft:netherite_ingot` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 242 | [`metal/refined_radiance`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:273>) | `create:refined_radiance` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 243 | [`metal/scarlet_neodymium_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:298>) | `alexscaves:scarlet_neodymium_ingot` | 沿用 | [磁场体系设计](DLC3-磁场体系设计.md) |
| 244 | [`metal/shadow_steel`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:320>) | `create:shadow_steel` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 245 | [`metal/undergarden_cloggrum`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:339>) | `undergarden:cloggrum_ingot` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 246 | [`metal/undergarden_forgotten_metal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:368>) | `undergarden:forgotten_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 247 | [`metal/undergarden_froststeel`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:396>) | `undergarden:froststeel_ingot` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 248 | [`metal/underworld_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:432>) | `kubejs:underworld_ingot` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 249 | [`metal/wind_iron_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:454>) | `pasterdream:wind_iron_block` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 250 | [`metal/wind_iron_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:473>) | `pasterdream:wind_iron_ingot` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 251 | [`metal/witherite_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:495>) | `cataclysm:witherite_ingot` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 252 | [`metal/behemoth_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:514>) | `sodom_expansion:behemoth_ingot` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 253 | [`metal/murderer_bokushuu_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:534>) | `sodom_expansion:murderer_bokushuu_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 254 | [`metal/stridite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:554>) | `netherexp:stridite` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 255 | [`metal/evil_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:576>) | `enigmaticlegacy:evil_ingot` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 256 | [`metal/enriched_uranium`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:603>) | `alexscavesenriched:enriched_uranium` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 257 | [`metal/bmc_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage2_metal.js:620>) | `sodom_expansion:bmc_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 258 | [巨岩锭](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:3>) | `radiation_zone_reborn:giantrock_ingot` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 259 | [沉积银锭](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:22>) | `radiation_zone_reborn:sedisilver_ingot` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 260 | [`metal/blazing_steel`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:42>) | `kubejs:blazing_steel` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 261 | [`metal/creat_rainbow_compound`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:63>) | `rainbowcompound:rainbow_compound` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 262 | [`metal/enderite_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:92>) | `cataclysm:enderite_block` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 263 | [`metal/meror_metal_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:114>) | `jerotesvillage:meror_metal_ingot` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 264 | [`metal/mythril_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:136>) | `echovoids:mythril_ingot` | 沿用 | [贯虹蓄力体系设计](DLC3-贯虹蓄力体系设计.md) |
| 265 | [`metal/pearlescent_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:154>) | `unusualend:pearlescent_ingot` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 266 | [`metal/qoaiku_metal_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:173>) | `jerotesvillage:qoaiku_metal_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 267 | [`metal/refine_meror_metal_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:192>) | `jerotesvillage:refine_meror_metal_ingot` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 268 | [`metal/serpon_alloy_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:214>) | `jerotesvillage:serpon_alloy_ingot` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 269 | [`metal/stratosilver`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:234>) | `thermal_shock:stratosilver` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 270 | [`metal/stratus_alloy`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:255>) | `thermal_shock:stratus_alloy` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 271 | [`metal/cryonic_alloy`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:277>) | `thermal_shock:cryonic_alloy` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 272 | [`metal/corrial_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:297>) | `thermal_shock:corrial_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 273 | [`metal/ferrum_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:317>) | `thermal_shock:ferrum_ingot` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 274 | [`metal/enderitium_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:337>) | `legendary_monsters:enderitium_ingot` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 275 | [`metal/creat_netherstar_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:361>) | `minecraft:bedrock` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 276 | [`metal/etherium_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:381>) | `enigmaticlegacy:etherium_ingot` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 277 | [`metal/stardome_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:409>) | `sodom_expansion:stardome_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 278 | [`metal/boogeyman_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/metal/stage3_metal.js:430>) | `sodom_expansion:boogeyman_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |

## misc

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 279 | [`misc/air_rune`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:3>) | `legendary_monsters:air_rune` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 280 | [`misc/chthonic_extractor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:56>) | `tetra:chthonic_extractor` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 281 | [`misc/echo_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:82>) | `minecraft:echo_shard` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 282 | [`misc/ender_pearl`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:99>) | `minecraft:ender_pearl` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 283 | [`misc/qu_mo_shu`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:157>) | `kubejs:qu_mo_shu` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 284 | [`misc/sturdy_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:168>) | `create:sturdy_sheet` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 285 | [`misc/vent_plate`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:188>) | `tetra:vent_plate` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 286 | [`misc/zhong_xing_jian_ren`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:204>) | `kubejs:zhong_xing_jian_ren` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 287 | [`misc/zhou_yi`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:226>) | `kubejs:zhou_yi` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 288 | [`misc/limestone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:238>) | `#cloudy:limestone` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 289 | [`misc/dark_cloud`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage2_misc.js:3>) | `pasterdream:dark_cloud` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 290 | [`misc/eerie_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage2_misc.js:31>) | `art_of_forging:eerie_shard` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 291 | [`misc/nuclear_bomb`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage2_misc.js:51>) | `alexscaves:nuclear_bomb` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 292 | [`misc/fire_secretor_adhesive`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage3_misc.js:3>) | `jerotesvillage:fire_secretor_adhesive` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 293 | [`misc/black_hole_bomb`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage3_misc.js:22>) | `alexscavesenriched:black_hole_bomb` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 294 | [`rod/forged_beam`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:114>) | `tetra:forged_beam` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 295 | [`rod/reedrod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:231>) | `pasterdream:reedrod` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 296 | [`rod/stick`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:244>) | `minecraft:stick` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 297 | [`stone/ocean_heart`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:211>) | `minecraft:heart_of_the_sea` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |

## paper

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 298 | [`paper/paper`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage1.js:2>) | `minecraft:paper` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 299 | [`paper/sandpaper`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage1.js:13>) | `#create:sandpaper` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 300 | [`paper/pergamyn`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage1.js:44>) | `pasterdream:pergamyn` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 301 | [`paper/return_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage1.js:58>) | `waystones:return_scroll` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 302 | [`paper/village_hero_honor`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage1.js:72>) | `jerotesvillage:certificate_of_honor_for_hero_of_the_village` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 303 | [`paper/pink_note`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage1.js:86>) | `#cloudy:pink_note` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 304 | [`paper/map`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage1.js:100>) | `minecraft:map` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 305 | [`paper/scroll_rolled`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage1.js:114>) | `tetra:scroll_rolled` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 306 | [`paper/bound_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage1.js:128>) | `waystones:bound_scroll` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 307 | [`paper/warp_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage1.js:142>) | `waystones:warp_scroll` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 308 | [`paper/thicc_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage1.js:156>) | `enigmaticlegacy:thicc_scroll` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 309 | [`paper/darkest_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage2.js:2>) | `enigmaticlegacy:darkest_scroll` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 310 | [`paper/dark_note`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage2.js:16>) | `#cloudy:dark_note` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 311 | [`paper/paper_plane`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage2.js:33>) | `pasterdream:paper_plane` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 312 | [`paper/wind_note`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage2.js:48>) | `pasterdream:dreamnotes_14` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 313 | [`paper/netherman_note`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage2.js:62>) | `netherman:note` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 314 | [`paper/bolok_research_notes`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage3.js:2>) | `unusualend:bolok_research_notes` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 315 | [`paper/second_rounder_map`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage3.js:16>) | `jerotesvillage:second_rounder_map` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 316 | [`paper/sediment_catacombs_map`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage3.js:30>) | `jerotesvillage:sediment_catacombs_map` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 317 | [`paper/witch_residence_map`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage3.js:44>) | `jerotesvillage:witch_residence_map` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 318 | [`paper/witch_coven_map`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage3.js:58>) | `jerotesvillage:witch_coven_map` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 319 | [`paper/wonderlin_cave_map`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage3.js:72>) | `jerotesvillage:wonderlin_cave_map` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 320 | [`paper/piglin_base_map`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage3.js:86>) | `jerotesvillage:piglin_base_map` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 321 | [`paper/wilderness_giant_hunter_camp_map`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage3.js:100>) | `jerotesvillage:wilderness_giant_hunter_camp_map` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 322 | [`paper/botanize_village_map`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage3.js:117>) | `jerotesvillage:botanize_village_map` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |

## power_saw

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 323 | [`power_saw/power_saw`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/jixie/stage1_jixie.js:192>) | `tetra:power_saw` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |

## reagent

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 324 | [`reagent/blaze_powder`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage1_reagent.js:3>) | `minecraft:blaze_powder` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 325 | [`reagent/emerald`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage1_reagent.js:24>) | `minecraft:emerald` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 326 | [`reagent/glowstone_dust`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage1_reagent.js:41>) | `minecraft:glowstone_dust` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 327 | [`reagent/heart_of_pagan`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage1_reagent.js:58>) | `eeeabsmobs:heart_of_pagan` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 328 | [`reagent/redstone_dust`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage1_reagent.js:72>) | `minecraft:redstone` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 329 | [`reagent/reagent_emerald`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage1_reagent.js:91>) | `minecraft:emerald` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 330 | [`reagent/charmof_endurance`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage1_reagent.js:118>) | `born_in_chaos_v1:charmof_endurance` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 331 | [`reagent/charmof_fury`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage1_reagent.js:118>) | `born_in_chaos_v1:charmof_fury` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 332 | [`reagent/charmof_power`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage1_reagent.js:118>) | `born_in_chaos_v1:charmof_power` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 333 | [`reagent/charmof_resistance`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage1_reagent.js:118>) | `born_in_chaos_v1:charmof_resistance` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 334 | [`reagent/charmof_stealth`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage1_reagent.js:118>) | `born_in_chaos_v1:charmof_stealth` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 335 | [`reagent/ghast_tear`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage2_reagent.js:3>) | `minecraft:ghast_tear` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 336 | [`reagent/magma_cream`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage2_reagent.js:20>) | `minecraft:magma_cream` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 337 | [`reagent/blazing_orb`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage3_reagent.js:4>) | `unusualend:blazing_orb` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 338 | [`reagent/golem_orb`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage3_reagent.js:22>) | `unusualend:golem_orb` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 339 | [`reagent/shulker_orb`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage3_reagent.js:40>) | `unusualend:shulker_orb` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 340 | [`reagent/withering_orb`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage3_reagent.js:58>) | `unusualend:withering_orb` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 341 | [`reagent/heart_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reagent/stage3_reagent.js:76>) | `thermal_shock:heart_crystal` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |

## reinforced_fuller

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 342 | [bedrock](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/disabled.js:3>) | `minecraft:bedrock` | 隐藏旧风系血槽覆盖。生存用途沿风系独立原理图 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 343 | [发酵蛛眼](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage1_reinforced_fuller.js:4>) | `minecraft:fermented_spider_eye` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 344 | [蜘蛛眼](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage1_reinforced_fuller.js:19>) | `minecraft:spider_eye` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 345 | [瓶中云](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage1_reinforced_fuller.js:37>) | `quark:bottled_cloud` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 346 | [厚重云朵](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:3>) | `pasterdream:thick_cloud` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 347 | [云朵](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:23>) | `pasterdream:cloud` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 348 | [`reinforced_fuller/congeal_wind`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:43>) | `pasterdream:congeal_wind` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 349 | [`reinforced_fuller/essence_of_the_storm`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:61>) | `cataclysm:essence_of_the_storm` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 350 | [`reinforced_fuller/fury_spell`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:80>) | `pasterdream:fury_spell` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 351 | [`reinforced_fuller/lightning_spell`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:100>) | `pasterdream:lightning_spell` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 352 | [`reinforced_fuller/magnetic_activator`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:121>) | `alexscaves:magnetic_activator` | 沿用 | [磁场体系设计](DLC3-磁场体系设计.md) |
| 353 | [`reinforced_fuller/poison_spell`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:141>) | `pasterdream:poison_spell` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 354 | [`reinforced_fuller/potent_mixture`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:165>) | `art_of_forging:potent_mixture` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 355 | [`reinforced_fuller/radon_bottle`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:182>) | `alexscaves:radon_bottle` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 356 | [`reinforced_fuller/toxic_paste`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:203>) | `alexscaves:toxic_paste` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 357 | [`reinforced_fuller/evil_essence`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:229>) | `enigmaticlegacy:evil_essence` | 沿用 | [诅咒戒指与咒魂体系设计](DLC3-诅咒戒指与咒魂体系设计.md) |
| 358 | [`reinforced_fuller/ichor_bottle`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:248>) | `enigmaticlegacy:ichor_bottle` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 359 | [`reinforced_fuller/ichor_droplet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage2_reinforced_fuller.js:267>) | `enigmaticaddons:ichor_droplet` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 360 | [悬浮云](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage3_reinforced_fuller.js:3>) | `echovoids:levitation_cloud` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 361 | [闪耀悬浮云](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage3_reinforced_fuller.js:18>) | `echovoids:sparkling_levitation_cloud` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 362 | [`reinforced_fuller/pyrogenic_energy`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage3_reinforced_fuller.js:35>) | `thermal_shock:pyrogenic_energy` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |
| 363 | [`reinforced_fuller/primordial_blood`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage3_reinforced_fuller.js:52>) | `thermal_shock:primordial_blood` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 364 | [`reinforced_fuller/astral_dust`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage3_reinforced_fuller.js:67>) | `enigmaticlegacy:astral_dust` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 365 | [`reinforced_fuller/astral_potion`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/reinforced_fuller/stage3_reinforced_fuller.js:101>) | `enigmaticaddons:astral_potion` | 沿用 | [炼金戒指与强化血槽体系设计](DLC3-炼金戒指与强化血槽体系设计.md) |

## rod

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 366 | [`rod/cardboard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/paper/stage1.js:30>) | `create:cardboard` | 沿用 | [刀鞘书页体系设计](DLC3-刀鞘书页体系设计.md) |
| 367 | [`rod/anchor_handle`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:3>) | `legendary_monsters:anchor_handle` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 368 | [`rod/bamboo`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:27>) | `minecraft:bamboo` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 369 | [`rod/bone_handle`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:47>) | `born_in_chaos_v1:bone_handle` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 370 | [`rod/cloud_rod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:68>) | `legendary_monsters:cloud_rod` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 371 | [`rod/dark_rod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:88>) | `born_in_chaos_v1:dark_rod` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 372 | [`rod/ji_xie_shou_bing`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:131>) | `kubejs:ji_xie_shou_bing` | 沿用 | [机械体系设计](DLC3-机械体系设计.md) |
| 373 | [`rod/keyof_pestilence`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:150>) | `faded_conquest_2:keyof_pestilence` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 374 | [`rod/lightning_rod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:169>) | `minecraft:lightning_rod` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 375 | [`rod/long_stick_half`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:188>) | `legendary_monsters:long_stick_half` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 376 | [`rod/obsidianite_stick`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage1_rod.js:208>) | `rainbowcompound:obsidianite_stick` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 377 | [`rod/banshee_rod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage2_rod.js:3>) | `netherexp:banshee_rod` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 378 | [`rod/blackstick`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage2_rod.js:25>) | `pasterdream:blackstick` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 379 | [`rod/blaze_rod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage2_rod.js:44>) | `minecraft:blaze_rod` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 380 | [`rod/moltengold_rod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage2_rod.js:72>) | `pasterdream:moltengold_ingot` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 381 | [`rod/uranium_rod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage2_rod.js:97>) | `alexscaves:uranium_rod` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 382 | [`rod/enriched_uranium_rod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage2_rod.js:125>) | `alexscavesenriched:enriched_uranium_rod` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 383 | [`rod/propelplant_cane`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage2_rod.js:145>) | `nethersdelight:propelplant_cane` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 384 | [沙尘棒](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage3_rod.js:3>) | `radiation_zone_reborn:dust_rod` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 385 | [`rod/botanize_rod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage3_rod.js:24>) | `jerotesvillage:botanize_rod` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 386 | [`rod/bulge_rod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage3_rod.js:44>) | `jerotesvillage:bulge_rod` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 387 | [`rod/end_rod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage3_rod.js:69>) | `minecraft:end_rod` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 388 | [`rod/ender_rod`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rod/stage3_rod.js:96>) | `enigmaticlegacy:ender_rod` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |

## rong_yao_zhi_zheng

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 389 | [`rong_yao_zhi_zheng/crystal_of_sandstorm`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage1_rong_yao_zhi_zheng.js:3>) | `legendary_monsters:crystal_of_sandstorm` | 沿用 | [荣耀之证头盔设计](DLC3-荣耀之证头盔设计.md) |
| 390 | [`rong_yao_zhi_zheng/nature_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage1_rong_yao_zhi_zheng.js:20>) | `legendary_monsters:nature_crystal` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 391 | [`rong_yao_zhi_zheng/primal_ice_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage1_rong_yao_zhi_zheng.js:40>) | `legendary_monsters:primal_ice_shard` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 392 | [`rong_yao_zhi_zheng/dragon_skull`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage2_rong_yao_zhi_zheng.js:4>) | `block_factorys_bosses:dragon_skull` | 沿用 | [荣耀之证头盔设计](DLC3-荣耀之证头盔设计.md) |
| 393 | [`rong_yao_zhi_zheng/pulse_windrunner_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage2_rong_yao_zhi_zheng.js:22>) | `pasterdream:pulse_windrunner_crystal` | 沿用 | [荣耀之证头盔设计](DLC3-荣耀之证头盔设计.md) |
| 394 | [`rong_yao_zhi_zheng/knight`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage2_rong_yao_zhi_zheng.js:41>) | `block_factorys_bosses:knight_sword` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 395 | [`rong_yao_zhi_zheng/azazel_trophy`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage2_rong_yao_zhi_zheng.js:54>) | `netherman:azazel_trophy` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 396 | [`rong_yao_zhi_zheng/bright_land_beast_fluff`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage3_rong_yao_zhi_zheng.js:4>) | `jerotesvillage:bright_land_beast_fluff` | 证印减伤已设计，原状态效果待核 | [荣耀之证头盔设计](DLC3-荣耀之证头盔设计.md) |
| 397 | [`rong_yao_zhi_zheng/corrosiver_broken_horn`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage3_rong_yao_zhi_zheng.js:17>) | `jerotesvillage:corrosiver_broken_horn` | 沿用 | [荣耀之证头盔设计](DLC3-荣耀之证头盔设计.md) |
| 398 | [`rong_yao_zhi_zheng/gemstone_malignasaur_scale`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage3_rong_yao_zhi_zheng.js:30>) | `jerotesvillage:gemstone_malignasaur_scale` | 沿用 | [荣耀之证头盔设计](DLC3-荣耀之证头盔设计.md) |
| 399 | [`rong_yao_zhi_zheng/ominous_banner_projection_emerald_fragment`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage3_rong_yao_zhi_zheng.js:43>) | `jerotesvillage:ominous_banner_projection_emerald_fragment` | 沿用 | [荣耀之证头盔设计](DLC3-荣耀之证头盔设计.md) |
| 400 | [`rong_yao_zhi_zheng/prosperous_envoy_flower`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage3_rong_yao_zhi_zheng.js:56>) | `jerotesvillage:prosperous_envoy_flower` | 沿用 | [荣耀之证头盔设计](DLC3-荣耀之证头盔设计.md) |
| 401 | [`rong_yao_zhi_zheng/purple_sand_hag_hair`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage3_rong_yao_zhi_zheng.js:69>) | `jerotesvillage:purple_sand_hag_hair` | 沿用 | [荣耀之证头盔设计](DLC3-荣耀之证头盔设计.md) |
| 402 | [`rong_yao_zhi_zheng/sediment_lord_robe_pieces`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage3_rong_yao_zhi_zheng.js:82>) | `jerotesvillage:sediment_lord_robe_pieces` | 沿用 | [荣耀之证头盔设计](DLC3-荣耀之证头盔设计.md) |
| 403 | [`rong_yao_zhi_zheng/serpon_combat_executer_medal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage3_rong_yao_zhi_zheng.js:95>) | `jerotesvillage:serpon_combat_executer_medal` | 沿用 | [荣耀之证头盔设计](DLC3-荣耀之证头盔设计.md) |
| 404 | [`rong_yao_zhi_zheng/celestial_coilvine_broken_vine`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage3_rong_yao_zhi_zheng.js:109>) | `jerotesvillage:celestial_coilvine_broken_vine` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 405 | [`rong_yao_zhi_zheng/portal_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/rong_yao_zhi_zheng/stage3_rong_yao_zhi_zheng.js:129>) | `legendary_monsters:portal_shard` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |

## scale

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 406 | [`scale/guardianscale`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage1_scale.js:3>) | `pasterdream:elder_guardian_scale` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 407 | [`scale/spiny_shell`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage1_scale.js:27>) | `born_in_chaos_v1:spiny_shell` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 408 | [`scale/turtle_scute`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage1_scale.js:48>) | `minecraft:scute` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 409 | [`scale/black_beetle_carapace`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage2_scale.js:3>) | `pasterdream:black_beetle_carapace` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 410 | [`scale/snailshell`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage2_scale.js:22>) | `pasterdream:basalt_snail_shell` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 411 | [霜鳞甲](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage3_scale.js:3>) | `radiation_zone_reborn:tortoise_shell` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 412 | [`scale/bolok_scale`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage3_scale.js:22>) | `unusualend:bolok_scale` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 413 | [`scale/dragon_scale`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage3_scale.js:40>) | `quark:dragon_scale` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 414 | [`scale/enderblob_moult`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage3_scale.js:59>) | `unusualend:enderblob_moult` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |
| 415 | [`scale/large_shulker_shell`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage3_scale.js:80>) | `legendary_monsters:large_shulker_shell` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 416 | [`scale/lightning_worm_chitin`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage3_scale.js:100>) | `jerotesvillage:lightning_worm_chitin` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 417 | [`scale/scaly_bear_scale`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage3_scale.js:124>) | `jerotesvillage:scaly_bear_scale` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 418 | [`scale/shulker_shell`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scale/stage3_scale.js:144>) | `minecraft:shulker_shell` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |

## scroll

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 419 | [`scroll/xp_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage1.js:2>) | `enigmaticlegacy:xp_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 420 | [`scroll/escape_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage1.js:12>) | `enigmaticlegacy:escape_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 421 | [`scroll/explorer_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage1.js:22>) | `enigmaticaddons:explorer_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 422 | [`scroll/hunter_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage1.js:32>) | `enigmaticaddons:hunter_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 423 | [`scroll/survivor_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage1.js:42>) | `enigmaticaddons:survivor_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 424 | [`scroll/heaven_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage1.js:52>) | `enigmaticlegacy:heaven_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 425 | [`scroll/cursed_xp_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage2.js:2>) | `enigmaticaddons:cursed_xp_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 426 | [`scroll/avarice_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage2.js:13>) | `enigmaticlegacy:avarice_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 427 | [`scroll/thunder_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage2.js:27>) | `enigmaticaddons:thunder_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 428 | [`scroll/night_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage2.js:38>) | `enigmaticaddons:night_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 429 | [`scroll/fabulous_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage2.js:48>) | `enigmaticlegacy:fabulous_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 430 | [`scroll/cursed_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage2.js:59>) | `enigmaticlegacy:cursed_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 431 | [`scroll/cosmic_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage3.js:2>) | `enigmaticlegacy:cosmic_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 432 | [`scroll/violence_scroll`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/scroll/stage3.js:21>) | `enigmaticaddons:violence_scroll` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |

## sheet

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 433 | [`sheet/dark_metal_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/sheet/stage_one.js:2>) | `born_in_chaos_v1:armor_plate_from_dark_metal` | 沿用 | [模块化锻锤与装甲板体系设计](DLC3-模块化锻锤与装甲板体系设计.md) |
| 434 | [`sheet/copper_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/sheet/stage_one.js:16>) | `create:copper_sheet` | 沿用 | [模块化锻锤与装甲板体系设计](DLC3-模块化锻锤与装甲板体系设计.md) |
| 435 | [`sheet/gold_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/sheet/stage_one.js:33>) | `create:golden_sheet` | 沿用 | [模块化锻锤与装甲板体系设计](DLC3-模块化锻锤与装甲板体系设计.md) |
| 436 | [`sheet/iron_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/sheet/stage_one.js:51>) | `create:iron_sheet` | 沿用 | [模块化锻锤与装甲板体系设计](DLC3-模块化锻锤与装甲板体系设计.md) |
| 437 | [`sheet/brass_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/sheet/stage_one.js:65>) | `create:brass_sheet` | 沿用 | [模块化锻锤与装甲板体系设计](DLC3-模块化锻锤与装甲板体系设计.md) |
| 438 | [`sheet/lapis_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/sheet/stage_one.js:80>) | `rainbowcompound:lapis_sheet` | 沿用 | [模块化锻锤与装甲板体系设计](DLC3-模块化锻锤与装甲板体系设计.md) |
| 439 | [`sheet/etherium_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/sheet/stage_three.js:2>) | `create:etherium_sheet` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 440 | [`sheet/shadow_steel_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/sheet/stage_two.js:2>) | `rainbowcompound:shadow_steel_sheet` | 沿用 | [模块化锻锤与装甲板体系设计](DLC3-模块化锻锤与装甲板体系设计.md) |
| 441 | [`sheet/refined_radiance_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/sheet/stage_two.js:19>) | `rainbowcompound:refined_radiance_sheet` | 沿用 | [模块化锻锤与装甲板体系设计](DLC3-模块化锻锤与装甲板体系设计.md) |
| 442 | [`sheet/sturdy_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/sheet/stage_two.js:33>) | `create:sturdy_sheet` | 沿用 | [模块化锻锤与装甲板体系设计](DLC3-模块化锻锤与装甲板体系设计.md) |
| 443 | [`sheet/protect_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/sheet/stage_two.js:47>) | `pasterdream:protect_deck` | 沿用 | [模块化锻锤与装甲板体系设计](DLC3-模块化锻锤与装甲板体系设计.md) |
| 444 | [`sheet/polymer_sheet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/sheet/stage_two.js:61>) | `alexscaves:polymer_plate` | 沿用 | [模块化锻锤与装甲板体系设计](DLC3-模块化锻锤与装甲板体系设计.md) |

## shi_wu

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 445 | [`shi_wu/amethyst_crab_sandwich`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/shi_wu/stage1_shi_wu.js:3>) | `lendersdelight:amethyst_crab_sandwich` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 446 | [`shi_wu/leviathan_and_abyssal_egg`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/shi_wu/stage1_shi_wu.js:14>) | `lendersdelight:leviathan_and_abyssal_egg` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 447 | [`shi_wu/maledictus_heart_stew`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/shi_wu/stage1_shi_wu.js:24>) | `lendersdelight:maledictus_heart_stew` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 448 | [`shi_wu/villager`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/shi_wu/stage1_shi_wu.js:34>) | `easy_villagers:villager` | 隐藏村民喂养材料，无配置词条 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 449 | [`shi_wu/cooked_netherite_monstrosity_meat`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/shi_wu/stage2_shi_wu.js:3>) | `lendersdelight:cooked_netherite_monstrosity_meat` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 450 | [`shi_wu/glazed_remnant_skull`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/shi_wu/stage2_shi_wu.js:13>) | `lendersdelight:glazed_remnant_skull` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 451 | [`shi_wu/ignis`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/shi_wu/stage2_shi_wu.js:26>) | `lendersdelight:ignis` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 452 | [`shi_wu/pasta_with_witherite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/shi_wu/stage2_shi_wu.js:36>) | `lendersdelight:pasta_with_witherite` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 453 | [`shi_wu/shi_wu`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_improvement/shared/living/food_feed/shared.js:14>) | — | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |

## skin

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 454 | [`fibre/haunted_membrane`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/fibre/stage1_fibre.js:18>) | `rainbowcompound:haunted_membrane` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 455 | [巨型沙虫的皮](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage1_skin.js:3>) | `kubejs:giant_sandworm_skin` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 456 | [`skin/leather`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage1_skin.js:23>) | `minecraft:leather` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 457 | [`skin/leivekilth_rimepelt`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage1_skin.js:43>) | `monsterexpansion:leivekilth_rimepelt` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 458 | [`skin/monster_skin`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage1_skin.js:65>) | `born_in_chaos_v1:monster_skin` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 459 | [`skin/skrythe_wing_membrane`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage1_skin.js:84>) | `monsterexpansion:skrythe_wing_membrane` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 460 | [`skin/lava_eaters_skin`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage2_skin.js:3>) | `legendary_monsters:lava_eaters_skin` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 461 | [暴龙皮](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage3_skin.js:3>) | `radiation_zone_reborn:tyrant_skin` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 462 | [巨鼠皮毛](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage3_skin.js:22>) | `radiation_zone_reborn:giant_rat_fur` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 463 | [`skin/booflo_hide`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage3_skin.js:39>) | `endergetic:booflo_hide` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 464 | [`skin/frost_yeti_hair`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage3_skin.js:57>) | `jerotesvillage:frost_yeti_hair` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 465 | [`skin/giant_monster_hair`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage3_skin.js:76>) | `jerotesvillage:giant_monster_hair` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 466 | [`skin/rambler_leather`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage3_skin.js:97>) | `jerotesvillage:rambler_leather` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 467 | [`skin/rambler_skin`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage3_skin.js:115>) | `jerotesvillage:rambler_skin` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 468 | [`skin/scaly_bear_hair`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage3_skin.js:133>) | `jerotesvillage:scaly_bear_hair` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 469 | [`skin/tough_hide`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/skin/stage3_skin.js:151>) | `alexscaves:tough_hide` | 沿用 | [工坊部件与护心行装体系设计](DLC3-工坊部件与护心行装体系设计.md) |

## smithing_template_materials

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 470 | [`smithing_template_materials/amethyst_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage1_smithing_template_materials.js:3>) | `minecraft:amethyst_shard` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 471 | [`smithing_template_materials/copper_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage1_smithing_template_materials.js:15>) | `minecraft:copper_ingot` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 472 | [`smithing_template_materials/diamond`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage1_smithing_template_materials.js:28>) | `minecraft:diamond` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 473 | [`smithing_template_materials/emerald`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage1_smithing_template_materials.js:41>) | `minecraft:emerald` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 474 | [`smithing_template_materials/gold_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage1_smithing_template_materials.js:54>) | `minecraft:gold_ingot` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 475 | [`smithing_template_materials/iron_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage1_smithing_template_materials.js:67>) | `minecraft:iron_ingot` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 476 | [`smithing_template_materials/lapis_lazuli`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage1_smithing_template_materials.js:83>) | `minecraft:lapis_lazuli` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 477 | [`smithing_template_materials/manyullyn_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage1_smithing_template_materials.js:96>) | `sodom_expansion:manyullyn_ingot` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 478 | [`smithing_template_materials/redstone_wire`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage1_smithing_template_materials.js:111>) | `minecraft:redstone_wire` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 479 | [`smithing_template_materials/villager_metal_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage1_smithing_template_materials.js:124>) | `jerotesvillage:villager_metal_ingot` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 480 | [`smithing_template_materials/forgotten_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage2_smithing_template_materials.js:3>) | `undergarden:forgotten_ingot` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 481 | [`smithing_template_materials/froststeel_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage2_smithing_template_materials.js:15>) | `undergarden:froststeel_ingot` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 482 | [`smithing_template_materials/ignitium_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage2_smithing_template_materials.js:34>) | `cataclysm:ignitium_ingot` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 483 | [`smithing_template_materials/netherite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage2_smithing_template_materials.js:51>) | `minecraft:netherite_ingot` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 484 | [`smithing_template_materials/regalium_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage2_smithing_template_materials.js:64>) | `undergarden:regalium_crystal` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 485 | [`smithing_template_materials/undergarden_utherium`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage2_smithing_template_materials.js:76>) | `undergarden:utherium_crystal` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 486 | [`smithing_template_materials/fire_secretor_adhesive`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage3_smithing_template_materials.js:3>) | `jerotesvillage:fire_secretor_adhesive` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 487 | [`smithing_template_materials/lightning_worm_chitin`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage3_smithing_template_materials.js:16>) | `jerotesvillage:lightning_worm_chitin` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 488 | [`smithing_template_materials/meror_metal_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage3_smithing_template_materials.js:29>) | `jerotesvillage:meror_metal_ingot` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 489 | [`smithing_template_materials/refine_meror_metal_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage3_smithing_template_materials.js:45>) | `jerotesvillage:refine_meror_metal_ingot` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 490 | [`smithing_template_materials/serpon_alloy_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/smithing_template_materials/stage3_smithing_template_materials.js:61>) | `jerotesvillage:serpon_alloy_ingot` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |

## socket

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 491 | [`socket/ancient_drive_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:3>) | `eeeabsmobs:ancient_drive_crystal` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 492 | [`socket/corrupted_soul`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:17>) | `legendary_monsters:corrupted_soul` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 493 | [`socket/abyssal_sacrifice`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:29>) | `cataclysm:abyssal_sacrifice` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 494 | [`socket/air_rune`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:49>) | `legendary_monsters:air_rune` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 495 | [`socket/amethyst`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:71>) | `minecraft:amethyst_shard` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 496 | [`socket/bone_heart`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:95>) | `born_in_chaos_v1:bone_heart` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 497 | [`socket/chungus_emerald`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:111>) | `soulsweapons:chungus_emerald` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 498 | [`socket/cogwheel`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:126>) | `create:cogwheel` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 499 | [`socket/crystallized_coral_fragments`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:140>) | `cataclysm:crystallized_coral_fragments` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 500 | [`socket/crystallized_coral`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:159>) | `cataclysm:crystallized_coral` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 501 | [`socket/dark_atrium`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:178>) | `born_in_chaos_v1:dark_atrium` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 502 | [`socket/diamond_heart`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:194>) | `quark:diamond_heart` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 503 | [`socket/diamond`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:210>) | `minecraft:diamond` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 504 | [`socket/emerald`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:227>) | `minecraft:emerald` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 505 | [`socket/ender_eye`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:248>) | `minecraft:ender_eye` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 506 | [`socket/ender_pearl`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:264>) | `minecraft:ender_pearl` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 507 | [`socket/envy_gem_ex`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:284>) | `sodom_expansion:envy_gem` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 508 | [`socket/essence_of_eventide`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:308>) | `soulsweapons:essence_of_eventide` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 509 | [`socket/ethereal_spirit`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:328>) | `born_in_chaos_v1:ethereal_spirit` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 510 | [`socket/experience_nugget`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:344>) | `create:experience_nugget` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 511 | [`socket/fang_charm`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:359>) | `art_of_forging:fang_charm` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 512 | [`socket/fel_lamp`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:379>) | `born_in_chaos_v1:fel_lamp` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 513 | [`socket/frozen_rune`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:403>) | `legendary_monsters:frozen_rune` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 514 | [`socket/greed_gem_ex`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:419>) | `sodom_expansion:greed_gem_ex` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 515 | [`socket/greed_gem`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:444>) | `sodom_expansion:greed_gem` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 516 | [`socket/guardian_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:488>) | `eeeabsmobs:guardian_core` | 沿用 | [诅咒戒指与咒魂体系设计](DLC3-诅咒戒指与咒魂体系设计.md) |
| 517 | [`socket/gunpowder`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:501>) | `minecraft:gunpowder` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 518 | [`socket/heart_of_ender`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:517>) | `art_of_forging:heart_of_ender` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 519 | [`socket/lacrima`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:539>) | `cataclysm:lacrima` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 520 | [`socket/lapis`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:561>) | `minecraft:lapis_lazuli` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 521 | [`socket/lord_pumpkinheads_lamp`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:578>) | `born_in_chaos_v1:lord_pumpkinheads_lamp` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 522 | [`socket/nature_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:598>) | `legendary_monsters:nature_crystal` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 523 | [`socket/nautilus_shell`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:617>) | `minecraft:nautilus_shell` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 524 | [`socket/orbofthe_summoner`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:634>) | `born_in_chaos_v1:orbofthe_summoner` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 525 | [`socket/phantom_power`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:650>) | `born_in_chaos_v1:phantom_powder` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 526 | [`socket/piglin_golden_fire`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:666>) | `jerotesvillage:piglin_golden_fire` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 527 | [`socket/polished_rose_quartz`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:686>) | `create:polished_rose_quartz` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 528 | [`socket/primordial_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:705>) | `biomancy:primordial_core` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 529 | [`socket/pristine_amethyst`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:722>) | `tetra:pristine_amethyst` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 530 | [`socket/pristine_diamond`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:746>) | `tetra:pristine_diamond` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 531 | [`socket/pristine_emerald`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:763>) | `tetra:pristine_emerald` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 532 | [`socket/pristine_lapis`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:783>) | `tetra:pristine_lapis` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 533 | [`socket/red_stone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:800>) | `minecraft:redstone` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 534 | [`socket/sculk_heart`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:816>) | `pasterdream:sculk_heart` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 535 | [`socket/seedof_chaos`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:832>) | `born_in_chaos_v1:seedof_chaos` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 536 | [`socket/shards_of_malice`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:848>) | `art_of_forging:shards_of_malice` | 沿用 | [诅咒戒指与咒魂体系设计](DLC3-诅咒戒指与咒魂体系设计.md) |
| 537 | [`socket/sigil_of_eden`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:870>) | `art_of_forging:sigil_of_eden` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 538 | [`socket/smoldering_infernal_ember`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:899>) | `born_in_chaos_v1:smoldering_infernal_ember` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 539 | [`socket/socket_undergarden_forgotten`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:915>) | `undergarden:forgotten_nugget` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 540 | [`socket/socket_undergarden_froststeel`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:940>) | `undergarden:froststeel_nugget` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 541 | [`socket/socket_undergarden_utherium`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:964>) | `undergarden:utheric_shard` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 542 | [`socket/transformative_flower`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:988>) | `born_in_chaos_v1:transformative_flower` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 543 | [`socket/vobrite_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:1004>) | `art_of_forging:vobrite_crystal` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 544 | [`socket/void_worm_eye`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:1025>) | `alexsmobs:void_worm_eye` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 545 | [`socket/wrath_gem_ex`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:1050>) | `sodom_expansion:wrath_gem_ex` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 546 | [`socket/wrath_gem`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:1075>) | `sodom_expansion:wrath_gem` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 547 | [`socket/earth_heart`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage1_socket.js:1094>) | `enigmaticlegacy:earth_heart` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 548 | [`socket/guardian_cube`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:3>) | `eeeabsmobs:guardian_cube` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 549 | [`socket/ancient_star`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:16>) | `kubejs:ancient_star` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 550 | [`socket/azure_neodymium_node`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:31>) | `alexscaves:azure_neodymium_node` | 沿用 | [磁场体系设计](DLC3-磁场体系设计.md) |
| 551 | [`socket/blue_heart_of_the_sea`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:50>) | `pasterdream:blue_heart_of_the_sea` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 552 | [`socket/demon_heart`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:69>) | `soulsweapons:demon_heart` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 553 | [`socket/dyedreamquartz`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:91>) | `pasterdream:dyedreamquartz` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 554 | [`socket/essence_of_luminescence`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:113>) | `soulsweapons:essence_of_luminescence` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 555 | [`socket/fissile_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:128>) | `alexscaves:fissile_core` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 556 | [`socket/fragment_of_eden`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:147>) | `art_of_forging:fragment_of_eden` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 557 | [`socket/ghast_tear`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:166>) | `minecraft:ghast_tear` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 558 | [`socket/machine_star`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:182>) | `kubejs:machine_star` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 559 | [`socket/magma_cream`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:205>) | `minecraft:magma_cream` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 560 | [`socket/meltdream_crystal_0`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:224>) | `pasterdream:meltdream_crystal_0` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 561 | [`socket/monochrome`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:263>) | `kubejs:monochrome` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 562 | [`socket/nether_star`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:279>) | `minecraft:nether_star` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 563 | [`socket/nuclear_furnace_component`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:296>) | `alexscaves:nuclear_furnace_component` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 564 | [`socket/occult_gem`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:315>) | `alexscaves:occult_gem` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 565 | [`socket/protect_deck`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:333>) | `pasterdream:protect_deck` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 566 | [`socket/pure_darkness`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:351>) | `alexscaves:pure_darkness` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 567 | [`socket/quartz`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:372>) | `minecraft:quartz` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 568 | [`socket/regalium_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:392>) | `undergarden:regalium_crystal` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 569 | [`socket/scarlet_neodymium_node`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:407>) | `alexscaves:scarlet_neodymium_node` | 沿用 | [磁场体系设计](DLC3-磁场体系设计.md) |
| 570 | [`socket/telecore`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:426>) | `alexscaves:telecore` | 沿用 | [磁场体系设计](DLC3-磁场体系设计.md) |
| 571 | [`socket/time_hourglass`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:442>) | `pasterdream:time_hourglass` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 572 | [`socket/uranium_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:458>) | `alexscaves:uranium_shard` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 573 | [`socket/uranium`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:480>) | `alexscaves:uranium` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 574 | [`socket/will_o_wisp`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:502>) | `netherexp:will_o_wisp` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 575 | [`socket/windrunner_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:522>) | `pasterdream:windrunner_crystal` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 576 | [`socket/withered_demon_heart`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:539>) | `soulsweapons:withered_demon_heart` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 577 | [`socket/twisted_heart`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:551>) | `enigmaticlegacy:twisted_heart` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 578 | [`socket/pure_heart`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:571>) | `enigmaticaddons:pure_heart` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 579 | [`socket/flame_star`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage2_socket.js:590>) | `cloudy:flame_star` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 580 | [荧岩晶](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:3>) | `radiation_zone_reborn:radiance_crystal_shard` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 581 | [沙尘之星](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:17>) | `radiation_zone_reborn:dust_star` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 582 | [风眼](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:29>) | `radiation_zone_reborn:dustorm_eye` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 583 | [放射焰](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:41>) | `radiation_zone_reborn:radioactive_flame` | 沿用 | [癫火体系设计](DLC3-癫火体系设计.md) |
| 584 | [放射珍珠](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:56>) | `radiation_zone_reborn:radiant_pearl` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 585 | [`socket/amber_curiosity`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:71>) | `alexscaves:amber_curiosity` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 586 | [`socket/ancient_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:87>) | `unusualend:ancient_shard` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 587 | [`socket/chorus_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:103>) | `legendary_monsters:chorus_crystal` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 588 | [`socket/citrine_chunk`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:120>) | `unusualend:citrine_chunk` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 589 | [`socket/creat_netherstarite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:139>) | `rainbowcompound:netherstar_ingot` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 590 | [`socket/dragon_egg`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:167>) | `minecraft:dragon_egg` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 591 | [`socket/eye_gem`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:181>) | `kubejs:eye_gem` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 592 | [`socket/gazing_pearl`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:200>) | `alexscaves:gazing_pearl` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 593 | [`socket/halite_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:216>) | `outer_end:halite_crystal` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 594 | [`socket/immortal_embryo`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:232>) | `alexscaves:immortal_embryo` | 沿用 | [雷霆体系设计](DLC3-雷霆体系设计.md) |
| 595 | [`socket/levitation_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:251>) | `outer_end:levitation_core` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 596 | [`socket/pearl`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:287>) | `alexscaves:pearl` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 597 | [`socket/pylon_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:305>) | `thermal_shock:pylon_core` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 598 | [`socket/pyrogenic_pylon_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:319>) | `thermal_shock:pyrogenic_pylon_core` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 599 | [`socket/bloodstone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:335>) | `thermal_shock:bloodstone` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 600 | [`socket/ruby`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:352>) | `thermal_shock:ruby` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 601 | [`socket/rainbow_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:370>) | `kubejs:rainbow_core` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 602 | [`socket/shiny_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:400>) | `unusualend:shiny_crystal` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 603 | [`socket/void_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:419>) | `cataclysm:void_core` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 604 | [`socket/volcanic_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:435>) | `alexscaves:volcanic_core` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 605 | [`socket/envy_gem`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:452>) | `sodom_expansion:envy_gem` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 606 | [`socket/bismuth`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:474>) | `thermal_shock:bismuth` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 607 | [`socket/cryonic_energy`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:492>) | `thermal_shock:cryonic_energy` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 608 | [`socket/cosmic_heart`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/socket/stage3_socket.js:506>) | `enigmaticlegacy:cosmic_heart` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |

## spellstone

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 609 | [`spellstone/golem_heart`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage1.js:2>) | `enigmaticlegacy:golem_heart` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 610 | [`spellstone/ocean_stone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage1.js:17>) | `enigmaticlegacy:ocean_stone` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 611 | [`spellstone/hell_blade_charm`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage1.js:35>) | `enigmaticaddons:hell_blade_charm` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 612 | [`spellstone/illusion_lantern`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage1.js:53>) | `enigmaticaddons:illusion_lantern` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 613 | [`spellstone/void_pearl`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage1.js:71>) | `enigmaticlegacy:void_pearl` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 614 | [`spellstone/eye_of_nebula`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage1.js:89>) | `enigmaticlegacy:eye_of_nebula` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 615 | [`spellstone/energized_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage1.js:107>) | `cloudy:energized_core` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 616 | [`spellstone/blazing_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage1.js:125>) | `enigmaticlegacy:blazing_core` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 617 | [`spellstone/forgotten_ice`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage1.js:143>) | `enigmaticaddons:forgotten_ice` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 618 | [`spellstone/angel_blessing`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage1.js:161>) | `enigmaticlegacy:angel_blessing` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 619 | [`spellstone/revival_leaf`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage1.js:179>) | `enigmaticaddons:revival_leaf` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 620 | [`spellstone/lost_engine`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage1.js:197>) | `enigmaticaddons:lost_engine` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |
| 621 | [`spellstone/etherium_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/spellstone/stage2.js:2>) | `enigmaticaddons:etherium_core` | 沿用 | [战术卷轴与法术石体系设计](DLC3-战术卷轴与法术石体系设计.md) |

## stone

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 622 | [`misc/chiseled_ancient_dripstone_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:34>) | `legendary_monsters:chiseled_ancient_dripstone_shard` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 623 | [`stone/ancient_spike`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:3>) | `legendary_monsters:ancient_spike` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 624 | [`stone/andesite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:26>) | `minecraft:andesite` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 625 | [`stone/brick`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:43>) | `minecraft:brick` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 626 | [`stone/diorite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:66>) | `minecraft:diorite` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 627 | [`stone/dirt`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:83>) | `minecraft:dirt` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 628 | [`stone/eumus_brick`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:119>) | `endergetic:eumus_brick` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 629 | [`stone/fel_soil`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:138>) | `born_in_chaos_v1:fel_soil` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 630 | [`stone/flint`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:156>) | `minecraft:flint` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 631 | [`stone/granite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:176>) | `minecraft:granite` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 632 | [`stone/moonstone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:193>) | `soulsweapons:moonstone` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 633 | [`stone/prismarine_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:231>) | `minecraft:prismarine_shard` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 634 | [`stone/redstone_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:250>) | `minecraft:redstone_block` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 635 | [`stone/undergarden_depthrock`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:269>) | `undergarden:depthrock` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 636 | [`stone/undergarden_shiverstone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:295>) | `undergarden:shiverstone` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 637 | [`stone/earth_heart_fragment`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage1_stone.js:321>) | `enigmaticaddons:earth_heart_fragment` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 638 | [`stone/acidic_radrock`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage2_stone.js:3>) | `alexscaves:acidic_radrock` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 639 | [`stone/azure_neodymium_pillar`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage2_stone.js:28>) | `alexscaves:azure_neodymium_pillar` | 沿用 | [磁场体系设计](DLC3-磁场体系设计.md) |
| 640 | [`stone/crimson_obsidian`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage2_stone.js:52>) | `soulsweapons:crimson_obsidian` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 641 | [`stone/nether_brick`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage2_stone.js:76>) | `minecraft:nether_brick` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 642 | [`stone/radrock`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage2_stone.js:95>) | `alexscaves:radrock` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 643 | [`stone/scarlet_neodymium_pillar`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage2_stone.js:116>) | `alexscaves:scarlet_neodymium_pillar` | 沿用 | [磁场体系设计](DLC3-磁场体系设计.md) |
| 644 | [`stone/shadow_stone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage2_stone.js:138>) | `pasterdream:shadow_stone` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 645 | [`stone/abyssmarine`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage3_stone.js:3>) | `alexscaves:abyssmarine` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 646 | [`stone/altered_entropite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage3_stone.js:31>) | `echovoids:altered_entropite` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 647 | [`stone/ancient_stone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage3_stone.js:56>) | `outer_end:ancient_stone` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 648 | [`stone/corrode_stone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage3_stone.js:77>) | `echovoids:corrode_stone` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 649 | [`stone/firelight_stone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage3_stone.js:96>) | `jerotesvillage:firelight_stone` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 650 | [`stone/gneiss`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage3_stone.js:119>) | `unusualend:gneiss` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 651 | [`stone/primal_magma`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage3_stone.js:137>) | `alexscaves:primal_magma` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 652 | [`stone/permafrost`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage3_stone.js:161>) | `thermal_shock:permafrost` | 沿用 | [冰霜体系设计](DLC3-冰霜体系设计.md) |
| 653 | [`stone/stromatolite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage3_stone.js:181>) | `outer_end:stromatolite` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 654 | [`stone/tectonic_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage3_stone.js:200>) | `alexscaves:tectonic_shard` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 655 | [`stone/violite`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage3_stone.js:218>) | `outer_end:violite` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |
| 656 | [`stone/void_stone`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/stone/stage3_stone.js:237>) | `cataclysm:void_stone` | 沿用 | [石骨易碎刃与矿晶镶嵌体系设计](DLC3-石骨易碎刃与矿晶镶嵌体系设计.md) |

## summoner_core

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 657 | [`summoner_core/summoner_crystal_of_sandstorm`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage1.js:49>) | `legendary_monsters:crystal_of_sandstorm` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 658 | [`summoner_core/summoner_nature_crystal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage1.js:49>) | `legendary_monsters:nature_crystal` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 659 | [`summoner_core/summoner_frozen_rune`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage1.js:49>) | `legendary_monsters:frozen_rune` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 660 | [`summoner_core/summoner_corrupted_soul`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage1.js:49>) | `legendary_monsters:corrupted_soul` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 661 | [`summoner_core/summoner_sculk_heart`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage1.js:49>) | `pasterdream:sculk_heart` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 662 | [`summoner_core/summoner_ice_gauntlet`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage1.js:49>) | `block_factorys_bosses:ice_gauntlet` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 663 | [`summoner_core/summoner_cursium_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage1.js:49>) | `cataclysm:cursium_ingot` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 664 | [`summoner_core/summoner_withered_horn`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage2.js:55>) | `legendary_monsters:withered_horn` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 665 | [`summoner_core/summoner_monochrome`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage2.js:55>) | `kubejs:monochrome` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 666 | [`summoner_core/summoner_witherite_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage2.js:55>) | `cataclysm:witherite_ingot` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 667 | [`summoner_core/summoner_monstrous_horn`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage2.js:55>) | `cataclysm:monstrous_horn` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 668 | [`summoner_core/summoner_essence_of_the_storm`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage2.js:55>) | `cataclysm:essence_of_the_storm` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 669 | [`summoner_core/summoner_sandstorm_in_a_bottle`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage2.js:55>) | `cataclysm:sandstorm_in_a_bottle` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 670 | [`summoner_core/summoner_guardian_cube`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage2.js:55>) | `eeeabsmobs:guardian_cube` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 671 | [`summoner_core/summoner_ignitium_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage2.js:55>) | `cataclysm:ignitium_ingot` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 672 | [`summoner_core/summoner_void_core`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage3.js:31>) | `cataclysm:void_core` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 673 | [`summoner_core/summoner_enderite_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage3.js:31>) | `cataclysm:enderite_block` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 674 | [`summoner_core/summoner_portal_shard`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage3.js:31>) | `legendary_monsters:portal_shard` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 675 | [`summoner_core/summoner_refine_meror_metal_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/summoner_core/stage3.js:31>) | `jerotesvillage:refine_meror_metal_ingot` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |

## tool

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 676 | [`tool/tool_double`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:248>) | `tetra:modular_double` | 本轮补齐 | [可换采集工具与工坊接口设计](DLC3-可换采集工具与工坊接口设计.md) |
| 677 | [`tool/tool_single`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:256>) | `tetra:single_gai` | 本轮补齐 | [可换采集工具与工坊接口设计](DLC3-可换采集工具与工坊接口设计.md) |
| 678 | [`tool/tool_knife`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:264>) | `tetra:sword_renew` | 本轮补齐 | [可换采集工具与工坊接口设计](DLC3-可换采集工具与工坊接口设计.md) |

## toulu

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 679 | [`toulu/anthony_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:3>) | `sodom_expansion:anthony_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 680 | [`toulu/aptrgangr_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:24>) | `cataclysm:aptrgangr_head` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 681 | [`toulu/boed_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:45>) | `sodom_expansion:boed_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 682 | [`toulu/bokuka_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:62>) | `sodom_expansion:bokuka_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 683 | [`toulu/bokushuu_ingot1`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:82>) | `sodom_expansion:bokushuu_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 684 | [`toulu/kleve_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:100>) | `sodom_expansion:kleve_ingot` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 685 | [`toulu/kobolediator_skull`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:122>) | `cataclysm:kobolediator_skull` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 686 | [`toulu/lifestealer_skull`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:144>) | `born_in_chaos_v1:lifestealer_skull` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 687 | [`toulu/nightmare_stalker_skull`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:162>) | `born_in_chaos_v1:nightmare_stalker_skull` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 688 | [`toulu/pile_of_skulls`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:180>) | `born_in_chaos_v1:pile_of_skulls` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 689 | [`toulu/senn_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:198>) | `sodom_expansion:senn_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 690 | [`toulu/shattered_skull`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:220>) | `born_in_chaos_v1:shattered_skull` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 691 | [`toulu/zap_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:238>) | `sodom_expansion:zap_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 692 | [`toulu/zombie_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:254>) | `minecraft:zombie_head` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 693 | [`toulu/bokushuu_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:276>) | `sodom_expansion:bokushuu_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 694 | [`toulu/adam_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:294>) | `sodom_expansion:adam_ingot` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 695 | [`toulu/saizuki_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage1_toulu.js:310>) | `sodom_expansion:saizuki_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 696 | [`toulu/remnant_skull`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage2_toulu.js:3>) | `cataclysm:remnant_skull` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 697 | [`toulu/wither_skeleton_skull`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage2_toulu.js:21>) | `minecraft:wither_skeleton_skull` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 698 | [`toulu/anthony_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage2_toulu.js:43>) | `sodom_expansion:anthony_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 699 | [`toulu/boed_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage2_toulu.js:59>) | `sodom_expansion:boed_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 700 | [`toulu/bokuka_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage2_toulu.js:74>) | `sodom_expansion:bokuka_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 701 | [`toulu/senn_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage2_toulu.js:89>) | `sodom_expansion:senn_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 702 | [`toulu/zap_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage2_toulu.js:109>) | `sodom_expansion:zap_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 703 | [`toulu/behemoth_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage2_toulu.js:123>) | `sodom_expansion:behemoth_ingot` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 704 | [`toulu/murderer_bokushuu_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage2_toulu.js:138>) | `sodom_expansion:murderer_bokushuu_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 705 | [`toulu/bmc_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage2_toulu.js:152>) | `sodom_expansion:bmc_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 706 | [沙尘人头颅](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage3_toulu.js:3>) | `radiation_zone_reborn:dustorm_head` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 707 | [`toulu/dragon_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage3_toulu.js:15>) | `minecraft:dragon_head` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 708 | [`toulu/stardome_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage3_toulu.js:32>) | `sodom_expansion:stardome_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 709 | [`toulu/boogeyman_head`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/toulu/stage3_toulu.js:47>) | `sodom_expansion:boogeyman_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |

## trim_smithing_template

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 710 | [`trim_smithing_template/coast_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:3>) | `minecraft:coast_armor_trim_smithing_template` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 711 | [`trim_smithing_template/dune_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:12>) | `minecraft:dune_armor_trim_smithing_template` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 712 | [`trim_smithing_template/host_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:20>) | `minecraft:host_armor_trim_smithing_template` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 713 | [`trim_smithing_template/raiser_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:28>) | `minecraft:raiser_armor_trim_smithing_template` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 714 | [`trim_smithing_template/rift_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:36>) | `netherexp:rift_armor_trim_smithing_template` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 715 | [`trim_smithing_template/sentry_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:48>) | `minecraft:sentry_armor_trim_smithing_template` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 716 | [`trim_smithing_template/shaper_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:56>) | `minecraft:shaper_armor_trim_smithing_template` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 717 | [`trim_smithing_template/silence_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:64>) | `minecraft:silence_armor_trim_smithing_template` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 718 | [`trim_smithing_template/tide_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:72>) | `minecraft:tide_armor_trim_smithing_template` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 719 | [`trim_smithing_template/vex_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:80>) | `minecraft:vex_armor_trim_smithing_template` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 720 | [`trim_smithing_template/ward_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:88>) | `minecraft:ward_armor_trim_smithing_template` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 721 | [`trim_smithing_template/wayfinder_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:96>) | `minecraft:wayfinder_armor_trim_smithing_template` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 722 | [`trim_smithing_template/wild_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage1_trim_smithing_template.js:104>) | `minecraft:wild_armor_trim_smithing_template` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 723 | [`trim_smithing_template/rib_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage2_trim_smithing_template.js:3>) | `minecraft:rib_armor_trim_smithing_template` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 724 | [`trim_smithing_template/snout_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage2_trim_smithing_template.js:11>) | `minecraft:snout_armor_trim_smithing_template` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 725 | [`trim_smithing_template/spirit_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage2_trim_smithing_template.js:19>) | `netherexp:spirit_armor_trim_smithing_template` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 726 | [`trim_smithing_template/valor_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage2_trim_smithing_template.js:27>) | `netherexp:valor_armor_trim_smithing_template` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 727 | [`trim_smithing_template/ancient_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage3_trim_smithing_template.js:3>) | `unusualend:ancient_armor_trim_smithing_template` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 728 | [`trim_smithing_template/eye_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage3_trim_smithing_template.js:11>) | `minecraft:eye_armor_trim_smithing_template` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 729 | [`trim_smithing_template/polarity_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage3_trim_smithing_template.js:19>) | `alexscaves:polarity_armor_trim_smithing_template` | 沿用 | [磁场体系设计](DLC3-磁场体系设计.md) |
| 730 | [`trim_smithing_template/serpent_dominater_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage3_trim_smithing_template.js:27>) | `jerotesvillage:serpent_dominater_armor_trim_smithing_template` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 731 | [`trim_smithing_template/spire_armor_trim_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage3_trim_smithing_template.js:35>) | `minecraft:spire_armor_trim_smithing_template` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 732 | [`trim_smithing_template/scaly_bear_upgrade_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/trim_smithing_template/stage3_trim_smithing_template.js:43>) | `jerotesvillage:scaly_bear_upgrade_smithing_template` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |

## upgrade_templates

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 733 | [`upgrade_templates/cursium_upgrade_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/upgrade_templates/stage1_upgrade_templates.js:3>) | `cataclysm:cursium_upgrade_smithing_template` | 沿用 | [诅咒戒指与咒魂体系设计](DLC3-诅咒戒指与咒魂体系设计.md) |
| 734 | [`upgrade_templates/dark_upgrade`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/upgrade_templates/stage1_upgrade_templates.js:18>) | `born_in_chaos_v1:dark_upgrade` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 735 | [`upgrade_templates/phantom_membrane_upgrade`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/upgrade_templates/stage1_upgrade_templates.js:33>) | `kubejs:phantom_membrane_upgrade` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 736 | [`upgrade_templates/forgotten_upgrade_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/upgrade_templates/stage2_upgrade_templates.js:3>) | `undergarden:forgotten_upgrade_smithing_template` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 737 | [`upgrade_templates/ignitium_upgrade_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/upgrade_templates/stage2_upgrade_templates.js:19>) | `cataclysm:ignitium_upgrade_smithing_template` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 738 | [`upgrade_templates/netherite_upgrade_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/upgrade_templates/stage2_upgrade_templates.js:35>) | `minecraft:netherite_upgrade_smithing_template` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 739 | [`upgrade_templates/magicka_scale_upgrade_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/upgrade_templates/stage3_upgrade_templates.js:3>) | `jerotesvillage:magicka_scale_upgrade_smithing_template` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 740 | [`upgrade_templates/meror_standard_upgrade_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/upgrade_templates/stage3_upgrade_templates.js:28>) | `jerotesvillage:meror_standard_upgrade_smithing_template` | 沿用 | [护甲纹饰与升格体系设计](DLC3-护甲纹饰与升格体系设计.md) |
| 741 | [`upgrade_templates/mint_upgrade_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/upgrade_templates/stage3_upgrade_templates.js:44>) | `outer_end:mint_upgrade_template` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 742 | [`upgrade_templates/pearlescent_upgrade_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/upgrade_templates/stage3_upgrade_templates.js:60>) | `unusualend:pearlescent_upgrade_smithing_template` | 沿用 | [暴击幸运与横扫体系设计](DLC3-暴击幸运与横扫体系设计.md) |
| 743 | [`upgrade_templates/slavery_supervisor_upgrade_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/upgrade_templates/stage3_upgrade_templates.js:76>) | `jerotesvillage:slavery_supervisor_upgrade_smithing_template` | 沿用 | [召唤援击体系设计](DLC3-召唤援击体系设计.md) |
| 744 | [`upgrade_templates/zenith_smithing_template`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/upgrade_templates/stage3_upgrade_templates.js:88>) | `thermal_shock:zenith_smithing_template` | 沿用 | [贯虹蓄力体系设计](DLC3-贯虹蓄力体系设计.md) |

## wood

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 745 | [`wood/oak`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/disabled.js:25>) | `minecraft:bedrock` | 基岩覆盖的隐藏橡木入口。普通木柄沿本体加工 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 746 | [`wood/acacia`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:3>) | `minecraft:acacia_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 747 | [`wood/ancient_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:23>) | `quark:ancient_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 748 | [`wood/azalea_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:43>) | `quark:azalea_planks` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 749 | [`wood/birch`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:64>) | `minecraft:birch_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 750 | [`wood/cactus`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:81>) | `minecraft:cactus` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 751 | [`wood/cherry`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:96>) | `minecraft:cherry_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 752 | [`wood/dark_oak`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:112>) | `minecraft:dark_oak_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 753 | [`wood/dyedreamwood`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:129>) | `pasterdream:dyedream_planks` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 754 | [`wood/jungle`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:149>) | `minecraft:jungle_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 755 | [`wood/scorched_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:166>) | `born_in_chaos_v1:scorched_planks` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 756 | [`wood/spruce`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:190>) | `minecraft:spruce_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 757 | [`wood/undergarden_smogstem`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:207>) | `undergarden:smogstem_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 758 | [`wood/yellow_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage1_wood.js:232>) | `echovoids:nillow_planks` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 759 | [风泊木板](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage2_wood.js:3>) | `pasterdream:windmoor_planks` | 沿用 | [风之力体系设计](DLC3-风之力体系设计.md) |
| 760 | [`wood/claret_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage2_wood.js:24>) | `netherexp:claret_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 761 | [`wood/crimson`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage2_wood.js:46>) | `minecraft:crimson_planks` | 沿用 | [贯虹蓄力体系设计](DLC3-贯虹蓄力体系设计.md) |
| 762 | [`wood/grongle_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage2_wood.js:69>) | `undergarden:grongle_planks` | 沿用 | [瘟疫体系设计](DLC3-瘟疫体系设计.md) |
| 763 | [`wood/shadowwood`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage2_wood.js:88>) | `pasterdream:shadow_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 764 | [`wood/thornwood_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage2_wood.js:110>) | `alexscaves:thornwood_planks` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 765 | [`wood/undergarden_grongle`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage2_wood.js:133>) | `undergarden:grongle_planks` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 766 | [`wood/undergarden_wigglewood`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage2_wood.js:158>) | `undergarden:wigglewood_planks` | 沿用 | [火焰体系设计](DLC3-火焰体系设计.md) |
| 767 | [`wood/warped`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage2_wood.js:180>) | `minecraft:warped_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 768 | [`wood/azure_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:3>) | `outer_end:azure_planks` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |
| 769 | [`wood/bitter_cold_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:24>) | `jerotesvillage:bitter_cold_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 770 | [`wood/black_yellow_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:45>) | `jerotesvillage:black_yellow_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 771 | [`wood/chorus_nest_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:64>) | `unusualend:chorus_nest_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 772 | [`wood/lucernia_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:84>) | `betterend:lucernia_planks` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 773 | [`wood/ochre_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:109>) | `thermal_shock:ochre_planks` | 沿用 | [幻影刃与剑气体系设计](DLC3-幻影刃与剑气体系设计.md) |
| 774 | [`wood/shiverglitter_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:129>) | `thermal_shock:shiverglitter_planks` | 沿用 | [贯虹蓄力体系设计](DLC3-贯虹蓄力体系设计.md) |
| 775 | [`wood/kyaneos_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:152>) | `thermal_shock:kyaneos_planks` | 沿用 | [贯虹蓄力体系设计](DLC3-贯虹蓄力体系设计.md) |
| 776 | [`wood/pewen_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:175>) | `alexscaves:pewen_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 777 | [`wood/poise_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:194>) | `endergetic:poise_planks` | 沿用 | [轻重护甲与反击体系设计](DLC3-轻重护甲与反击体系设计.md) |
| 778 | [`wood/rambler_leather_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:218>) | `jerotesvillage:rambler_leather_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 779 | [`wood/wonderland_planks`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:236>) | `jerotesvillage:wonderland_planks` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |
| 780 | [`wood/anemony_stalk`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/wood/stage3_wood.js:258>) | `echovoids:anemony_stalk` | 沿用 | [木柄刀鞘与织带体系设计](DLC3-木柄刀鞘与织带体系设计.md) |

## xuerou

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 781 | [`misc/bio_lab`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:20>) | `biomancy:bio_lab` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 782 | [`misc/digester`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:67>) | `biomancy:digester` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 783 | [`misc/primordial_cradle`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/misc/stage1_misc.js:142>) | `biomancy:primordial_cradle` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 784 | [`xuerou/flesh_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou/stage1_xuerou.js:3>) | `sodom_expansion:flesh_ingot` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 785 | [`xuerou/living_flesh`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou/stage1_xuerou.js:25>) | `biomancy:living_flesh` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 786 | [`xuerou/malignant_flesh`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou/stage1_xuerou.js:41>) | `biomancy:malignant_flesh` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 787 | [`xuerou/primal_flesh`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou/stage1_xuerou.js:63>) | `biomancy:primal_flesh` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 788 | [`xuerou/primal_orifice`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou/stage1_xuerou.js:85>) | `biomancy:primal_orifice` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 789 | [`xuerou/etherium_fresh`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou/stage3.js:2>) | `biomancy:etherium_fresh` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |

## xuerou_yaoji

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 790 | [`xuerou_yaoji/absorption_boost`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou_yaoji/stage1_xuerou_yaoji.js:3>) | `biomancy:absorption_boost` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 791 | [`xuerou_yaoji/breeding_stimulant`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou_yaoji/stage1_xuerou_yaoji.js:24>) | `biomancy:breeding_stimulant` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 792 | [`xuerou_yaoji/cleansing_serum`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou_yaoji/stage1_xuerou_yaoji.js:42>) | `biomancy:cleansing_serum` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 793 | [`xuerou_yaoji/enlargement_serum`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou_yaoji/stage1_xuerou_yaoji.js:60>) | `biomancy:enlargement_serum` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 794 | [`xuerou_yaoji/frenzy_serum`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou_yaoji/stage1_xuerou_yaoji.js:78>) | `biomancy:frenzy_serum` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 795 | [`xuerou_yaoji/healing_additive`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou_yaoji/stage1_xuerou_yaoji.js:96>) | `biomancy:healing_additive` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 796 | [`xuerou_yaoji/shrinking_serum`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou_yaoji/stage1_xuerou_yaoji.js:114>) | `biomancy:shrinking_serum` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 797 | [`xuerou_yaoji/unstable_compound`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou_yaoji/stage1_xuerou_yaoji.js:132>) | `biomancy:unstable_compound` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |
| 798 | [`xuerou_yaoji/last_stand`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/xuerou_yaoji/stage3_xuerou_yaoji.js:2>) | `biomancy:potion_serum` | 沿用 | [活体与血肉重铸体系设计](DLC3-活体与血肉重铸体系设计.md) |

## zai_bian

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 799 | [`zai_bian/abyssal_egg`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/zai_bian/stage1_zai_bian.js:3>) | `cataclysm:abyssal_egg` | 本轮补齐 | [灾变之心与独立饰品体系设计](DLC3-灾变之心与独立饰品体系设计.md) |
| 800 | [`zai_bian/essence_of_the_storm_metal`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/zai_bian/stage2_zai_bian.js:3>) | `kubejs:essence_of_the_storm_metal` | 本轮补齐 | [灾变之心与独立饰品体系设计](DLC3-灾变之心与独立饰品体系设计.md) |
| 801 | [`zai_bian/ignitium_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/zai_bian/stage2_zai_bian.js:25>) | `cataclysm:ignitium_ingot` | 本轮补齐 | [灾变之心与独立饰品体系设计](DLC3-灾变之心与独立饰品体系设计.md) |
| 802 | [`zai_bian/monstrous_horn`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/zai_bian/stage2_zai_bian.js:47>) | `cataclysm:monstrous_horn` | 本轮补齐 | [灾变之心与独立饰品体系设计](DLC3-灾变之心与独立饰品体系设计.md) |
| 803 | [`zai_bian/sandstorm_in_a_bottle`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/zai_bian/stage2_zai_bian.js:69>) | `cataclysm:sandstorm_in_a_bottle` | 本轮补齐 | [灾变之心与独立饰品体系设计](DLC3-灾变之心与独立饰品体系设计.md) |
| 804 | [`zai_bian/witherite_block`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/materials/zai_bian/stage2_zai_bian.js:91>) | `cataclysm:witherite_block` | 本轮补齐 | [灾变之心与独立饰品体系设计](DLC3-灾变之心与独立饰品体系设计.md) |

## 本地材料 JSON

| 原索引 | 原定义 | 原物品或标签 | DLC3 处置 | 对应设计 |
| ---: | --- | --- | --- | --- |
| 805 | [`materials/metal/anthony_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/anthony_ingot.json>) | `sodom_expansion:anthony_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 806 | [`materials/metal/boed_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/boed_ingot.json>) | `sodom_expansion:boed_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 807 | [`materials/metal/bokuka_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/bokuka_ingot.json>) | `sodom_expansion:bokuka_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 808 | [`materials/metal/bokushuu_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/bokushuu_ingot.json>) | `sodom_expansion:bokushuu_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 809 | [`materials/metal/experience_steel`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/experience_steel.json>) | `sodom_expansion:experience_steel_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 810 | [`materials/metal/gold`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/gold.json>) | `minecraft:gold_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 811 | [`materials/metal/iron`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/iron.json>) | `minecraft:iron_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 812 | [`materials/metal/iron1`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/iron1.json>) | `minecraft:iron_ingot` | 沿用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 813 | [`materials/metal/kleve_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/kleve_ingot.json>) | `sodom_expansion:kleve_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 814 | [`materials/metal/senn_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/senn_ingot.json>) | `sodom_expansion:senn_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 815 | [`materials/metal/test_material`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/test_material.json>) | `minecraft:structure_block` | 结构方块测试 JSON，开发验收专用 | [金属刀身与刀鞘重芯体系设计](DLC3-金属刀身与刀鞘重芯体系设计.md) |
| 816 | [`materials/metal/zap_ingot`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/metal/zap_ingot.json>) | `sodom_expansion:zap_ingot` | 沿用 | [猎首与战斗姿态体系设计](DLC3-猎首与战斗姿态体系设计.md) |
| 817 | [`materials/scale/guardianscale`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/scale/guardianscale.json>) | `pasterdream:elder_guardian_scale` | 沿用 | [渊海与潮汐体系设计](DLC3-渊海与潮汐体系设计.md) |
| 818 | [`materials/socket/crystallized_coral`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/socket/crystallized_coral.json>) | `cataclysm:crystallized_coral` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 819 | [`materials/socket/crystallized_coral_fragments`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/socket/crystallized_coral_fragments.json>) | `cataclysm:crystallized_coral_fragments` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 820 | [`materials/socket/envy_gem_ex`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/socket/envy_gem_ex.json>) | `sodom_expansion:envy_gem` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 821 | [`materials/socket/greed_gem`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/socket/greed_gem.json>) | `sodom_expansion:greed_gem` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 822 | [`materials/socket/greed_gem_ex`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/socket/greed_gem_ex.json>) | `sodom_expansion:greed_gem_ex` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 823 | [`materials/socket/polished_rose_quartz`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/socket/polished_rose_quartz.json>) | `create:polished_rose_quartz` | 沿用 | [通用刀镡镶嵌体系设计](DLC3-通用刀镡镶嵌体系设计.md) |
| 824 | [`materials/socket/prismarine_crystals`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/socket/prismarine_crystals.json>) | `minecraft:prismarine_crystals` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 825 | [`materials/socket/wrath_gem`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/socket/wrath_gem.json>) | `sodom_expansion:wrath_gem` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 826 | [`materials/socket/wrath_gem_ex`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/socket/wrath_gem_ex.json>) | `sodom_expansion:wrath_gem_ex` | 本轮补齐 | [咒印与特殊部件体系设计](DLC3-咒印与特殊部件体系设计.md) |
| 827 | [`materials/stone/eumus_brick`](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/data/tetra/materials/stone/eumus_brick.json>) | `endergetic:eumus_brick` | 沿用 | [物理破甲与猛刺体系设计](DLC3-物理破甲与猛刺体系设计.md) |

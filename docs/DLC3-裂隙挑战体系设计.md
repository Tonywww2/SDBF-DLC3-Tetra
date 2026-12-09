# DLC3 裂隙挑战体系设计

2026-12-01 审查：裂隙不占配装位，不受平衡模型的份额约束；挑战中的怪物先吃 DLC 生命倍率，再乘逐波加成、稳定与超频。

**2026-12-03 作者逐条定稿**（替换同日的「整体暂缓」）：核心加到四阶；刷怪、计时与结算由 DLC 模组自己做，不借用 Gateways；双生镜像、地脉涌现和奖牌充能（原能量供应 IV）取消。标「草拟」的数值与清单由实装时拟定，验收时调整。2026-12-08 实装，作者另定：探针按材料类别定类型，超频 IV 改用夜冥锭＋扼塞锭，充能改为主手能量供应、副手珍珠右键；玩家文本按示例批准。实装中的取法见第 10 节。

裂隙珍珠是一套可改造的挑战入口。原包三个核心各有怪池与奖励，切换核心另存可用次数；DLC3 保留按核心记次数的做法，怪池与奖励改按主包的维度阶段。 [原裂隙 I](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/gateways/rift_core/rift_core_1.js:12>) · [原裂隙 II](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/gateways/rift_core/rift_core_2.js:12>) · [原裂隙 III](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/gateways/rift_core/rift_core_3.js:12>) · [原怪池与充能记录](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/gateways/rift_core/event.js:1>) · [主包维度阶段](<C:/Users/Tony/AppData/Roaming/PrismLauncher/instances/SenDimsBanForges/minecraft/kubejs/server_scripts/enemy/enemy_attributes_patterns.js:320>) · [主包传送门构建器](<C:/Users/Tony/AppData/Roaming/PrismLauncher/instances/SenDimsBanForges/minecraft/kubejs/server_scripts/enemy/gateways/gateway_helpers.js:51>)

## 1. 裂隙珍珠

- Tetra 模块化物品，三个部件：**核心**（主）、**稳定器**、**探针**。坚冰之炬占探针位，装炬时不能装探针。
- **超频 I–V** 是核心上的工艺，逐级解锁（第 5 节）。
- 手持珍珠右键地面，在点击处开一场裂隙，扣当前核心 1 次。
- 次数按核心档分开记：首次施工某档核心时登记 1 次；换核心、拆装、换材料沿用各档已记的余量。

## 2. 核心与充能

| 核心 | 开放与施工 | 次数上限 | 充能 | 波数 | 首轮每波普通怪数 |
| --- | --- | ---: | --- | ---: | --- |
| I | 1.1 深境一层后；铜块＋紫水晶块＋末影珍珠 | 2 | 能量供应 I：红石块＋紫水晶块＋末影珍珠 | 3 | 4／5／6 |
| II | 2.1 深境二层后；感应砖＋魔力钢锭＋震动合金锭 | 3 | 能量供应 II：震动合金锭＋红石块＋紫晶石 | 4 | 5／6／7／8 |
| III | 3.1.2 小行星带后；虚空核心＋末地钢锭＋泪宝石 | 4 | 能量供应 III：泪宝石＋熔核炽铁＋末影珍珠 | 5 | 6／7／8／9／10 |
| IV | 4.1 土卫六后；草拟：冰晶合金锭＋陨铁锭＋生物电池 | 5 | 能量供应 IV（草拟）：生物电池＋冰晶合金锭＋末影珍珠 | 6 | 7／8／9／10／11／12 |

- 能量供应 N 给 N 阶及以上的当前核心加 1 次，不超过该核心的上限。
- 能量供应在合成台用表中三样合成。充能时主手拿能量供应、副手拿珍珠右键（2026-12-08 作者定），另从背包扣裂隙残片（草拟：每次 1 份）。
- 龙蛋按主包原用途保留。 [原奖牌充能（取消）](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/gateways/rift_core/energy_supply_4.js:6>)

## 3. 地区档与怪池

- **地区档**按主包的维度阶段（主世界照主包的特殊规则，解锁空岛之下后为 3.3）：1.x 为 I，2.x 为 II，3.x 为 III，4.x 为 IV。0.1 的地区（豆腐世界、未解锁时的主世界）不能开裂隙（草拟）。
- **任意组合。** 任何核心可在任何地区开：怪池和怪的强度按所在地区；波数、每波怪数和时限按核心；裂隙残片与 DLC 施工料按核心与地区中较低的一档。
- **怪池逐地区手列**（草拟，清单在 `tools/design_model/gen_rift.py`）。有主包网关的地区取该网关用到的普通怪；没有网关的地区按主包怪物表（`enemy_attributes_mobs.js`）里该维度的怪手列。精英是每波换入的别类怪。
- **神话Boss**用于坚冰之炬和超频 V：有清单的地区取主包网关用到的 Apotheosis 首领；清单为空时取 Apotheosis 里维度含该地区的首领（主包 `enemy/boss/` 按维度注册）；两者都没有时，该地区不能用炬，超频 V 不加首领。

| 地区（主包阶段） | 档 | 常见怪（草拟） | 精英（草拟） | 神话Boss | 每波材料（草拟） |
| --- | --- | --- | --- | --- | --- |
| 深境一层（1.1） | I | 僵尸、骷髅、蜘蛛（`sdbf_dr1_g1`） | `species:ghoul`、女巫 | `sdbf:deep_realm_1/` 两种 | 铁锭、金锭 |
| 暮色森林（1.2） | I | `kobold`、`redcap`、`skeleton_druid` | `fire_beetle` | 维度首领池 | 铁木锭、渡鸦羽毛 |
| 天境（1.2） | I | `cockatrice`、`blue_swet`、`deep_aether:venomite` | `zephyr` | 维度首领池 | 神能晶片、紫晶石 |
| 月球（1.2） | I | 僵尸、`corrupted_lunarian`、流浪者（`sdbf_moon_g1`） | 蜘蛛、`star_crawler` | `sdbf:moon/` 两种 | 戴斯锭、铁锭 |
| 下界（1.3） | I | 僵尸猪灵、`demon_eye`、烈焰人（`sdbf_nether_g1`） | 僵尸疣猪兽、凋灵骷髅 | `apotheosis:the_nether/` 三种 | 金锭、烈焰棒 |
| 火星（1.4） | I | `martian_raptor`、尸壳、幻翼（`sdbf_mars_g1`） | 僵尸疣猪兽、凋灵骷髅 | `sdbf:mars/` 两种 | 金锭、紫金锭 |
| 深境二层（2.1） | II | `pixie`、`spore_zombie`、`spore_skeleton`（`sdbf_dr2_g1`） | `granite_elemental`、`possess_armor` | `sdbf:deep_realm_2/` 三种 | 神秘碱晶 |
| 金星（2.1） | II | `pygro`、`zombified_pygro`、`mogler` | `pygro_brute`、`zombified_mogler` | 维度首领池 | 耐热金属锭 |
| 水星（2.1） | II | `zombified_mogler`、岩浆怪、`koboleton` | `wadjet` | 维度首领池 | 水星石 |
| 深境三层（2.2） | II | `rifter`、`stinger`、`nova` | `nightstag` | 维度首领池 | 夜冥锭 |
| 深园（2.2） | II | `rotling`、`rotwalker`、`muncher` | `rotbeast`、`nargoyle` | 维度首领池 | 霜钢锭、御腐水晶 |
| 末地（2.3） | II | 末影人、末影螨、`endermaptera` | 潜影贝 | 维度首领池 | 末影珍珠、爆裂紫颂果 |
| 小行星带（3.1） | III | 僵尸、骷髅、`meteor_head` | 洞穴蜘蛛、`demon_eye` | `sdbf:asteroid_belt/` 三种 | 钴锭、铂锭 |
| 黄蜂领域（3.2） | III | `rootmin`、`honey_slime` | 唤魔者 | 维度首领池 | 蜂蜜结晶碎片、蜜脾 |
| 土星环（3.3） | III | `lower_goblin_knight`、`pinch_beetle`、`helmet_crab`（`sdbf_sr_kp`） | `blockchain_goblin`、`yeti` | 无 | `tetra:geode`、耀魂碎片 |
| 末地里（3.3） | III | 末影螨、`ghost`、`possess_armor`（`sdbf_inside_end_g2`） | 唤魔者、卫道士 | `sdbf:inside_the_end/` 七种 | 龙尘、末影珍珠 |
| 星门星球（3.3） | III | 各星球 `sdbf_sgj_<星球>_g2` 的常见怪 | 同一网关的其余怪 | 各星球网关的四种 | 各星球特产（粗硅岩、粗凯金、合一碎片等） |
| 主世界（3.3） | III | 僵尸、骷髅、蜘蛛 | 女巫、卫道士 | 维度首领池 | 回响碎片、钻石 |
| 霜原星（4.1） | IV | `draugr`、`royal_draugr` | `elite_draugr` | 维度首领池 | 寒冰碎片 |
| 土卫六（4.1） | IV | `tholin_weaver`、`ammonia_stalker`、`corrupted_probe`（`sdbf_titan_g2`） | `cryo_scavenger` | `sdbf_titan_g3` 的四种 | 陨铁锭、冰晶甲壳 |
| 深境四层（4.2） | IV | 四个分支（`sdbf_dr4_<分支>`）开场随机取一支 | 林地分支 `redcap_sapper` | 各分支网关的两种 | 星浆晶体 |

星门星球为主包有网关的七个维度：`sgjourney:abydos`、`athos`、`chulak`、`lantea`、`rima`、`tollan`、`unitas`；`cavum_tenebrae`、`destiny` 没有网关，暂不列入。

## 4. 波次与结算

- **时限。** 第 n 波 70＋10n 秒（I 核心 80／90／100 秒；IV 核心第 6 波 130 秒），从该波准备完毕开始计时；每波准备 5 秒。
- **每波的怪。** 第 1 波全是常见怪，第 2–3 波换入 1 名精英，第 4 波起换入 2 名（草拟）。
- **逐波加成同主包网关。** 取所在地区主包网关普通波的逐波生命与攻击加成（含加成方式、移速与击退抗性）；波数多于该网关时按最后两波的差值延伸；没有网关的地区用神话传送门的普通波（生命 ×1.5／×2／×3，攻击 +2／+3／+5）延伸。另加追踪距离 +32，与主包网关相同。
- **强度顺序。** 主包地区阶段倍率 → DLC 生命倍率（[平衡模型](DLC3-拔刀剑特效与阶段平衡设计.md)第 1 节）→ 逐波加成 → 稳定器 → 超频，开场按配置只算一次。特殊百分比伤害、护盾、锁血、招架和虚空环境照主包。
- **刷怪。** 怪在起点周围 16 格内的合法落点生成（草拟），不设场地范围。怪离起点超过 128 格时传回起点附近，避免卡波（草拟）。
- **失败。** 某波超时、全部参与者死亡，或全部参与者都离起点超过 128 格（换维度也算离开）。失败照扣本次次数；已发的每波奖励保留，完成奖励取消。服务端生成失败且首波还未出现时退还次数。
- **多人。** 每波奖励与完成奖励各一份，掉在起点的地上。

## 5. 模块与超频

| 模块 | 用料与开放 | 规则 |
| --- | --- | --- |
| 稳定器 | 1.1 铜锭＋铁锭；1.2.3 铁木锭或感应砖；2.1.2 魔力钢锭 | 三选一：裂隙怪生命降低、直接攻击降低，或每波时限延长。数值按用料的平均硬度换算（草拟：铜铁 −5%、魔力钢 −8% 两点拟合）：铜铁 5.0%、铁木 4.9%、感应砖 5.3%、魔力钢 8.0%；时限为 10／10／11／16 秒 |
| 深度探针 | 任何金属、石材或宝石材料 | 按材料类别定类型（2026-12-08 作者定）：金属 +1 普通波，石材每波 +1 普通怪，宝石每波换 1 名别类的怪（本地区的精英，没有时取同档其他地区的常见怪）。完成残片最多 +1，与超频的重复项取高 |

| 超频 | 施工档 | 追加压力（累计） | 附加完成残片（累计） | 解锁用料 |
| --- | --- | --- | --- | --- |
| I | 1.2.3 | 增加 1 波，与金属探针取高 | +1 | 紫晶石＋感应砖＋裂隙残片 |
| II | 1.2.9 | 裂隙普通怪生命 +12% | +2 | 风锻板＋云母钢锭＋裂隙残片 ×2 |
| III | 2.2.0 | 裂隙普通怪直接攻击 +8% | +3 | 御腐锭＋青金石＋裂隙残片 ×3 |
| IV | 2.2.2 | 每波 +1 普通怪，与石材探针取高 | +4 | 夜冥锭＋扼塞锭＋裂隙残片 ×4（2026-12-08 作者定，原双极节点加工件已不存在） |
| V | 2.2.4 | 末波加 1 名同地区神话Boss | +5 | 虚空核心＋幽光紫水晶＋裂隙残片 ×5 |

超频逐级解锁，解锁下一级要先有上一级；残片数量草拟为每级 N 份（N 为级数）。 [原稳定器](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/gateways/rift_stability/rift_stability.js:5>) · [原探针](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/gateways/rift_depth/rift_depth.js:5>) · [原超频 I–V](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/gateways/rift_depth/overclock.js:3>) · [凝风素材](DLC3-风之力体系设计.md)

## 6. 奖励

- **每波**：所在地区的主包材料（第 3 节），草拟为第 n 波每种 n 个。
- **完成**：裂隙残片基数 I 3、II 5、III 7、IV 9，加超频与探针的附加残片；DLC 施工料（草拟）：I 耀魂碎片 ×4，II 熔核炽铁 ×1，III 奇点合金 ×1，IV 托林纤维 ×1。
- **裂隙残片**只有一种物品，用于解锁裂隙改造（超频）、充能和复战，不兑换材料。
- 任务旗标、阶段首杀和独占首领掉落照主包推进。

## 7. 坚冰之炬

- 珍珠的模块，占探针位；II 阶及以上核心才生效（开复战时检查）。炬在合成台用极光方块＋水星石＋钻石＋感应砖合成（2.1.2），装炬的原理图只放炬一格（草拟）。
- 装炬后右键地面开复战，两波：首波同地区普通怪，末波 1 名该地区的神话Boss。每次投入 1 份裂隙残片和该地区第一种每波材料 4 个（草拟），不扣核心次数。
- 可选的神话Boss 只看所在地区档：所在地区第 3 节列出的首领都可选。潜行对空气右键轮换目标（草拟），提示显示当前目标。
- 奖励（草拟）：1 份裂隙残片与该地区每波材料各 2 个；神话Boss 照 Apotheosis 规则掉落。失败、离场与多人规则同裂隙。 [原坚冰之炬任务](<C:/Users/Tony/Desktop/dzzl_kubejs-main/config/ftbquests/quests/chapters/secround.snbt:987>) · [原坚冰之炬配方](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/fetch/pei_fang/crafting_table.js:643>)

## 8. 取消的内容

- 双生镜像（原超频 V 的双生概率由「末波加 1 名神话Boss」接替）。 [原双生 I–V](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/gateways/rift_core/dual_rift.js:2>)
- 地脉涌现。 [原地脉](<C:/Users/Tony/Desktop/dzzl_kubejs-main/kubejs/server_scripts/tetra/tetra_data/schematic_module/other/gateways/rift_core/local_spawn.js:15>)
- 奖牌充能（原能量供应 IV）；新的能量供应 IV 只给 IV 阶核心充能。
- 原「高阶核心进入低阶地区要重选核心」「核心改造料三选一收获」与预览兑换。

## 9. 接入与验收

- 每场裂隙以启动 ID 保存核心、地区档、波次、状态、参与者与已发奖励。离场、重登、重载或挑战实体消失时按保存的状态续算或判负，同一场的奖励不重复发放。
- 测试权限、死亡与回收、重登、两队并行、落点不足、失败与重复回调，以及四档核心在高低地区的组合。
- 阶段 2 先测默认核心与稳定器，阶段 3 对照充能收益和超频；与同阶段的普通混搭、体系成型和主包无 DLC 基线比较击杀时间与承伤。 [主包难度计算](<C:/Users/Tony/AppData/Roaming/PrismLauncher/instances/SenDimsBanForges/minecraft/kubejs/server_scripts/enemy/enemy_attributes.js:47>) · [全局阶段平衡](DLC3-拔刀剑特效与阶段平衡设计.md)

## 10. 实装取法（2026-12-08 实装时拟定，验收时调整）

- **物品。** 裂隙珍珠由内容包用 Tetra JS 注册（`startup_scripts/rift.js`），合成时直接带 I 阶核心；裂隙残片、能量供应 I–IV、坚冰之炬由模组注册。模块、原理图、超频与地区表由 `gen_rift.py` 经 `export.py` 导出，模组读 `data/sdbf_dlc3_tetra/dlc3/rift.json`。
- **珍珠的读取。** 核心的档与次数上限、稳定器数值、探针类型都写成模块变体的 Tetra 效果，客户端的物品提示也能读；各档剩余次数与登记记在物品 NBT。首次用到某档核心（开启或充能）时才登记那 1 次，物品提示里先按已登记显示。
- **开启。** 点带方块实体的方块（工作台、箱子）时照常交互，不开裂隙。起点 32 格内已有一场、发起人已在一场里时不开。开场前先确认起点附近有落点，没有时不扣次数；首波仍刷不出时把次数退给发起人身上同档核心的珍珠。
- **参与者**：开场时与进行中进入起点 32 格的玩家。参与者都不在（下线、死亡、换维度或离开 128 格）时判负。血条只给在场的参与者。
- **会话不跨服务器重启**：重启后留在世界里的裂隙怪在加载时移除，这一场按失败处理。
- **怪的处理**：常见怪按每波人数轮流取，精英按第 4 节换入；开场后盯住最近的参与者（创造、旁观除外），丢了目标的每秒重新盯；卸载超过 10 秒的怪不再计入。神话Boss 用 Apotheosis 的首领生成（没装 Apotheosis 时不刷首领），超频的生命与攻击只加普通怪。
- **依赖**：模组编译依赖同步为实例当前的版本（SenDims 1.1.10、拔刀剑 1.9.67、SlashBladeTetra 1.0.17.8、GeckoLib 4.8.6、Umapyoi 1.13.1），另加 Apotheosis 7.4.8（只编译期）。

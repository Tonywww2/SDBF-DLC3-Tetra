# DLC3 对 SenDims 的需求：闪避成功事件

**状态：已实现**（2026-12-02，SenDims 1.1.6，`events/SprintDodgeSuccessEvent`，说明见 SenDims 仓库 `docs/sprint_dodge_event.md`；整合包实例 `mods/slashblade_sendims-1.1.6.jar` 已包含）。DLC3 实装时依赖 SenDims ≥ 1.1.6。

2026-12-02。DLC3 的入口 E16「闪避成功」（见[触发入口分配表](DLC3-触发入口分配表.md)）需要 SenDims 在闪避成功时发出一个服务端事件。本文是交给实现者的需求，只描述要做什么和怎么验收；实现在 SenDims 仓库里完成，DLC3 这边只订阅事件。

## 1. 用途

DLC3 有 7 个体系用到 E16：

| 体系 | 效果 |
| --- | --- |
| [轻重护甲与反击](DLC3-轻重护甲与反击体系设计.md) | 轻甲衬：闪避后 3 秒减伤、短时移速 |
| [护甲纹饰与升格](DLC3-护甲纹饰与升格体系设计.md) | 哨兵纹样：闪避后的首个直击增伤；2 件短时移速 |
| [战术卷轴与法术石](DLC3-战术卷轴与法术石体系设计.md) | 幻术迷灯、以太核心、生存者卷轴 |
| [机械](DLC3-机械体系设计.md) | 推进 |
| [召唤援击](DLC3-召唤援击体系设计.md) | 守护核心 |
| [猎首与战斗姿态](DLC3-猎首与战斗姿态体系设计.md) | 刺击 |
| [刀鞘书页](DLC3-刀鞘书页体系设计.md) | 放逐 |

这些效果都只认「一次特殊行动里第一次闪避成功」，和 SenDims 现有的闪避奖励（返还行动力、缩短特殊行动冷却）同一个判定。

## 2. 现状

以下内容来自 SenDims 源码（`com.tonywww.slashblade_sendims`）：

- `mixin/slashblade/UntouchableMixin` 注入 SlashBlade 的 `Untouchable.doUntouchable(LivingEntity, Entity)`，在返回处判断。返回 `true`、`self` 是 `ServerPlayer`、`other` 不为空且不是自己、玩家有马娘魂、本次特殊行动还没结算过成功（玩家持久数据 `sbsd.sprint.cd_success` 为 `false`）时，执行成功分支：返还行动力（乘 `AP_GAIN_PERCENTAGE`），按 `SPRINT_CD_RETURN` 缩短特殊行动冷却 `sbsd.sprint.cd`，播放成功提示，再把 `sbsd.sprint.cd_success` 置为 `true`。
- `utils/UmaUtils.checkSprint` 在特殊行动成功发动时把 `sbsd.sprint.cd_success` 置为 `false`；冷却归零（`ComboEventListener`）或瞬移收尾（`SlayerStyleArtsMixin.prepareTeleportEffects`）时置为 `true`。
- 成功分支没有发出任何事件，其他模组只能轮询持久数据。现有的 `events/SuperSlashArtsReleaseEvent` 是同类事件的先例。

## 3. 需求

1. **新增事件类** `com.tonywww.slashblade_sendims.events.SprintDodgeSuccessEvent`，与 `SuperSlashArtsReleaseEvent` 放在同一个包，继承 `net.minecraftforge.eventbus.api.Event`，**不可取消**（奖励已经发放，事件只是通知）。
2. **字段**（构造时传入，只提供 getter）：

   | getter | 类型 | 内容 |
   | --- | --- | --- |
   | `getPlayer()` | `ServerPlayer` | 闪避成功的玩家 |
   | `getAttacker()` | `Entity` | 被闪避的攻击来源，即 `doUntouchable` 的 `other` 参数 |
   | `getApGained()` | `int` | 这次实际加到马娘魂上的行动力 |
   | `getSprintCooldownAfter()` | `int` | 缩短之后的特殊行动冷却（刻） |

3. **发出位置。** `UntouchableMixin` 成功分支的末尾，即写入 `sbsd.sprint.cd_success = true` 并安排完成功提示之后，用 `MinecraftForge.EVENT_BUS.post(...)` 发出。
4. **发出条件与现有成功分支完全一致。** 一次特殊行动最多发一次。下列情况不发：`doUntouchable` 返回 `false`；不是服务端玩家；`other` 为空或是自己；没有马娘魂；本次特殊行动已经结算过；瞬移收尾直接把标记置为 `true` 的情况。
5. **线程。** 与原注入点相同，在逻辑服务端主线程发出。
6. **不改现有行为。** 行动力返还、冷却缩短、成功提示、持久数据的写法都不变。
7. **KubeJS 可订阅。** 提需求时 DLC3 计划沿用主包的写法，在 server_scripts 里用 `NativeEvents.onEvent` 订阅（可以 `/reload`），字段通过 getter 读取。DLC3 后来改为 Java 模组，在 Forge 事件总线上直接订阅同一个事件（见[实装计划](DLC3-实装计划.md)）；KubeJS 写法仍可用：

   ```js
   let $SprintDodgeSuccessEvent = Java.loadClass('com.tonywww.slashblade_sendims.events.SprintDodgeSuccessEvent')
   NativeEvents.onEvent($SprintDodgeSuccessEvent, event => {
     let player = event.getPlayer()
     let attacker = event.getAttacker()
     // DLC3 在这里结算 E16 效果
   })
   ```

## 4. 待实现者确认

- **没有马娘魂的玩家。** 现有成功分支要求玩家有马娘魂。主包里每个玩家默认都有；如果存在没有马娘魂也能特殊行动的情况，E16 效果会对这些玩家失效。默认按现有条件处理，若要放宽，需要同时决定行动力返还是否跟着放宽。
- **同一次特殊行动里的后续闪避。** DLC3 不需要事件，保持「每次特殊行动一次」即可。

## 5. 验收

按 SenDims 仓库的开发规范（`AGENTS.md`）：不写测试代码。

1. `gradlew build` 编译通过。
2. 放进整合包实例进游戏：特殊行动期间被攻击、闪避成功时事件发出一次；同一次特殊行动里再次闪避不再发出；瞬移收尾不发出；特殊行动冷却中、行动力不足而没能发动时不发出。不写临时测试脚本，直接用 DLC3 的闪避效果在游戏里确认。
3. 行动力返还、冷却缩短与改动前一致。

## 6. 实现前注意

- 先看 SenDims 仓库的 `git status`。工作区里可能有与本需求无关的未提交改动，不要修改或提交它们。
- 可以在 SenDims 的 `docs/` 下补一段事件说明，写法参照现有的 `leader_api.md`。

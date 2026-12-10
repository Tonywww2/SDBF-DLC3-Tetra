# DLC3 对 SenDims 的需求：斩击命中携带招式 id

**状态：已实现**（2026-12-09，SenDims 1.1.10 与 DLC3 `EventRouter`，见第 5 节；未进游戏验收）。

2026-12-08。[平衡调整方案](DLC3-平衡调整方案.md)第 1.6 节的「连段族」条件，以及入口 E02–E12（见[触发入口分配表](DLC3-触发入口分配表.md)），都要知道每次命中来自哪一招。本文是交给实现者的需求，只描述要做什么和怎么验收；实现在 SenDims 仓库里完成，DLC3 这边只读取结果。作者 2026-12-09 决定在 SenDims 里实现，DLC3 不另加 Mixin。

## 1. 用途

- **入口。** A 起手、A 收尾、EX 收尾、C 系、B 中段、B 收尾、上挑、空中收尾、下劈落地、迅冲斩、升龙斩按命中的招式判定。
- **连段族。** 平衡调整方案里，两类增强效果、轮换中的专属入口、增益与溢出窗口都按命中属于哪一系招式（A、B、C、空中、迅冲）取数值。判错一招，数值就落到另一系。

## 2. 现状

以下内容来自 SlashBlade Resharped 1.9.67、SenDims 1.1.10 与 DLC3 模组源码：

- DLC3 在 `SlashBladeEvent.HitEvent`（`ItemSlashBlade#hurtEnemy` 里发出）与 `LivingHurtEvent` 里读主手拔刀剑能力 `ISlashBladeState#getComboSeq()`，经 `EntryResolver` 把招式 id 映射到入口；`_end` 子状态归到所属招式。
- 斩击由 `AttackManager.doSlash` 生成斩击实体 `EntitySlashEffect`（发出前发 `SlashBladeEvent.DoSlashEvent`），实体在之后的刻里结算命中，再经 `hurtEnemy` 发出 `HitEvent`。`HitEvent` 只带拔刀剑状态，不带发出这一斩的招式。
- 招式最后一两刻发出的斩击，可能在玩家已进入下一招后才命中，这时 `getComboSeq()` 已是下一招，入口与连段族都差一招，多出在两系衔接处（例如 A4 接 B1、下劈落地接 A1）。
- SenDims 已有 `SlashEffectDamageMixin` 注入 `EntitySlashEffect`，以及 `ComboStateRegistryMixin`、`ItemSlashBladeMixin` 等。

## 3. 需求

1. **记下招式。** `EntitySlashEffect` 生成时（`doSlash` 返回前，以及 SenDims 自己生成斩击实体的地方），把当时主手拔刀剑的 `getComboSeq()`（`ResourceLocation`）存到实体上，字段或实体持久数据均可。
2. **命中时可查。** 斩击实体结算命中、调用 `hurtEnemy` 的这段时间里，把它记下的招式 id 设为当前命中的上下文，提供只读查询，二选一：
   - 静态方法 `com.tonywww.slashblade_sendims.api.ComboHitContext.current(LivingEntity attacker)`，返回 `ResourceLocation`，不是斩击实体造成的命中返回 `null`；
   - 或者在 `hurtEnemy` 之前发一个不可取消的事件 `SlashEffectHitEvent`，带 `getAttacker()`、`getTarget()`、`getComboId()`。
3. **不改现有行为。** 伤害、击退、命中次数与现有事件都不变。
4. **线程。** 逻辑服务端主线程，与原命中结算相同。
5. **刀光与光影兼容（作者 2026-12-09）。** 招式 id 只记在服务端的斩击实体上（普通字段或实体持久数据），不加同步数据（`SynchedEntityData`）、不发包；不改 `EntitySlashEffect` 的生成时刻、存活时长、位置与朝向，不碰渲染类。刀光的显示（拔刀剑原版刀光、SenDims 拔刀剑新特效在 `SlashEffectRenderer.render` 接管的新月刀光，见 SenDims `docs/blade_vfx.md`）与这项改动无关，开不开光影都一样。招式 id 的记录也不依赖刀光是否显示：简化拔刀剑渲染、新特效接管显示时照样记录。

DLC3 这边：在 `HitEvent` 与 `LivingHurtEvent` 里先查上述结果，没有时退回 `getComboSeq()`。

## 4. 验收

- A1–A4 打完立刻接 B1：A4 第二击报告 `combo_a4`（DLC3 的 `/dlc3 trace on` 会逐击打出命中的招式与入口）。
- 空中连段下劈落地后立刻 A1：落地那一斩报告 `aerial_cleave_landing`。
- 幻影剑、判决之斩等不是斩击实体的 SA、非拔刀剑造成的伤害：查询返回 `null`（DLC3 按玩家最近一次连段招式处理）。用斩击实体出招的 SA（如 `slashblade:void_slash`）返回 SA 自己的招式 id，入口表里没有，`/dlc3 trace on` 显示「无入口」（2026-12-09 调整，见第 5 节）。
- 光影：实例现在的渲染组合是 Emberbium、Emberlens（Oculus 系）与 Accelerated Rendering（`force_translucent_acceleration` 开着），光影包 Photon v1.4（SDBF 版，当前启用）、Complementary Reimagined、Complementary Unbound。改动前后各打同一段连招，开 Photon、开 Complementary、不开光影三种情况下刀光（原版刀与新特效刀）显示一致；`/dlc3 trace on` 报告的招式 id 不随光影开关变化。

## 5. 实现（2026-12-09）

SenDims：
- `api/ComboHitContext`：`current(LivingEntity attacker)` 按需求第 3 节第 2 条的第一种方式返回 `ResourceLocation`；按线程记录，客户端不设上下文。
- 记录：`events/SlashComboRecorder` 在斩击实体加入服务端世界时（`EntityJoinLevelEvent`，不含从存档读回的）记下发出者主手拔刀剑的 `getComboSeq()`。拔刀剑原版的 `doSlash`、SenDims 和附属模组生成斩击的地方都先设发出者再加入世界，统一在这里记。斩击生成时发出者主手不是拔刀剑就不记。
- 字段：`mixin/slashblade/SlashEffectComboMixin` 给 `EntitySlashEffect` 加一个普通字段（`utils/SlashComboHolder`），不加同步数据、不发包，不改生成时刻、存活时长、位置、朝向和渲染。
- 命中期间：同一个 Mixin 在 `EntitySlashEffect.tick` 的开头设上下文、结尾恢复，命中（含 `hurtEnemy`、`HitEvent`、`LivingHurtEvent`）都在 tick 里结算。`EntityChaoticSlashEffect`、`EntityMobSlashEffect` 重写了 tick 且不调用父类，在各自的 tick 里设。
- 用斩击实体出招的 SA 记的是 SA 自己的招式 id，不是 `null`：SA 收尾的斩击在玩家已经开始下一招后才命中时，按 `null` 退回会被算成下一招；记 SA 的 id 则查不到入口、也不改连段族。

DLC3：`EventRouter` 的 `onBladeHit` 与 `onLivingHurt` 先查 `ComboHitContext.current(player)`，没有时退回 `getComboSeq()`，入口、连段族和 `/dlc3 trace` 的输出都用这个结果。

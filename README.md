# 千界万锻：千机重构

[材料词条与 JEI](docs/DLC3-材料词条展示方案.md) · [拔刀剑操作与效果](docs/DLC3-拔刀剑操作与效果.md) · [逐条效果明细](docs/DLC3-操作效果明细.csv) · [文案表](docs/DLC3-文案表.csv) · [文案交接说明](docs/DLC3-文案交接.md)

《千界万锻》的 Tetra 内容扩展，面向 Minecraft 1.20.1 Forge，作者 Tonywww、hp12138。开发包使用整合包当前的 DLC Manager 4.0.3 和 KubeLoader。运行时引擎、DLC 物品和 Tetra 数据是 Forge 模组 `sdbf_dlc3_tetra`，源码在 `mod/`；设计文档在 `docs/`，实装路线见 [实装计划](docs/DLC3-实装计划.md)。

## 内容目录

| 路径 | 内容 |
| --- | --- |
| `pack/metadata/pack.dc` | DLC Manager 的包 ID、版本、语言和整合包兼容性 |
| `pack/mods/` | 随 DLC 发布的模组 JAR |
| `pack/config/` | DLC 需要安装的配置文件；`ftbquests/quests/chapters/sdbf_dlc3_tetra.snbt` 是玩家说明的任务章节「Tetra 拓展」 |
| `pack/kubejs/contentpacks/sdbf_dlc3_tetra/` | KubeLoader 内容包：Tetra JS 注册的模块化饰品（`startup_scripts`）、配方（`server_scripts`）、JEI 信息页（`client_scripts`），以及覆盖随附模组数据的数据包（`data/`，目前是 AE Tetra 的磁盘模块） |
| `pack/kubejs/server_scripts/sdbf_dlc3_tetra/` | 与主包脚本同一作用域的服务端脚本，目前是怪物生命倍率 |
| `mod/` | DLC 模组 `sdbf_dlc3_tetra` 的 Gradle 工程（Forge 47.4.0、Java 17）。代码在 `src/main/java`，Tetra、Curios、伤害类型等数据在 `src/main/resources/data` |
| `tools/design_model/` | 设计模型脚本，生成设计文档的数值表 |
| `tools/balance_sim/` | 理论平衡验证：按引擎规则模拟配装输出与承伤，生成 `docs/DLC3-理论平衡验证.md`；平衡调整方案的校准与验证，生成 `docs/DLC3-平衡调整方案.md` |

新增资源和数据使用 `sdbf_dlc3_tetra` 命名空间。依赖已有模组时，优先使用整合包已安装的版本。向此公开仓库添加第三方 JAR 前，确认该文件允许再分发。

## 许可证

DLC 模组 `sdbf_dlc3_tetra` 与本仓库的原创内容（代码、数据、设计文档与贴图）：All Rights Reserved。随包的第三方模组按各自的许可证发布，见下节。

## 随包模组

| 文件 | modId | 作者 | 许可证 | 用途 | CurseForge |
| --- | --- | --- | --- | --- | --- |
| `AE Tetra-6.9.0-1.0.0-fix.jar` | `ae_tetra` | _yi_ran_ | AGPL v3.0 | 原包的 Tetra 扩展内容，已获作者授权 | [ae-tetra](https://www.curseforge.com/minecraft/mc-mods/ae-tetra) |
| `Tetra JS-2001-6.9.0-1.0.2.jar` | `tetrajs` | _yi_ran_ | LGPL 3.0 | 用 KubeJS 注册 Tetra 模块化饰品 | [tetrajs](https://www.curseforge.com/minecraft/mc-mods/tetrajs) |
| `GeoTetraItem-6.9.0-1.0.0.jar` | `geotetraitem` | _yi_ran_ | AGPL 3.0 | 模块化饰品的 GeckoLib 外观 | [geotetraitem](https://www.curseforge.com/minecraft/mc-mods/geotetraitem) |

三个模组依赖主包已有的 Tetra 6.9.0、KubeJS 2001 和 GeckoLib 4。LGPL 与 AGPL 要求随发布提供源码或源码获取方式，发布页附上各模组的 CurseForge 页面（上表最后一列）作为获取地址。

## 打包和本地验证

材料用途页需要带 `api.MaterialTraitPages` 的 `slashblade_sendims`。先构建主包工程并更新实例 `mods/` 里的主包 JAR，再构建 DLC3。两边的改动需要一起分发。进入世界后在钻石上按 JEI 的查看用途键（默认 U），选择「千机重构 · 材料词条」，指向青色词条或简述查看详情。

从仓库根目录用 PowerShell 运行 `./Build-Dlc.ps1`，输出为 `dist/SDBF-DLC3-Tetra-<版本>.zip`。版本号取自 `pack/metadata/pack.dc`，升版本时连同 `mod/gradle.properties` 的 `mod_version` 和内容包的 `contentpack.json` 一起改，三处不一致时脚本会报错停下。脚本打包工作区中 `pack/` 下已跟踪或未被 Git 忽略的文件，因此可以测试尚未提交的改动。脚本先在 `mod/` 里运行 `gradlew.bat build` 构建 DLC 模组，再把 `mod/build/libs/sdbf_dlc3_tetra-<版本>.jar` 放进 ZIP 的 `mods/`；加 `-SkipModBuild` 时使用上次构建的 jar。

模组的依赖直接取整合包实例 `mods/` 与 `pack/mods/` 里的 jar，仓库放在实例根目录下即可构建；放在别处时在 `~/.gradle/gradle.properties` 里设置 `sdbf_instance_dir` 为实例的 `minecraft` 目录。首次构建要下载 Minecraft 与 Forge，约需数分钟。

仓库位于整合包实例根目录时，运行 `./Build-Dlc.ps1 -TestInInstance` 把开发 ZIP 写到主实例的 `SDBF_DLC/pack/`。随后在主实例的 DLC 管理器中打开拓展包界面，安装开发包并按提示重启。重复测试同一版本时，先卸载已安装的开发包，再安装重新打包的版本。工作区打包只生成 ZIP，实际安装和卸载由 DLC 管理器完成。

# SDBF DLC 3 · Tetra

《千界万锻》的 Tetra 内容扩展，面向 Minecraft 1.20.1 Forge。开发包使用整合包当前的 DLC Manager 4.0.3 和 KubeLoader。

## 内容目录

| 路径 | 内容 |
| --- | --- |
| `pack/metadata/pack.dc` | DLC Manager 的包 ID、版本、语言和整合包兼容性 |
| `pack/mods/` | 随 DLC 发布的模组 JAR |
| `pack/config/` | DLC 需要安装的配置文件 |
| `pack/kubejs/contentpacks/sdbf_dlc3_tetra/` | KubeLoader 内容包。按需添加 `startup_scripts`、`server_scripts`、`client_scripts`、`data` 和 `assets` |

新增资源和数据使用 `sdbf_dlc3_tetra` 命名空间。依赖已有模组时，优先使用整合包已安装的版本。向此公开仓库添加第三方 JAR 前，确认该文件允许再分发。

## 打包和本地验证

从仓库根目录用 PowerShell 运行 `./Build-Dlc.ps1`，输出为 `dist/SDBF-DLC3-Tetra.zip`。脚本打包工作区中 `pack/` 下已跟踪或未被 Git 忽略的文件，因此可以测试尚未提交的改动。

仓库位于整合包实例根目录时，运行 `./Build-Dlc.ps1 -TestInInstance` 把开发 ZIP 写到主实例的 `SDBF_DLC/pack/`。随后在主实例的 DLC 管理器中打开拓展包界面，安装开发包并按提示重启。重复测试同一版本时，先卸载已安装的开发包，再安装重新打包的版本。工作区打包只生成 ZIP，实际安装和卸载由 DLC 管理器完成。

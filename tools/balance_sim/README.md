# DLC3 理论平衡验证工具

按引擎的结算规则模拟 DLC3 配装的输出与承伤，对照[平衡模型](../../docs/DLC3-拔刀剑特效与阶段平衡设计.md)的目标。结论见 [DLC3 理论平衡验证](../../docs/DLC3-理论平衡验证.md)；按手法重定目标的调整方案见 [DLC3 平衡调整方案](../../docs/DLC3-平衡调整方案.md)。

读取的数据是导出结果 `mod/src/generated/resources/data/sdbf_dlc3_tetra/dlc3/`，改了 `tools/design_model` 的参数要先重新导出。

```
python tools/balance_sim/run.py       # 跑矩阵（约 2.5 分钟），结果写到 tools/balance_sim/out/results.json
python tools/balance_sim/run.py --ap=6000; python tools/balance_sim/run.py --ap=12000   # 行动力上限两端，供报告第 3.10 节
python tools/balance_sim/report.py    # 生成 docs/DLC3-理论平衡验证.md 与 out/dash/*.csv
python tools/balance_sim/plan_run.py choose    # 按现有数值选各配装的主打手法（本体系效果伤害最高），写 out/plan_choice.json（约 5 分钟）
python tools/balance_sim/plan_run.py           # 平衡调整方案：实测各手法、逐条、按体系与换打法上限校准、重跑验证（约 11 分钟）
python tools/balance_sim/plan_run.py rechoose  # 按新数值复核主打手法，有配装改选时写回 plan_choice.json，之后重跑上一行
python tools/balance_sim/plan_run.py alt       # 只重跑换打法上限校准与验证（约 10 分钟）
python tools/balance_sim/plan_report.py   # 生成 docs/DLC3-平衡调整方案.md
python tools/balance_sim/plan_export.py   # 写 tools/design_model/plan_effects.json，之后运行 design_model 的 export.py
```

导出数据套上平衡调整方案后，`run.py` 按导出的数值与规则（连段内外、连段族、变体、溢出）模拟，与模组一致；`plan_run.py`、
`plan_report.py`、`plan_export.py` 按调整前的数值计算，读 `export.py` 另存的 `out/base_values.json`，怪物生命倍率也按调整前的公式。

| 文件 | 内容 |
| --- | --- |
| `data.py` | 读取导出的效果、平衡、入口数据 |
| `loadout.py` | 按 `LoadoutParser` 汇总一套配装：同名按份额相加、并入、修正、上限组 |
| `engine.py` | 逐刻事件模拟：入口、冷却、条件、付费、派生伤害、窗口、标记、资源、上限、贯虹、承伤 |
| `budget.py` | 按入口参考频率复算每个效果的设计输出与隐含 k |
| `combos.py` | 招式时长、连招循环、环境 |
| `enemies.py` | 敌人场景 |
| `builds.py` | 各体系的成套配装与普通混搭 |
| `run.py` | 跑矩阵：配装 × 阶段组 × 连招 × 敌人，另跑环境、逐阶段与随机种子 |
| `analysis.py`、`report.py` | 汇总与生成文档 |
| `plan.py` | 平衡调整方案的口径：手法与档位（轮换与其他连招按连段族定档）、目标与前期拉平、换打法上限、效果分类、新旧数值比与校准系数、方案里的规则修改；`loadout.PLAN` 打开后模拟器按新口径取值 |
| `rotations.py` | 各配装的主打手法：候选（本体系各段组成的轮换、不带特殊设定的标准连招）、选定结果、「轮换中」的时限；轮换的简化打法 |
| `plan_run.py`、`plan_report.py` | 方案的实测、校准（逐条、按体系、换打法上限）、验证与生成文档 |
| `plan_export.py` | 把方案写成 design_model 的输入 `plan_effects.json`（调整前数值的倍数、连段外数值、连段族、变体） |

`out/` 是运行结果，不进版本库。

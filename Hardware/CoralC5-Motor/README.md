# CoralC5-Motor M2.8P2

这块小车底板通过 J14 连接 Core，提供两路 DRV8874 轮驱动、编码器输入、电流反馈、TFT、四个按键、八路灰度、蓝牙、步进和视觉模块接口。

**2026-12-19 已修正 J1 极性。** 原理图和 PCB 已同步，旧版电源转接板不能沿用。上电前按[电源输入勘误](docs/interfaces.md#电源输入勘误)核对实板和线束。

## 打开与核对

| 用途 | 文件 |
| --- | --- |
| 在 KiCad 10 中编辑 | [工程](CoralC5-Motor.kicad_pro) · [主原理图](CoralC5-Motor.kicad_sch) · [PCB](CoralC5-Motor.kicad_pcb) |
| 查看电路 | [现行电源原理图](02_Power.kicad_sch) · [电源与接口](docs/interfaces.md) · [旧版 PDF，J1 极性已过时](docs/CoralC5-Motor_Schematic.pdf) |
| 编写驱动前查信号 | [39 路功能分配](docs/functional-pinout.csv) · [Core 98 触点表](../Shared/interface.csv) |
| 核对元件 | [设计 BOM 草表](docs/BOM.csv) · [采购快照及替代件限制](docs/bom/README.md) |
| 查封装和模型 | [模型来源](Models/README.md) · [厂家资料](docs/sources/README.md) · [第三方声明](../../THIRD_PARTY.md) |
| 复核设计 | [当前验证结果](../../docs/validation.md#三板复查) · [合并时的问题清单](../../docs/validation.md#motor-m28p2) · [临时副本检查步骤](../Shared/design_tools/README.md) |

## 当前状态

2026-12-13 合并自 `c5-car` 的 `ba8ea08`。主原理图和 9 个子页共 142 个实体位号、184 个网络。现有 146 个封装、749 段走线和 878 个过孔。四个 M3 安装孔 H3～H6 仅在 PCB 中定义，TFT 安装孔仍为 H1、H2。

2026-12-19 修正两组驱动器周边的装配间距、J14 固定焊盘的避孔缺口和 J1 丝印。KiCad 10.0.8 的 ERC、保存及重铺后的 DRC、未连接和原理图一致性检查均为零项。[验证记录](../../docs/validation.md#三板复查)列出旧脚本仍报告的基线差异。

[本仓库的应用](../../Firmware/README.md) 只演示按键和 LED。来源项目记录过实车联调，其整车固件、车轮方向映射和灰度线束顺序不能直接套用于另一台车。

## 历史资料

- [2026-11-21 来源工程快照](docs/handoff-2026-11-21/snapshot.json) 记录当时的源文件哈希及检查结果。该次使用的 Core 与本仓库不同。
- [2026-10-27 电池估算](docs/battery_assessment.md) 仅覆盖 M1 的旧负载假设。M2.8P2 的两路降压与模块负载见[当前接口说明](docs/interfaces.md)。
- `docs/baseline-*`、旧网表、PDF、BOM 和检查 JSON 供追溯。复查时从当前原理图重新导出网表，保留本地库和 `Models/`。旧版本生成脚本会覆盖手工修改，请勿用它们重建设计。

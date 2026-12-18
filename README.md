# Coral-C5

Coral-C5 使用 STM32C5A3VGT6 核心板。Core 可插入 Expansion B4 实验底板或 Motor 小车底板。两者都使用自定义 C5-EDGE-3 插槽。

**Motor 上电前请先看 [J1 极性勘误](Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)。** 来源工程记录了 XT60 输入正负极画反，本仓库保留原设计。实际极性核清前请勿接电。

![Core B1 的 KiCad 设计渲染图](Hardware/CoralC5-Core/docs/placement_top.png)

## 选择工程

用 KiCad 10 打开下表中的工程，保留所在目录的库表、符号、封装、模型和设计规则。三套工程合计 26 页原理图。PDF 和渲染图是导出快照，编辑及核对连接时以 KiCad 源文件为准。

| 工程 | 主要内容 | 工作区复核 |
| --- | --- | --- |
| [Core B1](Hardware/CoralC5-Core/CoralC5-Core.kicad_pro) · [说明](Hardware/CoralC5-Core/README.md) | 最小系统、USB-C、按键和 LED，4 页 | ERC、DRC 无报项，VCAP 电容选料待复核 |
| [Expansion B4-S](Hardware/CoralC5-Expansion/CoralC5-Expansion.kicad_pro) · [说明](Hardware/CoralC5-Expansion/README.md) | J14 插槽、两组双排针、双网口、ESP32-S3、microSD、USB、CAN FD、LIN，12 页 | ERC 无报项。[双层布线副本](Hardware/CoralC5-Expansion-Modules/README.md)待补地。两板均为 82 × 82 mm，主板仅有电源和 USB 局部走线。两板各有 8 个间距错误，禁止投板。旧 B1 禁接 12 V |
| [Motor M2.8P2](Hardware/CoralC5-Motor/CoralC5-Motor.kicad_pro) · [说明](Hardware/CoralC5-Motor/README.md) | 双轮驱动、编码器、灰度、显示、蓝牙、步进和视觉模块接口，10 页 | 已布线，ERC 无报项，DRC 有 17 个错误、6 个警告，另有 6 个一致性警告 |

[本仓库固件](Firmware/README.md) 演示 USER 按键切换 D4。已有 Core 的 USB DFU 下载和按键实测记录。本次重新构建成功，未烧录。网络、存储和整车控制应用尚未移入本仓库。

## 开发入口

- [系统架构](docs/architecture.md) 说明选板、供电与资源复用。金手指沿用 Streamline 机械外形，针序自定义，**禁止插入计算机 PCIe 插槽**。
- [98 触点表](Hardware/Shared/interface.csv)、[Expansion B4 供电与接口](Hardware/CoralC5-Expansion/README.md#供电预算)和 [Motor 接口表](Hardware/CoralC5-Motor/docs/interfaces.md) 用于核对接线。
- [验证与待办](docs/validation.md) 列出本次合并来源、失败项和实测边界。[检查命令](Hardware/Shared/design_tools/README.md) 在临时副本中执行。
- [文档索引](docs/README.md) 收录各板说明、资料和审查记录。开发约定见 [AGENTS.md](AGENTS.md)。

## 资源与许可

本项目尚未为原创硬件和应用内容指定统一许可证。ST、Arm、KiCad、Streamline、模型和 Logo 的原有声明见 [第三方来源](THIRD_PARTY.md)。

# Coral-C5 使用手册

[项目首页](../README.md) · [系统架构](architecture.md) · [三板复查](validation.md#三板复查)

## 按任务查找

| 要做的事 | 从这里开始 |
| --- | --- |
| 用 Core 跑第一个程序 | [Core 板卡与指示灯](../Hardware/CoralC5-Core/README.md) → [编译和 USB DFU](../Firmware/README.md) |
| 复现 Expansion 联调 | [供电和跳帽](../Hardware/CoralC5-Expansion/README.md#两档电源选择) → [V4 接线和烧录](../Firmware/Expansion/README.md) → [实测对照](../outputs/Expansion-Bench-20261226/README.md) |
| 分辨 USB 和 DC 供电问题 | [电源测点图、MOS 管和二极管方向](../outputs/Expansion-DC-20261226/README.md) |
| 查某个引脚在哪里 | [金手指方向](../Hardware/Shared/interface.md) → [98 触点](../Hardware/Shared/interface.csv) → [Expansion 排针](../Hardware/CoralC5-Expansion/docs/header_pinout.csv) 或 [Motor 功能表](../Hardware/CoralC5-Motor/docs/functional-pinout.csv) |
| 备料和装配 | [三板 BOM](../outputs/README.md) · [Core 间距规则](../Hardware/CoralC5-Core/docs/fabrication_rules.md) · [Expansion 电源](../Hardware/CoralC5-Expansion/docs/LMR14050.md) · [网口时钟和薄膜电容](../Hardware/CoralC5-Expansion/docs/ethernet-50mhz.md) |
| 接电机、编码器、灰度、蓝牙或相机 | [Motor 接口和极性](../Hardware/CoralC5-Motor/docs/interfaces.md) · [外形与模型](../Hardware/CoralC5-Motor/Models/README.md) |
| 复核设计 | [KiCad 检查命令](../Hardware/Shared/design_tools/README.md) · [ST 参考板对照](mb2310b.md) · [资料与许可](../THIRD_PARTY.md) |

## 使用哪份文件

- **接线与制板**以对应版本的 KiCad 源文件、工程内库和规则为准。排针表按板端焊盘号查找，翻转电路板后注意左右镜像。
- **备料**以整板位号为索引。工作簿里的单价、库存、货源和起购量按制表日记录，复购时重新核实。
- **结果**以[结项检查](validation.md)中的日期、版本和测试条件为准。旧网表、脚本输入、报告和 Motor 旧版 PDF 只用于复核基线，不能据此接线或生产。

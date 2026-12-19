# Coral-C5

Coral-C5 用一块 STM32C5A3VGT6 核心板搭配两种底板。Core B1 可独立运行按键与 LED 示例，插入 Expansion B4-S 可开发网络、存储和总线应用，插入 Motor M2.8P2 可开发小车控制。J13 与 J14 采用自定义 C5-EDGE-3 针序，**禁止插入计算机 PCIe 插槽**。

> **Motor 新旧版的 J1 极性相反。** 本版已修正，旧板和旧线束请先按[输入极性检查](Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)断电核对。Expansion 旧版 B1 禁接 12 V。

| [Core B1](Hardware/CoralC5-Core/README.md) | [Expansion B4-S](Hardware/CoralC5-Expansion/README.md) | [Motor M2.8P2](Hardware/CoralC5-Motor/README.md) |
| :---: | :---: | :---: |
| [![Core 元件面](Hardware/CoralC5-Core/docs/placement_top.png)](Hardware/CoralC5-Core/docs/placement_top.png) | [![Expansion 早期布线快照，早于双网口改版](Hardware/CoralC5-Expansion/docs/layout-b4s/front.png)](Hardware/CoralC5-Expansion/docs/layout-b4s/front.png) | [![Motor 模型快照，2026-11-09](Hardware/CoralC5-Motor/docs/3d-models-2026-11-09-top.png)](Hardware/CoralC5-Motor/docs/3d-models-2026-11-09-top.png) |

上图用于识别板型。Expansion 预览早于双网口改版，Motor 预览早于 J1 极性修正。备料和接线请打开下表中的 KiCad 工程。

## 打开工程

请用 KiCad 10 打开对应的 `.kicad_pro`，保留同目录的库表、符号、封装、模型和规则。**Expansion 已合并为一个主工程**。编辑和接线请用当前源文件，旧版 PDF、BOM 与 [Modules 图集](Hardware/CoralC5-Expansion/docs/modules-history/README.md)仅供追溯。

| KiCad 工程 | 硬件 | [2026-12-19 静态检查](docs/validation.md#三板复查) |
| --- | --- | --- |
| [Core B1](Hardware/CoralC5-Core/CoralC5-Core.kicad_pro) | 4 页，最小系统、USB-C、按键和 LED | ERC、DRC 均为 0。C7 的耐压和 ESR 待复核 |
| [Expansion B4-S](Hardware/CoralC5-Expansion/CoralC5-Expansion.kicad_pro) | 12 页，90 × 82 mm 双层板。双网口、ESP32-S3、microSD、USB、CAN FD 和 LIN | ERC、DRC、未连接和一致性差异均为 0。[双级电源](Hardware/CoralC5-Expansion/docs/LMR14050.md)与[布线和铺铜](Hardware/CoralC5-Expansion/README.md#pcb-布局与走线)已合入。[百兆改用外部 50 MHz](Hardware/CoralC5-Expansion/docs/ethernet-50mhz.md)，投样前核对 U4、U21 阻焊与 C98 备料 |
| [Motor M2.8P2](Hardware/CoralC5-Motor/CoralC5-Motor.kicad_pro) | 10 页，双轮驱动、编码器、灰度、显示、蓝牙、步进和视觉接口 | 原生检查通过。[旧基线脚本仍有 4 项差异](docs/validation.md#motor-修正范围)。实物极性和带载温升待测 |

[固件](Firmware/README.md)已通过 Debug 构建，当前功能为 **Core USER 按键切换红色 D4**。本次未烧录。网络、无线下载、存储和电机控制仍需开发。

## 开发入口

- **接线**　[系统架构](docs/architecture.md) · [Core 98 触点](Hardware/Shared/interface.csv) · [Expansion 76 针](Hardware/CoralC5-Expansion/docs/header_pinout.csv) · [Motor 接口](Hardware/CoralC5-Motor/docs/interfaces.md)
- **底板调试**　[双网口备料与首板检查](Hardware/CoralC5-Expansion/docs/ethernet-50mhz.md) · [Motor 上电前核对](Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)
- **Expansion 图纸**　[供电与跳帽](Hardware/CoralC5-Expansion/README.md#两档电源选择) · [当前 PCB](Hardware/CoralC5-Expansion/CoralC5-Expansion.kicad_pcb) · [改版前的走线和铺铜图](Hardware/CoralC5-Expansion/README.md#pcb-布局与走线)
- **复查与维护**　[验证与待办](docs/validation.md) · [检查命令](Hardware/Shared/design_tools/README.md) · [文档索引](docs/README.md) · [开发约定](AGENTS.md)

## 资源与许可

本项目尚未为原创硬件和应用内容指定统一许可证。ST、Arm、KiCad、Streamline、模型和 Logo 的原有声明见 [第三方来源](THIRD_PARTY.md)。

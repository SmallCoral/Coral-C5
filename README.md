# Coral-C5

基于 STM32C5A3VGT6 的模块化开发板，包含一块核心板和两种可选底板的 KiCad 设计，以及系统初始化固件。

Core B1 通过自定义 C5-EDGE-3 金手指连接 Expansion B1 或 Motor M1。
Expansion 面向网络与存储扩展，Motor 面向双路直流电机与编码器。
**项目仍处于硬件开发阶段，外设应用固件尚未实现，仓库没有实板测试记录。**

![Core B1 设计渲染图，非实物照片](Hardware/CoralC5-Core/docs/placement_top.png)

上图为仓库已有的 KiCad 设计渲染，最新布局以 PCB 源文件为准。
三套原理图共 16 页，均提供可编辑工程、本地元件资源和 PDF。

## 设计内容与完成度

| 模块 | 已有设计 | 当前边界 |
| --- | --- | --- |
| [CoralC5-Core](Hardware/CoralC5-Core/README.md) | STM32C5A3VGT6、24 MHz HSE、3.3 V 降压、USB-C、复位／启动／用户按键、LED | 已有布线，本次原生 DRC 无违规；VCAP 电容选料仍待修正 |
| [CoralC5-Expansion](Hardware/CoralC5-Expansion/README.md) | LAN8720A RMII、ESP32-C3-MINI-1U、SPI microSD、GPIO 排针、SWD | 未布线；当前原理图有 ERC 错误，且与 PCB 网络不一致 |
| [CoralC5-Motor](Hardware/CoralC5-Motor/README.md) | 双 DRV8874、编码器整形、12 V 入口与开关、5 V 降压、SWD | 原理图检查通过；PCB 未布线，板框与制造检查未通过 |
| [固件](Firmware/README.md) | ST HAL、CMSIS、设备支持、系统初始化和 CMake 工程 | 已验证可编译；主循环为空，无外设通信或电机控制应用 |

检查日期为 2026-10-29，具体数量、工具版本、失败项及检查边界见 [验证与待办](docs/validation.md)。
ERC、DRC 和编译通过均不能替代上电、通信、温升或机械装配测试。

## 系统架构

```mermaid
flowchart LR
    Core["Core B1<br/>STM32C5A3VGT6 / USB / 最小系统"]
    Edge["C5-EDGE-3<br/>98 触点，自定义 GPIO 与电源"]
    Expansion["Expansion B1，可选底板<br/>以太网 / Wi-Fi·BLE / microSD / GPIO / SWD"]
    Motor["Motor M1，可选底板<br/>双电机 / 编码器 / 电流反馈 / SWD"]
    Core --- Edge
    Edge --- Expansion
    Edge --- Motor
```

Core 一次配合其中一种底板使用。
金手指沿用 Streamline 的机械外形，电气针序已自定义，**不能插入计算机 PCIe 插槽，也不能据外形推定与其他 Streamline 板兼容**。
电源路径、模块分工和器件依据见 [架构说明](docs/architecture.md)。

## 打开工程

```powershell
git clone https://github.com/SmallCoral/Coral-C5.git
cd Coral-C5
```

使用 KiCad 10 打开对应工程，保留工程目录内的符号库、封装库、`Models/` 和库表。

| 工程 | 电路 PDF | 物料与接口 |
| --- | --- | --- |
| [Core](Hardware/CoralC5-Core/CoralC5-Core.kicad_pro) | [4 页原理图](Hardware/CoralC5-Core/docs/CoralC5-Core_Schematic.pdf) | [BOM](Hardware/CoralC5-Core/docs/BOM.csv) |
| [Expansion](Hardware/CoralC5-Expansion/CoralC5-Expansion.kicad_pro) | [7 页原理图](Hardware/CoralC5-Expansion/docs/CoralC5-Expansion_Schematic.pdf) | [BOM](Hardware/CoralC5-Expansion/docs/BOM.csv)、[排针表](Hardware/CoralC5-Expansion/docs/header_pinout.csv) |
| [Motor](Hardware/CoralC5-Motor/CoralC5-Motor.kicad_pro) | [5 页原理图](Hardware/CoralC5-Motor/docs/CoralC5-Motor_Schematic.pdf) | [BOM](Hardware/CoralC5-Motor/docs/BOM.csv)、[接口说明](Hardware/CoralC5-Motor/README.md#接口和固件分配) |

PDF、预览图和历史 JSON 报告是已提交的导出快照，不能据此覆盖源文件的新变化。
本次核验发现 Expansion 的旧报告已过时，详见验证记录。

## 接线与固件开发入口

- 查触点与 GPIO，使用 [共享接口说明](Hardware/Shared/interface.md) 和 [98 触点表](Hardware/Shared/interface.csv)。
- 编译与 SWD 烧录，使用 [固件指南](Firmware/README.md)。其中烧录步骤尚未实机验证。
- 复查硬件，使用 [检查工具说明](Hardware/Shared/design_tools/README.md)。先处理当前失败项，再考虑制板和上电。
- 评估电机板电源与续航，使用 [Motor 说明](Hardware/CoralC5-Motor/README.md) 和 [电池估算](Hardware/CoralC5-Motor/docs/battery_assessment.md)。估算值不代表实测能力。

## 目录与文档维护

```text
Firmware/                  配置文件、CMake 固件工程与固件指南
Hardware/CoralC5-Core/      Core B1 原理图、PCB、本地库与检查快照
Hardware/CoralC5-Expansion/ Expansion B1 原理图、PCB、本地库与检查快照
Hardware/CoralC5-Motor/     Motor M1 原理图、PCB、本地库与检查工具
Hardware/Shared/           接口合同、参考资料、公共资源和双板检查工具
docs/                      跨板架构、验证记录与文档审查入口
outputs/                   采购表及辅助输出
```

[文档索引](docs/README.md) 指向各专题的维护位置。
修改电路后同步检查接口和导出记录；修改固件后重新核验构建步骤。
后续代理开发遵循 [AGENTS.md](AGENTS.md)，Skills 安装与适用范围见 [Skills 记录](docs/skills.md)。

## 许可证与资源来源

仓库尚未为原创硬件和应用内容指定统一开源许可证，不应把第三方资源的 MIT 或 BSD 许可视为整个项目的许可。
ST、Arm、KiCad 相关资源、Streamline 和 Logo 的现有声明均保留，详见 [第三方来源](THIRD_PARTY.md)。

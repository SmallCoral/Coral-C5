# 系统架构

Coral-C5 将 MCU 最小系统放在 Core，将不同用途的外设放在可替换底板。
本页说明设计分工，接口约定以 [共享接口](../Hardware/Shared/interface.md) 和各板源文件为准。
当前代码与硬件完成度见 [验证记录](validation.md)。

## 三套硬件工程

| 工程 | 版本与原理图 | 关键器件及分工 |
| --- | --- | --- |
| Core | B1，4 页 | U1 STM32C5A3VGT6；U2 AP63203；U3 USBLC6；24 MHz HSE；USB-C、启动、复位和用户输入输出 |
| Expansion | B1，7 页 | U4 LAN8720A 与 HR911105A；50 MHz 振荡器；U5 ESP32-C3-MINI-1U；SPI microSD；U6 AP63203；GPIO 和 SWD |
| Motor | M1，5 页 | U1 AP63205；Q1/Q2 AO4407A；U2/U4 DRV8874；U3/U5 SN74LVC2G17；双路编码器和 SWD |

位号只在对应板内唯一。
具体器件值、封装与模型查各板 BOM、本地库和 [厂家资料](../Hardware/Shared/sources/README.md)，Motor 器件另见 [Motor 资料](../Hardware/CoralC5-Motor/docs/sources/README.md)。
芯片额定能力不能直接作为整板的持续输出或实测性能。

## 电源路径

| 组合 | 电源路径 | 设计边界 |
| --- | --- | --- |
| Core + Expansion | Expansion J1 的稳压 5 V 输入经 D1 接 +5V_SYS；Core U2 和 Expansion U6 分别生成 +3V3、+3V3_EXP | 5 V／2 A 是输入设计要求；两路 3.3 V 输出不并联。当前 U6 EN 的原理图连接有错误，需先修正 |
| Core + Motor | Motor J1 经保险丝、背靠背 MOSFET 总开关，给驱动器供电；AP63205 生成 5 V，经 D3 隔离后送 +5V_SYS | 面向 12 V 电机和 3S 电池，输入、限流及负载预算详见 Motor 说明，均需实板验证 |
| Core USB 调试 | USB_VBUS 经 Core D2 接 +5V_SYS，再由 U2 降压 | 仅按低负载调试用途设计；USB 应用固件未实现 |

金手指的 +3V3 来自 Core，外接负载合计预算为 100 mA，属于设计约定，尚无负载测试记录。
插拔 Core 前断开底板主电源和 USB。
Motor 没有电池充电、单节均衡或单节电压检测功能，电池保护由外部方案承担。

## 信号与兼容边界

C5-EDGE-3 共 98 触点，A 面位于 Core 的 B.Cu，B 面位于 F.Cu。
PH0／PH1 留给本板 HSE，PC14／PC15 直接引出，没有外部 LSE 晶体。
完整接线与 NC 位置只在 [触点表](../Hardware/Shared/interface.csv) 维护。

Expansion 将 RMII 连接到独立 PHY，以 USART3 连接 ESP 模块的预定 AT 串口，以 SPI3 连接 microSD。
ESP 模块的 AT 固件版本、烧录过程及主控驱动尚未交付，硬件串口连接不代表已有无线功能。
Motor 将定时器、ADC 和普通 GPIO 用于电机与编码器，未复制 Expansion 的网络和存储外设。
两套底板之间存在端口复用，因此当前结构用于选配其中一种底板。

## 机械与资源

Core 沿用固定版本 Streamline 的 70.00 × 51.45 mm 板形与金手指几何，电气连接由本项目重新定义。
共享机械尺寸及连接器型号见 [接口说明](../Hardware/Shared/interface.md#机械约定)。
Expansion 的 100 × 86 mm 外框是本项目暂定尺寸；Motor 当前板框未通过 DRC。
PCB 文件显示 Core／Expansion／Motor 分别为 2／4／2 铜层，名义板厚均为 1.6 mm。

工程已保存本地符号、封装、模型及库表，模型路径使用项目相对路径。
部分模型是通用包络，绑定成功不代表已完成插合、公差或整机干涉检查。
仓库图片是设计渲染与检查图，没有可确认的实物照片；用户现有按键、连接器、线束和电机仍需实物核对。

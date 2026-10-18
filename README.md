# Coral-C5

Coral-C5 是一块围绕 STM32C5A3VGT6 做的开发板。板上放了百兆网口、带外置天线接口的 Wi-Fi／蓝牙模块和 microSD 卡座，也把主控的 GPIO 引到了两组长排针上，方便后面接自己的电路。

目前原理图做到 A2，PCB 已经摆放器件并同步这版网络，还没有走线。固件保留了 STM32 的 CMake 工程，`main.c` 在系统初始化后进入空循环，网口、无线和 SD 卡的应用还要继续写。现在下载下来，可以接着画板和开发固件，实物功能还没有验证。

## 先打开哪里

用 KiCad 10 打开 [硬件工程](Hardware/STM32C5A3VGT6/STM32C5A3VGT6.kicad_pro)。项目名叫 Coral-C5，硬件和固件里的文件名暂时保留主控料号，现有工程、脚本和库引用都能继续沿用。

原理图一共七页。想快速看电路，可以先翻 [原理图 PDF](Hardware/STM32C5A3VGT6/docs/STM32C5A3VGT6_Schematic.pdf)；准备接线时，查 [排针表](Hardware/STM32C5A3VGT6/docs/header_pinout.csv) 和 [硬件说明](Hardware/STM32C5A3VGT6/README_原理图说明.md)。

| 目录 | 放的东西 |
| --- | --- |
| `Hardware/STM32C5A3VGT6` | KiCad 工程、七页原理图和当前 PCB |
| `Hardware/STM32C5A3VGT6/DevBoard.pretty`、`Models` | 本地封装和 3D 模型，复制工程时一起带上 |
| `Hardware/STM32C5A3VGT6/docs` | PDF、BOM、针脚表、资料和检查记录 |
| `Hardware/STM32C5A3VGT6/design_tools` | 原理图生成、引脚规划和检查脚本 |
| `Firmware` | STM32 配置文件、CMake 工程及厂商驱动 |

## 板上留了什么

| 部分 | 当前设计 |
| --- | --- |
| 主控 | STM32C5A3VGT6，LQFP100 |
| 网口 | LAN8720A、独立 50MHz 时钟、HR911105A 百兆 RJ45，无 PoE |
| 无线 | ESP32-C3-MINI-1U-N4X，2.4GHz Wi-Fi 和 Bluetooth LE |
| 存储 | microSD，走 SPI1，带插卡检测 |
| USB | USB-C，全速设备接口，带数据线保护和 VBUS 检测 |
| 扩展 | 左侧 J9、右侧 J8，各一组 2×24、2.54mm 排针 |
| 调试 | J12 四线 SWD，JST XH 2.50mm 插座 |
| 操作 | 主控复位、BOOT、用户按键，无线复位和下载按键，两颗用户 LED |

两组排针一共覆盖 86 路 GPIO。82 路直接连出，另外四路与晶体共用，通过默认不装的零欧电阻预留。板载外设也会占用其中一部分引脚，接扩展模块前先看针脚表里的共用功能。

J12 从 1 脚到 4 脚依次为 **3V3／VTref、SWDIO、SWCLK、GND**。它没有 NRST 和 SWO，调试时需要复位可以按 SW1。这里选用的是实际间距 2.50mm 的 XH 插座，买线束时按封装尺寸核对。

## 供电和天线先看这两处

整板主电源从 J1 接入，1 脚为稳压 5V，2 脚为 GND，按 2A 电源准备。板上用 AP63203 降到 3.3V。USB 供电跳线 JP1 默认断开，闭合后供低负载调试使用；网口和无线一起工作时，从 J1 供电。

无线模块已经带天线座，需要另配 2.4GHz、50Ω 的外置天线，插头选 **I-PEX MHF III**。常见较大号 U.FL 尾线插不上这个座。ESP32-C3 支持低功耗蓝牙，经典蓝牙不在这块板的能力范围内。

## 接着写固件

工程入口和构建命令放在 [固件说明](Firmware/README.md)。A2 里，无线 AT 串口使用 USART3 的 PB10／PC4，SD 卡使用 SPI1 的 PA5／PA6／PA7。完整端口分配以 [硬件说明里的功能表](Hardware/STM32C5A3VGT6/README_原理图说明.md#mcu-功能分配) 为准。

先把供电、时钟和 SWD 调通，再逐个接入外设会比较容易定位问题。目前没有已经跑通的网络协议栈、ESP-AT 应用或 SD 文件系统示例。

## 检查到了哪一步

本次重新检查得到 **3 个 ERC 错误、2 个警告**，涉及 USB-C 的 A6 和降压芯片的 FB 引脚连接，问题尚未修复。额外连接检查也在 USB D+ 处停止，见 [ERC 报告](Hardware/STM32C5A3VGT6/docs/erc.json) 和 [检查明细](Hardware/STM32C5A3VGT6/docs/verification.json)。这些检查能发现一部分静态连接问题，实物上电、通信、射频和温升还要等首板验证。

3D 模型里，U4、J3、Y3 使用了明确标注的通用外形。需要确认外壳或装配空间时，仍要回到厂家尺寸图。当前 PCB 未布线，也没有完成板级 DRC、信号完整性和制板检查。

第三方代码和资源的来源见 [资源说明](THIRD_PARTY.md)。

# CoralC5-Expansion 分模块布线参考

在 KiCad 10 中打开 [独立工程](CoralC5-Expansion-Modules.kicad_pro) 或 [PCB](CoralC5-Expansion-Modules.kicad_pcb)。九个展示区包含十一个布线单元。USB 与 J-Link、CAN FD 与 LIN 各自独立。框线在 `Dwgs.User`，未定义板框。各区的电源、地和信号都未跨区接通，**不要直接投板或通电**。

![顶层红色、底层蓝色、焊盘金色，3.3 V 和地网络留空，飞线隐藏](routing.png)

[原理图](CoralC5-Expansion-Modules.kicad_sch)与主板共用相同的电源、调试和扩展口针序。打开飞线显示即可查看需要在整板设计时接通的网络。副本使用相邻 [Expansion 工程](../CoralC5-Expansion/) 的符号、封装和模型库。保留同级目录结构。

## 主板供电选择

SW6 改为 MSK-1132-2H 六脚两档侧拨开关。按 [主板两档电源说明](../CoralC5-Expansion/README.md#两档电源选择)核对实物通断和额定电压。图中绿色虚线为建议电源路径，紫色为栅极控制建议。已移除旧开关相连的铜线，未将虚线写入 PCB。USB 档仅适合轻载，DC 档使用 J2。CN22 保留给 LIN。

![电源与控制路径](power.png)

[分区参考图集](../CoralC5-Expansion/docs/layout-msk/README.md)包含 12 张独立 PNG。共享分区中的 USB、J-Link、CAN FD、LIN 各自出图，主控另附时钟、复位和测流局部图。

### J2 接线

按 [XKB DC-005-5A-2.0 A0 图纸](../CoralC5-Motor/docs/sources/DC005_XKB.pdf)的电路符号与 PCB 顶视图绘制，适配 5.5 × 2.1 mm 插头，中心正极。

| J2 引脚 | 接线 | 相对 1 脚的孔中心，mm |
| --- | --- | --- |
| 1 中心 | DC_IN 到 D4 阳极（2 脚） | 0，0 |
| 2 外套弹片 | GND | −5.9，0 |
| 3 常闭切换触点 | 悬空 | −3.0，+4.7 |

[本地符号](ModuleInput.kicad_sym)和[本地封装](ModuleInput.pretty/XKB_DC005_2mm_A0.kicad_mod)配套使用。槽孔为 1.0 × 3.5 mm，3 脚横放。此处的 2、3 脚定义与 Motor 旧符号不同，未修改 Motor，也未给 J2 绑定旧 3D 模型。投板前用实物插拔确认外套弹片、开关脚和开孔。图纸额定值栏为空，尚未核实该批插座的持续电流、二极管压降与温升。

## 分区与原厂依据

| 区 | 电路与布局 | 线段 / 过孔 |
| --- | --- | ---: |
| 01 | ESP32-S3-WROOM-1 天线朝上，保留四层禁布区。结合最终板边和外壳复核[乐鑫净空要求](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html)。 | 92 / 8 |
| 02 | [LAN8742](https://ww1.microchip.com/downloads/en/DeviceDoc/LAN8742_QFN_Rev_A_Placement_Checklist.pdf#page=2) 的 49.9 Ω 电阻靠 PHY，U18 位于 RJ45 与 PHY 之间。U4.25 未接地。 | 137 / 17 |
| 03 | [LAN8651](https://ww1.microchip.com/downloads/aemDocuments/documents/AIS/ProductDocuments/DataSheets/LAN8650-1-Data-Sheet-60001734.pdf#page=97) 到 L3 的 SPE 对称引出，分列去耦。U21.33 未接地。 | 69 / 0 |
| 04 | USB-C 经 [USBLC6](https://www.st.com/content/st_com/en/technical-documents/DS4260.html) 引出，数据线不换层。[CN4 四针 SWD](../CoralC5-Expansion/README.md#cn4-调试口)使用 XH 2.50 mm 立式座，保留飞线。 | 79 / 2 |
| 05 | [AP63205、AP63203](https://www.diodes.com/datasheet/download/AP63200-AP63201-AP63203-AP63205.pdf#page=15) 分列两级，输入旁路贴近芯片，U2 反馈绕开开关节点。U6 输出及反馈保留飞线。 | 43 / 0 |
| 06 | [STM32C5 硬件设计](https://www.st.com/resource/en/application_note/an6274-getting-started-with-stm32c5-mcu-hardware-development-stmicroelectronics.pdf#page=19)与[晶振布局](https://www.st.com/resource/en/application_note/cd00221665.pdf#page=46)。两组晶振顶层连接。CN7 与 CN10 的 1 脚中心距 60.96 mm，UNO 两侧单排横向间距 48.26 mm。 | 485 / 63 |
| 07 | [MCP2562FD](https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/MCP2561-2FD-High-Speed-CAN-Flexible-Data-Rate-Transceiver-DS20005284.pdf#page=6) 的 CANH/L 经 U27 到 CN20。[TJA1027](https://www.nxp.com/docs/en/data-sheet/TJA1027.pdf#page=15) 保留 CN22 外供选择。 | 61 / 1 |
| 08 | 用户键、指示灯及其驱动分列摆放。 | 18 / 0 |
| 09 | microSD 使用 SPI3，时钟和上拉集中在插座焊盘侧，卡片朝下退出。 | 25 / 0 |

## 留空范围和设计限制

- `GND`、`+3V3_EXP`、`+3V3_ETH`、`VDD_MCU`、`VREF_MCU`、`AREF` 在四层均无走线、过孔或铺铜。保留 264 个焊盘对象及其网络。通孔焊盘仍有孔，3.3 V 逻辑信号仍保留走线。`VCAP`、PHY 内部 `VDDCR` 和 `CHASSIS` 独立于上述供电网。
- 保留板上三处禁布区和 ESP32 封装内的天线禁布区。合板时需恢复内层参考地、各电源和回流，尤其是 U6 输出及反馈、JP5 电流测量两端、主控去耦、U4.25 和 U21.33 裸露地焊盘。保持普通工艺，未在裸露焊盘内加过孔。
- SW6、J2、TP6、TP9 没有绑定 3D 模型。其余模型路径均可解析。机械间隙、回流、温升、完整性与阻抗未验收。

## 2026-12-14 静态验证

[验证记录](../../docs/validation.md)包含两份工程的基线与检查命令。此副本现有 211 个封装、841 个焊盘对象、1,009 个线段和 91 个过孔。留空的六个网络没有铜线、过孔和铺铜。ERC 与原理图一致性均为零项。DRC 仍有 U20 的 4 项间距、CN13 的 4 项孔距、缺板框 1 项，另有 322 项未连接。不可投板。

在本目录用 PowerShell 重跑检查，报告写入临时目录。

```powershell
$cli = "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe"
$board = "CoralC5-Expansion-Modules"
& $cli version
& $cli sch erc --exit-code-violations --format json -o "$env:TEMP/$board-erc.json" "$board.kicad_sch"
& $cli sch export netlist --format kicadxml -o "$env:TEMP/$board.xml" "$board.kicad_sch"
& $cli pcb drc --schematic-parity --refill-zones --format json --exit-code-violations -o "$env:TEMP/$board-drc.json" "$board.kicad_pcb"
```

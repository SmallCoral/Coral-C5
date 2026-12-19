# CoralC5-Expansion-Modules B4-S · 合并前记录

> **2026-12-19 已合并到[主板](../../README.md)。** 本目录只留历史说明和配图。下文的未连接数、双工程目录结构和命令适用于合并前的版本。工程、图页和接口表链接指向当前主板。最新状态见[验证记录](../../../../docs/validation.md)，布局见[实际走线](../layout-b4s/traces.png)和[双面地铜](../layout-b4s/ground.png)。

[KiCad 工程](../../CoralC5-Expansion.kicad_pro) · [PCB](../../CoralC5-Expansion.kicad_pcb) · [原理图](../../CoralC5-Expansion.kicad_sch) · [76 针接口表](../header_pinout.csv) · [电源接线与备料](../../docs/LMR14050.md) · [旧总览](compact.png) · [正面](docs/front.png) · [背面](docs/back.png) · [改版前走线](traces.png)

**仅供审查，禁止投板或通电。** 两面均已铺地，双级电源及控制线待接，X4 支路尚未布线，仍有地网断点和间距错误。主板与副本的 J14、CN7、CN10 线序一致。196 个共用器件的安装位置与主板一致。此板另有 R140～R143，部分外设分配与主板不同。参考工程继续引用相邻的 [Expansion](../../) 符号、封装与模型库。

本页总览、正反面及走线图为 2026-12-18 的快照，早于电源改版。X4 已同步为晶技 7M25000083（立创 C337197），采用 3225 四脚圆角矩形焊盘。此处为历史用料，主板后来改为[有源时钟](../../README.md#x4-以太网晶振)，当前布局以 [PCB](../../CoralC5-Expansion.kicad_pcb) 为准。

![左为 KiCad 顶视图，右为参考板走线。红色为顶层，蓝色为底层，绿色为 GND 焊盘。右图隐藏地铜以便查线。](compact.png)

请保留两个工程的同级目录结构。已放置的封装从相邻的 [Models 目录](../../Models/)加载模型。部分共享封装的库文件使用 `${KIPRJMOD}/Models/`。从库更新副本封装时，保留 PCB 现有的 3D 模型路径，或把该前缀改为 `${KIPRJMOD}/../CoralC5-Expansion/Models/` 后再核对预览。

## 布局

板框 **90 × 82 mm**，左上角 (110, 53) mm，右下角 (200, 135) mm，面积 73.80 cm²。为容纳两个 10 × 10 mm 电感及配套电路，右边增加 8 mm，所有元件保持正面装配。两层铜，板材面积不含 U5 天线约 5.7 mm 的外伸量、RJ45 前沿、线缆或按钮操作空间。

- 上沿从左到右为 10BASE-T1S、CN4、USB-C 和 J2。J2 使用内正外负的稳压 12 V。右沿 SW6 换成与 Motor 同款的三脚拨动开关，接法见[两档电源选择](../../README.md#两档电源选择)。
- 元件面朝上、USB-C 在上方时，[CN4](../../README.md#cn4-调试口) 从左到右为 VREF、SWDIO、SWCLK、GND。XH 2.50 mm 立式座的双槽侧朝上沿，见 [CN4 局部图](docs/cn4.png)。T+、T− 属于旁边的 JP7。左沿从上到下为 RST、USER、CN20、CN21、CN22。CN22 只给 LIN 供电。
- 左下留出 U5 天线净空。底边依次为 J5、microSD、ESP BOOT、ESP EN、STM32 BOOT0 和 RJ45。三个底边按键中心距均为 4.78 mm。[HR911105A A/6 机械图](https://hrdzcn.oss-cn-beijing.aliyuncs.com/202601/26c2884b07a6bfa.pdf#page=2)中定位柱中心到插口前沿为 10.8 mm，按此估算插口伸出板边约 1.81 mm。J2、SW6、RJ45 模型仅用于检查占位，仍需实物试装。

电源与 USB 区保留主板的 35 段局部走线和 DC_IN、DC_PROT 两个铜区。U2、U6、L2、L6 和外部续流、定频、软启动及分压器件位置已同步。手工接线时请核对[电源焊盘表与网口 3.3 V 分支](../../docs/LMR14050.md#电源路径复核)。C102、C101、C89～C93 的电源端对齐。R30、R35、R36 按模组焊盘顺序调整，SW5 的 VDD_MCU 引线改为直线接 45° 斜线。

## 排针和插槽

J14 中心位于 (150.40, 84.24) mm，旋转 90°。CN7、CN10 分列左右，各 2×19，节距 2.54 mm，两座 1 脚中心距 20.32 mm。顶视时**右下角方焊盘为 1 脚**，右奇左偶，从下往上编号。J14 的 A1、B1 位于下端。CN7 取 A 侧，CN10 取 B 侧，跳过保留触点后按编号递增。

[正面](docs/front.png)逐针标注 14 组接口共 118 个脚位，[背面](docs/back.png)附两组 2×19 的针号。J6 的 3、4 脚在本板为 PB3、PB4，主板为 PD8、PD9。JP2、JP4、JP6 和 JP7 均保留，使用方法见[跳帽表](../../README.md#跳帽与电流测量)。

- 1、38 为 GND。2 至 35 共 34 个信号，两组共 67 路 GPIO 和一根 NRST。36 接底板 `+3V3_EXP`，37 接底板 `+5V_SYS`。禁止从排针反向供电。CN7 和 CN10 已改线序，旧线束不能直接沿用。
- 两边都不转接 RMII、USB 数据、SWD、PC10～PC12、PA15 和 VREF_MCU。以 [76 针表](../header_pinout.csv) 的 `paired_header` 查 J14 触点，`onboard` 列列出同网器件脚。坐标以各自 PCB 为准。Core 的 PD2、PE3 和 PA9 分别接用户键、LED 和 USB 检测分压，使用这些 I/O 前核对负载。
- [第 2 页](../../02_Interface.kicad_sch)使用 [Core 自定义 98 触点](../../../Shared/interface.csv)，由 J13 插入 J14。使用 [X1611WVS-98-9TV01 本地封装](../../DevBoard.pretty/Streamline_Socket_Core.kicad_mod)。51 号固定焊盘扩大定位孔避让，信号焊盘和孔位与原封装相同。装配前需试插，复核防呆口、板厚、核心板外伸、USB 线缆及机械干涉。请断电插拔。
- [第 8 页](../../08_MCU_System.kicad_sch)由底板 5 V 经 D1（SS14）送入 A48、B48。Core 经 A47、B47 送出的 `VDD_MCU` 只接 CN4 电平参考与两个按键。不得与底板 3.3 V 并联。底板 R3、R4 默认不装，CN13 默认仅供电。需要使用 CN13 数据时，先断开 Core 同名数据跳线，避免两个 USB 口直接并联。
- 已移除板载 U1、主控晶体、去耦与复位偏置、JP5 测流支路及 CN5、CN6、CN8、CN9。时钟使用 Core 的 24 MHz HSE，当前 Core 无外置 LSE。保留 SW2、SW5 和四针 SWD。

## 引脚与外设

按 [STM32C5A3 数据手册 DS15137 Rev 3](../../../Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf) 的 LQFP100 引脚及复用表核对。下表列出参考板接线，方向以 STM32 为准。此版本未改动固件。

| 模块 | 主控分配 |
| --- | --- |
| LAN8651 | SPI3，PC10/PC11/PC12 对应 SCK/MISO/MOSI，均为 AF6。PD0 片选，PD3 中断，PD4 复位 |
| microSD | SPI2，PB2 时钟 AF6，PC2 输入与 PC3 输出 AF5，PB9 片选，PH4 卡检测 |
| ESP32 | USART3，PB3 发送与 PB4 接收 AF11，PB5 控制 EN，PD7 控制 BOOT。PB3/PB4 与 J6 共用。下载与并行 I/O 见下节 |
| CAN FD | FDCAN2，PA10 发送与 PD9 接收 AF9，PD11 待机。CN20 从 1 脚起为 CANH、CANL、GND，JP2 选择端接 |
| LIN | USART6，PC6 发送与 PC7 接收 AF7，PD10 控制 SLP_N。JP4 的 1–2 选 VIN，2–3 选 CN22 外供，禁止同时跨接 |
| USB / SWD | PA11 为 D−，PA12 为 D+，PA15 检测 VBUS。CN4 的 SWDIO、SWCLK 分别接 PA13、PA14 |
| RJ45 | LAN8742A 保持 RMII 分配，相关高速信号不再额外引至双排针 |
| 按键与排针 | USER 默认 PB8。J14 到 CN7、CN10 的 68 根信号线均在顶层直达。外设分支可换层 |

## ESP32 与 STM32

U5 选 3.3 V I/O 的 ESP32-S3-WROOM-1-N16R8 或对应的 1U 版。IO47、IO48 的工作电压跟随 VDD_SPI，换用其他后缀时必须核对[乐鑫模组手册](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf)。IO35 至 IO37 留给八线 PSRAM。下表共 18 根互连，含原有四根。IO 编号为 GPIO 号。

| ESP32 | STM32 | 用途与约束 |
| --- | --- | --- |
| IO18 / IO17 | PB3 / PB4 | 原数据口，STM32 的 USART3 发送 / 接收，R35、R36 串联 |
| EN / IO0 | PB5 / PD7 | 原 ESP32 复位与下载控制，STM32 只开漏拉低或释放 |
| IO21 / IO47 | PA2 / PA3 | STM32 的 ROM 下载口 USART2，IO21 收、IO47 发，各串 1 kΩ（R140、R141）。与 CN7.2、CN10.2 共线 |
| IO48 / IO1 | PH2 / NRST | R142 为 1 kΩ 串阻，IO48 仅在请求下载时置高。R143 为 330 Ω，IO1 仅开漏拉低或释放。保留 BOOT0 下拉和板上按键 |
| IO42、41、40、39、38 | PE2、3、4、5、6 | 五根直连 GPIO。使用前核对 ESP32 外部 JTAG 与 STM32 Trace 复用 |
| IO14、13、12、11、10 | PE7、8、9、10、11 | 五根直连 GPIO。可由固件分配为握手、状态或数据线 |

按 [ST AN2606 第 12 节、表 27](https://www.st.com/resource/en/application_note/an2606-stm32microcontroller-system-memory-boot-mode-stmicroelectronics.pdf#page=92)，原来的 PB3/PB4 不属于此型号 ROM 监听的串口引脚。新增接线供 ESP32 作为无线桥，目标是给 STM32 写入固件。**本次只做硬件，尚无无线接收、验签、烧录程序或实测。**

1. 首次验证先使用 SWD 核对芯片状态和 AN2606 表 2 的 Pattern 19 条件。按引脚选启动时需 BootSel = 1。板上 PH2 共用 CN7.23，调试前释放外接驱动。
2. 正常运行时 IO47、IO48、IO1 保持高阻，十根数据线先设输入。双方协商方向后再使能输出。烧录前断开 PA3、PA2 外接设备，避免其他 ROM 接口活动。串阻不能消除总线争用。
3. 在确认供电、选项和镜像来源后，ESP32 拉低 NRST，置高 PH2，再释放 NRST，保持启动电平至采样完成。使用 USART2 的 8E1 与 [AN3155](https://www.st.com/resource/en/application_note/an3155-usart-protocol-used-in-the-stm32-bootloader-stmicroelectronics.pdf) 握手。写入和核验后释放 IO47、PH2，再复位启动。保留 SWD 有线恢复方式。

## 2026-12-19 静态验证

[本次验证](../../../../docs/validation.md)使用 KiCad 10.0.8。副本有 200 个封装，802 个焊盘对象，771 个唯一编号触点。保留 1,462 段走线和 150 个过孔。ERC、原理图一致性及丝印违规均为 0 项。U20 焊盘间距和 CN13 定位孔到铜间距各有 4 项违规。

74 项未连接中，40 项属于电源与控制，5 项属于 [X4 晶振支路](../../04_Ethernet.kicad_sch)，29 项属于 GND。两面已铺地，未画独立地线、未打地孔。参考[换型前地网图](ground.png)时请以当前 PCB 为准。优先检查 U4、U21 裸露焊盘、稳压器和接口回流。普通工艺不在焊盘内打孔，补地后重铺并复查。未进行阻抗、时序、实物插装或上电验证。PA11 和 PA12 数据支路各换层两次，底板 R3、R4 默认不装。

### 复查命令

在本目录下运行 PowerShell。DRC 预期返回非零状态。

```powershell
$cli = "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe"
$board = "CoralC5-Expansion-Modules"
& $cli version
& $cli sch erc --exit-code-violations --format json -o "$env:TEMP/$board-erc.json" "$board.kicad_sch"
& $cli sch export netlist --format kicadxml -o "$env:TEMP/$board.xml" "$board.kicad_sch"
& $cli pcb drc --schematic-parity --refill-zones --format json --exit-code-violations -o "$env:TEMP/$board-drc.json" "$board.kicad_pcb"
& $cli pcb render --side top --width 2000 --height 2000 --background transparent --zoom 0.87 -o "$env:TEMP/$board.png" "$board.kicad_pcb"
```

## 历史版本

2026-12-16 的 B3-C 四层合板为 78 × 144 mm，211 个封装，原有 160 项 GND 未连接。12 月 18 日先完成 B3-C 双层版，随后改为 99 × 99 mm 的 B4-D 直插版。当前版本为 B4-S。

[2026-12-14 验证记录](../../../../docs/validation.md#2026-12-14-expansion-b3-m-两档开关与布局同步)与[分区图集](../../docs/layout-msk/README.md)描述旧版。下方原始记录中的链接指向同名工程时，工作区文件已经更新。旧版引脚和线数不适用于当前 B4-S。

<details>
<summary>2026-12-14 分模块参考记录</summary>

### 原分模块布线参考

在 KiCad 10 中打开 [独立工程](../../CoralC5-Expansion.kicad_pro) 或 [PCB](../../CoralC5-Expansion.kicad_pcb)。九个展示区包含十一个布线单元。USB 与 J-Link、CAN FD 与 LIN 各自独立。框线在 `Dwgs.User`，未定义板框。各区的电源、地和信号都未跨区接通，**不要直接投板或通电**。

![顶层红色、底层蓝色、焊盘金色，3.3 V 和地网络留空，飞线隐藏](routing.png)

[原理图](../../CoralC5-Expansion.kicad_sch)与主板共用相同的电源、调试和扩展口针序。打开飞线显示即可查看需要在整板设计时接通的网络。副本使用相邻 [Expansion 工程](../../) 的符号、封装和模型库。保留同级目录结构。

### 主板供电选择

SW6 改为 MSK-1132-2H 六脚两档侧拨开关。按 [主板两档电源说明](../../README.md#两档电源选择)核对实物通断和额定电压。图中绿色虚线为建议电源路径，紫色为栅极控制建议。已移除旧开关相连的铜线，未将虚线写入 PCB。USB 档仅适合轻载，DC 档使用 J2。CN22 保留给 LIN。

![电源与控制路径](power.png)

[分区参考图集](../../docs/layout-msk/README.md)包含 12 张独立 PNG。共享分区中的 USB、J-Link、CAN FD、LIN 各自出图，主控另附时钟、复位和测流局部图。

### J2 接线

按 [XKB DC-005-5A-2.0 A0 图纸](../../../CoralC5-Motor/docs/sources/DC005_XKB.pdf)的电路符号与 PCB 顶视图绘制，适配 5.5 × 2.1 mm 插头，中心正极。

| J2 引脚 | 接线 | 相对 1 脚的孔中心，mm |
| --- | --- | --- |
| 1 中心 | DC_IN 到 D4 阳极（2 脚） | 0，0 |
| 2 外套弹片 | GND | −5.9，0 |
| 3 常闭切换触点 | 悬空 | −3.0，+4.7 |

[本地符号](../../ModuleInput.kicad_sym)和[本地封装](../../ModuleInput.pretty/XKB_DC005_2mm_A0.kicad_mod)配套使用。槽孔为 1.0 × 3.5 mm，3 脚横放。此处的 2、3 脚定义与 Motor 旧符号不同，未修改 Motor，也未给 J2 绑定旧 3D 模型。投板前用实物插拔确认外套弹片、开关脚和开孔。图纸额定值栏为空，尚未核实该批插座的持续电流、二极管压降与温升。

### 分区与原厂依据

| 区 | 电路与布局 | 线段 / 过孔 |
| --- | --- | ---: |
| 01 | ESP32-S3-WROOM-1 天线朝上，保留四层禁布区。结合最终板边和外壳复核[乐鑫净空要求](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html)。 | 92 / 8 |
| 02 | [LAN8742](https://ww1.microchip.com/downloads/en/DeviceDoc/LAN8742_QFN_Rev_A_Placement_Checklist.pdf#page=2) 的 49.9 Ω 电阻靠 PHY，U18 位于 RJ45 与 PHY 之间。U4.25 未接地。 | 137 / 17 |
| 03 | [LAN8651](https://ww1.microchip.com/downloads/aemDocuments/documents/AIS/ProductDocuments/DataSheets/LAN8650-1-Data-Sheet-60001734.pdf#page=97) 到 L3 的 SPE 对称引出，分列去耦。U21.33 未接地。 | 69 / 0 |
| 04 | USB-C 经 [USBLC6](https://www.st.com/content/st_com/en/technical-documents/DS4260.html) 引出，数据线不换层。[CN4 四针 SWD](../../README.md#cn4-调试口)使用 XH 2.50 mm 立式座，保留飞线。 | 79 / 2 |
| 05 | [AP63205、AP63203](https://www.diodes.com/datasheet/download/AP63200-AP63201-AP63203-AP63205.pdf#page=15) 分列两级，输入旁路贴近芯片，U2 反馈绕开开关节点。U6 输出及反馈保留飞线。 | 43 / 0 |
| 06 | [STM32C5 硬件设计](https://www.st.com/resource/en/application_note/an6274-getting-started-with-stm32c5-mcu-hardware-development-stmicroelectronics.pdf#page=19)与[晶振布局](https://www.st.com/resource/en/application_note/cd00221665.pdf#page=46)。两组晶振顶层连接。CN7 与 CN10 的 1 脚中心距 60.96 mm，UNO 两侧单排横向间距 48.26 mm。 | 485 / 63 |
| 07 | [MCP2562FD](https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/MCP2561-2FD-High-Speed-CAN-Flexible-Data-Rate-Transceiver-DS20005284.pdf#page=6) 的 CANH/L 经 U27 到 CN20。[TJA1027](https://www.nxp.com/docs/en/data-sheet/TJA1027.pdf#page=15) 保留 CN22 外供选择。 | 61 / 1 |
| 08 | 用户键、指示灯及其驱动分列摆放。 | 18 / 0 |
| 09 | microSD 使用 SPI3，时钟和上拉集中在插座焊盘侧，卡片朝下退出。 | 25 / 0 |

### 留空范围和设计限制

- `GND`、`+3V3_EXP`、`+3V3_ETH`、`VDD_MCU`、`VREF_MCU`、`AREF` 在四层均无走线、过孔或铺铜。保留 264 个焊盘对象及其网络。通孔焊盘仍有孔，3.3 V 逻辑信号仍保留走线。`VCAP`、PHY 内部 `VDDCR` 和 `CHASSIS` 独立于上述供电网。
- 保留板上三处禁布区和 ESP32 封装内的天线禁布区。合板时需恢复内层参考地、各电源和回流，尤其是 U6 输出及反馈、JP5 电流测量两端、主控去耦、U4.25 和 U21.33 裸露地焊盘。保持普通工艺，未在裸露焊盘内加过孔。
- SW6、J2、TP6、TP9 没有绑定 3D 模型。其余模型路径均可解析。机械间隙、回流、温升、完整性与阻抗未验收。

### 2026-12-14 静态验证

[验证记录](../../../../docs/validation.md)包含两份工程的基线与检查命令。此副本现有 211 个封装、841 个焊盘对象、1,009 个线段和 91 个过孔。留空的六个网络没有铜线、过孔和铺铜。ERC 与原理图一致性均为零项。DRC 仍有 U20 的 4 项间距、CN13 的 4 项孔距、缺板框 1 项，另有 322 项未连接。不可投板。

以下命令仅适用于合并前的 Modules 工程目录。

```powershell
$cli = "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe"
$board = "CoralC5-Expansion-Modules"
& $cli version
& $cli sch erc --exit-code-violations --format json -o "$env:TEMP/$board-erc.json" "$board.kicad_sch"
& $cli sch export netlist --format kicadxml -o "$env:TEMP/$board.xml" "$board.kicad_sch"
& $cli pcb drc --schematic-parity --refill-zones --format json --exit-code-violations -o "$env:TEMP/$board-drc.json" "$board.kicad_pcb"
```

</details>

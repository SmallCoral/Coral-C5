# CoralC5-Expansion B4-S

[KiCad 工程](CoralC5-Expansion.kicad_pro) · [原理图](CoralC5-Expansion.kicad_sch) · [PCB](CoralC5-Expansion.kicad_pcb) · [76 针表](docs/header_pinout.csv) · [整板 BOM](../../outputs/README.md#expansion-b4-s) · [V4 固件](../../Firmware/Expansion/README.md)

Core 直插底板，90 × 82 mm，双层，两面铺地。209 个封装均在正面，包含 LOGO1、TP9 和三个默认不装位。[整板 3D 图](../../docs/images/expansion-3d.png)中，ESP32 天线朝左，J2 与 USB-C 在上沿，J3 在下沿。

<table>
  <tr>
    <td align="center" valign="top" width="50%">
      <a href="docs/j2-3d.png"><img src="docs/j2-3d.png" width="100%" alt="从上沿看 J2 直流电源座，中央为圆柱形正极触针"></a><br>
      <strong>J2 · 直流电源</strong><br>
      <a href="Models/XKB_DC005_A0_Envelope.wrl">DC-005-5A-2.0</a><br>
      <sub>12 V，内正外负</sub>
    </td>
    <td align="center" valign="top" width="50%">
      <a href="docs/j3-3d.png"><img src="docs/j3-3d.png" width="100%" alt="从下沿看 J3 百兆网口，上方有八个触点，下方是卡扣槽和两个灯窗"></a><br>
      <strong>J3 · 百兆以太网</strong><br>
      <a href="Models/GENERIC_HR911105A_ENVELOPE.wrl">HR911105A</a><br>
      <sub>卡扣朝下，左绿右黄</sub>
    </td>
  </tr>
</table>

点击图片放大插口细节，点击型号打开 KiCad 模型文件。外壳开孔请以 [J2 尺寸图](../CoralC5-Motor/docs/sources/DC005_XKB.pdf)、[J3 尺寸图](../Shared/sources/HR911105A_Hanrun.pdf#page=2)和实物为准。

## 首次使用

1. 断电插入 Core，确认插槽两侧接触可靠。按[供电检查图](../../outputs/Expansion-DC-20261226/README.md)核对 Q2～Q5 和 SW6，检查[二极管方向](../../outputs/Expansion-DC-20261226/diode-bands.png)。**J2 只接稳压 12 V，内正外负。旧 B1 禁接 12 V。**
2. 轻载联调可在断电时选 USB，接顶部 CN13。LD5 表示 USB 支路带电，LD7 表示系统五伏带电。接入调试器前确认 Core 的 D3 也亮。
3. 按 [CN4 接线](#cn4-调试口)烧录 V4，检查三灯循环并用电脑直连 J3。[实测记录](../../outputs/Expansion-Bench-20261226/README.md)包含串口跳线、网络数据及异常排查。

## 接口与排针

[第 2 页](02_Interface.kicad_sch)采用 [C5-EDGE-3](../Shared/interface.md)。J13 插入 [J14 插槽](DevBoard.pretty/Streamline_Socket_Core.kicad_mod)，不能接电脑 PCIe。元件面俯视，J14 下端是 A1、B1，A 面朝左，B 面朝右。

- CN7、CN10 各 2×19，节距 2.54 mm，两座 1 脚中心距 20.32 mm。**每座右下角为 1 脚，同排右奇左偶，向上递增。** CN7 对应 A 侧，CN10 对应 B 侧。
- 每座 1、38 为 GND，2～35 为信号，两座合计 67 路 GPIO 和一根 NRST。36 接 `+3V3_EXP`，37 接 `+5V_SYS`。禁止从排针反向供电。
- 在[排针表](docs/header_pinout.csv)用 `paired_header` 查 J14 触点、`onboard` 查板载负载。Core 的 PD2、PE3 和 PA9 分别与按键、LED 和 USB 检测有关。留意共线外设。
- [第 8 页](08_MCU_System.kicad_sch)的 D1 把底板五伏送至 A48、B48。A47、B47 从 Core 引回的 `VDD_MCU` 供 CN4 检测及按键使用，禁止并到底板三伏三。
- CN13 默认仅供电，R3、R4 不装。启用底板 USB 数据前先断开 Core 上同名的 0 Ω 跳线，不要并接两路 USB 数据口。R57 默认不装，USER 接 PB8。

## 两档电源选择

[电源页](03_Power.kicad_sch)用 SW6 **SS12D10G5** 在 USB 和 DC-005 之间切换，无中间关机档。原外部 5 V 支路已取消。D1 现用于 Core 供电隔离。不要从扩展排针反向供电。切换前断开电源，USB 接口保护、VBUS 检测与 LD5 可能在 DC 档仍然带电。

| 设计档位 | SW6 闭合触点 | 设计电源路径 |
| --- | --- | --- |
| USB | 1–2 | CN13 经 U20、Q5、D2（SS34）接系统 5 V，Q2 关闭。C108 位于 U20 输出侧。供轻载调试，压降可能使 CAN 供电低于 4.5 V |
| DC | 2–3 | J2 经 D4、Q2 送至 VIN_12V 和 U2，降压后经共源背靠背 Q3、Q4 接系统 5 V。U6 再降至 3.3 V |

- SW6 使用 [SS12D10G5](../CoralC5-Motor/docs/sources/SS12D10G5_SHOUHAN.pdf)，脚距 4.80 mm。中脚接地，两端分别控制 USB_GATE 与 DC_CTRL。断电时按[背面通断图](../../outputs/Expansion-DC-20261226/SW6-check.png)核对。
- D5 使用 [BAV70 共阴极双二极管](https://assets.nexperia.com/documents/data-sheet/BAV70.pdf#page=2)，1、2 脚分别接 BUCK_GATE、DC_SEL，3 脚接 DC_CTRL。选 DC 时分别拉低两条控制线，避免将两个电压域的栅极直接短接。
- [AO3401A 原厂资料第 1–2 页](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf#page=1)对应 1 脚 G、2 脚 S、3 脚 D。[符号库](ModuleInput.kicad_sym)的 MOS 符号基于 KiCad 10 Transistor_FET 库的 TP0610T 图形和 GSD 顺序，使用 AO3401A 参数。Q2 由 R134、R135 各 10 kΩ 分压，按 D4 后 11.51 V、D5 正向压降 0.7 V 估算，选中后栅源电压约 −5.4 V。R136、R137 各 10 kΩ 提供栅源上拉。背靠背开关的用途参见 [TI TIDA-00514](https://www.ti.com/tool/TIDA-00514)。样板切换供电正常，关断隔离、瞬态、反灌和温升尚未定量测试。

## 供电预算

[双级电源](docs/LMR14050.md)采用两颗 LMR14050SDDAR。U2 设为 4.979 V，U6 设为 3.294 V。D2、D4、D6、D7 统一用 SMA 封装的 SS34。电感使用  NR1050M3R3N。下列为设计预算，尚未验证同时带载能力。

J2 使用 [DC-005](../CoralC5-Motor/docs/sources/DC005_XKB.pdf)，12 V 内正外负。1 脚接插头中心，2 脚接地，3 脚为切换触点，板上悬空。旧版 3.3 V 合计预算 1.35 A 中，原主控预留的 0.16 A 移到 Core，另为新增时钟、监控等支路暂留 50 mA，底板 U6 按 1.24 A 估算。系统五伏按 4.85 V，D1 压降先按 0.4 V，两板降压效率暂取 85%，其他五伏负载预留 0.15 A。

- U2 约需 `3.3 × 1.24 / (4.85 × 0.85) + 3.3 × 0.16 / (4.45 × 0.85) + 0.15 ≈ 1.282 A`。
- 按保护后输入 11.51 V 和 LIN 预留 0.05 A 折算，J2 约需 `5 × 1.282 / (11.51 × 0.85) + 0.05 ≈ 0.71 A`。12 V / 2 A 对该估算有余量。未计外接负载及浪涌，未做满载或温升测试。USB 档还需核实 D2、D1 串级压降及 Core 输入下限。

## 跳帽与电流测量

常用配置为 JP4 短接 1–2，JP6 短接 2–3，JP2、JP7 断开。断电切换，三针座一次只装一个跳帽。

| 位号 | 用法 |
| --- | --- |
| SW6 | 见[两档电源选择](#两档电源选择)，按实物先核对公共端和拨向 |
| JP2 | 正面 H、R 分别标识 CANH 及终端电阻侧。短接后在 CANH、CANL 之间接入 R110 的 120 Ω，仅在总线两端使用 |
| JP4、JP6 | JP4 选 1–2 使用 Q2 后的 12 V 支路，2–3 改用 CN22.1 提供的外部 LIN 电源，CN22.2 接地。JP6 的 1–2（M–L）接入主节点上拉和电容，2–3（L–S）选从节点电容。LIN 主从角色仍须由固件配置。CN21.2 与所选电源相通，禁止并接另一路电源 |
| 电流测量 | 本板无 JP5。D1 支路电流包含 Core 自身降压损耗和板上负载，不能当作 MCU 电流 |
| JP7 | 短接后接入两只 49.9 Ω 串联终端。仅在 10BASE-T1S 总线两端使用 |

## 板载接口

| 图页 | 功能与主控端口 |
| --- | --- |
| [04 百兆以太网](04_Ethernet.kicad_sch) | X4 经 U31 分送 50 MHz 至 PA1 和 LAN8742A，PHY 地址 0。PC1、PE12 为 MDC、MDIO。PB12、PB15、PB13 为 TXD0、TXD1、TX_EN。PC4、PC5、PD1 为 RXD0、RXD1、CRS_DV。J3 集成网络变压器 |
| [06 microSD](06_microSD.kicad_sch) | SPI2 用 PB2 作时钟（AF6），PC2、PC3 为 MISO、MOSI（AF5），PB9 片选，PH4 检测插卡 |
| [07 扩展](07_Headers_Debug.kicad_sch) | CN7、CN10 见[接口表](docs/header_pinout.csv)，信号使用 3.3 V 逻辑 |
| [09 USB 与外接调试](09_USB_Debug.kicad_sch) | CN13 经选装 R3、R4 接 PA11、PA12，PA15 经 R101、R102 分压检测 VBUS。调试走 CN4 |
| [10 CAN FD 与 LIN](10_CAN_LIN.kicad_sch) | MCP2562FD 使用 FDCAN2，PA10 发送、PD9 接收（AF9），PD11 控制待机。CN20 从 1 脚起为 CANH、CANL、GND。TJA1027T 使用 USART6，PC6 发送、PC7 接收、PD10 控制 SLP_N。CN21 依次为 LIN、VBAT_LIN、GND。两路均无电气隔离 |
| [11 单对以太网](11_10BASE_T1S.kicad_sch) | LAN8651 通过 SPI3 工作，WAKE_IN 接地，C98 用 1812 薄膜电容。PC10、PC11、PC12 为 SCK、MISO、MOSI（AF6），PD0、PD3、PD4 为低有效片选、中断、复位。CN18.1 为 P，2 为 N，不承载电源 |
| [12 按键与灯](12_Controls.kicad_sch) | USER 默认经 R50 接 PB8，按下为高。备选 PC13 的 R57 默认不装。SW2 复位，SW5 接 PH2 / BOOT0。绿灯 PA5 高有效，红灯 PE0、蓝灯 PE1 低有效。LD5 指示 USB 支路，LD7 指示 5 V |

端口复用参见 [DS15137 Rev 3](../Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf)。VBUS 检测用 J14.A45 的 PA15。目前已用 [V4](../../Firmware/Expansion/README.md) 验证 J3、三灯以及 ESP32-S3 串口收发。

## 以太网时钟

**本版 X4 是 3.3 V、50 MHz 有源振荡器。** 旧 25 MHz 晶体 C337197 已停用，不能按旧图装配。X5 仍为 LAN8651 的 25 MHz 无源晶体。两者均为 3225，分开备料。

[第 4 页](04_Ethernet.kicad_sch)用 U31 分别驱动 Core 的 PA1 和 U4 的 CLKIN。U4.4 悬空，U4.14 经 R77 上拉，不再向 PA1 输出时钟。U30 通过开漏输出控制共用 NRST。复位时须让 ESP32 的 IO1 保持高阻或开漏释放。电阻、电容改值、装配方向和时序判据见[双网口备料与测试](docs/ethernet-50mhz.md)。

## CN4 调试口

CN4 的 1 脚经 J14.A47、B47 读取 Core 的 `VDD_MCU`。

[第 9 页](09_USB_Debug.kicad_sch)采用 J-Link 转接板白色 4P 口的线序。[主板座](DevBoard.pretty/Connector_JST__JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical.kicad_mod)为 JST B4B-XH-A，立式，间距 2.50 mm。**元件面朝上、USB-C 在上时，左端圆角方焊盘为 1 脚，从左到右为 1～4 脚。** 双槽侧朝上板边，见[元件面示意](../../outputs/Expansion-DC-20261226/diode-bands.png)。

| CN4 | 信号 | 板上连接 |
| --- | --- | --- |
| 1 | VREF | Core 的 VDD_MCU，仅供调试器检测电平 |
| 2 | SWDIO | PA13，J14.B43 |
| 3 | SWCLK | PA14，J14.A46 |
| 4 | GND | 主板与调试器共地 |

主板独立供电，使用 SWD 模式。**首次接线先断电，按转接板背面的方焊盘和信号名逐芯测通断**，避免线束两端顺序相反。

CN4 不引出 NRST、JTAG 或 SWO。手动复位按 SW2，NRST 可从 CN7.9 接入。

## 无线模组

[第 5 页](05_WiFi_BLE.kicad_sch)只设一个 U5，BOM 选用 N16R8，标称 16 MB Flash 和 8 MB 八线 PSRAM。ROM 芯片 ID 只能确认芯片系列，配置存储容量前还需检查模组完整料号。

| U5 二选一 | 天线与装配 | 项目资源 |
| --- | --- | --- |
| ESP32-S3-WROOM-1-N16R8，默认 | 板载天线，模组长 25.5 mm。天线向左伸出板边，保留禁布区 | [封装](ModuleInput.pretty/ESP32-S3-WROOM-1_Edge.kicad_mod) · [STEP](Models/ESP32-S3-WROOM-1.STEP) |
| ESP32-S3-WROOM-1U-N16R8，备选 | 模组长 19.2 mm，外接 2.4 GHz 天线，预留插头及线缆空间 | [封装](DevBoard.pretty/ESP32-S3-WROOM-1U.kicad_mod) · [STEP](Models/ESP32-S3-WROOM-1U.STEP) |

两种模组的 40 个外围焊盘和 41 号接地焊盘位置一致。以较长的 1 版及其天线净空作为共用安装位的约束。选用 1U 时，在 [DevBoard 符号库](DevBoard.kicad_sym)中选择对应型号，核对封装和模型。U5 的 `Alternate`、`AlternateFootprint` 字段记录备选料号和封装。不要同时装两块。

| 功能 | 连接及使用条件 |
| --- | --- |
| 主控通信 | USART3 的 PB3 经 R35 接 IO18 / U1RXD，PB4 经 R36 接 IO17 / U1TXD。两路各串 1 kΩ。已通过 115200 8N1 收发测试，测试时在 ESP ROM 中临时将 UART0 映射到这两个引脚 |
| 复位 | PB5 经 R30 接 EN。R29 为 10 kΩ 上拉，C32 为 1 µF，标称 RC 时间常数 10 ms。SW3 拉低 EN |
| 下载 | PD7 经 R34 接 IO0。R31 为 10 kΩ 上拉，SW4 拉低 IO0。R32、R33 分别将 IO45、IO46 下拉。IO35～37 留给 PSRAM |
| JTAG 选择 | IO3 没有内部上下拉。按模组手册第 4.4 节和表 4-5，R46 用 10 kΩ 上拉，避免悬空。实际调试源取决于 eFuse。本板未引出模组 USB 差分对 |
| J4 下载口 | 1～6 依次为 +3V3_EXP、GND、模组 TXD0、模组 RXD0、EN、IO0。IO43 经 499 Ω 的 R45 发出，IO44 接收。仅接 3.3 V 逻辑，与串口适配器交叉收发、共地。板上供电时不要并接适配器电源 |
| J5 通用口 | 1～6 依次为 IO4、IO5、IO6、IO7、IO8、IO9 |
| J6 串口引出 | 1～6 依次为 IO15、IO16、PB3、PB4、+3V3_EXP、GND。前两脚可由固件映射为 RTS、CTS，默认不使用流控。3、4 脚在主控侧，避免外部推挽输出与板上发送端争用 |

主控控制线默认高阻，需要时用开漏拉低。手动进入串口下载模式时，保持主控释放两条控制线，按住 SW4，按下并释放 SW3，再松开 SW4。按[乐鑫模组手册 v1.8](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf)表 4-2、4-3，EN 拉高后绑带电平至少保持 3 ms。正常启动时释放 SW4 后复位。

模组从 +3V3_EXP 取电，C31 与 C30 分别为 22 µF、100 nF，另保留 C29 的 10 µF。按[乐鑫设计指南](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html)，3.3 V 电源需能为 ESP 提供至少 500 mA。网口和存储卡同时工作时的余量、压降与复位时序尚未实测。

ESP32 端需要配置 UART1 的收发引脚，不能假定出厂 AT 固件使用这组引脚。除数据口和复位、下载控制外，还有以下 14 根互连。

| ESP32 | Core | 用途 |
| --- | --- | --- |
| IO21 / IO47 | PA2 / PA3 | STM32 的 ROM 下载口 USART2，IO21 收、IO47 发，各串 1 kΩ（R140、R141）。与 CN7.2、CN10.2 共线 |
| IO48 / IO1 | PH2 / NRST | R142 为 1 kΩ 串阻，IO48 仅在请求下载时置高。R143 为 330 Ω，IO1 仅开漏拉低或释放。保留 BOOT0 下拉和板上按键 |
| IO42、41、40、39、38 | PE2、3、4、5、6 | 五根直连 GPIO。使用前核对 ESP32 外部 JTAG 与 STM32 Trace 复用 |
| IO14、13、12、11、10 | PE7、8、9、10、11 | 五根直连 GPIO。可由固件分配为握手、状态或数据线 |

**两种烧录方向需区分。** STM32 给 ESP32 写应用可走 [J4 / J6 的 ROM 串口](../../Firmware/Expansion/README.md#复测-esp32-s3)，本次只验证了收发。反向由 ESP32 给 STM32 无线更新程序的电路预留了 USART2 和启动控制线。按 [ST AN2606 第 12 节](https://www.st.com/resource/en/application_note/an2606-stm32microcontroller-system-memory-boot-mode-stmicroelectronics.pdf#page=92)核对启动选项和 USART2 引脚。正常运行时释放 NRST、PH2 和 PA3 的外部驱动。使用下载接口前断开排针上的冲突设备。固件尚未实现无线接收、校验和烧录流程。

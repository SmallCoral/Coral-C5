# CoralC5-Expansion B3-M

**独立主板，J2 接稳压 12 V，CN13 支持 USB 轻载供电。** STM32C5A3VGT6 直接焊在板上，无 Core 插槽、板载调试器或 M.2。用 KiCad 10 打开[工程](CoralC5-Expansion.kicad_pro)，从[总览](CoralC5-Expansion.kicad_sch)进入 11 张功能页。总览中间为主控端口，左右实线连接板载外设，同名网络也引至扩展口。

**[PCB](CoralC5-Expansion.kicad_pcb) 已同步 [CN4 四针 SWD 座](#cn4-调试口)、两档电源选择和分区摆位。已开始电源布线，尚无板框，不能据此下单。旧 B1 实物仅用 5 V，禁止接 12 V。** 参考[官方板差异](../../docs/mb2310b.md)、[元件依据](../Shared/sources/README.md#expansion-b3)和[检查结果](../../docs/validation.md#expansion)。

## PCB 布局进度

主板与[副本](../CoralC5-Expansion-Modules/)各有 211 个封装。主板保留后续手动调整和电源区的 72 段走线、2 处铜区。U1 位于 (169.700, 83.500) mm，旋转 45°。模块图使用副本坐标，查找主板器件请按位号定位。

**CN7、CN10 采用 Coral 自定义针序。** 2026-12-14 已按 [MB2310B](../Source/MB2310B/kicad/MB2310.kicad_pcb) 校正两组 2×19 排针的孔位。1 脚中心距 60.960 mm，两侧内列与相邻 UNO 母座各隔 5.080 mm。接线请查[当前 108 针表](docs/header_pinout.csv)及[第 7 页](07_Headers_Debug.kicad_sch)，不要照搬 ST Morpho 的 GPIO 线序。

CN5、CN6、CN8、CN9 沿用 [UNO R3 机械位置](https://docs.arduino.cc/hardware/uno-rev3/)。两列中心距 48.260 mm，VIN 到 A0 为 5.080 mm，D8 到 D7 为 4.064 mm，A5 与 D0 齐平。49 个双排 GPIO 都保留，22 个 UNO GPIO 各自与同侧双排的对应脚同网。CN7.6 已改为 NC，所有坐标均以本版主板为准。

**选择扩展板时注意 3.3 V 逻辑。** D0、D1 用 USART2，D10 用 GPIO 片选，D11～D13 用 SPI1。D13 与绿灯共用 PA5。I²C1 走 CN5 上独立的 SDA、SCL，A4、A5 仅作独立模拟口，不与 SDA、SCL 短接。六路 ADC 和六个 PWM 脚的复用选项见针表，PWM 与同脚 SPI 功能按需切换。A0、D3、D9 已分别避开卡检测、调试输出和 LIN 发送。上述分配尚未做固件或实物验证。

[打开 12 张模块参考图](docs/layout-msk/README.md) · [电源区放大图](docs/layout-msk/05-power.png) · [静态验证](../../docs/validation.md)

![各模块顶视布线参考](../CoralC5-Expansion-Modules/routing.png)

上一版 [B3 排布示意](docs/layout-b3/01-modules.png)仅作历史对照，位置及电源入口已变更。

## 两档电源选择

[电源页](03_Power.kicad_sch)用 SW6 **MSK-1132-2H** 在 USB 和 DC005 之间切换，无中间关机档。移除 J1、D1、JP1、JP3 和 CN2，原外部 5 V 支路取消。不要从扩展排针反向供电。切换前断开电源，USB 接口保护、VBUS 检测与 LD5 可能在 DC 档仍然带电。

| 设计档位 | SW6 闭合触点 | 设计电源路径 |
| --- | --- | --- |
| USB | 1–2、4–5 | CN13 经 U20、Q5、D2 接系统 5 V，Q2 关闭。4 脚悬空。供轻载调试，压降可能使 CAN 供电低于 4.5 V |
| DC | 2–3、5–6 | J2 经 D4、Q2 送至 VIN_12V 和 U2，降压后经共源背靠背 Q3、Q4 接系统 5 V。U6 再降至 3.3 V |

- [SW6 封装](ModuleInput.pretty/MSK-1132-2H_2x03_P2.50mm_Horizontal.kicad_mod)依据用户图纸下半部。外壳 9.1 × 3.5 mm，侧柄伸出 2 mm，六个 1.20 × 1.85 mm 焊盘，同排节距 2.50 mm，排距 (7.8 + 4.1) / 2 = 5.95 mm。没有定位孔。以本板顶视滑柄向左为准，靠滑柄一列从上至下为 1、2、3，另一列为 4、5、6。
- **触点定义为设计假设。** 截图只提供尺寸，未能从厂家核实额定电压、电流、拨向或内部接法。在焊接前用万用表确认两档分别闭合上表的两组触点，两排互相绝缘。若两档次序相反，按实测修订标识。若公共端不同，需调整引脚映射。SW6 只切换栅极控制，开路时 3 脚仍可能接近 12 V，须核实额定值。
- [AO3401A 原厂资料第 1–2 页](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf#page=1)对应 1 脚 G、2 脚 S、3 脚 D。[符号库](ModuleInput.kicad_sym)的 MOS 符号基于 KiCad 10 Transistor_FET 库的 TP0610T 图形和 GSD 顺序，使用 AO3401A 参数。Q2 由 R134、R135 各 10 kΩ 分压，选中后栅源电压约 −5.8 V。R136、R137 各 10 kΩ 提供栅源上拉。背靠背开关的用途参见 [TI TIDA-00514](https://www.ti.com/tool/TIDA-00514)。关断隔离、切换瞬态、反灌和温升均待验证。

## 供电预算

J2 为 [DC-005 插座](../CoralC5-Expansion-Modules/README.md#j2-接线)，稳压 12 V，内正外负。以下为 12 V / 2 A 适配器的单板估算，不含外接负载、马达、车载电源瞬态或未来 M.2。未做上电或满载实测。

| 支路 | 同时工作时的预留电流 | 取值说明 |
| --- | ---: | --- |
| 3.3 V 主控及参考支路 | 160 mA | 工程预留，含外设活动 |
| 3.3 V ESP32-S3 | 600 mA | 单个模组，高于乐鑫 500 mA 供电能力建议 |
| 3.3 V LAN8742A 和磁性器件 | 160 mA | 手册表 5-5 给出工作典型值，另留余量 |
| 3.3 V LAN8651 | 100 mA | 手册表 9-4 连续发送最大功耗 200 mW |
| 3.3 V microSD | 250 mA | 暂估写入负载，需用目标卡验证 |
| 3.3 V 其余电路 | 80 mA | 指示灯、上拉和接口等 |
| 5 V 直接负载 | 150 mA | CAN FD 预留 100 mA，另留 50 mA。收发器在手册指定条件下显性电流最大 70 mA |
| Q2 后的 LIN 及偏置 | 50 mA | 只含本节点，不向其他节点供电 |

两级效率各暂取 85%，D4 暂取 0.45 V 压降。以下逐级折算，避免重复计算。

- U6 输出合计 **1.35 A**，即 4.46 W。
- U2 以 5 V 计算。暂按 Q3、Q4 各 60 mΩ，串联损耗约 0.18 W，系统电压约 4.85 V。估算 U2 电流为 `4.46 ÷ (4.85 × 0.85) + 0.15 ≈ 1.23 A`。
- 暂按 Q2 压降 0.04 V、D4 压降 0.45 V，J2 输入约 `5 × 1.23 ÷ (11.51 × 0.85) + 0.05 ≈ 0.68 A`，约 8.2 W。按此预算 12 V / 2 A 有余量，不能据此认定 USB 可带全负载。两级降压输出额定值均为 2 A，不能相加。


## 跳帽与电流测量

建议 JP4 短接 1–2，JP5 短接，JP6 短接 2–3，JP2、JP7 断开。断电切换，三针座一次只装一个跳帽。

| 位号 | 用法 |
| --- | --- |
| SW6 | 见[两档电源选择](#两档电源选择)，按实物先核对公共端和拨向 |
| JP2 | 短接后在 CANH、CANL 之间接入 R110 的 120 Ω，仅在总线两端使用 |
| JP4、JP6 | JP4 选 1–2 使用 Q2 后的 12 V 支路，2–3 改用 CN22.1 提供的外部 LIN 电源，CN22.2 接地。JP6 的 1–2 选主节点，2–3 选从节点。CN21.2 与所选电源相通，禁止并接另一路电源 |
| JP5 | 常态短接。串表前断电，确认 R115 未装，拔下跳帽，电流表正端接 1 脚、负端接 2 脚再上电。测完断电恢复跳帽。另可用已知阻值的 R115 做压降测量，此时也须拔下跳帽 |
| JP7 | 短接后接入两只 49.9 Ω 串联终端。仅在 10BASE-T1S 总线两端使用 |

[第 8 页](08_MCU_System.kicad_sch)的 JP5.2 为 VDD_MCU，连接 U1 的 11、28、50、75、100 脚，另经 R5 给 21 脚 VREF+ 供电。TP6 可观察测量后的电压。主控复位、按键及外接参考脚也在这条支路上。ESP、存储卡、两个网口和总线收发器的主电源在测量点外。测低功耗前断开外设驱动和调试器，关闭指示灯，检查电流表压降及 I/O 反灌，避免在 JP5 开路且外设仍驱动时上电。

## 板载接口

[第 2 页](02_Interface.kicad_sch)按 LQFP100 分配端口。[第 8 页](08_MCU_System.kicad_sch)用 PH0、PH1 接 48 MHz 的 X3，PC14、PC15 接 32.768 kHz 的 X2。C7 为 VCAP 专用 2.2 µF / 16 V，采购前核实直流偏压下有效容量及 3 MHz 时 ESR 小于 20 mΩ。

**X3 选用 [ECS-480-6-33B2-CTN-TR3](https://ecsxtal.com/products/crystals/surface-mount-crystals/ecs-480-6-33b2-ctn-tr3/)**，四脚无源晶体，3.2 × 2.5 mm，负载电容 6 pF。1、3 脚接 PH0、PH1，2、4 脚接地。C8、C9 各 1.8 pF 为调试初值，需在布线后按[负载与起振核算](../Shared/sources/README.md#expansion-b3)复核。原 1.6 × 1.2 mm 晶体与新焊盘不兼容。

| 图页 | 功能与主控端口 |
| --- | --- |
| [04 百兆以太网](04_Ethernet.kicad_sch) | LAN8742A 由 X4 的 25 MHz 产生 50 MHz 送 PA1，PHY 地址 0。PC1、PE12 为 MDC、MDIO。PB12、PB15、PB13 为 TXD0、TXD1、TX_EN。PC4、PC5、PD1 为 RXD0、RXD1、CRS_DV。J3 集成网络变压器 |
| [06 microSD](06_microSD.kicad_sch) | SPI3 使用 PC10、PC11、PC12，片选使用 PD15，PA15 引至 CN10.18。PH4 低电平表示插卡，另引至 CN7.26 |
| [07 扩展](07_Headers_Debug.kicad_sch) | CN5、CN6、CN8、CN9 按 Uno V3 信号顺序，CN7、CN10 使用 Morpho 孔位及自定义 GPIO 顺序，已移除 CN11、CN12。3.3 V 逻辑，按图核对留空和共用脚。R130、R131 默认断开 USB 支线，R132 默认断开 AREF。外部参考接入前须先隔离 R5 |
| [09 USB 与外接调试](09_USB_Debug.kicad_sch) | CN13 为 USB-C 全速设备，PA11 为 D−，PA12 为 D+，PE15 检测 U20 后电压。主控仅设一个 [CN4 调试口](#cn4-调试口)，按转接板白色四针口接线 |
| [10 CAN FD 与 LIN](10_CAN_LIN.kicad_sch) | MCP2562FD 使用 FDCAN1，PB9 发送、PB8 接收、PD0 控制待机。CN20 从 1 脚起为 CANH、CANL、GND。TJA1027T 使用 USART6，PC6 发送、PC7 接收、PD7 控制 SLP_N。CN21 依次为 LIN、VBAT_LIN、GND。两路均无电气隔离 |
| [11 单对以太网](11_10BASE_T1S.kicad_sch) | LAN8651 通过 SPI2 工作。PB2、PC2、PC3 为 SCK、MISO、MOSI，PD10、PD11、PD12 为低有效片选、中断、复位。CN18.1 为 P，2 为 N，不承载电源 |
| [12 按键与灯](12_Controls.kicad_sch) | USER 默认经 R50 接 PC8，按下为高。SW2 复位，SW5 接 PH2 / BOOT0。绿灯 PA5 高有效，红灯 PE0、蓝灯 PE1 低有效。LD5 指示 USB 支路，LD7 指示 5 V |

**使用 LSE 时保持 PC13 稳定。** [ES0677 Rev 1 第 4～5 页](../Shared/sources/ES0677_C5A3_C593_C591_Errata.pdf)指出 PC13 跳变可能扰动 LQFP 器件的 LSE，且禁止使用 LSEDRV = 00。只有在停用晶体 LSE 后才考虑移除 R50、装 R57 切回官方 PC13。CN7.23 和 CN10.26 分别共用 PC13、PC8。

[现有固件](../../Firmware/README.md)针对 Core，不能直接沿用其按键、时钟和 LED 配置。B3 的无线、总线、以太网、USB 和存储功能均待固件适配与实测。

## CN4 调试口

[第 9 页](09_USB_Debug.kicad_sch)采用 J-Link 转接板白色 4P 口的线序。[主板座](DevBoard.pretty/Connector_JST__JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical.kicad_mod)为 JST B4B-XH-A，立式，间距 2.50 mm。**按当前 PCB 元件面俯视，右端圆角方焊盘为 1 脚，从右向左为 1～4 脚。** 见[局部图](docs/layout-msk/04b-jlink.png)。

| CN4 | 信号 | 板上连接 |
| --- | --- | --- |
| 1 | VREF | JP5.2 后的 VDD_MCU，仅供调试器检测电平 |
| 2 | SWDIO | PA13，U1.72，与 CN10.16 共用 |
| 3 | SWCLK | PA14，U1.76，与 CN10.1 共用 |
| 4 | GND | 主板与调试器共地 |

主板独立供电，使用 SWD 模式。**首次接线先断电，按转接板背面的方焊盘和信号名逐芯测通断**，避免线束两端顺序相反。测量主控电流前拔下调试线。

CN4 不引出 NRST、JTAG 或 SWO。手动复位按 SW2，需要外接复位时可从 CN6.3 或 CN7.14 取 NRST。PA15 和 PB3 分别保留在 CN10.18 和 CN7.9，原调试供电支路 R133 已取消。

已取消独立的 J12 四针 SWD、CN17 串口和 CN4 并行跟踪。PA2、PA3 分别引至 CN9 的 D1、D0，并与 CN10.35、CN10.37 同网。移除两组 2×16 排针后，PD13、PD14、PE2～PE11、PH3 和 PH15 留空。调试期间不要从扩展排针驱动复用脚。

## 无线模组

[第 5 页](05_WiFi_BLE.kicad_sch)只设一个 U5，按照片暂选 N16R8。该后缀对应 16 MB Flash 与 8 MB 八线 PSRAM。右侧模组的小字较模糊，装配和设置固件容量前需核对包装料号。

| U5 二选一 | 天线与装配 | 项目资源 |
| --- | --- | --- |
| ESP32-S3-WROOM-1-N16R8，默认 | 板载天线，模组长 25.5 mm。后续布局须保留天线净空 | [封装](DevBoard.pretty/ESP32-S3-WROOM-1.kicad_mod) · [STEP](Models/ESP32-S3-WROOM-1.STEP) |
| ESP32-S3-WROOM-1U-N16R8，备选 | 模组长 19.2 mm，外接 2.4 GHz 天线，预留插头及线缆空间 | [封装](DevBoard.pretty/ESP32-S3-WROOM-1U.kicad_mod) · [STEP](Models/ESP32-S3-WROOM-1U.STEP) |

两种模组的 40 个外围焊盘和 41 号接地焊盘位置一致。以较长的 1 版及其天线净空作为共用安装位的约束。选用 1U 时，在 [DevBoard 符号库](DevBoard.kicad_sym)中选择对应型号，核对封装和模型。U5 的 `Alternate`、`AlternateFootprint` 字段记录备选料号和封装。不要同时装两块。

| 功能 | 连接及使用条件 |
| --- | --- |
| 主控通信 | USART3 的 PD8 经 R35 接 IO18 / U1RXD，PD9 经 R36 接 IO17 / U1TXD。沿用 1 kΩ 串阻，速率和波形待测 |
| 复位 | PD3 经 R30 接 EN。R29 为 10 kΩ 上拉，C32 为 1 µF，标称 RC 时间常数 10 ms。SW3 拉低 EN |
| 下载 | PD4 经 R34 接 IO0。R31 为 10 kΩ 上拉，SW4 拉低 IO0。R32、R33 分别将 IO45、IO46 下拉。IO35～37 留给 PSRAM |
| JTAG 选择 | IO3 没有内部上下拉。按模组手册第 4.4 节和表 4-5，R46 用 10 kΩ 上拉，避免悬空。实际调试源取决于 eFuse。本板未引出模组 USB 差分对 |
| J4 下载口 | 1～6 依次为 +3V3_EXP、GND、模组 TXD0、模组 RXD0、EN、IO0。IO43 经 499 Ω 的 R45 发出，IO44 接收。仅接 3.3 V 逻辑，与串口适配器交叉收发、共地。板上供电时不要并接适配器电源 |
| J5 通用口 | 1～6 依次为 IO4、IO5、IO6、IO7、IO8、IO9 |
| J6 串口引出 | 1～6 依次为 IO15、IO16、PD8、PD9、+3V3_EXP、GND。前两脚可由固件映射为 RTS、CTS，默认不使用流控。3、4 脚在主控侧，避免外部推挽输出与板上发送端争用 |

主控控制线默认高阻，需要时用开漏拉低。手动进入串口下载模式时，保持主控释放两条控制线，按住 SW4，按下并释放 SW3，再松开 SW4。按[乐鑫模组手册 v1.8](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf)表 4-2、4-3，EN 拉高后绑带电平至少保持 3 ms。正常启动时释放 SW4 后复位。

模组从 +3V3_EXP 取电，C31 与 C30 分别为 22 µF、100 nF，另保留 C29 的 10 µF。按[乐鑫设计指南](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html)，3.3 V 电源需能为 ESP 提供至少 500 mA。网口和存储卡同时工作时的余量、压降与复位时序尚未实测。

主控侧须配置 S3 的 UART1，不能假定出厂 AT 固件已使用这组引脚。

## 历史文件

旧 [排针 CSV](docs/header_pinout_b1_b2.csv) 仅用于 B1/B2 的 J8、J9。[历史 PDF](docs/CoralC5-Expansion_Schematic.pdf)、[BOM](docs/BOM.csv)、[渲染图](docs/placement_top.png)、网表、JSON 和[布局分析](../Shared/full_review_2026-10-23.md)均不适用于 B3。B3 针表的 paired_header 列指同网接口，onboard 标注共用板载功能或装配条件，坐标单位为 mm。器件模型来源和通用外形例外见[第三方来源](../../THIRD_PARTY.md)。

# CoralC5-Expansion B3

**独立主板，J1 设计输入为稳压 12 V。** STM32C5A3VGT6 直接焊在板上，无 Core 插槽、板载调试器或 M.2。用 KiCad 10 打开[工程](CoralC5-Expansion.kicad_pro)，从[总览](CoralC5-Expansion.kicad_sch)进入 11 张功能页。总览中间为主控端口，左右实线连接板载外设，同名网络也引至扩展口。

**[PCB](CoralC5-Expansion.kicad_pcb) 已同步 [CN4 十针调试座](#cn4-调试口)和扩展排针变更。尚无板框和走线，不能据此下单。旧 B1 实物仅用 5 V，禁止接 12 V。** 参考[官方板差异](../../docs/mb2310b.md)、[元件依据](../Shared/sources/README.md#expansion-b3)和[检查结果](../../docs/validation.md#expansion)。

## PCB 布局进度

U1 保留在 (209.5, 120.25) mm，旋转 45°。以它为中心，参照 [Core PCB](../CoralC5-Core/CoralC5-Core.kicad_pcb) 排布供电去耦、VCAP、参考电压、48 MHz 晶体、复位与 BOOT0 电路。X3 仍用 ECS 3225 封装，C8、C9 各 1.8 pF。低速晶体 X2 和测流跳帽 JP5 等独有器件留待后续布局。

当前文件保留了迁移后手动调整的排针和 BOOT0 区域。布线前先复核排针机械位置、CN13 和 U20 的间距，详见[最新检查](../../docs/validation.md#expansion)。

## 供电预算

[J1、JP1 和两级降压](03_Power.kicad_sch)按 12 V / 2 A 适配器设计。J1.1 为正，J1.2 为地。D1 串联防反接，U2 AP63205WU-7 产生 5 V，U6 AP63203WU-7 产生 3.3 V。LIN 从 D1 后取电。**单板按下表估算约需 7.9 W，12 V / 2 A 足够。** 不含外部负载、马达、车载电源瞬态或未来 M.2。未做上电、浪涌、温升或满载实测。

| 支路 | 同时工作时的预留电流 | 取值说明 |
| --- | ---: | --- |
| 3.3 V 主控及参考支路 | 160 mA | 工程预留，含外设活动 |
| 3.3 V ESP32-S3 | 600 mA | 单个模组，高于乐鑫 500 mA 供电能力建议 |
| 3.3 V LAN8742A 和磁性器件 | 160 mA | 手册表 5-5 给出工作典型值，另留余量 |
| 3.3 V LAN8651 | 100 mA | 手册表 9-4 连续发送最大功耗 200 mW |
| 3.3 V microSD | 250 mA | 暂估写入负载，需用目标卡验证 |
| 3.3 V 其余电路 | 80 mA | 指示灯、上拉和接口等 |
| 5 V 直接负载 | 150 mA | CAN FD 预留 100 mA，另留 50 mA。收发器在手册指定条件下显性电流最大 70 mA |
| D1 后的 LIN 及偏置 | 50 mA | 只含本节点，不向其他节点供电 |

两级效率各暂取 85%，D1 暂取 0.45 V 压降。以下逐级折算，避免重复计算。

- U6 输出合计 **1.35 A**，即 4.46 W。
- U2 输出包含 U6 输入，`3.3 × 1.35 ÷ (5 × 0.85) + 0.15 ≈ 1.20 A`，即约 6 W。
- J1 输入约 `5 × 1.198 ÷ (11.55 × 0.85) + 0.05 ≈ 0.66 A`。两级各按 80% 时约 0.73 A。
- 两颗降压芯片的额定输出均为 2 A。5 V 级总上限按 10 W、3.3 V 级按 6.6 W 核算，**两者不能相加**。扩展负载须同时满足 `1.35 + ΔI₃.₃ ≤ 2` 与 `1.20 + 0.776 × ΔI₃.₃ + ΔI₅ ≤ 2`，单位 A，仅为额定边界。实际还需留出电感、接插件、压降、温升和瞬态余量。

## 跳帽与电流测量

出厂建议为 JP1、JP4 短接 1–2，JP5 短接，JP6 短接 2–3，JP2、JP3、JP7 断开。断电切换，三针座一次只装一个跳帽。

| 位号 | 用法 |
| --- | --- |
| JP1、JP3 | JP1 选 1–2 使用 J1。选 2–3 时，可从 CN2.1 输入稳压 5 V、CN2.2 接地，JP3 断开。仅在轻载 USB 调试时，断开 CN2 和其他外部 5 V 源，选 2–3 并短接 JP3。CN7.6 也接 EXT_5V。USB 经 U20 和 D2，压降后可能无法满足 CAN 的 4.5 V 下限 |
| JP2 | 短接后在 CANH、CANL 之间接入 R110 的 120 Ω，仅在总线两端使用 |
| JP4、JP6 | JP4 选 1–2 使用 D1 后的 12 V 支路，2–3 改用 CN22.1 提供的外部 LIN 电源，CN22.2 接地。JP6 的 1–2 选主节点，2–3 选从节点。CN21.2 与所选电源相通，禁止并接另一路电源 |
| JP5 | 常态短接。串表前断电，确认 R115 未装，拔下跳帽，电流表正端接 1 脚、负端接 2 脚再上电。测完断电恢复跳帽。另可用已知阻值的 R115 做压降测量，此时也须拔下跳帽 |
| JP7 | 短接后接入两只 49.9 Ω 串联终端。仅在 10BASE-T1S 总线两端使用 |

[第 8 页](08_MCU_System.kicad_sch)的 JP5.2 为 VDD_MCU，连接 U1 的 11、28、50、75、100 脚，另经 R5 给 21 脚 VREF+ 供电。TP6 可观察测量后的电压。主控复位、按键及外接参考脚也在这条支路上。ESP、存储卡、两个网口和总线收发器的主电源在测量点外。测低功耗前断开外设驱动和调试器，关闭指示灯，检查电流表压降及 I/O 反灌，避免在 JP5 开路且外设仍驱动时上电。

## 板载接口

[第 2 页](02_Interface.kicad_sch)按 LQFP100 分配端口。[第 8 页](08_MCU_System.kicad_sch)用 PH0、PH1 接 48 MHz 的 X3，PC14、PC15 接 32.768 kHz 的 X2。C7 为 VCAP 专用 2.2 µF / 16 V，采购前核实直流偏压下有效容量及 3 MHz 时 ESR 小于 20 mΩ。

**X3 选用 [ECS-480-6-33B2-CTN-TR3](https://ecsxtal.com/products/crystals/surface-mount-crystals/ecs-480-6-33b2-ctn-tr3/)**，四脚无源晶体，3.2 × 2.5 mm，负载电容 6 pF。1、3 脚接 PH0、PH1，2、4 脚接地。C8、C9 各 1.8 pF 为调试初值，需在布线后按[负载与起振核算](../Shared/sources/README.md#expansion-b3)复核。原 1.6 × 1.2 mm 晶体与新焊盘不兼容。

| 图页 | 功能与主控端口 |
| --- | --- |
| [04 百兆以太网](04_Ethernet.kicad_sch) | LAN8742A 由 X4 的 25 MHz 产生 50 MHz 送 PA1，PHY 地址 0。PC1、PE12 为 MDC、MDIO。PB12、PB15、PB13 为 TXD0、TXD1、TX_EN。PC4、PC5、PD1 为 RXD0、RXD1、CRS_DV。J3 集成网络变压器 |
| [06 microSD](06_microSD.kicad_sch) | SPI3 使用 PC10、PC11、PC12，片选从 PA15 改至 PD15，以保留 JTDI。PH4 低电平表示插卡，与 CN8 的 A0 共用 |
| [07 扩展](07_Headers_Debug.kicad_sch) | CN5、CN6、CN8、CN9 按 Uno V3 信号顺序，CN7、CN10 为 Morpho 风格，已移除 CN11、CN12。3.3 V 逻辑，按图核对留空和共用脚。R130、R131 默认断开 USB 支线，R132 默认断开 AREF。外部参考接入前须先隔离 R5 |
| [09 USB 与外接调试](09_USB_Debug.kicad_sch) | CN13 为 USB-C 全速设备，PA11 为 D−，PA12 为 D+，PE15 检测 U20 后电压。主控仅设一个 [CN4 调试口](#cn4-调试口)，使用照片中最左侧的十针线序 |
| [10 CAN FD 与 LIN](10_CAN_LIN.kicad_sch) | MCP2562FD 使用 FDCAN1，PB9 发送、PB8 接收、PD0 控制待机。CN20 从 1 脚起为 CANH、CANL、GND。TJA1027T 使用 USART6，PC6 发送、PC7 接收、PD7 控制 SLP_N。CN21 依次为 LIN、VBAT_LIN、GND。两路均无电气隔离 |
| [11 单对以太网](11_10BASE_T1S.kicad_sch) | LAN8651 通过 SPI2 工作。PB2、PC2、PC3 为 SCK、MISO、MOSI，PD10、PD11、PD12 为低有效片选、中断、复位。CN18.1 为 P，2 为 N，不承载电源 |
| [12 按键与灯](12_Controls.kicad_sch) | USER 默认经 R50 接 PC8，按下为高。SW2 复位，SW5 接 PH2 / BOOT0。绿灯 PA5 高有效，红灯 PE0、蓝灯 PE1 低有效。LD5 指示 USB 支路，LD7 指示 5 V |

**使用 LSE 时保持 PC13 稳定。** [ES0677 Rev 1 第 4～5 页](../Shared/sources/ES0677_C5A3_C593_C591_Errata.pdf)指出 PC13 跳变可能扰动 LQFP 器件的 LSE，且禁止使用 LSEDRV = 00。只有在停用晶体 LSE 后才考虑移除 R50、装 R57 切回官方 PC13。CN7.23 和 CN10.2 分别共用 PC13、PC8。

[现有固件](../../Firmware/README.md)针对 Core，不能直接沿用其按键、时钟和 LED 配置。B3 的无线、总线、以太网、USB 和存储功能均待固件适配与实测。

## CN4 调试口

[第 9 页](09_USB_Debug.kicad_sch)按 J-Link 转接板最左侧的带缺口 2×5 座设计。**正看插接面，缺口朝左，1 脚在左上，左列为奇数。** 照片中的背面方焊盘为 1 脚。使用直通排线，核对两端 1 脚，不套用标准 Cortex 10 针或原 MIPI-20 线序。

| 左列 | 板端连接 | 右列 | 板端连接 |
| --- | --- | --- | --- |
| 1 · VREF | JP5.2 后的 VDD_MCU，电平参考 | 2 · 3.3 V | JL_3V3，R133 默认不装 |
| 3 · NRST | U1.14，系统复位 | 4 · NRST | 同接 U1.14 |
| 5 · TDI | PA15，U1.77 | 6 · TDO / SWO | PB3，U1.89 |
| 7 · TMS / SWDIO | PA13，U1.72 | 8 · GND | 地 |
| 9 · TCK / SWCLK | PA14，U1.76 | 10 · GND | 地 |

- **使用 SWD** 时主板自行供电，接参考、数据、时钟和地，可带 NRST。两根复位线按用户确认并接，均不接 PB4。**新 CN4.10 为地**。使用其他转接板前先断电确认线序，尤其要排除两路不同输出并接。
- **R133 保持不装。** 2 脚与板上 +3V3_EXP 默认隔离，避免电源反灌。1 脚单独取自测流跳帽的主控侧。用 JP5 测低功耗时拔下调试排线。
- **针距按照片暂估 2.00 mm。** [本地封装](DevBoard.pretty/IDC__WR-BHD_62501021621_2x05_P2.00mm_Vertical.kicad_mod)带防呆缺口。定板前核实同列 1 至 9 脚中心距为 8.00 mm、两列中心距为 2.00 mm，并用实际排线核对键位和方向。

已取消独立的 J12 四针 SWD、CN17 串口和 CN4 并行跟踪。PA2、PA3 仍接 CN7.9、CN7.11。移除两组 2×16 排针后，PD13、PD14、PE2～PE11、PH3 和 PH15 留空。调试期间不要从扩展排针驱动复用脚。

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

旧 [排针 CSV](docs/header_pinout.csv) 仅用于 B1/B2 的 J8、J9。[历史 PDF](docs/CoralC5-Expansion_Schematic.pdf)、[BOM](docs/BOM.csv)、[渲染图](docs/placement_top.png)、网表、JSON 和[布局分析](../Shared/full_review_2026-10-23.md)均不适用于 B3。B3 排针以第 7 页为准，未验证机械兼容性。器件模型来源和通用外形例外见[第三方来源](../../THIRD_PARTY.md)。

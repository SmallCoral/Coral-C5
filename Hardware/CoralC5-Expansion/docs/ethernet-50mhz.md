# Expansion B4-S 以太网装配与检查

[底板接口与供电](../README.md) · [百兆原理图](../04_Ethernet.kicad_sch) · [T1S 原理图](../11_10BASE_T1S.kicad_sch) · [主 PCB](../CoralC5-Expansion.kicad_pcb) · [检查结果](../../../docs/validation.md#三板复查)

J3 使用外部 50 MHz 时钟和 RMII，CN18 使用 25 MHz 晶体和 SPI3。[2026-12-26 样板测试](../../../outputs/Expansion-Bench-20261226/README.md#j3-链路与回显)读到 LAN8742A 的 ID，并协商至 100 Mbit/s 全双工。CN18 的 10BASE-T1S 未作实板测试。下文时序为设计预算。

## 关键器件

| 位号 | 选型与数量 | 装配要点 |
| --- | --- | --- |
| X4 | [同晶 XOS32050000LT00351005，C37634189](https://item.szlcsc.com/39361353.html) × 1 | 3.3 V CMOS，50 MHz，3225。1 脚使能接高，2 脚地，3 脚输出，4 脚供电。旧晶体 C337197 不适用 |
| U31 | [TI LMK1C1102PWR](https://www.ti.com/lit/ds/symlink/lmk1c1102.pdf)，C2859546 × 1 | [PW0008A，4.4 × 3 mm](#u31-装配核对)，2 脚 1G 置高，6 脚 VDD，5、7 脚不接。C66、C109、C110 分别给 X4、U31、U30 去耦，均为 100 nF |
| R76、R144、C68 | 33 Ω、56 Ω、15 pF C0G 各 1 | 分别为 MCU 路串阻、PHY 路串阻和 PHY 端对地电容。均按首装值备料，需用实测边沿与时序决定最终值 |
| U30 | [TI TLV803EA29DBZR](https://www.ti.com/lit/ds/symlink/tlv803e.pdf)，C1852114 × 1 | SOT-23-3，低有效开漏输出。核对后缀 A29，对应 2.93 V 门限、典型 200 ms 释放延时 |
| U18、U32 | [ST USBLC6-2SC6](https://www.st.com/resource/en/datasheet/usblc6-2.pdf#page=10)，C7519 × 2 | SOT-23-6L，每片保护一对信号。U3 另用 1 片，同料共 3 片。C24、C111 各 100 nF |
| C112 | 三星 CL10B223KB8NNNC，C21122 × 1 | 0603，22 nF / 50 V，X7R。J3 中心抽头旁路，与 C105、C106 同料 |
| C98 | [Rubycon 35MU475KC44532，C3778321](https://www.lcsc.com/product-detail/C3778321.html) × 1 | 最终采购表为 4.7 µF / 35 V，±10%，1812 金属化薄膜。早期候选为 16MU475MC14532。应按低 ESR 薄膜要求复核，不能用普通 0805 陶瓷电容替代 |
| D2、C108 | MDD SS34，C8678 × 1 和 4.7 µF / 16 V X7R，0805 × 1 | USB 档隔离与 U20 输出旁路。D1 仍用 SS14。细节见[电源说明](LMR14050.md) |

完整选料见[整板 BOM](../../../outputs/README.md#expansion-b4-s)。装配前核对 U4、U21 的 QFN 阻焊分窗、U31 引脚跨度与 J3 插合。

## U31 装配核对

选用 **LMK1C1102PWR，PW0008A**。不要用旧的 3 × 3 mm TSSOP-8 焊盘。封装同为 8 脚、0.65 mm 脚距，旧焊盘的两列只相距 4.30 mm，无法匹配本型号的引脚跨度。

- [TI 数据手册 SNAS791D 第 24～26 页](https://www.ti.com/lit/ds/symlink/lmk1c1102.pdf#page=24)给出 4.4 × 3 mm 标称本体和 6.2～6.6 mm 引脚外跨。[本地封装](../DevBoard.pretty/TI_PW0008A_TSSOP-8_4.4x3mm_P0.65mm.kicad_mod)按图 4221848/A 制作，两列焊盘中心相距 5.80 mm，外跨 7.30 mm。焊盘 1.50 × 0.45 mm，圆角半径 0.05 mm，同列相邻焊盘净距 0.20 mm。
- 元件面朝上，CN13 在上、J3 在下，U31 左上角三角标记指向 1 脚。按[表 6-1](https://www.ti.com/lit/ds/symlink/lmk1c1102.pdf#page=4)核对，1 脚接 X4 输出，2 脚使能，3 和 8 脚分别驱动 R76、R144，4 脚接地，6 脚接 3.3 V 并由 C109 就近去耦，5、7 脚悬空。
- [STEP](../Models/TSSOP-8_4.4x3mm_P0.65mm.step)采用 KiCad 的通用 4.4 × 3 mm TSSOP-8 模型，用于检查占位和引脚落点。实物公差、钢网和阻焊扩窗仍需按 TI 图纸与工厂工艺确认。

## 百兆口与复位

- X4.3 接 U31.1。U31 的 Y0 经 R76 到 J14.A3，再到 Core 的 PA1。Y1 经 R144 到 U4.5，C68 贴近该输入。U4.4 悬空。根据[同晶尺寸图](https://datasheet.lcsc.com/datasheet/pdf/01aae85db191a56e34c7ae9cf63abc26.pdf)，[X4 焊盘](../DevBoard.pretty/Oscillator__XOS_3225_50MHz.kicad_mod)为 1.40 × 1.20 mm，中心距 2.40 × 1.90 mm。X5 是无源晶体，不能与 X4 混装。
- U4 的 LED2/nINTSEL 经 R24 上拉至 `+3V3_ETH`，选择外部时钟输入。U4.14 只作 nINT，经 R77 上拉。REGOFF 下拉，内部稳压器启用，PHY 地址为 0。按 [HR911105A 图纸第 1 页](../../Shared/sources/HR911105A_Hanrun.pdf)，J3.9 为绿灯阳极，J3.10 经 R22 回到 U4.2，低电平点亮。黄灯 J3.12 为阳极、J3.11 接地。J3.4、J3.5 接 `+3V3_ETH`，C112 贴近抽头。参见 [Microchip 原理图检查表](https://ww1.microchip.com/downloads/en/DeviceDoc/LAN8742A%20QFN%20Rev%20A%20Schematic%20Checklist.pdf#page=4)。
- U30 监视 `+3V3_EXP`，2 脚与 U4.15、SW2、J14.A12、CN7.9 共用 NRST。释放延时规格为 130～270 ms，只监控底板 3.3 V。须另测 Core 电源和 PHY 模拟电源的建立时间。ESP32 的 IO1 通过 R143 接该线，平时高阻，复位时开漏拉低，禁止推挽置高。外部按键或 ESP32 复位会同时复位 PHY。

### 网线侧走线

U18、U32 的 2 脚接地、5 脚接 `+3V3_ETH`。按 [ST 的通道图与应用图](https://www.st.com/resource/en/datasheet/usblc6-2.pdf)核对 1 ↔ 6、4 ↔ 3。以下长度只累计顶层线段，排除封装内部和焊盘，四条路径均不换层。

| 信号 | LAN8742A | 保护器件 | J3 | 铜线合计 |
| --- | --- | --- | --- | ---: |
| TX+ | U4.21 | U18.1 → 6 | 1 | 15.753 mm |
| TX− | U4.20 | U18.4 → 3 | 2 | 15.713 mm |
| RX+ | U4.23 | U32.4 → 3 | 3 | 17.911 mm |
| RX− | U4.22 | U32.1 → 6 | 6 | 17.824 mm |

按未舍入值计算，TX、RX 对内长度差分别为 0.040 mm 和 0.088 mm。长度接近不能证明差分阻抗或回流合格。按 [Microchip 布线检查表](https://ww1.microchip.com/downloads/en/DeviceDoc/LAN8742_QFN_Rev_A_Routing_Checklist.pdf#page=2)，交板厂用实际双层叠构、成品铜厚、线宽、线距和邻近地铜复算 100 Ω 差分阻抗。换层处、排针支路和背面跨线仍须检查回流。

### RMII 时序预算

依据 [STM32C5A3 数据手册第 109 页表 73](../../Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf#page=109)和 [LAN8742A 表 5-13 与时钟规格](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/DS_LAN8742_00001989A.pdf#page=111)。ST 给出的是特性评估值，条件包括 `OSPEEDR = 0b10`、开启 I/O 补偿、负载 20 pF、在 0.5 VDD 处计时。实际插槽、支路和探头会改变负载。

50 MHz 的周期为 20 ns。定义 Δ 为同一上升沿到达 PHY 的时间减去到达 MCU 的时间，正值表示 PHY 更晚。tTX 和 tRX 为两片芯片引脚之间的数据路径延时，包含两块板和连接器。下表以 ns 为单位，结果还要扣除时钟抖动、器件差异和测量不确定度。

| 项目 | 仅按器件参数计算 | 加入板级延时后的余量 |
| --- | --- | --- |
| TXD 建立 | 20 − 15.5 − 4 = 0.5 | 0.5 + Δ − tTX最大 |
| TX_EN 建立 | 20 − 14 − 4 = 2 | 2 + Δ − tTX最大 |
| TXD、TX_EN 保持 | 7.5 − 1.5 = 6 | 6 − Δ + tTX最小 |
| RXD 建立 | 20 − 15 − 2 = 3 | 3 − Δ − tRX最大 |
| RXD、CRS_DV 保持 | 3 − 1 = 2 | 2 + Δ + tRX最小 |

原 REF_CLK OUT 模式按 7.5 ns 建立要求计算，TXD 的同相余量为 −3 ns。外部输入模式改善为 **+0.5 ns**，仍需测量。R144、C68 用于调整 PHY 侧时钟边沿，首板可先观察 Δ 是否在约 0.8～1.2 ns，最终以收发两向四类余量都为正、波形满足规格为准。延后 PHY 时钟会压缩接收建立时间，不能单看发送。

## 10BASE-T1S

- U21（LAN8651B1）采用无低功耗唤醒配置，32 脚 WAKE_IN 接地，21 脚 CCOMP 只接 C98 再到地。依据 [Microchip 硬件检查表](https://ww1.microchip.com/downloads/aemDocuments/documents/AIS/ProductDocuments/UserGuides/LAN8650-1-Hardware-Design-Checklist-UG-60001746.pdf#page=3)和 [LAN8650/1 数据手册](https://ww1.microchip.com/downloads/aemDocuments/documents/AIS/ProductDocuments/DataSheets/LAN8650-1-Data-Sheet-60001734.pdf#page=88)，CCOMP 需 4.7 µF 低 ESR 金属化薄膜电容。
- [C98 焊盘](../DevBoard.pretty/C_Rubycon_MU_1812_4532Metric.kicad_mod)按 [Rubycon MU 系列](https://www.rubycon.co.jp/wp-content/uploads/catalog-pmlcap/MU.pdf#page=2)及[推荐焊盘表](https://www.rubycon.co.jp/wp-content/uploads/catalog/film-and-pmlcap-catalog.pdf#page=43)制作。两块 1.50 × 3.00 mm 圆角矩形，内距 2.70 mm，外跨 5.70 mm。装配时按该薄膜电容的焊接温度和时间限制设置回流曲线。
- X5 仍用 25 MHz、CL 10 pF，C96、C97 各 15 pF。R126 为 12.4 kΩ / 1%。配套共模扼流圈 L3 沿用 MB2310，需用实际线束测试。CN18 接单对总线，JP7 只在物理总线两端闭合。不要接入普通百兆交换机。

## 首板检查

1. **下单前**　核对板厂能否按 Gerber 保留 U4、U21 的阻焊桥、独立锡膏窗及窗间过孔双面盖油。U4 中心 1 孔，U21 中心 4 孔，孔径均为 0.20 mm。禁止自动合窗。复核 CN13、U20 的局部开窗、J14 插合间隙，检查 ESP32 天线净空。若工艺不支持，先改图再下单。
2. **限流上电**　断电插拔。先不装 Core，SW6 选 DC，J2 输入稳压 12 V、中心正极。量 5 V、3.3 V、PHY 模拟电源，再断电装 Core 测 D1 后电压、纹波与温升。USB 档另测线损与两级二极管压降。CAN 收发器供电低于 4.5 V 时不要用 USB 档验证 CAN。复核 Core 上 C7 的实装耐压及 ESR，见[验证记录](../../../docs/validation.md#三板复查)。
3. **时钟与复位**　用低电容探头在接收端测量。确认上电时 PHY 各电源达到工作范围至少 25 ms 后才释放 NRST，复位低脉宽至少 100 µs，配置脚建立至少 200 ns、保持至少 1 ns。检查 50 MHz 时钟总偏差不超过 ±50 ppm，CLKIN 占空比 40%～60%，峰峰抖动不超过 150 ps。X4 系列手册未给出等效峰峰抖动保证，需向供应商确认或实测。对比 PA1、CLKIN 和收发信号，分别测冷启动、热复位和不同负载。
4. **两路分测**　先通过 MDIO 地址 0 读 PHY ID，再验证 10/100 Mbit/s 协商、双向收发和 CRC 错包计数。T1S 先测 X5、PD4 复位、SPI3 读 ID 和 PD3 中断，再接已知正常的另一节点，核对终端、PLCA 设置和收发。最后叠加 Wi-Fi 发射、SD 写入和两路网络负载，观察压降、丢包和复位。当前[固件](../../../Firmware/README.md)尚未实现上述双网口验证。

# 设计资料

## Expansion B4-S

- [Core 引脚依据](DS15137_STM32C5Axxx_Datasheet_Rev3.pdf)使用 DS15137 Rev 3 表 13 和表 14。底板复用请查[当前接口](../../CoralC5-Expansion/README.md#板载接口)。
- [U2、U6 与电感](../../CoralC5-Expansion/docs/LMR14050.md#资料与封装)记录 TI DDA0008B 和 Coilank NR1050 的推荐尺寸与模型限制。[双网口设计](../../CoralC5-Expansion/docs/ethernet-50mhz.md)记录 X4 的 50 MHz 有源时钟、nINTSEL 上拉、U30 复位、U18 和 U32 保护通道及 C98 的 1812 推荐焊盘。
- [CN13、U20、U4](../../../docs/validation.md#三处本地封装调整)列出本地调整、参考图纸与投板前待核项。旧版的独立主控和 JP5 不适用于当前底板。

## Expansion B3

2026-12-13 对照 [MB2310 B-02](https://www.st.com/resource/en/schematic_pack/mb2310-c5a3zg-b02-schematic.pdf) 的页码与[装配变体](../../../docs/mb2310b.md)。参考板主控为 ZG，B3 以 VG 器件手册为准。

| 电路 | 核对依据与设计选择 |
| --- | --- |
| U1、JP5 | [DS15137 Rev 3](DS15137_STM32C5Axxx_Datasheet_Rev3.pdf) 第 63 页与表 13、14，电源、VCAP、LQFP100 管脚与复用。[ES0677 Rev 1](ES0677_C5A3_C593_C591_Errata.pdf) `2.2.2、`2.2.3 限制 PC13 和 LSE 最低驱动档 |
| CN4 | [针序](../../CoralC5-Expansion/README.md#cn4-调试口)来自 J-Link 转接板白色四针座背面丝印。按用户选择采用 [JST XH 立式 B4B-XH-A](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf)，间距 2.50 mm，首末孔中心距 7.50 mm。按 [DS15137 表 13](https://www.st.com/resource/en/datasheet/stm32c5a3vg.pdf#page=54) 核对 LQFP100 的 PA13、PA14。转接板实物间距和线束方向仍须实测 |
| 参考晶体 | MB2310 第 3、10 页和 AD 器件属性。X2 参考 MU01499-32.768K，X4 参考 NX2016SA-25MHz-EXS00A-CS11321。负载电容分别从每侧 8.2、5.6 pF 起调。X5 为 25 MHz、CL 10 pF 的 3225 初选，每侧 15 pF，假设总寄生约 2.5 pF。须在确定晶体、寄生和驱动后验证起振裕量 |
| X3 主控高速晶体 | 原参考板为 NX1612SA-48MHz-EXS00A-CS13835。B3 改用 [ECS-480-6-33B2-CTN-TR3](https://ecsxtal.com/products/crystals/surface-mount-crystals/ecs-480-6-33b2-ctn-tr3/)，48 MHz 基频、CL 6 pF、ESR 最大 30 Ω。按 [ECS-33B2 图 1、2](https://www.ecsxtal.com/store/pdf/ECS-33B2.pdf)核对 1、3 脚为晶体端，2、4 脚接地。焊盘 1.30 × 1.10 mm，横纵中心距 2.30 × 1.90 mm |
| X3 负载与起振 | 按 [ST AN2867](https://www.st.com/resource/en/application_note/an2867-guidelines-for-oscillator-design-on-stm8afals-and-stm32-mcusmpus-stmicroelectronics.pdf)计算，C8、C9 各 1.8 pF 的串联等效为 0.9 pF。达到 CL 6 pF 需要约 5.1 pF 的等效寄生电容，实际值未知。取 C0 最大 2 pF、ESR 30 Ω，无外串电阻时，`4 × ESR × (2πf)² × (C0 + CL)²` 约为 0.699 mA/V，低于 [DS15137 表 35](DS15137_STM32C5Axxx_Datasheet_Rev3.pdf)的 1.5 mA/V 上限。仅为选型估算，定板后须确认频偏、起振裕量及驱动功率 |
| U2、U6 | [DS41326](AP63203_DS41326.pdf) 第 11、13 页、[AP63205 EVB](../../CoralC5-Motor/docs/sources/AP63205_EVB.pdf) 第 2、4 页及 [AP63203 EVM](AP63203_EVM.pdf) 第 5、6 页。固定输出，EN 接输入，FB 取电感后，100 nF 自举。两级各 6.8 µH、两颗 22 µF。[SRN6045TA-6R8M](SRN6045TA.pdf) 第 1 页列 3.6 A 温升电流和 5.7 A 饱和电流。输出电容暂选 10 V，低于评估板 25 V，用料前须核实直流偏压下的有效容量 |
| U4、J3 | [LAN8742A DS00001989A](https://ww1.microchip.com/downloads/en/DeviceDoc/DS_LAN8742_00001989A.pdf) 表 2-8、REF_CLK OUT、表 5-5、第 118 页。nINTSEL、REGOFF 下拉。含磁性器件的 100/10 Mbit/s 典型电流分别为 102/139 mA。HR911105A 按下表图纸复核 |
| U21、L3 | [LAN8651 DS60001734E](https://ww1.microchip.com/downloads/aemDocuments/documents/AIS/ProductDocuments/DataSheets/LAN8650-1-Data-Sheet-60001734.pdf) 表 3-2、图 8-8、表 9-4、第 106 页。无休眠连接，TEST 接 3.3 V，RBIAS 12.4 kΩ，CCOMP 4.7 µF。按 [AN1718](https://www.microchip.com/en-us/application-notes/an1718) 的总线接口网络采用 100 nF 串联耦合、10 kΩ 与 220 nF 共模支路、两只 49.9 Ω。共模扼流圈沿用 MB2310 第 11 页的 [744232222](https://www.we-online.com/components/products/datasheet/744232222.pdf)，相对应用笔记的器件差异须做链路和 EMC 验证 |
| U26、U27 | [MCP2562FD DS20005284A](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/20005284A.pdf) 第 3、9 页，VDD 4.5～5.5 V、VIO 1.8～5.5 V。SO8 选 E 温度级。按 [ESDCAN03-2BWY](https://www.st.com/resource/en/datasheet/esdcan03-2bwy.pdf) 第 1 页核对 1、2 脚信号与 3 脚地 |
| U28、U29 | [TJA1027T/20](https://www.nxp.com/docs/en/data-sheet/TJA1027.pdf) `6 图 2、表 3，RXD 为开漏。按 MB2310 第 14 页保留主从端接，按 [ESDLIN03-1BWY](https://www.st.com/resource/en/datasheet/esdlin03-1bwy.pdf) 图 1 核对 2 脚悬空 |
| U20、CN13 | [STEF05S DS13054 Rev 2](https://www.st.com/resource/en/datasheet/stef05s.pdf) 第 3 页、MB2310 第 12 页。ILIM 至输出 100 Ω，斜率电容 100 pF，TP9 为 EN/FAULT 观察点。R101/R102 改为 68 kΩ/100 kΩ，5 V 时 PE15 约 2.98 V，C81 为 10 pF。不将保护器动作门限当成 USB 允许取电电流 |
| 阻容封装 | 通常用英制 0603。电源储能、VCAP、补偿、总线耐压及端接功耗相关器件按需要选 0805 或 1206，R115 留 1206 分流位。选料时复核精度、降容、耐压和温升 |

## 通用与历史资料


优先采用用户资料包内的主控手册和勘误，参考模块只用于结构和器件选择。关键外围取值已按原厂手册修正。以下同时列出本地资料和在线原厂文档。DS15137 另保留文本提取结果，供引脚与复用检查脚本使用。

| 资料 | 版本、定位与用途 |
| --- | --- |
| ST DS15137 | 用户提供 Rev3，2026-08；Table13、Table14，电源章节及封装章节。完整 100 脚表独立解析比对；在线资料入口 [ST 文档页](https://www.st.com/content/st_com/en/technical-documents/stm32c5a3cg.html) |
| ST ES0677 | 用户提供 Rev1，2026-02；§2.2.2、§2.2.3，PC13/LSE 与最低驱动档限制 |
| [LAN8720A/AI · B1/B2](https://ww1.microchip.com/downloads/aemDocuments/documents/UNG/ProductDocuments/DataSheets/LAN8720A-LAN8720Ai-Data-Sheet-DS00002165.pdf) | DS00002165C，2024；引脚表、§3.7/§3.8，VDDCR、RBIAS、模式采样、LED 极性与外部时钟 |
| [ESP32-S3-WROOM-1 / 1U](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) | Expansion B2/B3，v1.8。第 3 页表 1-1、1-2 为选型，第 11～12 页表 3-1 为引脚及 PSRAM 限制，第 13～16 页为绑带与 JTAG 选择，第 41 页图 9-1 为供电与 EN，第 45～46 页图 11-1、11-2 为焊盘 |
| [ESP32-S3 硬件设计指南](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html) | 2026-12-13 查阅 Power Supply、Chip Power-up and Reset、UART、Strapping Pins，复核 3.3 V 供电能力、EN 延时、TXD0 的 499 Ω 和下载电平 |
| [B1 历史 ESP32-C3-MINI-1/1U](https://documentation.espressif.com/esp32-c3-mini-1_datasheet_en.pdf) | v2.2，2026-05-06；p11 引脚、p12-15 启动、p34 应用电路、p36-37 外置天线 |
| [B1 历史 ESP-AT 连接说明](https://docs.espressif.com/projects/esp-at/en/latest/esp32c3/Get_Started/Hardware_connection.html) | 默认 GPIO6/7 AT UART、GPIO20/21 下载 UART、GPIO4/5 流控；访问于 2026-10-18 |
| [Espressif KiCad 库](https://github.com/espressif/kicad-libraries) | B1 的 MINI-1U 和 B2/B3 的 S3-WROOM-1、1U 封装与 STEP，见[来源与修改](../../../THIRD_PARTY.md) |
| [AP63200/01/03/05](https://www.diodes.com/assets/Datasheets/AP63200-AP63201-AP63203-AP63205.pdf) | DS41326 Rev3-2，2024-11；固定输出反馈接法、引脚和外围要求 |
| [AP63203 EVM](https://www.diodes.com/assets/Evaluation-Boards/AP63203WU-EVM-User-Guide.pdf) | p4-5，固定输出参考电路，6.8uH 与两颗 22uF 输出电容 |
| [SRN6045TA](https://www.bourns.com/docs/product-datasheets/srn6045ta.pdf) | p1，6R8M 的额定和饱和电流 |
| [ABM8](https://abracon.com/Resonators/abm8.pdf)、[ABS07](https://abracon.com/Resonators/ABS07.pdf)、[ASE](https://abracon.com/Oscillators/ASEseries.pdf) | 晶体负载选项、封装与 50MHz 振荡器供电、引脚及旁路要求 |
| [HanRun HR911105A 原厂页](https://www.hanrun.com/rj45_100/154.html) | 本地原厂 A/2 图纸 p1 电气连接、p2 外形；[原厂图纸镜像](https://xonstorage.z8.web.core.windows.net/pdf/hanrun_hr911105a_apr22_xonlink.pdf) |
| [GCT USB4105](https://gct.co/files/specs/usb4105-spec.pdf) | A3，2023-02-27；USB-C 连接器型号与尺寸 |
| [JST XH](https://www.jst-mfg.com/product/index.php?lang=2&series=277) | B4B-XH-A 四针直插座，2.50mm 间距，针跨距 7.50mm，壳体宽 12.40mm；与 KiCad 库内对应符号脚号、封装和 STEP 核对 |
| [Hirose DM3AT-SF-PEJM5](https://www.hirose.com/en/product/p/CL0609-0031-0-00) | 官方产品页及 KiCad 对应卡座符号、封装、模型；官方二维图直链返回 403，未将其列为已下载资料 |

B1/B2 的参考资料中，本机 `pcb-model` 中的 LAN8720A/HR911105A、microSD 和 IPEX 示例用于交叉参考。PHY 的 12.1k 偏置、1uF+470pF 内核去耦、外部 RMII 时钟和无线模块自带射频接口均以本次所用芯片的原厂资料为准。

2026 年 10 月 23 日晚的 USB-C 孔距修订另核对了在线 [USB4105 机械图 B4，2023-12-18](https://gct.co/files/drawings/usb4105.pdf)。定位孔仍为 0.65mm，原孔位及 0.60×1.15mm 地焊盘外尺寸保留；本项目将这两处地焊盘的圆角半径增至 0.30mm，孔到铜约为 0.233mm。具体修改和当前 DRC 结果见 [Core PCB 复查记录](../../CoralC5-Core/docs/pcb_review.md)。


# 设计资料

## Expansion B4-S

- [Core 引脚依据](DS15137_STM32C5Axxx_Datasheet_Rev3.pdf)使用 DS15137 Rev 3 表 13 和表 14。底板复用请查[当前接口](../../CoralC5-Expansion/README.md#板载接口)。
- [U2、U6 与电感](../../CoralC5-Expansion/docs/LMR14050.md#资料与封装)记录 TI DDA0008B 和 Coilank NR1050 的推荐尺寸与模型限制。[双网口设计](../../CoralC5-Expansion/docs/ethernet-50mhz.md)记录 X4 的 50 MHz 有源时钟、nINTSEL 上拉、U30 复位、U18 和 U32 保护通道及 C98 的 1812 推荐焊盘。
- [ST MB2310 B-02](https://www.st.com/resource/en/schematic_pack/mb2310-c5a3zg-b02-schematic.pdf) 与[原厂工程对照](../../../docs/mb2310b.md)供查阅器件连接。主控封装和引脚分配以 Coral-C5 为准。

## 三处本地封装调整

| 位号 | 调整与待核项 |
| --- | --- |
| [CN13](../../CoralC5-Expansion/DevBoard.pretty/USB4105_16P_GND_Relief.kicad_mod) | 参照 [GCT USB4105](https://gct.co/connector/usb4105)。原四处孔边距 0.233 mm，小于 0.25 mm。固定孔不动，四个端部 GND 焊盘沿局部 Y 轴由 −3.68 移至 −3.71 mm，尺寸不变，几何净距约 0.262 mm。装配前确认接地脚搭接量。 |
| [U20](../../CoralC5-Expansion/DevBoard.pretty/STEF05S_TSOT23_8_P0.65_Land0.44.kicad_mod) | 参照 [ST STEF05S 表 8](https://www.st.com/resource/en/datasheet/stef05s.pdf#page=18)。节距 0.65 mm，焊盘长度 1.325 mm，宽度由 0.50 改为 0.44 mm。相邻净距从 0.15 增至 0.21 mm，原间距规则为 0.20 mm。 |
| [U4](../../CoralC5-Expansion/DevBoard.pretty/LAN8742A_VQFN24_4x4_EP2.6_MaskWeb.kicad_mod) | 参照 [LAN8742A 封装与散热说明](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/DS_LAN8742_00001989A.pdf#page=118)。EP25 保持 2.60 × 2.60 mm 外廓，四个同号 1.20 × 1.20 mm 焊接区在内角倒角 0.30 mm，留 0.20 mm 阻焊桥。四个 1.02 × 1.02 mm 锡膏窗避开中心。四段 0.46 mm 地线连接中心的 0.50 / 0.20 mm 通孔。孔位在芯片腹下，处于阻焊覆盖区。 |

## 总线与外接调试

| 电路 | 核对依据与设计选择 |
| --- | --- |
| CN4 | [针序](../../CoralC5-Expansion/README.md#cn4-调试口)来自 J-Link 转接板白色四针座背面丝印。按用户选择采用 [JST XH 立式 B4B-XH-A](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf)，间距 2.50 mm，首末孔中心距 7.50 mm。按 [DS15137 表 13](https://www.st.com/resource/en/datasheet/stm32c5a3vg.pdf#page=54) 核对 LQFP100 的 PA13、PA14。装配时按实物线束复核方向 |
| U21、L3 | [LAN8651 DS60001734E](https://ww1.microchip.com/downloads/aemDocuments/documents/AIS/ProductDocuments/DataSheets/LAN8650-1-Data-Sheet-60001734.pdf) 表 3-2、图 8-8、表 9-4、第 106 页。无休眠连接，TEST 接 3.3 V，RBIAS 12.4 kΩ，CCOMP 4.7 µF。按 [AN1718](https://www.microchip.com/en-us/application-notes/an1718) 的总线接口网络采用 100 nF 串联耦合、10 kΩ 与 220 nF 共模支路、两只 49.9 Ω。共模扼流圈沿用 MB2310 第 11 页的 [744232222](https://www.we-online.com/components/products/datasheet/744232222.pdf)，相对应用笔记的器件差异须做链路和 EMC 验证 |
| U26、U27 | [MCP2562FD DS20005284A](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/20005284A.pdf) 第 3、9 页，VDD 4.5～5.5 V、VIO 1.8～5.5 V。SO8 选 E 温度级。按 [ESDCAN03-2BWY](https://www.st.com/resource/en/datasheet/esdcan03-2bwy.pdf) 第 1 页核对 1、2 脚信号与 3 脚地 |
| U28、U29 | [TJA1027T/20](https://www.nxp.com/docs/en/data-sheet/TJA1027.pdf) 第 6 页图 2、表 3，RXD 为开漏。按 MB2310 第 14 页保留主从端接，按 [ESDLIN03-1BWY](https://www.st.com/resource/en/datasheet/esdlin03-1bwy.pdf) 图 1 核对 2 脚悬空 |

## 器件资料与许可

| 资料 | 版本、定位与用途 |
| --- | --- |
| ST DS15137 | 用户提供 Rev3，2026-08。Table13、Table14，电源章节及封装章节。完整 100 脚表独立解析比对。在线资料入口 [ST 文档页](https://www.st.com/content/st_com/en/technical-documents/stm32c5a3cg.html) |
| ST ES0677 | 用户提供 Rev1，2026-02。§2.2.2、§2.2.3，PC13/LSE 与最低驱动档限制 |
| [ESP32-S3-WROOM-1 / 1U](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) | Expansion B2/B3，v1.8。第 3 页表 1-1、1-2 为选型，第 11～12 页表 3-1 为引脚及 PSRAM 限制，第 13～16 页为绑带与 JTAG 选择，第 41 页图 9-1 为供电与 EN，第 45～46 页图 11-1、11-2 为焊盘 |
| [ESP32-S3 硬件设计指南](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html) | 2026-12-13 查阅 Power Supply、Chip Power-up and Reset、UART、Strapping Pins，复核 3.3 V 供电能力、EN 延时、TXD0 的 499 Ω 和下载电平 |
| [Espressif KiCad 库](https://github.com/espressif/kicad-libraries) | B1 的 MINI-1U 和 B2/B3 的 S3-WROOM-1、1U 封装与 STEP，见[来源与修改](../../../THIRD_PARTY.md) |
| [AP63200/01/03/05](https://www.diodes.com/assets/Datasheets/AP63200-AP63201-AP63203-AP63205.pdf) | DS41326 Rev3-2，2024-11。固定输出反馈接法、引脚和外围要求 |
| [AP63203 EVM](https://www.diodes.com/assets/Evaluation-Boards/AP63203WU-EVM-User-Guide.pdf) | p4-5，固定输出参考电路，6.8uH 与两颗 22uF 输出电容 |
| [SRN6045TA](https://www.bourns.com/docs/product-datasheets/srn6045ta.pdf) | p1，6R8M 的额定和饱和电流 |
| [ABM8](https://abracon.com/Resonators/abm8.pdf)、[ABS07](https://abracon.com/Resonators/ABS07.pdf)、[ASE](https://abracon.com/Oscillators/ASEseries.pdf) | 晶体负载选项、封装与 50MHz 振荡器供电、引脚及旁路要求 |
| [HanRun HR911105A 原厂页](https://www.hanrun.com/rj45_100/154.html) | 本地原厂 A/2 图纸 p1 电气连接、p2 外形。[原厂图纸镜像](https://xonstorage.z8.web.core.windows.net/pdf/hanrun_hr911105a_apr22_xonlink.pdf) |
| [GCT USB4105](https://gct.co/files/specs/usb4105-spec.pdf) | A3，2023-02-27。USB-C 连接器型号与尺寸 |
| [JST XH](https://www.jst-mfg.com/product/index.php?lang=2&series=277) | B4B-XH-A 四针直插座，2.50mm 间距，针跨距 7.50mm，壳体宽 12.40mm。与 KiCad 库内对应符号脚号、封装和 STEP 核对 |
| [Hirose DM3AT-SF-PEJM5](https://www.hirose.com/en/product/p/CL0609-0031-0-00) | 官方产品页及 KiCad 对应卡座符号、封装、模型。官方二维图直链返回 403，未将其列为已下载资料 |

Core 的 USB-C 接口另参照 [USB4105 机械图 B4](https://gct.co/files/drawings/usb4105.pdf)。两处 GND 焊盘圆角半径为 0.30 mm，详见[Core 打样规则](../../CoralC5-Core/docs/fabrication_rules.md)。

目录还保存过往使用的 LAN8720A、ESP32-C3 等原厂资料。B4-S 采用的是 LAN8742A 和 ESP32-S3，装配请用[当前 BOM](../../../outputs/README.md#expansion-b4-s)。

# Coral-C5 硬件说明

Coral-C5 使用 STM32C5A3VGT6 做主控，原理图当前为 A2，使用 KiCad 10.0.6。网口、SD 卡和无线模块的端口分配，按 PCB 上主控和连接器的位置做过调整，两侧长排针也按主控封装脚号重新排了顺序。

A2 的排针线序和部分外设端口与 A1 不同。2026-10-18 整理仓库时，保存的 PCB 已同步 A2 网络，尚无走线和过孔。115 个实体器件的标识保持稳定，可以继续沿用现有摆放。A1 的本地备份留在 `docs/before_layout_remap`，不随 Git 提交。

## 打开与文件

从本目录的 `STM32C5A3VGT6.kicad_pro` 打开工程，进入 `STM32C5A3VGT6.kicad_sch`。主页上的六个层次图页均可进入编辑。符号、封装、模型采用 `${KIPRJMOD}` 项目相对路径，复制工程时应一同保留 `DevBoard.kicad_sym`、两个库表、`DevBoard.pretty` 和 `Models`。

| 页 | 文件 | 内容 |
| --- | --- | --- |
| 1 | STM32C5A3VGT6.kicad_sch | 带有效电气端口和实线连接的模块总览 |
| 2 | 02_Power_USB.kicad_sch | 5V 输入、3.3V 降压、USB-C 设备接口与 VBUS 检测 |
| 3 | 03_MCU.kicad_sch | LQFP100 主控、供电、复位、BOOT0、24MHz 与 32.768kHz 时钟 |
| 4 | 04_Ethernet.kicad_sch | LAN8720A、独立 50MHz 时钟、集成变压器 RJ45 |
| 5 | 05_WiFi_BLE.kicad_sch | ESP32-C3-MINI-1U、外置天线座、AT 串口及下载接口 |
| 6 | 06_microSD.kicad_sch | SPI microSD、上拉、串联阻尼和卡检测 |
| 7 | 07_Headers_Debug.kicad_sch | 两组 2x24 GPIO 排针、SWD、用户按键和两颗 LED |

`docs/STM32C5A3VGT6_Schematic.pdf` 是七页预览；`docs/BOM.csv` 是逐位号器件表；`docs/header_pinout.csv` 是两组扩展排针的全部 96 个针位。排针表同时记录 MCU 封装脚号、板载共用功能和默认是否连通。

## 供电与接口使用

- J1 的 1 脚接稳压 5V，2 脚接 GND，建议电源能力 2A。D1 防止主电源反灌；`+5V_SYS` 是二极管后的电源，电压会低于输入端。
- U2 使用 AP63203WU-7 固定 3.3V/2A 降压方案。L1 为 6.8uH，选用 SRN6045TA-6R8M，额定有效电流 3.6A、饱和电流 5.7A。输入 C2 和输出 C4/C5 采用 1206，以保留直流偏压后的有效容量。
- J2 是 USB-C USB2.0 全速设备接口，CC1、CC2 分别配置 5.1k 下拉。USB 数据线经过 USBLC6-2SC6 和 22Ω 电阻接入 MCU。
- JP1 默认不装跳帽，USB 的 VBUS 不向整板供电。闭合后可用于低负载调试；无线和网口同时工作时仍使用 J1 外部电源。5V 输入的设计目标不代表任意 USB 端口都能提供所需电流。
- PA9 通过 100k/150k 分压检测 USB VBUS，5V 输入对应约 3.0V。采用外部电源运行 USB 时，固件应根据 VBUS 状态控制设备连接。
- 排针逻辑电平为 3.3V。扩展供电暂按不超过 300mA 使用预算安排；不要从扩展排针反向注入 3.3V。
- 同一组去耦电容已用可见电源母线、地母线并联。PHY 模拟 3.3V 和内核 1.2V 分组独立。

## 主要器件和选型

| 位号 | 型号或要求 | 说明 |
| --- | --- | --- |
| U1 | STM32C5A3VGT6 | LQFP100，按 DS15137 Rev3 的 100 脚封装逐脚建立符号 |
| U2 | AP63203WU-7 | 固定 3.3V，同步降压，TSOT-23-6 |
| U3 | USBLC6-2SC6 | USB 数据线保护，SOT-23-6 |
| U4 | LAN8720A-CP-TR | 10/100M RMII PHY，QFN24 加裸露焊盘 |
| U5 | ESP32-C3-MINI-1U-N4X | 2.4GHz Wi-Fi 与 Bluetooth LE，4MB Flash，外置天线型 |
| J2 | GCT USB4105-GF-A | 使用 USB4105 系列 16 接点卧式封装 |
| J3 | HanRun HR911105A | 内置变压器和双色指示灯的百兆 RJ45，无 PoE |
| J7 | Hirose DM3AT-SF-PEJM5 | 带卡检测的 microSD 卡座 |
| Y1 | ABM8-24.000MHZ-B2-T | 24MHz，CL=18pF，3225 四焊盘 |
| Y2 | ABS07-32.768KHZ-7-T | 32.768kHz，CL=7pF，3215 两焊盘 |
| Y3 | ASE-50.000MHZ-LC-T | 3.3V CMOS 50MHz 有源振荡器，3225 四焊盘 |
| FB1 | BLM18AG601SN1D | 600Ω@100MHz 磁珠，0603 英制 |
| J8、J9 | 2x24，2.54mm，直插排针 | 每组 48 位，奇数针与偶数针分列；J10、J11 已取消 |
| J12 | JST B4B-XH-A，1x4，2.50mm，SWD | 带壳直插座，配 XHP-4 插壳及适合线径的 SXH 系列端子 |

J12 四线顺序固定为 **1=3V3/VTref，2=SWDIO（SWD），3=SWCLK（SWC），4=GND**，属于本板约定脚序。VTref 接板上 3.3V，供下载器检测目标电平；整板仍从电源入口供电。该接口不含 NRST 和 SWO，必要时配合板载 SW1 复位；PB3/SWO 仍可从 GPIO 扩展排针引出。XH 使用原厂实际 2.50mm 间距，采购所谓“XH254”时应核对具体尺寸，不用普通 2.54mm 排针封装替代。

普通电阻、电容优先使用 0603 英制，即 1608 公制；C2、C4、C5、C28、C31 使用 1206。C17-C20、C26 使用 C0G/NP0。C28 要求 1nF、2kV，采购时同时核对额定耐压和器件尺寸。其他电容的容量、耐压按 BOM 选取；大容量陶瓷电容还需核对厂家在工作偏压下的容量曲线。

## 外置天线与无线串口

U5 已自带射频匹配和第三代微型天线连接器。外接附件应选 **2.4GHz、50Ω、I-PEX MHF III 插头**的天线或转接尾线，也可使用手册列出的 W.FL / 对应 AMC 兼容连接器。它与常见较大号 U.FL 插头不兼容。主板不再增设独立射频接口或重复匹配网络。

天线为外接附件，未计入 115 个板载器件。若希望沿用模块认证条件，应按模块手册选择不超过 2.33dBi 的天线并核对适用的认证条件。

PB10/PC4 的 USART3 连接 ESP-AT 默认 AT 数据串口 GPIO6/GPIO7，R35/R36 各串联 1kΩ。J4 引出的 GPIO20/GPIO21 是独立 UART0 下载/日志接口。下载器应使用 3.3V 逻辑并共地。

| 接口 | 脚号顺序 |
| --- | --- |
| J4 | 1=3.3V，2=GND，3=ESP GPIO21/TX0，4=ESP GPIO20/RX0，5=EN，6=BOOT/GPIO9 |
| J5 | 1=GPIO0，2=GPIO1，3=GPIO3，4=GPIO10，5=GPIO18，6=GPIO19 |
| J6 | 1=GPIO4/AT_RTS，2=GPIO5/AT_CTS，3=STM32 PB10/TX，4=STM32 PC4/RX，5=3.3V，6=GND |

默认按无硬件流控模式使用。J6 仅预留流控线，并未将 CTS/RTS 自动连接到 MCU。GPIO18/19 只引出信号，未额外配置第二路 USB 连接器及保护电路。SW3 复位模块，按住 SW4 再复位可进入下载模式。主控 PC5、PB0 分别可控制 EN 和 BOOT，建议以开漏方式拉低，释放时保持高阻。项目内已有 STM32 初始化工程，尚未接入外设应用，也没有烧录验证记录。ESP32-C3 提供 BLE，不支持经典蓝牙。

## MCU 功能分配

| 功能 | MCU 端口及封装脚号 | 固件配置要点 |
| --- | --- | --- |
| RMII REF_CLK | PA1 / 24 | AF10，输入 50MHz |
| RMII MDIO / MDC | PA2 / 25，PC1 / 16 | AF10 |
| RMII CRS_DV、RXD0、RXD1 | PD1 / 82，PE4 / 3，PE5 / 4 | AF10 |
| RMII TXD0、TX_EN、TXD1 | PC10 / 78，PB13 / 52，PB15 / 54 | AF10 |
| PHY 复位、IRQ | PC0 / 15，PH4 / 19 | GPIO 输出、低有效 EXTI4；PHY 地址 0 |
| SD SCK、MISO、MOSI | PA5 / 30，PA6 / 31，PA7 / 32 | SPI1，AF5 |
| SD CS、卡检测 | PA4 / 29，PA3 / 26 | CS 用 GPIO；检测低有效，可用 EXTI3 |
| 无线 AT TX、RX | PB10 / 47，PC4 / 33 | USART3，AF7 |
| 无线 EN、BOOT | PC5 / 34，PB0 / 35 | 开漏控制或释放为输入 |
| USB DM、DP、VBUS 检测 | PA11 / 70，PA12 / 71，PA9 / 68 | USB 设备；PA9 为分压后的 GPIO 检测 |
| SWDIO、SWCLK | PA13 / 72，PA14 / 76 | 接 J12 的 2、3 脚 |
| 可选 SWO | PB3 / 89 | 仅保留在 GPIO 扩展排针，不接四线 SWD 座 |
| 用户按键 | PD2 / 83 | 低有效 |
| 绿灯、蓝灯 | PE2 / 1，PE3 / 2 | 高电平点亮，各串 1kΩ |
| BOOT0 | PH2 / 94 | 10k 下拉，SW2 拉高；启动行为还取决于选项字节 |

两组扩展排针覆盖 86 路 GPIO，其中 82 路直接连接，PH0、PH1、PC14、PC15 通过默认不装的 R45-R48 预留。根据当前主控的 45° 摆放，**左侧 J9** 的 GPIO 按封装脚号 76→100→1→25 的方向排列，**右侧 J8** 按 75→26 的方向排列，均跳过电源、复位、参考电压和 VCAP 专用脚。这样从两组排针的 1/2 脚向 47/48 脚看，GPIO 顺序与对应侧的芯片焊盘从上到下相符。

J8、J9 各有 43 路 GPIO，占 1-43 脚；44-48 脚均依次为 3.3V、GND、+5V_SYS、3.3V、GND。逐针对应关系见 `docs/header_pinout.csv` 和 `docs/layout_review/引脚调整说明.md` 中的顶视图针序表，不能继续使用 A1 的针脚表。

使用四路晶体引脚作为 GPIO 时，应先停用相应晶体、处理晶体及负载电容，再安装对应零欧电阻。板载外设与扩展排针共用引脚；外设工作时不要将这些信号接到外部推挽输出。

## 时钟、网口和存储的关键设置

- 主控 VCAP 仅接 C7=2.2uF，不接 3.3V。五个 VDD 各配 100nF，另有 4.7uF；VREF+ 通过 R5=0Ω 连接 3.3V，配 1uF 和 100nF。
- Y1 配 27pF/27pF，按 `CL = C1*C2/(C1+C2) + Cstray`、寄生约 4.5pF 得到 18pF；Y2 配 8.2pF/8.2pF，按寄生约 2.9pF 得到 7pF。寄生值属于设计估算，首板仍需测频和核对起振裕量。
- 遵循 ES0677 Rev1，LSE 不使用最低驱动档 LSEDRV=00；LSE 工作时 PC13 保持静态，用户按键因此选用 PD2。
- LAN8720A 使用外部 50MHz 时钟输入方案，时钟经独立 22Ω 支路送入 PHY XTAL1 和 MCU PA1，XTAL2 悬空。MODE=111，PHY 地址 0，REGOFF=0，nINTSEL=1。没有采用手册提示存在 RMII 时序限制的 REFCLKO 输出方案。
- PHY VDDCR 是内部 1.2V 输出，只配 1uF 和 470pF；RBIAS 为 12.1kΩ/1%。RJ45 四组线侧偏置为 49.9Ω/1%，中心抽头接滤波后的 3.3V。HR911105A 的 8 脚按原厂图接系统地；金属屏蔽壳另通过 1nF/2kV 和 1MΩ 并联接地。LED1、LED2 按复位采样电平配置相应极性。
- microSD 使用 SPI 模式，初始化时钟不超过 400kHz，正常速度再按卡片能力设置。CMD 与所有 DAT 线保留 10k 上拉，DAT1/DAT2 不接地。卡座没有独立电源开关，插拔后应重新初始化文件系统。

## 校验结果与模型说明

2026-10-18 整理仓库时，重新导出网表并运行 KiCad 10.0.6 ERC，当前保存的原理图得到 **3 个错误、2 个警告**。J2 的 A6（USB D+）和 U2 的 1 脚（FB）被判为未连接，两处对应导线也报出端点未连接。额外连接检查在 J2 A6、B6 与 U3 的 D+ 同网检查处停止。问题还没有修复，报告见 `docs/erc.json` 和 `docs/verification.json`。

此前 A2 的 221 项连接和资源检查曾通过，历史结果保存在 `docs/verification_A2_previous.json`。当时的范围包括 96 个排针针位、14 项外设复用、MCU 完整脚号及封装和模型绑定；七页 PDF 也已检查过。当前文件复查未通过，不能把那次结果当作这版文件已经通过的证明。

115 个实体器件包含 4 个默认不装的零欧电阻；115/115 绑定封装、115/115 绑定可解析模型，共 24 种本地封装。U5 使用 Espressif 官方 STEP；其余主要采用 KiCad 库内对应封装外形模型。以下三项是明确标注的通用外形替代，不能当作精确厂家模型用于机构配合判断。

| 位号 | 替代模型 | 限制 |
| --- | --- | --- |
| U4 | GENERIC_LAN8720A_QFN24.wrl | QFN24 4x4mm 外形与焊盘示意 |
| J3 | GENERIC_HR911105A_ENVELOPE.wrl | RJ45 标称外包络，未完整还原内部和细节 |
| Y3 | GENERIC_ASE_3225.wrl | 3225 振荡器通用外形 |

ERC 沿用原工程已有规则，原先忽略的四项为单独出现的全局标签、四线交点、仿真模型、封装过滤条件；没有新增忽略项或排除记录。报告见 `docs/erc.json`、`docs/verification.json`、`docs/resource_audit.json`。这些结果属于原理图静态检查，尚未做实物上电、射频、通信或温升测试。

## 资料依据

优先采用用户资料包内的主控手册和勘误，参考模块只用于结构和器件选择。关键外围取值已按原厂手册修正。以下 PDF 已存于 `docs/sources`，旁边的 `.txt` 用于检索。

| 资料 | 版本、定位与用途 |
| --- | --- |
| ST DS15137 | 用户提供 Rev3，2026-08；Table13、Table14，电源章节及封装章节。完整 100 脚表独立解析比对；在线资料入口 [ST 文档页](https://www.st.com/content/st_com/en/technical-documents/stm32c5a3cg.html) |
| ST ES0677 | 用户提供 Rev1，2026-02；§2.2.2、§2.2.3，PC13/LSE 与最低驱动档限制 |
| [LAN8720A/AI](https://ww1.microchip.com/downloads/aemDocuments/documents/UNG/ProductDocuments/DataSheets/LAN8720A-LAN8720Ai-Data-Sheet-DS00002165.pdf) | DS00002165C，2024；引脚表、§3.7/§3.8，VDDCR、RBIAS、模式采样、LED 极性与外部时钟 |
| [ESP32-C3-MINI-1/1U](https://documentation.espressif.com/esp32-c3-mini-1_datasheet_en.pdf) | v2.2，2026-05-06；p11 引脚、p12-15 启动、p34 应用电路、p36-37 外置天线 |
| [ESP-AT 连接说明](https://docs.espressif.com/projects/esp-at/en/latest/esp32c3/Get_Started/Hardware_connection.html) | 默认 GPIO6/7 AT UART、GPIO20/21 下载 UART、GPIO4/5 流控；访问于 2026-10-18 |
| [Espressif KiCad 库](https://github.com/espressif/kicad-libraries) | MINI-1U 官方封装和 STEP，本地保存并改为项目相对模型路径 |
| [AP63200/01/03/05](https://www.diodes.com/assets/Datasheets/AP63200-AP63201-AP63203-AP63205.pdf) | DS41326 Rev3-2，2024-11；固定输出反馈接法、引脚和外围要求 |
| [AP63203 EVM](https://www.diodes.com/assets/Evaluation-Boards/AP63203WU-EVM-User-Guide.pdf) | p4-5，固定输出参考电路，6.8uH 与两颗 22uF 输出电容 |
| [SRN6045TA](https://www.bourns.com/docs/product-datasheets/srn6045ta.pdf) | p1，6R8M 的额定和饱和电流 |
| [ABM8](https://abracon.com/Resonators/abm8.pdf)、[ABS07](https://abracon.com/Resonators/ABS07.pdf)、[ASE](https://abracon.com/Oscillators/ASEseries.pdf) | 晶体负载选项、封装与 50MHz 振荡器供电、引脚及旁路要求 |
| [HanRun HR911105A 原厂页](https://www.hanrun.com/rj45_100/154.html) | 本地原厂 A/2 图纸 p1 电气连接、p2 外形；[原厂图纸镜像](https://xonstorage.z8.web.core.windows.net/pdf/hanrun_hr911105a_apr22_xonlink.pdf) |
| [GCT USB4105](https://gct.co/files/specs/usb4105-spec.pdf) | A3，2023-02-27；USB-C 连接器型号与尺寸 |
| [JST XH](https://www.jst-mfg.com/product/index.php?lang=2&series=277) | B4B-XH-A 四针直插座，2.50mm 间距，针跨距 7.50mm，壳体宽 12.40mm；与 KiCad 库内对应符号脚号、封装和 STEP 核对 |
| [Hirose DM3AT-SF-PEJM5](https://www.hirose.com/en/product/p/CL0609-0031-0-00) | 官方产品页及 KiCad 对应卡座符号、封装、模型；官方二维图直链返回 403，未将其列为已下载资料 |

本机 `pcb-model` 中的 LAN8720A/HR911105A、microSD 和 IPEX 示例用于交叉参考。PHY 的 12.1k 偏置、1uF+470pF 内核去耦、外部 RMII 时钟和无线模块自带射频接口均以本次所用芯片的原厂资料为准。

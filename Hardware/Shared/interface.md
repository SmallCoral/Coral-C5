# Core 与底板接口

本页维护 Core B1 与 Expansion B1 的 C5-EDGE-3 电气和机械约定，Motor M1 沿用其中的核心板触点，并在 [Motor 说明](../CoralC5-Motor/README.md#接口和固件分配) 定义自身用途。
当前有三套硬件工程，Core 一次配合其中一种底板。
2026-10-29 复核发现 Expansion 的部分内部电源和 ESP 启动网络与旧版不同，需先修复，具体见 [验证与待办](../../docs/validation.md)。
以下接口约定不能当作整板已通过检查的证明。

## 机械约定

公共资源取自 [CurrentMakers 官方 KiCad 库](https://github.com/currentmakers/streamline_kicad_libraries/tree/27dc9a9413d3e3f1fc1cdf63371ded3b01293c0f)，固定在 `27dc9a9413d3e3f1fc1cdf63371ded3b01293c0f`。用于复核的板框和针位源文件、MIT 许可证及来源记录放在 [Streamline](Streamline) 目录中，实际使用的封装与模型随两块板分别保存。摆放参考了 [STM32H562 核心板](https://stm32world.com/wiki/Streamline_MCU_STM32H562) 的公开照片，接口同时对照 [Streamline 公共定义](https://stm32world.com/wiki/Streamline)。

| 项目 | 当前尺寸或约定 |
| --- | --- |
| Core 完整外框 | 70.00×51.45mm，直接沿用 SL_BOARD 的闭合轮廓 |
| Core 安装孔 | 两个 3.00mm NPTH，中心间距 64.00mm，距上边和侧边各 3.00mm |
| 板厚与层数 | 两板名义板厚均为 1.60mm；Core 为双层，Expansion 仍为四层，插槽配合公差待制板前确认 |
| 金手指 | A、B 各 49 个触点，1.00mm 间距，单触点 0.70×4.30mm |
| 接触面 | A 面在背面 B.Cu，B 面在正面 F.Cu |
| 防呆缺口 | 位于 11 与 12 号触点之间，宽 1.90mm，沿用原模板的圆顶缺口 |
| 母座 | XKB X1611WVS-98-9TV01，C21263085，采用官方符号映射的 3133 封装和随附 STEP |
| 母座附加焊盘 | 50、51 为固定金属焊盘，均接地，另有两个定位 NPTH |
| Expansion 外框 | 本项目暂定 100.00×86.00mm，四个 3.00mm 安装孔 |

Core 的 J13 封装自带公共板框和金手指，Expansion 的 J14 使用对应母座封装，已放进两套工程的本地库，便于继续复用。Expansion 外框没有冒充 Streamline 的统一底板尺寸。金手指镀层、倒角角度和深度、接触区阻焊以及具体连接器公差还需要在制板前按厂商图纸确认，这次没有生成 Gerber。

## 电气约定

完整表以 [interface.csv](interface.csv) 为准，两块板的原理图、PCB 和表格已经逐触点核对。C5-EDGE-3 按 MCU 当前 −45° 摆放的实际焊盘坐标排序，以器件正面俯视、金手指在下方为基准，各排沿同一视图从左到右排列。下半的 43 路 GPIO 接正面 B2–B44；上半的 41 路 GPIO、NRST 和 VREF_MCU 接背面 A2–A46，其中 A13、A14 空置。电源、地及 VCAP 不参加信号排序。

Streamline 只沿用机械板形与触点几何，信号针序已经自定义，必须配套使用符合 C5-EDGE-3 的底板。interface.csv 的 standard 列保留历史规范用于对照，net 列才是当前实际网络，copper_layer 和 mcu_half 列标出铜面与 MCU 半区。背面 A 排的顺序仍按正面俯视坐标定义；翻转实物看背面时，视觉左右会反转。

| 触点 | 本项目连接 | 需要知道的区别 |
| --- | --- | --- |
| A1、B1、A49、B49 | GND | 公共地 |
| A47、B47 | Core 的 +3V3 | 输出参考与小负载电源，外接预算合计 100mA |
| A48、B48 | +5V_SYS | J1 经 D1 保护后送两块板，各自稳压 |
| A12 | NRST | Core 复位，Expansion 的 TP5 可接调试器复位线 |
| A28 | PH2／BOOT0 | C5A3 的 BOOT0 为 PH2，不能照搬 C551 的 PC15 |
| A6 | VREF_MCU | 当前经 R5 零欧接 Core 3.3V，只作参考，不从这里外部供电 |
| B45、B46 | 不连接 | 本次排序后空出的两个触点，原理图均明确标记 NC |
| A18、B44 | PH15、PH3 | 自定义触点 |
| A7、A5 | PH4、PH5 | 自定义触点 |
| A14、A13 | 不连接 | PH0、PH1 仅接 Core 的 HSE，不再引出 |
| A15、A16 | PC15、PC14 | LSE 晶体及引出零欧电阻已移除，直接连接 GPIO |

主控共有 86 路 GPIO，其中 PH0、PH1 仅用于 HSE，其余 84 路直接连接金手指与扩展排针。PC14、PC15 已取消 LSE 晶体和选装连接电阻，分别直连 A16、A15 和 J9 的 31、32 脚；J9 的 33、34 脚不连接。用户灯使用 PE3，用户按键使用 PD2。公共接口只传 GPIO 和电源，不能插电脑 PCIe 插槽。

Core 保留 24MHz HSE、VCAP 和 C5A3 的启动电路，32.768kHz LSE 晶体 Y2 及 C19/C20 已移除，没有把 C551 电路整段复制过来。复用功能依据本地 DS15137 Rev3 的表格解析，特别保留了 PC4 的 ETH_RXD0 为 AF12、PC5 的 ETH_RXD1 为 AF13 这两处差异。

## 外设端口

下表是 Core + Expansion 的端口分配，描述硬件设计，尚未在固件中接入。
LAN8720A 的预定 PHY 地址为 0，50 MHz 振荡器独立供给 PHY 与 RMII REF_CLK。
PHY 中断 PE1、卡检测 PH4、用户按键 PD2 分别占用 EXTI1、EXTI4、EXTI2。
Motor 的端口用途见其独立说明，不能同时套用两种底板功能。

| 功能 | B1 主控端口 |
| --- | --- |
| RMII REF_CLK、MDIO、MDC | PA1、PA2、PC1 |
| RMII CRS_DV、RXD0、RXD1 | PA7、PC4、PC5 |
| RMII TXD0、TX_EN、TXD1 | PB12、PB13、PB15 |
| PHY 复位、中断 | PE0、PE1 |
| SPI3 SCK、MISO、MOSI | PC10、PC11、PC12 |
| SD 片选、卡检测 | PA15、PH4 |
| USART3 TX、RX | PD8、PD9 |
| 无线 EN、BOOT | PD3、PD4 |
| USB DM、DP、VBUS 检测 | PA11、PA12、PA9 |
| SWDIO、SWCLK | PA13、PA14 |
| 用户按键、红灯 | PD2、PE3 |

## 调试、操作和供电

Expansion 的 J12 和 Motor 的 J8 为四线 SWD 插座，使用 JST B4B-XH-A，实际间距 2.50mm，1 至 4 脚为 3V3／VTref、SWDIO、SWCLK、GND。当前 Core 已移除 TP1 至 TP4，单独调试需从金手指或对应网络接线；Expansion 的 TP5 为 NRST，TP6 为 VREF_MCU。Motor 的 NRST 可从 J9.10 接出。

Core 与 Expansion 的五个按钮统一为两脚常开贴片按键，参考 [SD-1107 厂家图纸](sources/SD-1107_drawing.pdf)。这是市场常标的 3×6×2.5 款，图纸实际本体为 6.10×3.60mm，总高 2.50mm，推荐焊盘为 1.50×1.00mm、中心距 7.90mm。用户现有按键尚未实物测量，焊接前要核对脚距及常开形式；只有标称外形一致还不足以证明互换。对应模型明确采用通用外形，不作为精确厂商模型。

Core 的 D3 为黄绿色电源灯，D4 为 PE3 驱动的红色用户灯，均使用 0603 英制封装和 1kΩ 电阻。按约 1.8 至 2.4V 的常见正向压降估算，电流约 0.9 至 1.5mA，实际亮度取决于手头 LED，未指定精确料号。RJ45 内置指示灯属于连接器自身，与这两颗分立 LED 分开。

主电源从 Expansion 的 J1 输入 5V、2A，D1 后为 +5V_SYS。Core 的 U2 负责本板 +3V3，Expansion 的 U6 负责 +3V3_EXP，网口、无线和 SD 都从后者供电。两路稳压输出没有并联。USB 的 JP1 已移除，USB_VBUS 直接连接 D2 阳极，D2 阴极接 +5V_SYS；USB 仅用于低负载调试，整机运行仍从 J1 供电。两板之间不支持带电插拔。

## 检查记录与使用边界

接口 CSV 的 `net` 列是本项目实际定义，`standard` 列只保留历史规范对照。
已取消元件由各板 manifest 记录，不能据旧图恢复 Y2、C19／C20、R45～R48 或调试测试点。

2026-10-29 已重新导出网表并检查，接口、84 路 GPIO、排针和资源检查的结果见 [验证记录](../../docs/validation.md#接口资源和参数)。
共享脚本的全部检查并未通过，不能再写为“2019 项无失败”。
原生 ERC／DRC 及其失败项也统一在验证记录维护。

[2026-10-23 全检](full_review_2026-10-23.md) 和 [Core 2026-10-24 复查](../CoralC5-Core/docs/pcb_review.md) 保留设计过程中的数据。
Core 的 USB-C 孔距、B49 接地与重叠线段旧问题已在后者记录解决，不应继续列为当前待办。

本地模型可解析不代表已完成机械插合，芯片额定、供电预算和电路连接不代表已通过实板通信或温升测试。
金手指工艺、连接器公差、封装孔距及输入电源均需在实际制板和上电前确认。

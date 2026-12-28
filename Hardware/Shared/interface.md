# Coral-C5 核心板与底板接口

**C5-EDGE-3 使用自定义电气针序，禁止插入计算机 PCIe 插槽。** Core 的 J13 通过 98 个触点接到底板 J14。插拔前断开外部电源和 USB。切勿把 12 V 接入金手指或历史版 Expansion B1。

| 用途 | 查阅位置 |
| --- | --- |
| 从触点查 Core 引脚 | [98 触点表](interface.csv)的 `contact`、`net`、`mcu_pin`。`standard` 供对照，`function` 包含早期底板用途 |
| 查 Expansion B4-S | [板载接口](../CoralC5-Expansion/README.md#板载接口) · [CN7、CN10 排针表](../CoralC5-Expansion/docs/header_pinout.csv) · [供电与跳帽](../CoralC5-Expansion/README.md#两档电源选择) |
| 查 Motor M2.8P2 | [39 路功能表](../CoralC5-Motor/docs/functional-pinout.csv) · [板端接线及 J1 极性勘误](../CoralC5-Motor/docs/interfaces.md#电源输入勘误) |

例如，A2 仍直连 Core 的 PA2。旧版在 `function` 列将其标为 ETH_MDIO，**B4-S 的 MDIO 已改接 PE12**，详见[当前以太网页](../CoralC5-Expansion/04_Ethernet.kicad_sch)。引脚配置要按实际底板选择。

## 机械约定

公共资源取自 [CurrentMakers 官方 KiCad 库](https://github.com/currentmakers/streamline_kicad_libraries/tree/27dc9a9413d3e3f1fc1cdf63371ded3b01293c0f)，固定在 `27dc9a9413d3e3f1fc1cdf63371ded3b01293c0f`。用于复核的板框和针位源文件、MIT 许可证及来源记录放在 [Streamline](Streamline) 目录中，实际使用的封装与模型随各板分别保存。摆放参考了 [STM32H562 核心板](https://stm32world.com/wiki/Streamline_MCU_STM32H562) 的公开照片，接口同时对照 [Streamline 公共定义](https://stm32world.com/wiki/Streamline)。

| 项目 | 当前尺寸或约定 |
| --- | --- |
| Core 完整外框 | 70.00×51.45mm，沿用 SL_BOARD 的闭合轮廓 |
| Core 安装孔 | 两个 3.00mm NPTH，中心间距 64.00mm，距上边和侧边各 3.00mm |
| 板厚与层数 | Core 和 Expansion B4-S 均为双层，名义板厚 1.60 mm，Core 与 B4-S 样板已插合，批量公差未测试 |
| 金手指 | A、B 各 49 个触点，1.00mm 间距，单触点 0.70×4.30mm |
| 接触面 | A 面在背面 B.Cu，B 面在正面 F.Cu |
| 防呆缺口 | 位于 11 与 12 号触点之间，宽 1.90mm，沿用原模板的圆顶缺口 |
| 母座 | XKB X1611WVS-98-9TV01，C21263085，采用官方符号映射的 3133 封装和随附 STEP |
| 母座附加焊盘 | 50、51 为固定金属焊盘，均接地，另有两个定位 NPTH |
| Expansion B4-S 外框 | [主板](../CoralC5-Expansion/CoralC5-Expansion.kicad_pcb)为 90 × 82 mm |

Core 的 J13 封装自带公共板框和金手指，Expansion 的 J14 使用对应母座封装，两者都保存在工程本地库。Expansion 外框由本项目定义。金手指镀层、倒角角度和深度、接触区阻焊以及具体连接器公差还需要在制板前按厂商图纸确认。

## 电气约定

完整表以 [interface.csv](interface.csv) 为准，Core 与 Expansion B4-S 的核查方法见[三板复查](../../docs/validation.md#三板复查)。C5-EDGE-3 按 MCU 当前 −45° 摆放的实际焊盘坐标排序，以器件正面俯视、金手指在下方为基准，各排沿同一视图从左到右排列。下半的 43 路 GPIO 接正面 B2–B44。上半的 41 路 GPIO、NRST 和 VREF_MCU 接背面 A2–A46，其中 A13、A14 空置。电源、地及 VCAP 不参加信号排序。

Streamline 只沿用机械板形与触点几何，信号针序已经自定义，必须使用针序相同的底板。interface.csv 的 standard 列保留历史规范用于对照，net 列才是当前实际网络，copper_layer 和 mcu_half 列标出铜面与 MCU 半区。背面 A 排的顺序仍按正面俯视坐标定义。翻转实物看背面时，视觉左右会反转。

| 触点 | 本项目连接 | 需要知道的区别 |
| --- | --- | --- |
| A1、B1、A49、B49 | GND | 公共地 |
| A47、B47 | Core 的 +3V3 | B4-S 端名为 `VDD_MCU`，与 `+3V3_EXP` 分开。Core 外接预算合计 100 mA |
| A48、B48 | +5V_SYS | B4-S 经 D1 送入 `CORE_5V`，Motor 从 V5_EXT 经 D3 送入 |
| A12 | NRST | Core 复位。B4-S 通过 CN7 引出，CN4 无复位线。Motor 的 A12 空接 |
| A28 | PH2／BOOT0 | C5A3 的 BOOT0 为 PH2，不能照搬 C551 的 PC15 |
| A6 | VREF_MCU | Core 经 R5 零欧接 3.3 V，只作参考。B4-S 侧空接，禁止从此处供电 |
| B45、B46 | 不连接 | 本次排序后空出的两个触点，原理图均明确标记 NC |
| A18、B44 | PH15、PH3 | 自定义触点 |
| A7、A5 | PH4、PH5 | 自定义触点 |
| A14、A13 | 不连接 | PH0、PH1 仅接 Core 的 HSE，不再引出 |
| A15、A16 | PC15、PC14 | LSE 晶体及引出零欧电阻已移除，直接连接 GPIO |

主控共有 86 路 GPIO，PH0、PH1 仅供 HSE，其余 84 路连接金手指。B4-S 的 CN7、CN10 从中引出 67 路 GPIO，另含一根 NRST。PC14、PC15 直接连接 A16、A15。Core 用户灯使用 PE3，按键使用 PD2。B4-S 上的 USER 键默认使用 PB8。

Core 保留 24MHz HSE、VCAP 和 C5A3 的启动电路，32.768kHz LSE 晶体 Y2 及 C19/C20 已移除。复用功能依据本地 DS15137 Rev3 的表格解析，特别保留了 PC4 的 ETH_RXD0 为 AF12、PC5 的 ETH_RXD1 为 AF13 这两处差异。

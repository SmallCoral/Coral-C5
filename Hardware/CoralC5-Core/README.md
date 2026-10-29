# CoralC5-Core

Core B1 保存 STM32C5A3VGT6 最小系统、电源、USB 和用户输入输出，通过 J13 金手指连接 Expansion 或 Motor。
用 KiCad 10 打开 [工程](CoralC5-Core.kicad_pro)。

## 设计与资源

| 项目 | 当前设计 |
| --- | --- |
| MCU 与时钟 | STM32C5A3VGT6、24 MHz HSE；PH0／PH1 仅接本板晶振；没有外部 LSE |
| 电源 | AP63203 生成 +3V3；USB 5 V 经 D2 接 +5V_SYS；JP1 已移除 |
| USB 数据 | USBLC6 ESD，R3／R4 均为 0R，保留原 0603 封装与布线 |
| 操作与指示 | SW1 RESET、SW2 PH2／BOOT0、SW5 PD2／USER；D3 黄绿色电源灯，D4 红色用户灯由 PE3 高电平点亮 |
| PCB | 双层、名义板厚 1.60 mm；Streamline 70.00 × 51.45 mm 板形 |
| 资源 | [4 页原理图 PDF](docs/CoralC5-Core_Schematic.pdf)、[BOM](docs/BOM.csv)、本地符号、封装和模型 |

USB 的 0R 是已确认的设计约定，不能按早期记录改回 22 Ω。
[DS15137 Rev3](../Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf) 表 71 注 2 说明 USB 驱动已包含片内匹配阻抗。
Y2、C19／C20、R45～R48 已移除，PC14／PC15 直接引出。
接口铜面与 NC 位置统一查 [C5-EDGE-3 说明](../Shared/interface.md)。

![Core 已有设计渲染，非实物照片](docs/placement_top.png)

图中 MCU 为 −45° 摆放，电源与 USB 位于右侧，左侧为珊瑚 Logo。
初始分区参考 [H562 公开照片](https://stm32world.com/wiki/Streamline_MCU_STM32H562)，实际电路保留本项目的 AP63203 降压设计。
Logo 来源、转换和署名见 [branding](../Shared/branding/README.md)。
预览是已提交快照，最新布局和走线以 PCB 为准。

## 调试与装配

Core 已移除 TP1～TP4，没有独立四针 SWD 座。
通过底板的 SWD 接口或按触点表引出调试网络，步骤见 [固件指南](../../Firmware/README.md#swd-接线和烧录)。
USB 供电仅按低负载调试用途设计，插拔核心板前断开所有电源。

三个按钮使用 SD-1107 两脚贴片参考封装，图纸本体 6.10 × 3.60 mm、高 2.50 mm、推荐焊盘中心距 7.90 mm。
焊接前核对实际按键脚距与常开形式。
按钮模型为通用包络，模型绑定不等于机械验收。

复制工程时同时保留本地库、`Models/`、库表和 `CoralC5-Core.kicad_dru`。
本项目过孔与孔距设置及其制造条件见 [打样规则](docs/fabrication_rules.md)。
规则依据具有工艺适用范围，不能代替实际订单的能力确认。

## 检查状态

2026-10-29 重跑原生 ERC、填铜 DRC 和原理图一致性均无违规，详细结果统一见 [验证与待办](../../docs/validation.md)。
C7 的 2.2 µF／6.3 V 标注仍需按 VCAP 要求改选器件，DRC 全零不代表器件规格或实板性能已通过。
历史 USB-C 焊盘圆角、B49 接地和重叠线段处理保留在 [PCB 复查记录](docs/pcb_review.md)。

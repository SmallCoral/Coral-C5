# CoralC5-Core

用 KiCad 10 打开 CoralC5-Core.kicad_pro。本板保留 STM32C5A3VGT6 最小系统、24MHz 与 32.768kHz 晶体、独立 3.3V 降压、USB-C、复位与 BOOT、用户按键和两颗 LED，通过 J13 金手指插入 Expansion。

板形与接点直接沿用固定版本的 Streamline SL_BOARD，外框为 70.00×51.45mm。当前摆放参照 [H562 实物照片](https://stm32world.com/wiki/Streamline_MCU_STM32H562)，MCU 沿用用户调整的 −45° 方向，移到板中上部。RESET 和 BOOT 竖放在左上，24MHz 晶体在主控左上，LSE 晶体在上方，VREF 滤波集中在左侧，五颗 VDD 去耦分别靠近对应电源脚，VCAP 电容留在下方。右上安排 LED 与降压电源，USB-C、ESD 和供电二极管位于右侧。

照片中的 H562 使用 AMS1117，我们保留 AP63203 与电感，电源区按降压回路集中摆放。D3 是黄绿色电源灯，D4 是红色用户灯，PE3 高电平点亮。SW1、SW2、SW5 已统一改为两脚 3×6×2.5 贴片款，按 SD-1107 图纸绘制，实际本体 6.1×3.6mm，需与现有按键脚距核对。照片用于估计功能区域，具体走线和晶体回路仍需后续布局布线时复核。

四线 XH SWD 座放在 Expansion，本板 TP1 至 TP4 仍可用于单独调试，依次为 3V3／VTref、SWDIO、SWCLK、GND。BOOT0 保留 C5A3 的 PH2，PC13 遵守 LSE 相关勘误要求。R45 至 R48 默认不装，用来隔离四个晶体引脚与金手指。

本板有四页原理图，见 [电路 PDF](docs/CoralC5-Core_Schematic.pdf)，元件清单在 [BOM.csv](docs/BOM.csv)。全部 50 个采购或可选装配位号绑定了本地模型，四个零欧连接电阻默认不装，三个开关模型为标明来源的通用外形。金手指和四个测试点不需要采购模型。

![Core 初步摆放](docs/placement_top.png)

2026 年 10 月 19 日清理后重新检查，ERC 为 3 个错误、2 个警告，涉及 J2 的 D+ 和 U2 的 FB 连接，PCB 与原理图有 4 个网络一致性问题。原理图与 PCB 保持清理前的内容，恢复完整符号库后复测仍得到同样结果，旧的零错误记录已替换。PCB 尚未布线，有 212 个未连接项；J2 的四处定位孔到铜距离约 0.1944mm，未达到当前 0.25mm 规则，需制板前处理。详细约定及两板间的供电、接口差异见 [共同说明](../Shared/interface.md)，当前文件不作为制板发布版。

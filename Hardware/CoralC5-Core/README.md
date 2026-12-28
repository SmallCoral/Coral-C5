# CoralC5-Core B1

[KiCad 工程](CoralC5-Core.kicad_pro) · [主原理图](CoralC5-Core.kicad_sch) · [PCB](CoralC5-Core.kicad_pcb) · [98 触点表](../Shared/interface.csv) · [BOM](../../outputs/README.md#core-b1) · [固件](../../Firmware/README.md)

STM32C5A3VGT6，LQFP100。板上有 24 MHz HSE、独立 3.3 V 降压、USB-C、复位、启动选择、USER 和两颗指示灯。外框 70.00 × 51.45 mm。独立运行可用 USB-C 轻载供电，也可以通过 J13 插入 [Expansion B4-S](../CoralC5-Expansion/README.md) 或 [Motor M2.8P2](../CoralC5-Motor/README.md)。

[![Core 元件面位置参考](docs/placement_top.png)](CoralC5-Core.kicad_pcb)

## 使用

| 板上标识 | 用法 |
| --- | --- |
| J2 | USB-C，经 D2 向五伏母线供电，U2 产生 3.3 V。[电源与 USB 图](02_Power_USB.kicad_sch)中 R3、R4 是 PA11 / PA12 的 0 Ω 跳线 |
| D3、D4 | D3 黄绿色电源灯，D4 红色用户灯。D4 由 PE3 高电平点亮。[焊接方向图](../../outputs/led-soldering-2026-11-05/Core_LED_焊接方向.png) |
| SW1、SW2、SW5 | RESET、BOOT0（PH2）、USER（PD2，低有效）。[按键示例](../../Firmware/README.md#core-按键示例)每次按下 SW5 切换 D4 |
| J13 | 断电插拔，和底板 J14 配套。自定义 [C5-EDGE-3](../Shared/interface.md) 触点，禁止插到电脑 PCIe 槽 |
| 调试 | 单板可用 [USB DFU](../../Firmware/README.md#usb-dfu-烧录)。板上无独立 SWD 座，搭配底板时使用 Expansion CN4 或 Motor J8 |

[主控](03_MCU.kicad_sch)的 PH0、PH1 用于 HSE，没有外部 LSE。PC14、PC15 直接连到金手指 A16、A15。[接口页](04_Interface.kicad_sch)的 A13、A14、B45、B46 空置。使用 Expansion 的 USB 数据口前，先断开 Core 的 R3、R4，避免两个接口并联。

## 装配注意事项

**C7 的耐压标注需复核。** [现有原理图](03_MCU.kicad_sch)标为 2.2 µF / 6.3 V X7R。[ST DS15137 Rev 3，第 63 页](https://www.st.com/resource/en/datasheet/stm32c5a3vg.pdf#page=63)要求 VCAP 外接 2.2 µF、额定耐压至少 10 V、3 MHz 时 ESR 小于 20 mΩ。复刻时按完整料号核对这三项和焊盘尺寸。已有样板能运行程序，不能据此确认电容符合规格。

复制工程时保留 [KiCad 规则](CoralC5-Core.kicad_dru)。[打样间距](docs/fabrication_rules.md)按双层 FR4 和 1 oz 外层铜设置。金手指镀层、倒角和插槽配合另按板厂工艺确认。三板静态检查与实测范围见[结项检查](../../docs/validation.md)。

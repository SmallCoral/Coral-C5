# Motor M2.8P2 电源与接口

本页按板端连接器的焊盘号列出信号。TX、RX 均从 Core 方向命名，NC 表示原理图未连接。查 MCU 端口、定时器、通道和复用编号请用 [39 路功能分配](functional-pinout.csv)，查核心板触点请用 [interface.csv](../../Shared/interface.csv)。

## 电源输入勘误

**以元件面朝上、XT60PW-M 插口朝左为准。** 2026-12-19 已同步[电源图](../02_Power.kicad_sch)、[本地符号](../Motor.kicad_sym)和 [PCB](../CoralC5-Motor.kicad_pcb)。不能用旧版 PDF 或从插合面看到的左右顺序接线。

| 本板位置 | J1 焊盘 | 极性 | 断电时应导通到 |
| --- | --- | --- | --- |
| 上方圆形焊盘 | 2 | + | 保险丝 F1 的 1 脚，BAT+ |
| 下方圆角方形焊盘 | 1 | − | GND，例如 C1 的 2 脚 |

拔下所有电源和线束，用万用表核对上表两条通路，确认正负极之间没有持续短路。另查线束与插座壳体的正负号。**旧板可能接反，修正版不得串接旧版反极性 Transfer 转接板。** 实物与接线不一致时停止上电。

[AMASS XT60PW 产品图](https://www.china-amass.com/biao/289.html)及 [XT60PW 规格书 V1.2，第 2 页](https://www.triopak.fi/files/product/Amass/XT60PW%20SPEC.pdf#page=2)用于核对公座外形、7.2 mm 脚距和安装方向。焊盘编号按[本地封装](../Motor.pretty/AMASS_XT60PW-M_1x02_P7.20mm_Horizontal.kicad_mod)和项目约定。图纸、网表和制板文件均已核查，尚未测量实物。

## 电源分配

| 路径 | 负载及限制 |
| --- | --- |
| 输入经 F1、Q1/Q2 至 VM | 两个轮驱动、J23 和两路降压。J10 只控制轮驱动使能，不能切断 VM 或步进电源 |
| U1 AP64500 → V5_EXT | 经 D3 送 Core，另供灰度、U7 和荔枝派电源口 J25 |
| U6 AP64500 → V5_CAM | 经 U10 送 MaixCAM2，经 U16 送 Action 4 电源口 J28 |
| U7 AP2112K → V3V3_EXT | TFT 和 HC-08 的独立电源，与 Core 的三伏三分开 |
| Core 3.3 V → V3V3 | 编码器、逻辑和调试参考等。Core 全部外接负载合计预算为 100 mA |

来源方案采用 12 V / 12.5 A 适配器，两路 5 V 负载分别按 4.2 A 和 4.0 A 估算。预算没有覆盖所有启动、再生及温升条件，本次没有实测板级持续输出能力。

## 轮驱动和调试

[左电气组 J4](../04_Left_Motor.kicad_sch) 和 [右电气组 J6](../05_Right_Motor.kicad_sch) 均为六针 XH 2.50 mm。按插座 1 脚标记核对线束，勿按照片方向或线色猜测。

| 针号 | J4、J6 信号 |
| --- | --- |
| 1 | 电机 OUT2 |
| 2 | 编码器电源，来自 Core 3.3 V |
| 3、4 | 编码器 A、B |
| 5 | 编码器 GND |
| 6 | 电机 OUT1 |

OUT1 和 OUT2 都是 H 桥输出。来源项目于 2026-11-17 记录的实车线束为 **J6 接左轮、J4 接右轮**，与电气组名相反。该车的灰度线束也与 J20 的通道顺序相反。移植前逐车核对左右、计数方向和探头顺序。

- J10 的 1 脚经 R6 接 MCU 请求，2 脚接 MOTOR_RUN。拔帽后由 R7 下拉。J10 不能代替总开关。
- J8 为四针 SWD，针序见[固件指南](../../../Firmware/README.md#swd-接线和烧录)。J14 的 A12 在 Motor 上悬空，本版没有 J9 复位引出。

## 外接模块

| 接口 | 板端连接 |
| --- | --- |
| [J15 HC-08](../09_Bluetooth_Stepper.kicad_sch) | 1 至 4 为 V3V3_EXT、GND、BT_TX、BT_RX |
| [J17 TFT、SW2～SW5](../07_TFT_Buttons.kicad_sch) | J17 从 1 至 8 为 GND、V3V3_EXT、SCK、MOSI、RES、DC、CS、BL。四个按键为独立输入 |
| [J20、J21 灰度](../08_Grayscale_Cameras.kicad_sch) | J20 的 1 至 8 对应电气通道 CH1 至 CH8。J21 的 1、2 为 GND、V5_EXT |
| [J23 一体步进驱动](../09_Bluetooth_Stepper.kicad_sch) | 1、2 为 VM、GND，3 至 6 为 NC，7、8 为 STEP_UART_TX、STEP_UART_RX。使用 TTL 串口，无独立 MCU 断电开关 |
| [J18、J25 荔枝派 4A](../10_Lichee_Interface.kicad_sch) | J18 的 3、4 为 GND，11 经 U12 接 Core TX，12 经 U11 接 Core RX，其余为 NC。J25 为 U8 控制的 5 V Type-C 供电口 |
| [J19 MaixCAM2](../08_Grayscale_Cameras.kicad_sch) | 1 至 6 为 GND、受保护的 5 V、NC、NC、VIDEO_RX、VIDEO_TX。没有独立防反灌或串口掉电隔离，避免与带电的 USB VBUS 并接 |
| [J28 Action 4](../06_Module_Power.kicad_sch) | U16 控制的 5 V Type-C 供电口。J25、J28 都没有 USB 数据通道 |

其他接口沿用 2026-12-13 的网表与 PCB 核对结果。来源工程 `c5-car` 提交 `ba8ea08` 的 `Documentation/reference/motor-interface.md`、`Documentation/reference/m2-interfaces.md` 和 Transfer 说明记录了旧板线束及极性问题。本次[复查](../../../docs/validation.md#三板复查)中，网表变化仅涉及 J1 的两个引脚。

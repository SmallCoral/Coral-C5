# CoralC5-Motor M2.8P2

[KiCad 工程](CoralC5-Motor.kicad_pro) · [主原理图](CoralC5-Motor.kicad_sch) · [PCB](CoralC5-Motor.kicad_pcb) · [板端接口](docs/interfaces.md) · [39 路功能分配](docs/functional-pinout.csv) · [采购表](docs/bom/README.md)

通过 J14 接入 Core。两路 DRV8874 驱动车轮，配套编码器、电流反馈、TFT、四个按键、八路灰度、蓝牙、串口步进和视觉模块接口。

整车控制程序、视觉识别和装配照片见 [c5-car 小车项目](https://github.com/SmallCoral/c5-car)。该项目保留了比赛时的旧版 Motor，接线前请核对下方的 J1 极性。

## 上电前

**先查 J1。** 元件面向上、XT60PW-M 插口朝左时，正极在上（2 脚，经 F1），负极在下（1 脚，GND）。2026-12-19 修正了极性，旧板、旧线束和反极性转接板不能直接沿用。断电按[实物核对表](docs/interfaces.md#电源输入勘误)测通断。

- [电源图](02_Power.kicad_sch)中两路 AP64500 分别供外设与相机。J10 只控制轮驱动使能，步进电源和 VM 仍可能带电。
- 插入核心板前核对 [J13 / J14 触点方向](../Shared/interface.md)，拔下所有外接电源。J8 是四线 SWD 座，见[接线表](../../Firmware/README.md#swd-接线和烧录)。
- 接线按[接口表](docs/interfaces.md)查板端焊盘号，再按[功能分配](docs/functional-pinout.csv)查 Core 触点、GPIO、定时器及复用功能。其他项目的左右轮方向和灰度线束不能直接套用。

## 装配和复核

10 页原理图，142 个实体位号。PCB 有 146 个封装，其中 H3～H6 是仅在 PCB 上的 M3 安装孔。H1、H2 用于 TFT。装配前核实[外形和模型](Models/README.md)、[原厂资料](docs/sources/README.md)及[备料表限制](docs/bom/README.md)。

三板的 KiCad 检查结果和 [Motor 基准差异](../../docs/validation.md#motor-基准差异)均已记录。旧校验器依赖的 PDF 和基线网表保留在 `docs/`，其中的 J1 极性已经过时。接线、制板使用本页顶部的源工程。未实测本版插座极性、整车带载、堵转保护、回生或温升。

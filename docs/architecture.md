# 系统架构

Expansion B3 独立运行。Core 通过自定义 C5-EDGE-3 接入 Motor。两颗主控型号相同，时钟、按键和外设分配不同。

```mermaid
flowchart LR
    C["Core B1 · STM32C5A3VGT6"] --- J["C5-EDGE-3 · 98 触点"]
    E["Expansion B3 · STM32C5A3VGT6"] --- P["双网口、无线、存储、USB、CAN FD、LIN"]
    J --- M["Motor M2.8P2 · 小车底板"]
```

## 模块分工

| 工程 | 主控与外设 | 接口依据 |
| --- | --- | --- |
| [Core](../Hardware/CoralC5-Core/README.md) | STM32C5A3VGT6、24 MHz HSE、USB-C、启动、复位、按键和 LED | [98 触点](../Hardware/Shared/interface.csv) |
| [Expansion](../Hardware/CoralC5-Expansion/README.md) | 48 MHz HSE、32.768 kHz LSE、LAN8742A、LAN8651、S3、microSD、CAN FD、LIN、USB-C 和外接调试 | [外设端口](../Hardware/CoralC5-Expansion/README.md#板载接口) · [参考设计差异](mb2310b.md) |
| [Motor](../Hardware/CoralC5-Motor/README.md) | 两路 DRV8874 和编码器、ADC 电流反馈、TFT 与按键、八路灰度。HC-08、MaixCAM2、步进驱动和荔枝派分别使用独立串口 | [板端接口](../Hardware/CoralC5-Motor/docs/interfaces.md) · [功能分配](../Hardware/CoralC5-Motor/docs/functional-pinout.csv) |

例如，Expansion 用 SPI3 接 microSD，Motor 用 SPI3 驱动 TFT，应分别配置片选和复用功能。[当前固件](../Firmware/README.md) 没有自动识别底板或初始化这些外设。

## 供电路径

- **Core + Motor** 使用两路 AP64500。A 路通过 D3 给 Core 供电，B 路供相机设备。轮驱动和步进驱动使用 VM。J1 存在输入极性勘误，详见[电源与接口](../Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)。
- **Expansion B3** 从 J1 输入稳压 12 V，分两级转换到 5 V 与 3.3 V。JP5 只测主控支路。详见[预算和跳帽](../Hardware/CoralC5-Expansion/README.md#供电预算)。旧 B1 PCB 使用 5 V 输入，不可接 12 V。
- **Core USB 调试** 由 USB_VBUS 经 D2 送 +5V_SYS，再由 Core U2 降压。USB 仅按低负载调试用途设计。

插拔 Core 前断开底板主电源和 USB。各板的 3.3 V 稳压输出不能并联。元件额定值和设计预算均不能代替整板负载测试。

## 机械与资源

Core 沿用 Streamline 的板形和触点几何，电气针序已自定义。板厚、触点方向与插槽尺寸见[机械约定](../Hardware/Shared/interface.md#机械约定)。Core 和 Motor 为双层，名义板厚 1.6 mm。Expansion B3 的 [CN4 调试口](../Hardware/CoralC5-Expansion/README.md#cn4-调试口)采用 XH 2.50 mm 四针 SWD 座。原理图与 PCB 已同步移除 CN11、CN12，保留 CN22 供 LIN 外部供电。板框和布线尚未完成。

三套工程随附本地符号、封装和模型。部分模型只表示通用外形，不能据此判断实物间隙。Motor 的安装孔位号和封装关联仍需复核，见[当前失败项](validation.md#motor-m28p2)。

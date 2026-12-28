# 系统架构

Core B1 上只有一颗 STM32C5A3VGT6。底板通过 J14 接入 Core 的 J13。两块底板共用同一组物理触点，各自决定外设用途。更换底板时先断电，再核对固件的引脚配置。

| 组合 | 电源路径 | 逻辑与数据 |
| --- | --- | --- |
| [独立 Core](../Hardware/CoralC5-Core/README.md) | J2 USB-C → D2 → Core 五伏母线 → U2 → 3.3 V | 24 MHz HSE、复位、启动选择、USB、USER、D4 |
| [Core + Expansion](../Hardware/CoralC5-Expansion/README.md) | J2 直流经 U2 降压，或 CN13 USB 供电。SW6 选源后，系统五伏经 D1 送 Core，U6 单独供底板 3.3 V | RMII 百兆网、SPI3 单对以太网、SPI2 存储、ESP32-S3、CAN FD、LIN 和两组 2×19 排针 |
| [Core + Motor](../Hardware/CoralC5-Motor/README.md) | J1 → F1 → VM。两路 AP64500 分别供外设与相机。V5_EXT 经 D3 送 Core | 两路轮驱动与编码器、灰度、TFT、蓝牙、串口步进和视觉接口 |

## 接口与电源域

[触点表](../Hardware/Shared/interface.csv)的 `net` 表示 Core 侧网络。比如 J13.A2 接 PA2，而 B4-S 网口的 MDIO 实际使用 PE12。配置外设时，应从[底板的外设分配](../Hardware/CoralC5-Expansion/README.md#板载接口)或 [Motor 功能表](../Hardware/CoralC5-Motor/docs/functional-pinout.csv)反查，不能照用历史用途列。

- Core 经 A48、B48 从底板获得五伏。A47、B47 是 Core 的 3.3 V，底板上的独立三伏三稳压输出不得与它并联。
- 由外置调试器读取目标电压参考。两个四针 SWD 座均不带 NRST。Core 的 USER 与 Expansion 的 USER 使用不同 GPIO。
- Expansion 的 USB-C 默认只供电。要使用它的数据通道，先核对[两个 USB 口的跳线](../Hardware/CoralC5-Expansion/README.md#接口与排针)，避免把相同数据线接到两台主机。

## 固件边界

[Core 示例](../Firmware/README.md)和 [Expansion V4](../Firmware/Expansion/README.md)各自从 `0x08000000` 启动，烧录其中一份会替换另一份。V4 使用固定网络参数和测试用串口协议。完整板载外设清单、软件实现和实板验证范围分别见[用板手册](README.md)、[固件入口](../Firmware/README.md)与[结项检查](validation.md)。

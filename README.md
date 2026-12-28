<img src="Hardware/Shared/branding/coral-logo.svg" alt="SmallCoral" width="84" align="right">

# Coral-C5

**项目已结项 · 2026-12-28**

一块 STM32C5A3VGT6 核心板，两块可替换的底板。Core 可独立运行按键与 LED 示例。插入 Expansion 可复现网口和 ESP32-S3 串口联调，插入 Motor 可接入双轮驱动和车载模块。

[使用与装配](docs/README.md) · [固件与烧录](Firmware/README.md) · [BOM 和取料](outputs/README.md) · [实测记录](outputs/Expansion-Bench-20261226/README.md) · [结项检查](docs/validation.md)

| 板卡 | KiCad 10 工程 | 已验证的范围 |
| --- | --- | --- |
| [Core B1](Hardware/CoralC5-Core/README.md) | [打开 Core](Hardware/CoralC5-Core/CoralC5-Core.kicad_pro) | USB DFU 下载及 USER 切换 D4 有实板记录 |
| [Expansion B4-S](Hardware/CoralC5-Expansion/README.md) | [打开 Expansion](Hardware/CoralC5-Expansion/CoralC5-Expansion.kicad_pro) | USB / DC 选源、四线 J-Link、LD1～LD3、PB14、百兆网口和 ESP32-S3 ROM 串口 |
| [Motor M2.8P2](Hardware/CoralC5-Motor/README.md) | [打开 Motor](Hardware/CoralC5-Motor/CoralC5-Motor.kicad_pro) | J1 极性与 PCB 连通性已核对。整车和带载性能未实测 |

三板的 KiCad ERC、DRC、未连接和原理图一致性检查均为零项。Motor 的[旧基准检查](docs/validation.md#motor-基准差异)仍报告四项差异。仓库提供两套独立示例，未实现整车控制或 ESP32 无线烧录。

## 先跑起来

1. 下载完整仓库，用上表中的工程打开原理图和 PCB。板内符号、封装、模型和规则文件需要一起保留。
2. 单独使用 Core 时，烧录 [USER 示例](Firmware/README.md#core-按键示例)。使用 Expansion 时，断电将 J13 插入 J14，SW6 拨到 USB，接底板顶部 CN13 和 [CN4 调试器](Hardware/CoralC5-Expansion/README.md#cn4-调试口)。
3. 用 [Expansion V4](Firmware/Expansion/README.md) 检查三灯循环。将 J3 直连电脑的有线网卡，电脑地址设为 `192.168.0.3/24`，执行 `ping -4 192.168.0.32`。这一步无需接 ESP32 跳线。

## 上电前核对

- **J13 / J14 只适配自定义 [C5-EDGE-3](Hardware/Shared/interface.md)。禁止插入计算机 PCIe 插槽。** 插拔核心板或改跳线前断开全部电源和调试器。
- **Expansion B4-S** 的 J2 使用稳压 12 V、内正外负。旧 B1 禁接 12 V。装配前核对 [Q2～Q5 的型号和方向](outputs/Expansion-DC-20261226/README.md)。
- **Motor 新旧版极性相反。** 当前 J1 的 2 脚为正，1 脚接地。先按[断电核对表](Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)检查插座和线束。
- **复刻 Core** 前核对 [C7 的耐压与 ESR](Hardware/CoralC5-Core/README.md#装配注意事项)。现有设计标注的耐压低于 ST 要求。

本项目未为原创硬件和应用指定统一许可证。厂商资料、软件包、元件库及 Logo 的使用条件见[第三方来源](THIRD_PARTY.md)。

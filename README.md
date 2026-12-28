<p align="center">
  <img src="Hardware/Shared/branding/coral-logo.svg" width="72" alt="SmallCoral">
</p>

<h1 align="center">Coral-C5</h1>

<p align="center"><strong>STM32C5A3VGT6 模块化开发平台</strong></p>

<p align="center">
  <a href="#快速开始">快速开始</a> ·
  <a href="docs/README.md">手册</a> ·
  <a href="Firmware/README.md">固件</a> ·
  <a href="outputs/README.md">BOM</a> ·
  <a href="docs/validation.md">验证记录</a>
</p>

<table>
  <tr>
    <td align="center" valign="bottom" width="33%">
      <a href="docs/images/core-3d.png"><img src="docs/images/core-3d.png" width="100%" alt="Core B1 核心板 3D 渲染图，前沿是 98 触点金手指"></a><br>
      <a href="Hardware/CoralC5-Core/README.md"><strong>Core</strong></a><br>
      <sub>70 × 51.45</sub>
    </td>
    <td align="center" valign="bottom" width="33%">
      <a href="docs/images/expansion-3d.png"><img src="docs/images/expansion-3d.png" width="100%" alt="Expansion B4-S 通信底板 3D 渲染图，左侧为 ESP32-S3，前沿为网口和 microSD 卡座"></a><br>
      <a href="Hardware/CoralC5-Expansion/README.md"><strong>Expansion</strong></a><br>
      <sub>90 × 82</sub>
    </td>
    <td align="center" valign="bottom" width="33%">
      <a href="docs/images/motor-3d.png"><img src="docs/images/motor-3d.png" width="100%" alt="Motor M2.8P2 双轮驱动底板 3D 渲染图，左侧为 XT60 电源座，前沿为四个按键"></a><br>
      <a href="Hardware/CoralC5-Motor/README.md"><strong>Motor</strong></a><br>
      <sub>100 × 100</sub>
    </td>
  </tr>
</table>

<p align="center"><sub>板框尺寸（mm） · 各图独立缩放 · 点击查看 3D 原图</sub></p>

**Core** 核心板可通过 USB-C 独立运行。插上 **Expansion** 通信底板，可以调试以太网和串口。换成 **Motor** 电机底板，同一块核心板就能用于[双轮循线小车](https://github.com/SmallCoral/c5-car)。两块底板共用 [98 触点金手指接口](Hardware/Shared/interface.md)，外设引脚按底板分配。

仓库包含三套 [KiCad 硬件设计](Hardware/)、两份 [STM32 示例固件](Firmware/README.md)，以及配套的[物料清单、装配图和实测记录](outputs/README.md)。

## 硬件一览

| 板卡 | 板载资源 | 设计文件 |
| --- | --- | --- |
| [Core B1](Hardware/CoralC5-Core/README.md) | 24 MHz 晶振、USB-C、独立 3.3 V 电源、启动与复位按键、用户按键和 LED | [KiCad 工程](Hardware/CoralC5-Core/CoralC5-Core.kicad_pro) · [金手指表](Hardware/Shared/interface.csv) |
| [Expansion B4-S](Hardware/CoralC5-Expansion/README.md) | 百兆以太网、10BASE-T1S、ESP32-S3、CAN FD、LIN、microSD、两组 2×19 排针 | [KiCad 工程](Hardware/CoralC5-Expansion/CoralC5-Expansion.kicad_pro) · [排针表](Hardware/CoralC5-Expansion/docs/header_pinout.csv) |
| [Motor M2.8P2](Hardware/CoralC5-Motor/README.md) | 双路 DRV8874、编码器与电流反馈、八路灰度、TFT、蓝牙和视觉模块接口 | [KiCad 工程](Hardware/CoralC5-Motor/CoralC5-Motor.kicad_pro) · [引脚表](Hardware/CoralC5-Motor/docs/functional-pinout.csv) |

> [!WARNING]
> Core 的 J13 使用自定义 **C5-EDGE-3** 针序，只能接配套底板的 J14。**严禁插入电脑 PCIe 插槽。** 插拔核心板、更换跳线或切换供电前，先断开全部电源和调试器。

## 快速开始

```sh
git -c core.longpaths=true clone https://github.com/SmallCoral/Coral-C5.git
cd Coral-C5
```

用 **KiCad 10** 打开对应的 `.kicad_pro` 即可查看原理图和 PCB。请保留工程内的符号、封装、模型和规则文件。

运行示例时，按手头的板卡选择下面一项。两份固件都从 STM32 的 `0x08000000` 启动，烧录其中一份会覆盖另一份。需要保留原程序时请先备份。

### Core · 用按键控制 LED

只需 Core 和一根支持数据传输的 USB-C 线。准备 CMake 3.30 或更高版本、Ninja 和 Arm GNU 工具链，在仓库根目录编译[按键示例](Firmware/STM32C5A3VGT6_cmake/main.c)。

```sh
cd Firmware/STM32C5A3VGT6_cmake
cmake --preset debug_GCC_STM32C5A3VGT6
cmake --build --preset debug_GCC_STM32C5A3VGT6
```

用 STM32CubeProgrammer 通过 [USB DFU](Firmware/README.md#usb-dfu-烧录) 烧录生成的 `STM32C5A3VGT6.elf`。启动后红色 D4 默认熄灭。按一次 Core 上的 **USER** 点亮，再按一次熄灭。

### Core + Expansion · 用网线直连电脑

准备 USB-C 供电线、四线 J-Link 和网线。可以直接使用[已验证的 V4 镜像](outputs/Expansion-Bench-20261226/bench.bin)，也可以[从源码构建](Firmware/Expansion/README.md#从源码构建)。

1. 断电插好 Core，将 SW6 拨到 **USB**，按 [CN4 针序](Hardware/CoralC5-Expansion/README.md#cn4-调试口)接好调试线。用底板顶部的 CN13 供电。
2. 按 [J-Link 烧录步骤](Firmware/Expansion/README.md#用-j-link-烧录)写入 V4。底板应循环显示 **LD1 → LD2 → LD3 → 全亮 → 全灭**。
3. 将 J3 直连电脑有线网卡，把这块网卡的 IPv4 地址设为 `192.168.0.3/24`。链路建立后，在电脑上执行 `ping -4 192.168.0.32`，应能收到来自板端的回复。

V4 只响应来自 `192.168.0.3` 的测试流量。网口测试无需连接 ESP32 跳线。要复现串口收发，请看 [ESP32-S3 接线与测试](Firmware/Expansion/README.md#复测-esp32-s3)。

### Core + Motor · 获取整车工程

[c5-car 最新版](https://github.com/SmallCoral/c5-car) 包含循线小车与钢球稳控装置的 STM32 固件、MaixCAM2 识别程序和整车照片。点击 GitHub 根目录中的 `c5-car @ …` 可查看本仓库固定的版本。

只看板卡设计可以跳过这一步。要下载固定版本，在 Coral-C5 根目录执行以下命令。

```sh
git -c core.longpaths=true submodule update --init -- c5-car
```

**小车项目保留了比赛时的旧版 Motor，J1 极性与本版相反。** 制板和接线请以[本版 Motor 工程及上电检查](Hardware/CoralC5-Motor/README.md#上电前)为准。

<details>
<summary>Windows 下的路径和换行提示</summary>

建议把仓库放在较短的路径下，例如 `C:/Dev/Coral-C5`。小车工程中的部分模型文件名较长。
首次检出后，Git 可能因换行符差异将旧版 Core 的部分文件标为已修改。用 `git -c core.longpaths=true -C c5-car diff --ignore-cr-at-eol` 检查是否还有其他未暂存的内容差异。

</details>

## 复刻与装配

- **Core** · 选料时先核对 [C7 的耐压与 ESR](Hardware/CoralC5-Core/README.md#装配注意事项)。现有图纸标注 6.3 V，ST 对这颗 VCAP 电容的要求是至少 10 V。
- **Expansion** · B4-S 的 J2 使用稳压 12 V 直流，内正外负。旧版 Expansion B1 禁接 12 V。焊接前核对 [Q2～Q5 的型号和方向](outputs/Expansion-DC-20261226/README.md)。
- **Motor** · 当前 J1 的 2 脚为正，1 脚接地，与旧版极性相反。接电前按[实物核对表](Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)检查插座和线束。

## 验证状态

项目于 **2026-12-28** 结项。[三板复查](docs/validation.md#三板复查)中，KiCad 的 ERC 和 DRC 均未发现违规、未连接项或图板差异。Motor 的旧版检查脚本仍报告[四项历史基准差异](docs/validation.md#motor-基准差异)。

- **Core** 已通过 USB DFU 下载和按键点灯测试。
- **Expansion** 已验证 USB / DC 切换、J-Link 烧录与调试、三灯循环、百兆全双工链路和 ESP32-S3 ROM 串口收发。两轮不同载荷长度的 ping [共发送 200 次，全部收到回复](outputs/Expansion-Bench-20261226/README.md)。
- 10BASE-T1S、CAN FD、LIN、microSD、无线通信和本版 Motor 整车带载**尚未实测**。本仓库的示例未实现 ESP32 无线烧录。

## 参与开发

修改底板前，先对照[系统架构](docs/architecture.md)和对应板卡的引脚表。硬件改动可按 [KiCad 检查步骤](Hardware/Shared/design_tools/README.md)在副本中复核。反馈问题时，请附上板卡版本、固件版本、供电方式、复现步骤和实际现象。

## 许可与致谢

原创硬件和应用代码暂未指定统一的开源许可证。感谢 ST、Espressif 和 CurrentMakers 提供的参考设计、软件包与元件库。第三方文件及 SmallCoral Logo 的来源和许可见[第三方声明](THIRD_PARTY.md)。

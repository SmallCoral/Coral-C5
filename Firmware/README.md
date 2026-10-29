# Coral-C5 固件

本目录保存 STM32C5A3VGT6 配置文件和生成的 CMake 工程。
当前 [main.c](STM32C5A3VGT6_cmake/main.c) 调用 `mx_system_init()`，成功后进入空循环，失败时返回 `-1`。
没有 LED 闪烁、串口输出、USB 枚举、网络、SD 文件系统或电机控制示例。

## 当前初始化范围

[mx_system.c](STM32C5A3VGT6_cmake/generated/hal/mx_system.c) 初始化 MPU、HAL、NVIC、ICACHE 和 RCC。
[mx_rcc.c](STM32C5A3VGT6_cmake/generated/hal/mx_rcc.c) 使用内部 HSI 作为 PSI 参考，配置 144 MHz 系统时钟。
这是源码中的配置值，尚无实板频率测量；Core 上的 24 MHz HSE 当前没有用于此初始化。
原有 `.ioc2` 的时钟设置仍保留 8 MHz HSE 输入值，与板上 24 MHz 晶体不同；重新生成前应校准该配置，不能直接沿用。
[HAL 配置](STM32C5A3VGT6_cmake/generated/hal/stm32c5xx_hal_conf.h) 中 GPIO、ETH、SPI、USART 模块均未启用。

| 路径 | 用途 |
| --- | --- |
| [STM32C5A3VGT6.ioc2](STM32C5A3VGT6.ioc2) | 原有主控配置文件，尚未按三板硬件完成外设接入 |
| [CMakePresets.json](STM32C5A3VGT6_cmake/CMakePresets.json) | Ninja、Debug preset 与输出目录 |
| [cmake/](STM32C5A3VGT6_cmake/cmake) | GCC 工具链、源文件、组件及编译选项 |
| [generated/](STM32C5A3VGT6_cmake/generated) | 生成的初始化代码 |
| [user_modifiable/](STM32C5A3VGT6_cmake/user_modifiable) | 启动代码、系统文件、链接脚本及生成基线 |
| [设备支持](STM32C5A3VGT6_cmake/stm32c5xx_dfp)、[HAL](STM32C5A3VGT6_cmake/stm32c5xx_drivers)、[CMSIS](STM32C5A3VGT6_cmake/arch/cmsis) | 随工程提交的厂商支持包 |

应用入口是工程根目录的 `main.c`，`user_modifiable/Application/` 中的 `.base@2.1.0` 文件是生成基线。
重新生成前保存应用修改，并检查生成差异。

## 编译

准备 CMake **3.30 或更高版本**、Ninja 和 Arm GNU 工具链。
现有工具链文件名为 `GCC.14.3.1.cmake`，实际调用 PATH 中的 `arm-none-eabi-gcc`、`arm-none-eabi-g++` 等程序，不会自动安装工具链或锁定其版本。

以下命令从**仓库根目录**执行。
先确认工具解析到预期版本，再进入固件工程。

```powershell
cmake --version
ninja --version
arm-none-eabi-gcc --version
cd Firmware/STM32C5A3VGT6_cmake
cmake --preset debug_GCC_STM32C5A3VGT6
cmake --build --preset debug_GCC_STM32C5A3VGT6
Test-Path build/debug_GCC_STM32C5A3VGT6/STM32C5A3VGT6.elf
```

构建成功后最后一条命令应返回 `True`。
产物为 `build/debug_GCC_STM32C5A3VGT6/STM32C5A3VGT6.elf`，工程未配置自动导出 HEX 或 BIN。
`build/` 和编译产物由根目录 `.gitignore` 排除。

2026-10-29 在提交 `7312a23` 的临时副本中，使用 CMake 4.4.4、Ninja 1.11.1、Arm GNU GCC 14.3.1 完成配置和全部 17 个构建步骤，生成 ELF。
本机默认 CMake 3.28.1 的配置尝试因版本不足失败；遇到同一提示，应调整 PATH 或用 `& '实际路径/cmake.exe'` 调用合格版本。
本次没有修改工程配置，也没有烧录硬件。

## SWD 接线和烧录

先完成 [硬件待办](../docs/validation.md) 中与所用底板相关的修正和上电检查。
Expansion 的 J12、Motor 的 J8 均为四针 XH 2.50 mm SWD 座。
按连接器焊盘编号接线，不能仅凭照片判断左右顺序。

| 针号 | 板端网络 | 调试器端 |
| --- | --- | --- |
| 1 | Core +3V3 | VTref，目标电平参考 |
| 2 | PA13 | SWDIO |
| 3 | PA14 | SWCLK |
| 4 | GND | GND |

VTref 是目标电压参考，连接前核对调试器定义，不能默认作为供电输出。
Core 无独立四针座，单独调试需按 [触点表](../Hardware/Shared/interface.csv) 引出对应网络。
四针座没有 NRST；需要复位线时，Expansion 可使用 TP5，Motor 可使用 J9.10。

安装 STM32CubeProgrammer，将 `STM32_Programmer_CLI` 放入 PATH。
下面的示例从**固件工程目录**执行，使用已生成 ELF 的地址信息。

```powershell
STM32_Programmer_CLI -c port=SWD -w build/debug_GCC_STM32C5A3VGT6/STM32C5A3VGT6.elf -v -rst
```

本次仅用 STM32CubeProgrammer 2.22.0 的 `--help` 核对了 `port=SWD`、ELF 下载、`-v` 和 `-rst` 参数，未连接调试器，**烧录与运行步骤尚未实机验证**。
成功下载后，当前程序也不会产生可见的功能演示。
仓库没有 USB DFU、USB CDC 或其他 USB 应用实现与验证记录。

## 接入外设前

Expansion 的 RMII、USART3、SPI3、USB、按键和 LED 端口统一查 [共享接口说明](../Hardware/Shared/interface.md#外设端口)。
Motor 的 PWM、方向、休眠、故障、电流采样和编码器端口统一查 [Motor 引脚表](../Hardware/CoralC5-Motor/README.md#接口和固件分配)。
两种底板复用了部分 GPIO，不能把两套端口功能同时套入一个无条件配置。
目前没有两种底板的自动识别或固件 profile。

实现电机控制时还需补齐上电默认关闭、唤醒等待、换向、停车及失联处理，并验证驱动反馈和实际负载。
修改后记录实际硬件版本、固件提交、工具版本与测试条件，不能用编译通过代替运行测试。
厂商许可证入口见 [第三方来源](../THIRD_PARTY.md)。

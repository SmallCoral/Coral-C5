# Coral-C5 固件

本目录保存 STM32C5A3VGT6 配置文件和生成的 CMake 工程。
当前 [main.c](STM32C5A3VGT6_cmake/main.c) 调用 `mx_system_init()`，成功后运行 Core USER 按键切换用户 LED 的示例，失败时返回 `-1`。
上电时红色 D4 熄灭，按下 SW5 USER 后切换一次亮灭；按下和松开均需稳定 30 ms，长按不连发。
该应用没有串口输出、USB 枚举、网络、SD 文件系统或电机控制功能。

SW5 按下时将 PD2 拉低，R49 为外部 10 kΩ 上拉；固件同时启用内部上拉。
PE3 通过 R51 驱动 D4，高电平点亮。引脚已与当前原理图网表、PCB 焊盘及 DS15137 的 LQFP100 引脚表核对。
消抖使用 HAL 毫秒时基，主循环通过 `__WFI()` 等待中断。

## 当前初始化范围

[mx_system.c](STM32C5A3VGT6_cmake/generated/hal/mx_system.c) 初始化 MPU、HAL、NVIC、ICACHE 和 RCC。
[mx_rcc.c](STM32C5A3VGT6_cmake/generated/hal/mx_rcc.c) 使用内部 HSI 作为 PSI 参考，配置 144 MHz 系统时钟。
这是源码中的配置值，尚无实板频率测量；Core 上的 24 MHz HSE 当前没有用于此初始化。
原有 `.ioc2` 的时钟设置仍保留 8 MHz HSE 输入值，与板上 24 MHz 晶体不同；重新生成前应校准该配置，不能直接沿用。
[HAL 配置](STM32C5A3VGT6_cmake/generated/hal/stm32c5xx_hal_conf.h) 中 GPIO、ETH、SPI、USART 模块均未启用。
按键和 LED 使用随工程提供的 LL GPIO，不需要重新生成 HAL 初始化代码。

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
同一目录自动生成 `STM32C5A3VGT6.elf`、`STM32C5A3VGT6.hex` 和 `STM32C5A3VGT6.bin`。
ELF 与 HEX 包含地址信息，BIN 的烧录起始地址为 `0x08000000`。
`build/` 和编译产物由根目录 `.gitignore` 排除。

### 2026-12-19 构建复核

用 CMake 4.3.1、Ninja 1.13.2 和 Arm GNU GCC 14.3.1 从待提交文件重新构建。17 步全部完成，ELF、HEX 和 6,176 字节的 BIN 均已生成。此次未烧录，也未运行底板测试。[三板复查](../docs/validation.md#三板复查)记录源码基线和工具版本。

### 2026-10-29 构建记录

2026-10-29 在提交 `7312a23` 的临时副本中，使用 CMake 4.4.4、Ninja 1.11.1、Arm GNU GCC 14.3.1 完成配置和全部 17 个构建步骤，生成 ELF。
当时本机默认 CMake 3.28.1 的配置尝试因版本不足失败；遇到同一提示，应调整 PATH 或用 `& '实际路径/cmake.exe'` 调用合格版本。
本次没有修改工程配置，也没有烧录硬件。

### 2026-12-13 构建复核

本轮合并仅涉及 Motor 硬件、配套资料与文档。当前固件在临时副本中重新构建，BIN 为 6176 字节，工具及命令见[验证记录](../docs/validation.md#固件与实测边界)。该产物未下载到实板。下面的实板记录只对应 2026-11-05 的 6256 字节版本。

### 2026-11-05 USER／LED 示例验证

源版本为 `18194b5` 加本次工作区固件修改；未运行原理图或 PCB 生成器。
KiCad CLI 10.0.6 新导出 Core 网表，确认 SW5／PD2／U1.83 和 D4／PE3／U1.2，与当前 PCB 和 DS15137 引脚表一致。

使用 CMake 4.3.1、Ninja 1.13.2、Arm GNU GCC 14.3.1 运行上面的配置及构建命令，全部 17 个步骤成功。
`arm-none-eabi-size build/debug_GCC_STM32C5A3VGT6/STM32C5A3VGT6.elf` 输出 text=6160、data=96、bss=1896；BIN 为 6256 字节。
当时的编译器解压在 `$HOME/Documents/Codex/tools/arm-gnu-14.3.rel1`，仅构建进程临时调整 PATH，没有修改全局环境。

另用桌面 GCC 15.2.0 在临时目录编译实际 `main.c`，替换 GPIO、毫秒时基及等待中断为模拟接口，9 项检查全部通过：
空闲熄灭、长按一次、连续两次、按下／松开抖动、短脉冲、短暂松开、32 位时基溢出、上电按住、初始化失败停止。
命令为 `gcc -std=c11 -Wall -Wextra -Werror button_led_test.c -o button_led_test.exe` 后执行该程序。
这证明消抖状态逻辑，不能代替实板按钮和 LED 的实际操作验收。
本次修改范围内的 `git diff --check -- Firmware README.md docs/validation.md` 通过。

STM32CubeProgrammer 2.23.0 的 `-l usb` 已实机列出一块 DFU 设备，`-c port=USB1` 可识别 STM32C59x/5A3。
随后使用同一工具通过 USB DFU 将 6256 字节的应用写入 `0x08000000`，输出 `Download verified successfully`，再启动应用。
烧录前读取该地址的前 16 字节均为 `FFFFFFFF`，本次只擦写应用所在的 sector 0。
用户于当日现场确认：第一次按 USER，D4 点亮；松开后第二次按 USER，D4 熄灭。
这是用户操作反馈；没有示波器测量，也没有验证其他外设。

## USB DFU 烧录

2026-11-05 已用 STM32CubeProgrammer 2.23.0 在当前 Core 实板完成 USB DFU 下载、回读校验与启动。
在芯片已经进入 ROM DFU、`STM32_Programmer_CLI -l usb` 可列出 `USB1` 的前提下，从固件工程目录执行：

```powershell
STM32_Programmer_CLI -c port=USB1 -w build/debug_GCC_STM32C5A3VGT6/STM32C5A3VGT6.elf -v
STM32_Programmer_CLI -c port=USB1 -g 0x08000000
```

本机程序路径为 `C:/Program Files/STMicroelectronics/STM32Cube/STM32CubeProgrammer/bin/STM32_Programmer_CLI.exe`。
下载后由应用接管芯片；本示例没有 USB 设备功能，不会继续作为应用 USB 设备枚举。

## SWD 接线和烧录

先完成[硬件待办](../docs/validation.md)中与所用底板相关的修正。Motor 须另查 [J1 极性勘误](../Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)。
Expansion B4-S 通过 J14 接入 Core，调试器接 [CN4 四针 SWD 座](../Hardware/CoralC5-Expansion/README.md#cn4-调试口)。CN4 不带 NRST，复位可使用 SW2。[三板复查](../docs/validation.md#三板复查)中 B4-S 的 DRC 和未连接均为 0。尚未在实板上通过 CN4 验证烧录。

以下针序适用于 Expansion B4-S 的 CN4、Motor 的 J8 和历史 Expansion B1/B2 的 J12。三者均为 XH 2.50 mm，按焊盘编号接线。

| 针号 | 板端网络 | 调试器端 |
| --- | --- | --- |
| 1 | Core +3V3 | VTref，目标电平参考 |
| 2 | PA13 | SWDIO |
| 3 | PA14 | SWCLK |
| 4 | GND | GND |

VTref 是目标电压参考，连接前核对调试器定义，不能默认作为供电输出。
Core 无独立四针座，单独调试需按 [触点表](../Hardware/Shared/interface.csv) 引出对应网络。
四针座没有 NRST。Motor M2.8P2 的 J14.A12 未连接，旧版 J9.10 已取消。

安装 STM32CubeProgrammer，将 `STM32_Programmer_CLI` 放入 PATH。
下面的示例从**固件工程目录**执行，使用已生成 ELF 的地址信息。

```powershell
STM32_Programmer_CLI -c port=SWD -w build/debug_GCC_STM32C5A3VGT6/STM32C5A3VGT6.elf -v -rst
```

此前仅用 STM32CubeProgrammer 2.22.0 的 `--help` 核对了 `port=SWD`、ELF 下载、`-v` 和 `-rst` 参数，未连接调试器，**烧录与运行步骤尚未实机验证**。
成功下载并正常启动后，使用 Core 上的 USER 按钮切换红色 D4。
固件没有 USB DFU、USB CDC 或其他 USB 应用实现；芯片 ROM 的 USB DFU 下载功能独立于本应用。

## 接入外设前

Expansion B4-S 通过 J14 接入 Core。24 MHz HSE 位于 Core，当前固件使用内部 HSI。Core 的 USER 键接 PD2。[底板 USER 键](../Hardware/CoralC5-Expansion/README.md#板载接口)默认经 R50 接 PB8，R57 为 PC13 选装位。Core 固件验证不覆盖底板外设。
Motor M2.8P2 的轮驱动、编码器、显示、灰度和串口分配查 [39 路功能表](../Hardware/CoralC5-Motor/docs/functional-pinout.csv)。查线束方向、轮驱动使能和模块供电请看[板端接口](../Hardware/CoralC5-Motor/docs/interfaces.md)。
两种方案复用部分 GPIO，目前未实现自动识别或分别配置。

实现电机控制时还需补齐上电默认关闭、唤醒等待、换向、停车及失联处理，并验证驱动反馈和实际负载。
修改后记录实际硬件版本、固件提交、工具版本与测试条件，不能用编译通过代替运行测试。
厂商许可证入口见 [第三方来源](../THIRD_PARTY.md)。

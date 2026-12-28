# STM32C5A3VGT6 固件

| 目标 | 入口 | 启动后应看到 |
| --- | --- | --- |
| Core 独立使用 | [USER 示例](STM32C5A3VGT6_cmake/main.c) | 红色 D4 初始熄灭，每次按下 Core 的 USER 切换一次 |
| Core 插入 Expansion B4-S | [V4 联调固件、镜像与操作步骤](Expansion/README.md) | 底板三灯循环，J3 尝试自动协商。ESP32 测试需额外接线和命令 |

两套程序都写入 STM32 的应用起始地址 `0x08000000`，烧录前请备份需要保留的程序。实板记录及未测试项见[结项检查](../docs/validation.md)。

Motor 的[整车控制固件和构建说明](https://github.com/SmallCoral/c5-car/tree/main/Firmware)由 `c5-car` 项目维护。比赛用板与当前版本的 J1 极性不同，接线前请看[本版 Motor 上电检查](../Hardware/CoralC5-Motor/README.md#上电前)。

## Core 按键示例

Core SW5 按下时将 PD2 拉低，R49 提供外部上拉，固件同时启用内部上拉。PE3 经 R51 驱动 D4，高电平点亮。按下和松开分别消抖 30 ms，长按只触发一次。Expansion 上的 USER 默认接 PB8，不能代替 Core 的 SW5。

应用在 `mx_system_init()` 成功后进入按键循环，使用 LL GPIO 和 HAL 毫秒时基。它不提供串口输出、USB 应用枚举或网口响应。

- [时钟初始化](STM32C5A3VGT6_cmake/generated/hal/mx_rcc.c)使用内部 HSI 作为 PSI 参考，目标系统时钟为 144 MHz。该数值来自配置，未用仪表测量。
- [Cube 配置](STM32C5A3VGT6.ioc2)保留 8 MHz HSE 输入值，实际 Core 上是 24 MHz 晶体。当前示例未以它作参考，重新生成前应先核对。
- [CMake 预设](STM32C5A3VGT6_cmake/CMakePresets.json)和[工具链配置](STM32C5A3VGT6_cmake/cmake)使用 PATH 中的编译器。厂商文件及许可见[第三方来源](../THIRD_PARTY.md)。

## 编译

准备 CMake 3.30 或更高版本、Ninja 和 Arm GNU 工具链。从仓库根目录打开 PowerShell。

```powershell
cmake --version
ninja --version
arm-none-eabi-gcc --version
Set-Location Firmware/STM32C5A3VGT6_cmake
cmake --preset debug_GCC_STM32C5A3VGT6
cmake --build --preset debug_GCC_STM32C5A3VGT6
Get-ChildItem build/debug_GCC_STM32C5A3VGT6/STM32C5A3VGT6.*
```

构建生成 ELF、HEX 和 BIN。ELF 适合带符号调试，BIN 烧录时需指定起始地址。下面的 DFU 命令继续在这个目录执行。

## USB DFU 烧录

使用 Core 自己的 USB-C。确认板子已进入 ROM DFU，先用 STM32CubeProgrammer 枚举设备。仅当目标对应 `USB1` 时使用下面的端口号。

```powershell
STM32_Programmer_CLI -l usb
```

确认目标和要写入的文件后执行。校验失败时停止，不继续启动。

```powershell
STM32_Programmer_CLI -c port=USB1 -w build/debug_GCC_STM32C5A3VGT6/STM32C5A3VGT6.elf -v
if ($LASTEXITCODE) { throw 'DFU 校验失败' }
STM32_Programmer_CLI -c port=USB1 -g 0x08000000
```

程序接管芯片后，DFU 设备消失属于预期现象。按一下 USER 检查 D4，再松开并按第二次确认熄灭。

## SWD 接线和烧录

Core 没有独立四针座。插入 Expansion 后用 [CN4](../Hardware/CoralC5-Expansion/README.md#cn4-调试口)，插入 Motor 后用 [J8](../Hardware/CoralC5-Motor/docs/interfaces.md#轮驱动和调试)。按板端编号核线，二者均为 1 目标电压参考、2 SWDIO、3 SWCLK、4 GND。目标独立供电，不从调试器向参考脚送电。

两座都没有 NRST。Expansion 可按 SW2 手动复位，Motor 的 J14.A12 空接。实测使用 J-Link 的设备名、速率、写入和回读步骤见 [V4 烧录](Expansion/README.md#用-j-link-烧录)。要改回 Core 按键示例，选择本页编译出的 Core 镜像。

# Coral-C5 固件

这里保留了 STM32C5A3VGT6 的配置文件和生成的 CMake 工程。当前 `main.c` 只调用 `mx_system_init()`，初始化成功后进入空循环。网口、ESP32-C3 和 microSD 的应用代码还没有接进去。

## 文件放在哪里

`STM32C5A3VGT6.ioc2` 是主控配置文件。`STM32C5A3VGT6_cmake` 是 CMake 工程，里面包含 ST HAL、设备支持文件、CMSIS、生成的初始化代码和用户代码目录。厂商代码随附的许可证保留在各自目录里。

主控料号、CMake 目标和 preset 名称沿用生成工具的命名。Coral-C5 是整个开发板项目的名称。

## 构建入口

生成的工程要求 CMake 至少 3.30，使用 Ninja。现有 preset 对应 GCC 14.3.1，`arm-none-eabi-gcc`、`arm-none-eabi-g++` 等工具需要能从 PATH 找到。

在本目录执行下面的命令。

```powershell
cd STM32C5A3VGT6_cmake
cmake --preset debug_GCC_STM32C5A3VGT6
cmake --build --preset debug_GCC_STM32C5A3VGT6
```

输出目录由 preset 指定为 `build/debug_GCC_STM32C5A3VGT6`。这次整理仓库没有编译或烧录固件，构建结果还需要在装好工具链的环境里确认。

## 写外设代码前

A2 原理图已经按器件位置调整过端口。无线 AT 串口用 USART3，PB10 发、PC4 收；PC5 控制 EN，PB0 控制 BOOT。SD 卡走 SPI1，PA5 为 SCK，PA6 为 MISO，PA7 为 MOSI，PA4 为片选，PA3 为卡检测。

网口使用 RMII，PHY 地址为 0，独立振荡器提供 50MHz。PHY 中断 PH4、SD 检测 PA3 和用户按键 PD2 分别占用 EXTI4、EXTI3、EXTI2。其余引脚和时钟限制见 [硬件说明](../Hardware/STM32C5A3VGT6/README_原理图说明.md)。这些连接尚未在应用固件中逐项实现。

如果重新生成工程，先保存自己加的代码，再检查生成结果有没有覆盖它。需要提交的是配置和源码，`build`、调试缓存及编译产物由根目录的 `.gitignore` 排除。

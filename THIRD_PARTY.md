# 代码和资源来源

Coral-C5 把硬件、固件和本地元件资源放在一起，方便换一台电脑继续做。随项目保存的第三方文件仍按各自的版权声明和许可证使用。本项目没有另外为原创内容指定开源许可证。

## 固件

ST 设备支持包、HAL 和系统调用代码保留了原文件头及随附许可。

| 内容 | 本地许可证 |
| --- | --- |
| STM32C5 设备支持 | [stm32c5xx_dfp/LICENSE.md](Firmware/STM32C5A3VGT6_cmake/stm32c5xx_dfp/LICENSE.md) |
| STM32 HAL | [stm32c5xx_drivers/LICENSE.md](Firmware/STM32C5A3VGT6_cmake/stm32c5xx_drivers/LICENSE.md) |
| Arm CMSIS | [arch/cmsis/LICENSE.md](Firmware/STM32C5A3VGT6_cmake/arch/cmsis/LICENSE.md) |
| 系统调用 | [utilities/syscalls/LICENSE.md](Firmware/STM32C5A3VGT6_cmake/utilities/syscalls/LICENSE.md) |

生成目录中还保留了 `mx_stm32c5xx_hal_drivers_license.md` 和 `mx_syscalls_license.md`，它们对应各自的生成文件。

## 元件库和资料

本地库的大部分通用符号、封装与外形模型来自 KiCad 安装库。无线模块的封装和 STEP 来自 [Espressif KiCad 库](https://github.com/espressif/kicad-libraries)。项目把模型路径改成了相对路径，相关来源记录和模块库文件保存在 `Hardware/STM32C5A3VGT6/docs/library_sources`。

U4、J3、Y3 的 `GENERIC_` 模型是通用外形替代，具体限制写在 [硬件说明](Hardware/STM32C5A3VGT6/README_原理图说明.md#校验结果与模型说明) 中。它们不能代替厂家的精确结构模型。

`docs/sources` 保存了设计时使用的厂家资料及文本提取结果，便于复核原理图检查脚本。手册、产品图纸和其中的内容归原权利人所有。关键版本、章节和原始链接列在 [资料依据](Hardware/STM32C5A3VGT6/README_原理图说明.md#资料依据) 中。

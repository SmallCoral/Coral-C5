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

本地库的大部分通用符号、封装与外形模型来自 KiCad 安装库。无线模块的封装和 STEP 来自 [Espressif KiCad 库](https://github.com/espressif/kicad-libraries)。项目把模型路径改成了相对路径，Core 与 Expansion 使用的封装、符号和模型分别保存在各自的本地库中，资料入口见 [厂家资料](Hardware/Shared/sources/README.md)。

Expansion B2、B3 的 ESP32-S3-WROOM-1 和 1U 封装与 STEP 取自 [Espressif KiCad 库 d5b68fd](https://github.com/espressif/kicad-libraries/tree/d5b68fd9269c639b3a60681e00b91df33b4db4a3)，保留其 [CC BY-SA 4.0 及设计使用例外](Hardware/CoralC5-Expansion/Espressif-LICENSE.md)。两个 STEP 保持原文件。封装改用 `${KIPRJMOD}/Models` 相对路径，1 版的 41 号焊盘去掉两处完全重合的重复定义，保留九个不同位置的接地焊盘。两个本地符号按乐鑫手册表 3-1 分组绘制。

B4-S 的 [ESP32-S3 板边封装](Hardware/CoralC5-Expansion/ModuleInput.pretty/ESP32-S3-WROOM-1_Edge.kicad_mod)沿用上述 Espressif 库资源。SW6 的 [STEP](Hardware/CoralC5-Expansion/Models/DEALON_SS-12D10-G5_PackageReference_C2998777.step) 与 [Motor 的同名参考模型](Hardware/CoralC5-Motor/Models/DEALON_SS-12D10-G5_PackageReference_C2998777.step)相同。它只用于检查占位，不能据此确定实物尺寸。

Expansion 的 [J2 直流座](Hardware/CoralC5-Expansion/Models/XKB_DC005_A0_Envelope.wrl)和 [J3 网口](Hardware/CoralC5-Expansion/Models/GENERIC_HR911105A_ENVELOPE.wrl)由本项目分别依据 [XKB DC-005-5A-2.0 A0](Hardware/CoralC5-Motor/docs/sources/DC005_XKB.pdf) 与 [HanRun HR911105A A/2 第 2～3 页](Hardware/Shared/sources/HR911105A_Hanrun.pdf#page=2)重建。引脚位置对应项目封装，内部弹片和外壳细节仅作装配示意。

B4-S 的 [TI DDA0008B](Hardware/CoralC5-Expansion/Models/TI_DDA0008B_PowerPAD-8.step) 和 [Coilank NR1050](Hardware/CoralC5-Expansion/Models/Coilank_NR1050_10x10x5.1mm.step) 是根据[尺寸图](Hardware/CoralC5-Expansion/docs/LMR14050.md#资料与封装)在本地制作的简化占位模型。X4 的旧 TXC 7M 封装保留在库中。本版使用 [XOS、USBLC6 和 Rubycon MU 的建议焊盘](Hardware/CoralC5-Expansion/docs/ethernet-50mhz.md)，U21 的裸露焊盘另做阻焊与锡膏分窗。U31 基于 KiCad 10 的 `TSSOP-8_4.4x3mm_P0.65mm`，按 [TI PW0008A 推荐尺寸](https://www.ti.com/lit/ds/symlink/lmk1c1102.pdf#page=25)调整焊盘、装配边界和 1 脚标记。C98 的 1812 外形及两者的通用 STEP 来自 KiCad 10 安装库。C98 与 X4 模型仅供占位，器件高度以实物为准。[CN13、U20 和 U4 的调整](Hardware/Shared/sources/README.md#三处本地封装调整)保留了 GCT、ST 和 Microchip 的资料入口。旧版 E-Switch 封装随历史库保留，当前 SW6 使用 SS12D10G5。

B1 的 U4、J3、Y3 以及 SW1 至 SW5 的 `GENERIC_` 模型是通用外形替代，具体限制写在 [双板说明](Hardware/Shared/interface.md) 中。它们不能代替厂家的精确结构模型。分立 LED 使用 KiCad 原模型，按用户现有颜色调整了显示材质，几何尺寸未改。

Streamline 公共符号、板框金手指封装、母座封装及 STEP 来自 [CurrentMakers 官方库](https://github.com/currentmakers/streamline_kicad_libraries/tree/27dc9a9413d3e3f1fc1cdf63371ded3b01293c0f)，保留了 [MIT 许可证](Hardware/Shared/Streamline/LICENSE)，版权归 CurrentMakers，2026。项目对资源作了名称和模型路径本地化，移除未设置的丝印变量，接口符号按 C5A3 实际引脚重新绘制。原始母座封装的 UUID 与几何尺寸保持原样。Expansion B4-S 另存了 [J14 本地封装](Hardware/CoralC5-Expansion/DevBoard.pretty/Streamline_Socket_Core.kicad_mod)，扩大 51 号固定焊盘对定位孔的避让，未改变信号焊盘和孔位。

新两脚按键封装与通用外形按 [SD-1107 产品页](https://sungmun.cn/qingchukaiguan/qingchu3625liangjiaotiepiananj.html) 中的厂家图纸绘制。图纸原件保存在 Hardware/Shared/sources，版权归原权利人所有。板形摆放参考了 STM32World 公开的 H562 照片和 C551、H562 原理图，来源记录保存在 Hardware/Shared/Streamline。

`Hardware/Shared/sources` 保存了设计时使用的厂家资料，并保留 DS15137 的文本提取结果供检查脚本使用。手册、产品图纸和其中的内容归原权利人所有。关键版本、章节和原始链接列在 [资料依据](Hardware/Shared/sources/README.md) 中。

新增 `Hardware/CoralC5-Motor` 的通用符号、封装和模型基于KiCad 10安装库，母座资源沿用上述Streamline来源。DRV8874封装按TI PWP0016原厂图调整，DC-005和SS12D07VG4封装按各自厂家图建立；这两件的VRML是明确标注的通用外形。厂家资料、用户指定的schematic-design skill快照及限制见 [Motor资料依据](Hardware/CoralC5-Motor/docs/sources/README.md)，原资料版权归原权利人。

Motor M2.8P2 的原生设计、模型和配套检查工具来自 `c5-car` 的 `ba8ea08`。以上 DC-005 和 SS12D07VG4 记录属于早期设计。当前 XT60、保险丝、开关和其他补充模型的来源与精度限制见 [Motor 模型说明](Hardware/CoralC5-Motor/Models/README.md)及[模型清单](Hardware/CoralC5-Motor/docs/models-2026-11-09.json)。原有资源的版权和许可声明继续适用。

Expansion B3 的 [X3 封装](Hardware/CoralC5-Expansion/DevBoard.pretty/Crystal__ECS-33B2_3225-4Pin_3.2x2.5mm.kicad_mod)基于 KiCad 3225 四脚晶体封装，按 [ECS-33B2 图 2](https://www.ecsxtal.com/store/pdf/ECS-33B2.pdf)调整焊盘、丝印与装配边界。沿用项目中的 3225 通用 STEP 模型，X5 的库和焊盘未改。

Expansion B3-M 的 [CN4](Hardware/CoralC5-Expansion/README.md#cn4-调试口)按转接板四针丝印定义，复用本地 KiCad 库的 [JST XH 封装](Hardware/CoralC5-Expansion/DevBoard.pretty/Connector_JST__JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical.kicad_mod)与 [STEP 模型](Hardware/CoralC5-Expansion/Models/JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical.step)，尺寸见 [JST XH 图纸](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf)。

旧版 Expansion B3 的 [CN4](Hardware/CoralC5-Expansion/README.md#cn4-调试口)符号按实物转接板定义。[封装](Hardware/CoralC5-Expansion/DevBoard.pretty/IDC__WR-BHD_62501021621_2x05_P2.00mm_Vertical.kicad_mod)与[简化模型](Hardware/CoralC5-Expansion/Models/GENERIC_IDC_2x05_P2.00mm_17.2x5.5mm.wrl)按 [Würth 62501021621 尺寸图](https://www.we-online.com/components/products/datasheet/62501021621.pdf)绘制。模型只表示外廓、缺口和针位，实际配合待确认。

Expansion B3 的电路参考 [ST MB2310B](docs/mb2310b.md)。主控与 USB-C 等复用本仓库 Core 的项目库，新增通用封装和模型取自 KiCad 10 安装库。LAN8742A、LAN8651 的周边焊盘按 Microchip 推荐尺寸调整，模型使用项目相对路径。J3、SW1～SW5、L3、U21 为通用外形，其中 U21 的模型中心焊盘为 3.45 mm，电气封装按 3.50 mm。L3 只表示外包尺寸。原厂项目、商标及其许可归原权利人，参见 [ST 开放平台许可](https://www.st.com/resource/en/license_agreement/open_platform_license_agreement.pdf)。

[AT8236 模块资料](Hardware/Source/AT8236)是随原项目提供的参考图，权利归原作者。当前 Motor 使用 DRV8874，请按[本版接口](Hardware/CoralC5-Motor/docs/interfaces.md)查线。

## 珊瑚 Logo

Core 丝印中的珊瑚图案沿用 [SmallCoral/Coral-Wave](https://github.com/SmallCoral/Coral-Wave/blob/main/Images/coral-logo.svg) 的 Logo。原始 SVG、随附的 MIT 许可和转换说明保存在 [branding](Hardware/Shared/branding/README.md)，原许可中的版权署名为 Coral Launcher contributors，2025。板上采用单色轮廓，图案下方署名 Designed by SmallCoral。

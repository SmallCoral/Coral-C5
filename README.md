# Coral-C5

Coral-C5 现在分成核心板和扩展板。STM32C5A3VGT6、时钟、电源、USB 和几个常用按键留在 CoralC5-Core，网口、无线、SD 卡和四线 SWD 放到 CoralC5-Expansion。两块板通过 98 触点金手指连接，核心板可以单独做低负载调试，扩展板负责把外设接齐。

当前硬件版本为 B1。原理图已拆成两套工程，PCB 做了公共板形、接口和初步器件摆放，尚未布线。Core 的复检连接问题列在下方。固件仍保留之前的生成工程，应用代码与端口配置还没有按 B1 完整接入。

| 要做什么 | 从这里打开 |
| --- | --- |
| 继续画核心板 | [CoralC5-Core](Hardware/CoralC5-Core/CoralC5-Core.kicad_pro) |
| 继续画扩展板 | [CoralC5-Expansion](Hardware/CoralC5-Expansion/CoralC5-Expansion.kicad_pro) |
| 查金手指和兼容边界 | [双板接口说明](Hardware/Shared/interface.md)、[98 触点表](Hardware/Shared/interface.csv) |
| 查扩展排针 | [J8、J9 针脚表](Hardware/CoralC5-Expansion/docs/header_pinout.csv) |
| 看电路 | [Core 原理图](Hardware/CoralC5-Core/docs/CoralC5-Core_Schematic.pdf)、[Expansion 原理图](Hardware/CoralC5-Expansion/docs/CoralC5-Expansion_Schematic.pdf) |
| 接着写固件 | [固件说明](Firmware/README.md) |

Core 沿用 Streamline 的 70.00×51.45mm 公共板形和 PCIe x8 形状的金手指，参照 H562 公开照片整理摆放。MCU 沿用 −45° 方向放在板中上部，复位与 BOOT 竖放在左上，状态灯与降压电源在右上，USB-C 从右侧接入。这里传的是 GPIO 和电源，不能插电脑 PCIe 插槽。Expansion 的 100×86mm 板框是本项目暂定尺寸，顶部放核心板插槽，左右各一组 2×24 排针，下方放 RJ45 和 microSD，右侧放外置天线无线模块。

板上保留 LAN8720A 百兆网口、ESP32-C3-MINI-1U 的 2.4GHz Wi-Fi 和 Bluetooth LE，以及走 SPI3 的 microSD。无线天线座使用 I-PEX MHF III，选尾线时要按这个规格核对。两组排针覆盖 86 路 GPIO，其中四路与晶体共用，经过默认不装的零欧电阻预留。

四线 SWD 在 Expansion，1 至 4 脚依次为 **3V3／VTref、SWDIO、SWCLK、GND**，插座为 JST XH 2.50mm。Core 另留四个小测试点，Expansion 也留了 NRST 测试点。五个按键统一改成常见的两脚 3×6×2.5 贴片款，参考 SD-1107 图纸，实际本体为 6.1×3.6mm、高 2.5mm，购买或焊接前核对实物脚距。LED 按现有物料改成黄绿色电源灯和红色用户灯，保持 0603 封装与 1kΩ 限流。

整机从 Expansion 的 J1 输入稳压 5V、2A。Core 的 U2 和 Expansion 的 U6 分别降压，两个 3.3V 输出各带自己的负载。金手指上的 3V3 来自 Core，给调试参考和少量扩展负载使用，外接负载预算合计 100mA。USB 供电跳帽默认断开，闭合后供低负载调试使用；插拔核心板前先断电。

2026 年 10 月 19 日清理后重新检查，Expansion 的 ERC 为 0 错误、0 警告，原理图与 PCB 一致性问题为 0。Core 得到 3 个错误、2 个警告，涉及 USB-C 的 D+ 和 U2 的 FB 连接，另有 4 个原理图与 PCB 网络一致性问题。恢复清理前的完整符号库后结果相同，原理图与 PCB 的文件内容均未改动；旧的零错误报告不再作为当前通过记录。

额外检查覆盖全部 100 个 MCU 引脚、86 路 GPIO、98 个触点、供电隔离和封装网络，共通过 1780 项，8 项未通过，集中在上述 Core 连接及其一致性检查。板级 DRC 仍有 5 处原库封装的孔到铜间距问题，Core 的 USB-C 占 4 处，Expansion 的母座占 1 处；未布线连接项分别为 212 和 316。详细记录在两套工程的 docs/verification.json、docs/drc.json 和 [共同检查记录](Hardware/Shared/verification.json)，还不能直接拿去制板。

硬件目录只保留 Core、Expansion 和 Shared。两块板各自带着实际使用的本地封装与模型，共同针脚表、检查工具和厂家资料放在 Shared。固件的配置、源码与厂商支持包保留在 Firmware。复制单块板工程时，把它的 DevBoard.pretty、DevBoard.kicad_sym、Models 及库表一起带上。第三方来源见 [资源说明](THIRD_PARTY.md)。

原单板及清理前的完整快照已备份到项目同级的 Coral-C5-archive 目录，归档时核对过原 PCB 哈希。旧单板、一次性生成脚本、历史缓存和临时预览已从当前项目移除，后续直接用 KiCad 修改两套 B1 工程。

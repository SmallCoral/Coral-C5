# 结项检查

**2026-12-28** · 源码基线 [fc6259a](https://github.com/SmallCoral/Coral-C5/commit/fc6259ae57ec314b978a8d1f360490aec2765254) 加本次保存的 Expansion 与 Motor 板图、V4 联调文件。板图以本页 SHA-256 区分。本次在独立副本内做静态检查、构建和离线测试，没有再次烧写实板。

## 实板测试

| 测试日期 | 对象 | 结果与限制 |
| --- | --- | --- |
| 2026-11-05 | Core USER 示例 | STM32CubeProgrammer 2.23.0 通过 USB DFU 写入、校验和启动。现场确认两次按下 SW5 分别点亮和熄灭 D4。仅对应当次样板和固件 |
| 2026-12-26 | Expansion 供电 | Q2～Q5 更换为 P 沟道管后，现场确认 USB 和 DC 档可切换。[测点与方向](../outputs/Expansion-DC-20261226/README.md) |
| 2026-12-26 | Core + Expansion V4 | J-Link 识别、V4 烧录及回读通过，早期灯测程序另验证过单步和继续运行。LD1～LD3 和 PB14 有现场确认。J3 百兆全双工，普通 ping 4/4，变长载荷 200/200。ESP32-S3 的两条串口路径均读到芯片 ID 9。[记录、原始输出与复测条件](../outputs/Expansion-Bench-20261226/README.md) |

这些结果只覆盖测试过的功能。ESP32-S3 未写入应用，正常启动曾报 `invalid header`。10BASE-T1S、microSD、CAN FD、LIN、无线功能、Motor 整车及带载性能没有本次实测结论。百兆协商成功不能证明持续吞吐量、信号裕量或断电冷启动可靠性。

## 三板复查

使用 Git 2.45.1.windows.1、KiCad CLI 10.0.8、KiCad Python 3.11.5 和 Python 3.12.16。按[独立副本步骤](../Hardware/Shared/design_tools/README.md)从暂存区导出，逐板执行 `sch export netlist`、`sch erc` 和带 `--schematic-parity --all-track-errors --severity-all` 的 `pcb drc`。分别检查已保存铜区和 `--refill-zones` 重填后的铜区，保留工程规则和排除配置。

| 板卡 | 封装数 | 网表与 PCB 一致的位号和引脚组合 | ERC | DRC 保存 / 重填 | 未连接 | 图板差异 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Core B1](../Hardware/CoralC5-Core/README.md) | 44 | 305 / 305 | 0 | 0 / 0 | 0 | 0 |
| [Expansion B4-S](../Hardware/CoralC5-Expansion/README.md) | 209 | 798 / 798 | 0 | 0 / 0 | 0 | 0 |
| [Motor M2.8P2](../Hardware/CoralC5-Motor/README.md) | 146 | 542 / 542 | 0 | 0 / 0 | 0 | 0 |

按位号与引脚号比较网络。同号多焊盘只计一次，不含无编号的机械孔。交叉核对 [J13 触点](../Hardware/Shared/interface.csv)、[Expansion 排针](../Hardware/CoralC5-Expansion/docs/header_pinout.csv)与 ST DS15137 的 LQFP100 引脚分配。CN7、CN10 共 76 针，表中 68 根信号的 J14 对应关系一致。底板电源网有独立命名，J14.A6 在 Expansion 侧空接。

| PCB | Git 中 LF 换行文件的 SHA-256 |
| --- | --- |
| Core | `943e1529ed8f25e8d9c838a79eae10f7d765efaa2b86e48e66c522fda6055a3b` |
| Expansion | `5dadbf60deacb883401a985a1ca25ceddc3b2c7dfd4180e39aeb6af96fb668ca` |
| Motor | `df99915d314d35629f5dedffdb806500fe30c067792ab0e3ed05d8435e4cd003` |

### Motor 基准差异

[功能引脚](../Hardware/CoralC5-Motor/tools/verify_functional_pinout.py) 320 项、[PCB 关联](../Hardware/CoralC5-Motor/tools/verify_pcb_sync.py)及[模型检查](../Hardware/CoralC5-Motor/tools/verify_3d_models.py) 311 项通过。另有 [verify_schematic.py](../Hardware/CoralC5-Motor/tools/verify_schematic.py) 返回 1，957 项中 4 项不符合历史预期，和上次记录的项目相同。

| 历史预期 | 当前核对结果 |
| --- | --- |
| J1.1 与 F1.1 同网 | [修正后的接线](../Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)为 J1.2 接 F1.1，J1.1 接 GND |
| Core 电源图与基线文件相同 | `02_Power_USB.kicad_sch` 文件摘要已不同 |
| Motor PCB 与基线文件相同 | 含极性修正和后续保存的 PCB 摘要已不同 |
| XT60 缺模型 | J1 已绑定模型。140 个电气封装均有模型 |

装配前仍应核对实物插座与线束。基准差异本身没有证明焊点、额定电流或热性能合格。

## 固件和备料复核

两套工具链都报告 GCC 14.3.1。分别在干净副本构建，得到以下 BIN 大小。

| 工具链发行版 | Core Debug | Expansion V4 |
| --- | ---: | ---: |
| Arm GNU Toolchain 14.3.Rel1（Build arm-14.174） | 6,256 字节 | 8,192 字节 |
| GNU Tools for STM32 14.3.rel1.20251027-0700 | 6,176 字节 | 8,192 字节 |

- [Core 编译](../Firmware/README.md#编译)使用 CMake 4.3.1 和 Ninja 1.13.2。两次均完成 17 步，输出 ELF、HEX 和 BIN。对比文件大小时需核对工具链发行版。
- [Expansion 构建与离线测试](../Firmware/Expansion/README.md#从源码构建)的代码和初始化数据共 4,544 字节，两次补齐后的镜像都与归档文件逐字节一致。通过 Python 3.12.16 与 Unicorn 2.1.4 执行 ARM 报文处理程序，两次均正确响应 ARP、忽略无关 ARP，8 种长度的回显通过，24 个损坏或截短的输入被丢弃。
- [Expansion 整板 BOM](../outputs/README.md#expansion-b4-s)逐位来源表中 204 个装配位的位号及图纸原值与新导出网表一致。自备与采购位号无重叠。此项只核对表格及设计，未重新清点库存。
- [Core C7](../Hardware/CoralC5-Core/README.md#装配注意事项)的原理图标注仍低于 ST 要求。Expansion 上的时钟裕量和满载温升也需单独评估。电气规则检查不能替代选料和实物验证。

# Expansion B4-S 供电与装配检查

适用于带三脚 SW6、两颗 LMR14050 和 DC-005 的 B4-S。按图看元件面时，USB-C 位于上沿。**旧版 B1 禁接 12 V。**

2026-12-26 的样板曾出现 USB 两档都亮、DC 不亮的情况。当时 ④ 有约 5 V，⑤ 无电压。更换 Q2～Q5 后，现场确认两种输入均能正常切换。以下图中数值为设计预期，不能代替自己板上的读数。

## 断电检查

拔掉两路电源、调试器及外接线，确认电压归零后再测通断。电压档和通断档不能混用。操作方法见 [Fluke 万用表指南](https://www.fluke.com/en-us/learn/blog/maintenance-monitoring/how-to-use-a-multimeter-guide)。

| 检查位置 | 判据 |
| --- | --- |
| [SW6 背面图](SW6-check.png) | USB 档 1–2 导通，DC 档 2–3 导通，中脚 2 两档都接地 |
| [四颗 MOS 管位置](Q2-Q5.png)与[引脚方向](AO3401A-orientation.png) | Q2～Q5 都用 [AO3401A](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf) P 沟道，1 为 G、2 为 S、3 为 D。单脚侧 Q2 朝左，Q3 和 Q4 朝上，Q5 朝下。不要只按三脚外形选料 |
| [二极管色带方向](diode-bands.png) | SS14、SS34 色带为阴极，对应本板 1 脚。D1、D2、D4 朝下，D3 朝左，D6、D7 朝右。D5 是三脚双二极管，按封装核对 |
| [Q3 路径](Q3-path.png)与[局部通断图](continuity.png) | C20 正端应与 Q3.3 同网。明确测量的是引脚还是焊盘，排除虚焊。图中的通断判断只适用于对应测点 |

## 只接 DC 检查

断电将 SW6 拨到 DC。J2 使用稳压 12 V 直流、中心正、外圈负。黑表笔插 COM 并固定在 GND，红表笔插 VΩ，选择直流电压档，避免同时碰到相邻焊点。异常发热或电源保护时立即断电。

[![直流供电五个测点](front-usb-dc.png)](front-usb-dc.png)

| 测点 | 看哪一段 |
| --- | --- |
| ① D4 上端 | J2 输入，约 12 V |
| ② D4 下端，③ JP4 的 VIN | 经过保护后的电压，略低于输入。③ 是送往 U2 的电源 |
| ④ C20 左端 | U2 的 `BUCK_5V`，约 5 V，位于背靠背开关之前 |
| ⑤ CN10.37 | `+5V_SYS`，DC 档约 5 V。④ 正常而⑤ 异常时，断电核对 SW6、Q3、Q4 及其控制支路 |

[电源区放大图](power-area.png) · [R136 测点](R136-AB.png) · [断电测 Q3 与地的电阻](Q3-gnd.png) · [U6 三伏三输出](../Expansion-Bench-20261226/U6-3V3.png)

## 只接 USB 检查

断开 J2，断电将 SW6 拨到 USB，再接 CN13。LD5 标识 USB 支路，LD7 标识系统五伏。只看 LD5 无法判断系统母线是否供电。USB 路径有二极管压降，不能用 DC 档的标称值直接判断。排查细节见[选源电路](../../Hardware/CoralC5-Expansion/README.md#两档电源选择)和[双级降压说明](../../Hardware/CoralC5-Expansion/docs/LMR14050.md)。

# Core 打样间距规则

以下是本版工程的设计约束，适用于双层 FR4、1.6 mm、外层 1 oz 铜。更换板厂、铜厚或加工工艺时，按实际订单能力重新核对。

| 检查对象 | 当前设置 | 保存位置 |
| --- | --- | --- |
| 过孔铜环到其他铜 | 0.15mm | CoralC5-Core.kicad_dru，仅对含过孔的对象对生效 |
| 孔边到其他铜 | 0.20mm | 项目约束 min_hole_clearance |
| 过孔孔边到孔边 | 0.20mm | 项目约束 min_hole_to_hole |
| 有铜插件孔参与的孔边间距 | 0.45mm | CoralC5-Core.kicad_dru，保留插件孔的较大要求 |
| 其他普通铜间距 | 0.20mm | 原 Default 网络类，保持原样 |

现有过孔的外径和孔径为 0.50/0.30mm 或 0.60/0.30mm。

依据 [嘉立创PCB 工艺能力表](https://www.jlc.com/portal/vtechnology.html)，FR4、1oz 的线路与焊盘间距能力为 0.10mm，过孔孔边间距为 0.20mm，有铜插件孔孔边间距为 0.45mm。本工程过孔铜环间距选择 0.15mm，保留一定裕量。

[旧制造工艺要求页](https://www.jlc.com/portal/1/serviceGuide)仍列过孔孔边距 0.254mm，本次采用当前能力表的 0.20mm。无铜孔周围需留出 0.20mm 铜间距。

J2 两处定位孔直径为 0.65 mm，相邻 GND 焊盘圆角半径为 0.30 mm，孔到铜约 0.233 mm。详见[USB-C 资料](../../Shared/sources/README.md)和[当前检查结果](../../../docs/validation.md#三板复查)。

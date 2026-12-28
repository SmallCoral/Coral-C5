# BOM、装配与实测资料

## Expansion B4-S

首板备料表日期为 2026-12-20。**先看[整板 BOM 与逐位来源](CoralC5-Expansion-BOM-20261220/CoralC5-Expansion-整板BOM-自备与采购.xlsx)**。自备和采购按这块样板当时的来源划分，表内数量、报价及订单状态不代表今天的库存或实际支付。

| 用途 | 内容 |
| --- | --- |
| [单板自备取料](CoralC5-Expansion-BOM-20261220/CoralC5-Expansion-自备取料BOM-单板.xlsx) | 55 组物料、163 个装配位，含自备模组、按键和排针。JP4、JP6 的跳线帽另备 |
| [立创模板采购表](CoralC5-Expansion-BOM-20261220/CoralC5-Expansion-立创下单-35项.xlsx) | 35 项、41 个装配位。实际分为立创主单 33 项和单独采购的 J3、U26。复购前更新价格、封装和替代关系 |
| [电源和焊接方向](Expansion-DC-20261226/README.md) | USB 与 DC 测点、SW6 通断、MOS 管、二极管及背靠背开关 |
| [实板联调记录](Expansion-Bench-20261226/README.md) | J-Link、三灯、J3、ESP32-S3 和 PB14。附固件及测试输出 |

[当前原理图](../Hardware/CoralC5-Expansion/CoralC5-Expansion.kicad_sch)导出 208 个位号。R3、R4、R57 默认不装，TP9 是测试焊盘，剩余 **204 个装配位**。PCB 另有 LOGO1。自备和采购两表逐位核对后覆盖全部 204 位。

**易混料**　Q2～Q5 共四颗 AO3401A，均为 P 沟道。C98 最终选用 Rubycon [35MU475KC44532](https://www.lcsc.com/product-detail/C3778321.html)，4.7 µF、35 V、1812。X4 为 50 MHz 有源振荡器，X5 为 25 MHz 晶体。合并的阻容在焊接前按逐位来源表复核耐压、精度与介质。

同目录的 [0603 / 0805 盘点表](CoralC5-Expansion-BOM-20261220/Expansion-0603-0805.xlsx)、[早期整板估算](CoralC5-Expansion-BOM-20261220/CoralC5-Expansion-B4S-BOM.xlsx)和[早期补料表](CoralC5-Expansion-BOM-20261220/CoralC5-Expansion-LCSC-补料.xlsx)保留用于比对。它们与最终表有重叠，不能合并下单。早期表的 C98 为 16 V 候选型号。

## Core B1

[立创 BOM](CoralC5-Core-BOM-20261029/CoralC5-Core_立创BOM_国内渠道_2026-10-29.xlsx) · [设计清单](../Hardware/CoralC5-Core/docs/BOM.csv) · [生成脚本与数据](CoralC5-Core-BOM-20261029) · [LED 极性图](led-soldering-2026-11-05/Core_LED_焊接方向.png)

采购表为 2026-10-29 快照。请先读 [VCAP 电容要求](../Hardware/CoralC5-Core/README.md#装配注意事项)。脚本依赖本机立创模板和 `@oai/artifact-tool`，仓库未包含模板、依赖目录或实时库存。

## Motor M2.8P2

[采购表与替代限制](../Hardware/CoralC5-Motor/docs/bom/README.md) · [设计清单](../Hardware/CoralC5-Motor/docs/BOM.csv) · [现行 J1 极性](../Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)

采购快照早于 J1 极性修正，只供选料参考。线束和正负极以修正版 PCB 与实物测量为准。

# 文档索引

根 [README](../README.md) 介绍项目与开发状态，本目录保存跨板说明和本次审查结果。

| 需要的信息 | 维护位置 |
| --- | --- |
| 模块分工、电源路径、关键器件 | [系统架构](architecture.md) |
| 合并来源、当前失败项和复现步骤 | [验证与待办](validation.md) · [检查步骤](../Hardware/Shared/design_tools/README.md) |
| Markdown 审查范围、修改文件和验证结果 | [文档审查](documentation-review.md) |
| Skills 安装版本、适用范围与后续使用 | [Skills 记录](skills.md) |
| Core 电路、布局、制造规则 | [Core 说明](../Hardware/CoralC5-Core/README.md) |
| Core 装配参考 | [LED 焊接方向](../outputs/led-soldering-2026-11-05/Core_LED_焊接方向.png) · [2026-10-29 采购表](../outputs/01a14dff-52c1-7cc0-9a6c-ac57c4de5423/CoralC5-Core_立创BOM_国内渠道_2026-10-29.xlsx) · [表格生成脚本](../outputs/01a14dff-52c1-7cc0-9a6c-ac57c4de5423/build_bom.mjs) |
| Expansion B4-S 直插底板、供电和跳帽 | [主板说明](../Hardware/CoralC5-Expansion/README.md) · [主板排针表](../Hardware/CoralC5-Expansion/docs/header_pinout.csv) |
| Expansion B4-S 双层布线副本 | [副本说明](../Hardware/CoralC5-Expansion-Modules/README.md) · [副本排针表](../Hardware/CoralC5-Expansion-Modules/docs/header_pinout.csv) · [实际走线](../Hardware/CoralC5-Expansion-Modules/traces.png) · [地网](../Hardware/CoralC5-Expansion-Modules/ground.png) |
| ST 官方板两种装配版本与导入差异 | [MB2310B 外设对照](mb2310b.md) |
| Motor M2.8P2 工程与采购 | [Motor 说明](../Hardware/CoralC5-Motor/README.md) · [采购快照](../Hardware/CoralC5-Motor/docs/bom/README.md) |
| Motor 输入极性、轮组、外设和 GPIO | [电源勘误与板端接口](../Hardware/CoralC5-Motor/docs/interfaces.md) · [39 路功能表](../Hardware/CoralC5-Motor/docs/functional-pinout.csv) |
| 共享电气约定 | [接口说明](../Hardware/Shared/interface.md)、[98 触点 CSV](../Hardware/Shared/interface.csv) |
| 固件源码、编译、USB DFU 与 SWD | [固件指南](../Firmware/README.md) |
| 厂家资料、资源来源及许可证 | [共享资料](../Hardware/Shared/sources/README.md)、[Motor 资料](../Hardware/CoralC5-Motor/docs/sources/README.md)、[第三方来源](../THIRD_PARTY.md) |

Core 采购表是历史快照。查看工作簿无需安装依赖。重新生成时需要 Node.js、`@oai/artifact-tool` 和立创商城 BOM 模板，运行前将脚本中的 `template` 路径改为本机模板位置。仓库保留工作簿、输入数据和脚本，本机 `node_modules` 不再纳入版本控制。

Core 金手指的定义见共享接口表。Expansion 主板和副本的 CN7、CN10 针序相同，部分外设接线不同。核对共用引脚时，请使用对应版本的排针表。构建命令见固件指南。
带日期的历史检查记录保留当时的结果；当前状态以源文件及最新验证记录为准。

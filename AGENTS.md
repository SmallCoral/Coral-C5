# Coral-C5 开发约定

本仓库包含 STM32 固件和 Core、Expansion、Motor 三套 KiCad 设计。

## Skills

- 后续开发继续使用 [mthines/agent-skills 固定版本](https://github.com/mthines/agent-skills/tree/2b8d75d325c4816c4c1f5f3e982f682442b79c5d)，按实际任务加载适用的 Skills 和规则。先查本机技能目录，缺少入口或支持文件时核对同版本的 `skills/`、`agents/` 和对应规则。
- 文档任务使用 `docs`，命令和行为声明使用 `verify-behavior` 核验；提交前的独立审查使用 `review-loop` 的本地模式或适用的 PR 模式。
- 没有 UI、视频、遥测或代码修改时，不为调用所有 Skills 而制造相关任务；在审查记录中合并说明不适用项。
- 缺少 Skill 或支持文件时明确报告，不能把未执行的流程写成已通过。

## 元器件选型与入库

- 硬件选型先查[个人元器件库](https://github.com/SmallCoral/parts-inventory)，本机副本与本工程同级，目录名为 `parts-inventory`。优先使用封装、脚序和电气参数均匹配的现货。待点或待辨的器件先核实，不能直接抵扣采购量。
- 收到新器件信息时按该库的 [选型与入库规则](https://github.com/SmallCoral/parts-inventory/blob/main/AGENTS.md) 查重，确认到货后分批入账。选型不扣库存，实际领用才扣。原图只保留在本机，发布按当次授权执行。

## 修改与验证

- 按变更查证相关资料。固件看相关源码与接口，硬件看受影响的图页、PCB 和接口表，涉及版本差异时查历史记录。仅维护文档时核对对应事实来源。汇报检查结果和拟改范围，用户要求先审计划时等确认。
- 文档维护只改 Markdown；未获相应任务授权时，不改源码、硬件、项目配置、生成 PDF、BOM 或 JSON 报告。
- 用户手工调整过原理图和 PCB，禁止直接重跑生成器覆盖这些修改。
- 编译入口见 [固件指南](Firmware/README.md)，硬件检查命令见 [工具说明](Hardware/Shared/design_tools/README.md)。实际编译或执行检查前核对所用工具版本。
- 硬件检查脚本会更新 BOM 或报告；只核验文档时，在临时副本运行。保留失败，不降低规则或添加排除项以换取通过。
- 每次验证记录日期、源提交、工具版本和命令；区分静态检查、设计估算、芯片额定和实测结果。
- 引脚以当前网表、PCB 焊盘及厂家引脚表交叉核对，不能只引用旧 PDF 或旧检查 JSON。
- 不把硬件外围设计描述为已实现的固件功能，不编造测试记录。

## 文档归属

- 根 README 保留简介、现状与入口，跨板说明放 `docs/`。
- 98 触点映射由 `Hardware/Shared/interface.csv` 维护，Expansion 排针由其 `docs/header_pinout.csv` 维护；详细接线不在多处重复维护。
- 当前验证状态由最新日期的记录维护，历史记录保留日期并提供最新状态入口。
- 所有相对链接、图片和命令路径应能在新克隆中解析，文件名大小写需兼容 GitHub。
- 保留第三方文件和许可声明；没有项目统一许可证时，不自行选择许可或添加许可徽章。

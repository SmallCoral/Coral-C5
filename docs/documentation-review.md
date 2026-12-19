# Markdown 文档审查记录

## 2026-12-19 晚间工程整理

本次以 `ed8a50161736b2f2af9b63ab9161f61372964cff` 和已保存的手工修改为基础。三块板的工程入口集中在[首页](../README.md)，跨板说明由[文档索引](README.md)导航。复查命令、结果和未验证项见[三板复查](validation.md#三板复查)。

| 查阅目的 | 本次整理 |
| --- | --- |
| 备料、焊接与调试 | [双网口说明](../Hardware/CoralC5-Expansion/docs/ethernet-50mhz.md)区分 X4 与 X5，列出 C98 薄膜电容、上电复位和时序判据。[电源说明](../Hardware/CoralC5-Expansion/docs/LMR14050.md)同步 D2 和 C108 |
| 连接 Core 和底板 | [共享接口](../Hardware/Shared/interface.md)标明历史功能列的边界。[排针表](../Hardware/CoralC5-Expansion/docs/header_pinout.csv)补入共用复位线上的 U30。接入 Motor 前请看 [J1 输入勘误](../Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误) |
| 识别旧图与旧报告 | [资料索引](../Hardware/Shared/sources/README.md)、[第三方来源](../THIRD_PARTY.md)补充本地封装与模型来源。[检查步骤](../Hardware/Shared/design_tools/README.md)说明旧基线脚本的适用范围 |

按仓库约定采用固定版本的 `docs` 支持树、本机 `verify-behavior` 和 `review-loop` 本地审查。审查发现 U31 与 TI 推荐封装不符，已更正[装配说明](../Hardware/CoralC5-Expansion/docs/ethernet-50mhz.md#u31-装配核对)。除获准清理的 CANL 残段及 U31 的封装和局部布线外，保留手工调整。检查在独立副本运行，历史 BOM 未改。没有固件逻辑、应用界面、视频或遥测变更。使用 Git 2.45.1.windows.1 导出暂存区，在 Python 3.12.16 下逐一核对 18 份更新文档的 640 个本地引用、图片路径和标题锚点，大小写与检出文件相符。第三方固件文档仍缺下文列出的 4 个图片资源，保留上游原文。未逐一检查外站可用性。

## 2026-12-19 三板工程整理

以 `f5ca5dd937d5492d390881a93baf80d5c73c0d66` 加本地已保存的设计为准。按[固定版本的 docs 支持树](skills.md)、本机 `verify-behavior` 和 `review-loop` 本地审查流程核对。设计结果与命令见[三板复查](validation.md#三板复查)。文档整理没有重新生成 KiCad 工程、固件源文件、BOM 或制造文件。没有应用界面、视频或遥测开发内容。

| 文档 | 本轮更新 |
| --- | --- |
| [项目首页](../README.md)、[索引](README.md)、[架构](architecture.md) | 三块板的预览、工程入口、供电边界与风险。区分当前主板、历史设计及实测范围 |
| [Expansion](../Hardware/CoralC5-Expansion/README.md)、[电源](../Hardware/CoralC5-Expansion/docs/LMR14050.md)、[官方板对照](mb2310b.md) | 汇总双级降压、排针与走线。旧 Modules 说明和图移入 [历史目录](../Hardware/CoralC5-Expansion/docs/modules-history/README.md)，保留[更早的分区图](../Hardware/CoralC5-Expansion/docs/layout-msk/README.md) |
| [Core](../Hardware/CoralC5-Core/README.md)、[历史复查](../Hardware/CoralC5-Core/docs/pcb_review.md)、[Motor](../Hardware/CoralC5-Motor/README.md)、[共享接口](../Hardware/Shared/interface.md) | 更正 B4-S 板框、排针、复位及调试口说明。标明旧功能列的使用限制与 J1 极性风险 |
| [资料](../Hardware/Shared/sources/README.md)、[来源与许可](../THIRD_PARTY.md)、[开发约定](../AGENTS.md) | 本地焊盘、占位模型来源和库存优先选型规则。第三方许可保留原文 |
| [固件](../Firmware/README.md)、[检查步骤](../Hardware/Shared/design_tools/README.md)、[验证记录](validation.md) | 复跑 Debug 构建、网表导出、ERC、两轮 DRC 及 Motor 脚本，保留失败项。把只适用旧 B1 的检查移出默认步骤 |

用 PowerShell 7.6.9、Git 2.45.1.windows.1 和 Python 3.12.16 核对 `git ls-files --cached -z` 与暂存区导出的文件。相对路径按大小写匹配，同时检查 Markdown 图片和标题锚点。`git diff --cached --check` 核对本轮差异。临时检查结果和编译产物留在仓库外。外部链接未逐一联网验证。

项目自有文档的本地链接均能解析。上游 [CMSIS 概览](../Firmware/STM32C5A3VGT6_cmake/arch/cmsis/CMSIS/Documentation/Overview.md)引用的 `cmsis_components.png`、`cmsis6introwebinar.png` 以及 [HAL 发布说明](../Firmware/STM32C5A3VGT6_cmake/stm32c5xx_drivers/Release_Notes.md)引用的 `st_logo_2020.png`、`favicon.png` 没有随厂商包入库。保留上游原文，缺失的四个图像资源不参与固件编译。

## 2026-12-13 Expansion B3 主控晶体

基于 `18194b5` 加本地手工布局，沿用[项目 docs 支持树](skills.md)，按 `verify-behavior` 核验[主板说明](../Hardware/CoralC5-Expansion/README.md#板载接口)、[选型与封装依据](../Hardware/Shared/sources/README.md#expansion-b3)和[检查结果](validation.md#expansion)。区分厂家规格、设计估算与实测，保留此前记录。无程序、固件、应用界面开发、视频或遥测改动。未提交 Git，未执行提交前独立审查。

## 2026-12-13 Expansion B3 调试座与排针同步

以 `18194b5` 加已保存的工作区为基线，对照[接线说明](../Hardware/CoralC5-Expansion/README.md#cn4-调试口)、[官方板差异](mb2310b.md)与[板级核查记录](validation.md#expansion)。标清 CN11、CN12 已移除，CN22 仍是 LIN 外部电源口。按 `verify-behavior` 回读工程并复核命令，文档沿用[本地 docs 支持树](skills.md)。无程序、固件、应用界面开发、视频或遥测改动。未提交 Git，未运行提交前独立审查。

## 2026-12-13 Expansion B3 十针调试口

在 `18194b5` 加已有工作区改动上，按 `schematic-design`、`verify-behavior` 和[项目记录的 docs 副本](skills.md)复核[针序表](../Hardware/CoralC5-Expansion/README.md#cn4-调试口)、[固件接线](../Firmware/README.md#swd-接线和烧录)、[官方板差异](mb2310b.md)和[验证记录](validation.md#expansion)。区分用户确认的双 NRST、照片估计的间距及模型参考尺寸，保留旧版本的接线和检查记录。全局未安装 `docs`。用 Python 3.12.16 检查 14 份 Markdown 中 294 处本地链接及锚点，并通过 Git 2.45.1.windows.1 的 `git diff --check` 检查本轮涉及的受控文件。未改固件、程序、应用界面、视频或遥测，相关流程不适用。未提交 Git，未执行提交前独立审查。

## 2026-12-13 Expansion B3 独立主板

在 `18194b5` 的工作区复核了[工程说明](../Hardware/CoralC5-Expansion/README.md)、[架构](architecture.md)、[参考板对照](mb2310b.md)、[厂家资料](../Hardware/Shared/sources/README.md#expansion-b3)与[验证记录](validation.md#expansion)。Core 与固件指南已区分旧核心板接线和独立主板，历史 5 V 输入、排针、板级检查和导出均限定适用版本。

按 [schematic-design](https://github.com/SmallCoral/schematic-design-skill/blob/main/SKILL.md) 当日 main 的文件对象 `d3a524e7a0d674d03a9a8d0d8c21931c14746278` 核对层次实线、原厂资料、文字和资源，使用 `verify-behavior` 核验命令与网表。全局缺少 `docs`，使用[已记录的本地支持树副本](skills.md)。核对本轮涉及的 14 份 Markdown 及其相对链接、锚点、大小写和 Git 可见性。没有程序代码、固件、应用界面、视频或遥测改动，未执行相应流程。本轮未提交 Git，未做提交前独立审查。

## 2026-12-13 Expansion B2 原理图

在 `18194b5` 的工作区更新了[入口](../README.md)、[架构](architecture.md)、[无线与下载](../Hardware/CoralC5-Expansion/README.md)、[官方板对照](mb2310b.md)、共享资料和[验证记录](validation.md#expansion)。B1 失败记录、PCB、历史导出和原厂参考工程保持原状。

使用 `schematic-design` 的功能分区、原厂资料、封装与实际渲染要求，文档沿用[已记录的 docs 副本](skills.md)，按 `verify-behavior` 用独立副本核对命令和连接。本轮检查 12 个 Markdown 文件中的 216 处相对链接和锚点，核对路径大小写与 Git 可见性。未提交 Git，未做提交前独立审查。无应用界面、视频、遥测、固件或检查脚本改动，对应流程不适用。

## 2026-12-13 Motor M2.8P2 合并

检查对象为 `18194b5` 的本地工作区和 `c5-car` 的 `ba8ea08`。硬件、固件、命令和失败项见[验证与待办](validation.md)。文档使用 [docs 更新规则](skills.md)，沿用现有 Markdown 层级。

| 文档 | 本轮修正 |
| --- | --- |
| [项目首页](../README.md)、[索引](README.md)、[架构](architecture.md) | 改正 Motor 版本、页数、布线和电源分配，标出输入极性风险 |
| [Motor](../Hardware/CoralC5-Motor/README.md)、[板端接口](../Hardware/CoralC5-Motor/docs/interfaces.md) | 将来源工程的跨仓库入口换成本地文件，区分电气左右组和来源实车线束，保留引脚表的单一维护位置 |
| [采购](../Hardware/CoralC5-Motor/docs/bom/README.md)、[资料](../Hardware/CoralC5-Motor/docs/sources/README.md)、[电池估算](../Hardware/CoralC5-Motor/docs/battery_assessment.md)、[第三方声明](../THIRD_PARTY.md) | 区分设计值、候选件和旧版估算，保留资料与模型来源 |
| [Core](../Hardware/CoralC5-Core/README.md)、[共享接口](../Hardware/Shared/interface.md)、[固件](../Firmware/README.md) | 修正 Motor 调试复位引出、过期端口链接和历史状态，区分固件构建与实测 |
| [工具说明](../Hardware/Shared/design_tools/README.md)、[验证记录](validation.md) | 记录新网表、重填铜、原理图一致性、脚本输入和失败项 |

本轮在 PowerShell 7.6.9 中用 Git 2.45.1、Python 3.11.5 检查本地引用。用 `git ls-files` 和来源清单准备临时 Git 副本，按 `.gitattributes` 检出。逐条解析项目 Markdown 中的本地链接、图片、路径大小写和锚点，也在工作区重复核对。临时副本不含交付范围外的个人缓存、旧设计备份和 `outputs` 中的依赖。未检查外站可用性，也未改写存档里的历史页面或厂商文档。

27 份项目 Markdown 中的 277 个本地链接和图片引用均能解析，其中 26 个带锚点。工作区与临时副本结果相同。合并差异通过 `git diff --check`。

`review-loop` 在隔离的本地对比副本中执行。独立 `branch-reviewer` 对比合并前工作区，发现一项中等风险。F8 记录归档后，目标仓库独有的旧工具可能在 Python 优化模式下覆盖 BOM。已补齐新旧路径保护，独立复核和隔离测试均确认在写入前退出。硬件检查失败项继续保留，见上方验证记录。

此次没有 UI、视频、遥测、PR 发布或整车程序开发，相关流程不适用。

## 2026-10-29 历史审查

日期为 2026-10-29，输入工程提交为 `7312a23`。
本次先检查仓库、源码、原理图、PCB、图片、已有文档与许可，向用户汇报发现及计划后再修改。
硬件和固件结果见 [验证与待办](validation.md)，本页只记录文档审查范围与交付。

## 发现与处理

| 问题 | 文档处理 |
| --- | --- |
| 根 README 混用双板与三板描述，设计历史淹没入口 | 改为简介、三板状态、架构图、工程入口与文档索引 |
| 旧 Expansion JSON 与当前源文件不符 | 以本次新网表、ERC 和 DRC 记录当前失败；旧文件不改写为新通过记录 |
| 共享说明仍把 Core 已解决问题列为当前待办 | 将历史问题归回带日期的处理记录，当前状态集中维护 |
| 固件构建未验证，缺少烧录和可见行为说明 | 实际编译成功；标明空循环、内部时钟、未启用外设和未实机烧录 |
| Motor 参数和续航结论可能被读成能力承诺 | 明确设计取值、估算假设、外部资料缺口及实板测试边界 |
| 缺少后续代理约定 | 新增 AGENTS.md 与 Skills 固定版本和适用性记录 |

没有新增未经实现的功能，没有编造性能或实测结果，没有为原创内容选择许可证。
保持已有 R3／R4 为 0R、取消 LSE、PC14／PC15 直出、三板本地资源及用户手工编辑约定。

## 修改文件

| 文件 | 修改 |
| --- | --- |
| [README.md](../README.md) | 重写项目入口、状态与导航 |
| [AGENTS.md](../AGENTS.md) | 后续 Skills、事实核验与文档维护约定 |
| [Firmware/README.md](../Firmware/README.md) | 初始化范围、可复现构建、SWD 接线及烧录边界 |
| [Core README](../Hardware/CoralC5-Core/README.md) | 设计表、资源、调试与最新状态入口 |
| [Expansion README](../Hardware/CoralC5-Expansion/README.md) | 当前失败提醒、设计分工、历史预览边界 |
| [Motor README](../Hardware/CoralC5-Motor/README.md) | 设计取值边界、PCB 状态和检查入口 |
| [共享接口](../Hardware/Shared/interface.md) | 三板范围、单一端口表、移除过时待办 |
| [检查工具说明](../Hardware/Shared/design_tools/README.md) | 实际命令、目录、写入副作用、退出码与检查限制 |
| [电池评估](../Hardware/CoralC5-Motor/docs/battery_assessment.md) | 消除续航保证语气，明确未提交的原始资料 |
| [Motor 资料依据](../Hardware/CoralC5-Motor/docs/sources/README.md) | 就地标明 Murata 原资料链接不可验证 |
| [打样规则](../Hardware/CoralC5-Core/docs/fabrication_rules.md) | 澄清历史调整范围，链接当前状态 |
| [Core PCB 复查](../Hardware/CoralC5-Core/docs/pcb_review.md) | 保留原记录并加入最新入口 |
| [历史全检](../Hardware/Shared/full_review_2026-10-23.md) | 标明历史结果与当前 Expansion 差异 |
| [第三方来源](../THIRD_PARTY.md) | 澄清本地资源归属范围 |
| [文档索引](README.md) | 新增专题导航和事实归属 |
| [系统架构](architecture.md) | 新增模块、电源与兼容边界 |
| [验证与待办](validation.md) | 新增本次实跑结果、失败项和人工确认 |
| [Skills 记录](skills.md) | 新增 49 个 Skills 的安装与适用性 |
| 本页 | 文档审查记录 |

## 审查范围与例外

审查前仓库共有 36 份 Markdown。
项目维护文档按当前工程核对，带日期的检查记录保留历史内容，第三方许可和来源快照保留原文。
所有 Markdown 均纳入本地链接和图片路径扫描。

厂商包发现 4 处原有缺失图片引用，分别位于 CMSIS Overview 和 HAL Release Notes。
它们不属于本次修改，未删除厂商说明或伪造缺失图片。
这些例外在下表标为 WARN，其余厂商内容标为 N/A，表示未重写上游文档。

## 独立审查与验证结果

本地链接、图片路径、锚点与文件名大小写扫描已覆盖全部 Markdown；项目维护文档没有断链。
厂商原文的 4 处缺失图片分别为 CMSIS 的 `images/cmsis_components.png`、`images/cmsis6introwebinar.png`，HAL Release Notes 的 `_htmresc/st_logo_2020.png`、`_htmresc/favicon.png`。
`git diff --check` 通过，当前差异均为 Markdown。
全部 42 份 Markdown 已用 CommonMark 解析器及表格扩展读取；修改文档的标题层级、代码围栏语言检查通过。
4 个 PowerShell 命令围栏通过原生 PowerShell AST 语法检查，本地工作区内的 10 个 PNG 和 4 个 SVG 资源通过格式解析。
49 个 Skill 的 548 份入口及支持资源逐文件核对内容一致，比较时忽略 CRLF／LF 换行差异，完整支持树固定在同一上游提交。

外部链接共检查 68 个唯一 URL，直接 HTTP 请求有 60 个返回 200。
补充浏览核验后，Hirose 产品页可读，两个 ST 文档入口可读但依赖 JavaScript 跳转；它们不应被误报为永久失效。
仍有以下需要人工确认的外部引用，保留原 URL 和不确定性，未猜测替换地址。

| 引用 | 本次结果与处理 |
| --- | --- |
| CMSIS Core Test 中的 LLVM `release-20.1.0` | 返回 404，属于未修改的厂商测试说明 |
| CMSIS Overview 的 Arm webinar | 本机证书链校验失败，未绕过校验 |
| ST 系统调用 Release Notes 的 HTTP 产品入口 | 超时，未改写厂商原文 |
| 厂商 SW_Security_Level 中的 ST 安全策略页 | 超时，未认证目标内容 |
| Motor 资料中的 Murata 输出电容 PDF | 本机证书错误，补充浏览返回 404；具体电容频率与偏压特性仍需取得有效原件核对 |

独立 `branch-reviewer` 已审查 `7312a23..working tree` 的 19 份 Markdown，包含最终 HSE 提醒和 Murata 资料说明。
文档事实审查结果为 **PASS：0 项可行动发现、0 阻塞、0 延后**，未要求修正文档。
审查代理独立读取源码、当前 PCB、网表与新报告，复核接口、引脚、检查数量、命令和许可边界；没有重跑完整硬件检查或构建。

上游 finalizer 另外返回 **WARN**，原因是本分支没有正式 `plan/brief` 文件，不能执行其形式化意图推断；代码审查与文档门禁通过。
用户的文档任务范围由独立代理直接核对，未为了消除 WARN 补造计划或测试结果。
本次使用独立代理内的检测与核验，没有宣称执行三票审查、隔离 intent worker 或单独 verifier 代理。
UI、视频、遥测、端到端功能、TDD、代码简化和 PR 评论未运行，属于本次任务不适用项。

该结论只针对文档变更，硬件失败和所有实机待验证项仍保留在 [验证与待办](validation.md)。

## 原有 Markdown 逐文件审查

| 文件 | 结果 | 说明 |
| --- | --- | --- |
| [Firmware/README.md](../Firmware/README.md) | PASS | 路径与引用检查通过，项目内容已核对 |
| [Firmware/STM32C5A3VGT6_cmake/arch/cmsis/CMSIS/Core/Test/README.md](../Firmware/STM32C5A3VGT6_cmake/arch/cmsis/CMSIS/Core/Test/README.md) | WARN | 保留厂商原文；LLVM release-20.1.0 外链返回 404 |
| [Firmware/STM32C5A3VGT6_cmake/arch/cmsis/CMSIS/Documentation/Overview.md](../Firmware/STM32C5A3VGT6_cmake/arch/cmsis/CMSIS/Documentation/Overview.md) | WARN | 保留厂商原文；有 2 处原有缺失图片路径 |
| [Firmware/STM32C5A3VGT6_cmake/arch/cmsis/LICENSE.md](../Firmware/STM32C5A3VGT6_cmake/arch/cmsis/LICENSE.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/arch/cmsis/SW_Security_Level.md](../Firmware/STM32C5A3VGT6_cmake/arch/cmsis/SW_Security_Level.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/generated/hal/mx_stm32c5xx_hal_drivers_license.md](../Firmware/STM32C5A3VGT6_cmake/generated/hal/mx_stm32c5xx_hal_drivers_license.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/generated/utilities/mx_syscalls_license.md](../Firmware/STM32C5A3VGT6_cmake/generated/utilities/mx_syscalls_license.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/stm32c5xx_dfp/IDEs_patches/EWARM/README.md](../Firmware/STM32C5A3VGT6_cmake/stm32c5xx_dfp/IDEs_patches/EWARM/README.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/stm32c5xx_dfp/LICENSE.md](../Firmware/STM32C5A3VGT6_cmake/stm32c5xx_dfp/LICENSE.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/stm32c5xx_dfp/README.md](../Firmware/STM32C5A3VGT6_cmake/stm32c5xx_dfp/README.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/stm32c5xx_dfp/SW_Security_Level.md](../Firmware/STM32C5A3VGT6_cmake/stm32c5xx_dfp/SW_Security_Level.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/stm32c5xx_drivers/LICENSE.md](../Firmware/STM32C5A3VGT6_cmake/stm32c5xx_drivers/LICENSE.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/stm32c5xx_drivers/README.md](../Firmware/STM32C5A3VGT6_cmake/stm32c5xx_drivers/README.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/stm32c5xx_drivers/Release_Notes.md](../Firmware/STM32C5A3VGT6_cmake/stm32c5xx_drivers/Release_Notes.md) | WARN | 保留厂商原文；有 2 处原有缺失图片路径 |
| [Firmware/STM32C5A3VGT6_cmake/stm32c5xx_drivers/SW_Security_Level.md](../Firmware/STM32C5A3VGT6_cmake/stm32c5xx_drivers/SW_Security_Level.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/stm32c5xx_drivers/doc/STMicroelectronics.stm32c5xx_hal_drivers_dependencies.md](../Firmware/STM32C5A3VGT6_cmake/stm32c5xx_drivers/doc/STMicroelectronics.stm32c5xx_hal_drivers_dependencies.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/utilities/syscalls/LICENSE.md](../Firmware/STM32C5A3VGT6_cmake/utilities/syscalls/LICENSE.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/utilities/syscalls/README.md](../Firmware/STM32C5A3VGT6_cmake/utilities/syscalls/README.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/utilities/syscalls/Release_Notes.md](../Firmware/STM32C5A3VGT6_cmake/utilities/syscalls/Release_Notes.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Firmware/STM32C5A3VGT6_cmake/utilities/syscalls/SW_Security_Level.md](../Firmware/STM32C5A3VGT6_cmake/utilities/syscalls/SW_Security_Level.md) | N/A | 厂商包说明或许可证，保留原文；纳入链接扫描 |
| [Hardware/CoralC5-Core/README.md](../Hardware/CoralC5-Core/README.md) | PASS | 路径与引用检查通过，项目内容已核对 |
| [Hardware/CoralC5-Core/docs/fabrication_rules.md](../Hardware/CoralC5-Core/docs/fabrication_rules.md) | PASS | 保留带日期的历史记录，增加或核对当前状态入口 |
| [Hardware/CoralC5-Core/docs/pcb_review.md](../Hardware/CoralC5-Core/docs/pcb_review.md) | PASS | 保留带日期的历史记录，增加或核对当前状态入口 |
| [Hardware/CoralC5-Expansion/README.md](../Hardware/CoralC5-Expansion/README.md) | PASS | 路径与引用检查通过，项目内容已核对 |
| [Hardware/CoralC5-Motor/README.md](../Hardware/CoralC5-Motor/README.md) | PASS | 路径与引用检查通过，项目内容已核对 |
| [Hardware/CoralC5-Motor/docs/battery_assessment.md](../Hardware/CoralC5-Motor/docs/battery_assessment.md) | PASS | 路径与引用检查通过，项目内容已核对 |
| [Hardware/CoralC5-Motor/docs/sources/README.md](../Hardware/CoralC5-Motor/docs/sources/README.md) | WARN | 本地路径通过；Murata PDF 外链未取得有效内容 |
| [Hardware/CoralC5-Motor/docs/sources/schematic-design_SKILL.md](../Hardware/CoralC5-Motor/docs/sources/schematic-design_SKILL.md) | N/A | 第三方来源快照，保留原文；纳入链接扫描 |
| [Hardware/Shared/Streamline/README.md](../Hardware/Shared/Streamline/README.md) | N/A | 第三方来源快照，保留原文；纳入链接扫描 |
| [Hardware/Shared/branding/README.md](../Hardware/Shared/branding/README.md) | PASS | 路径与引用检查通过，项目内容已核对 |
| [Hardware/Shared/design_tools/README.md](../Hardware/Shared/design_tools/README.md) | PASS | 路径与引用检查通过，项目内容已核对 |
| [Hardware/Shared/full_review_2026-10-23.md](../Hardware/Shared/full_review_2026-10-23.md) | PASS | 保留带日期的历史记录，增加或核对当前状态入口 |
| [Hardware/Shared/interface.md](../Hardware/Shared/interface.md) | PASS | 路径与引用检查通过，项目内容已核对 |
| [Hardware/Shared/sources/README.md](../Hardware/Shared/sources/README.md) | PASS | 路径与引用检查通过，项目内容已核对 |
| [README.md](../README.md) | PASS | 路径与引用检查通过，项目内容已核对 |
| [THIRD_PARTY.md](../THIRD_PARTY.md) | PASS | 路径与引用检查通过，项目内容已核对 |

新增的 AGENTS.md 及 docs/ 下 5 份文档同样纳入链接、格式和独立审查；文件列表见上表。

## 后续维护优先级

1. 先修复 Expansion 的电源使能与 ESP 启动连接，并同步原理图、PCB 和导出记录。
2. 完成 Core C7 选料、两种底板的制造检查和固件端口接入，再补充可复现的实机测试记录。
3. 取得有效的电容、电机和电池原始资料，按真实测量更新参数与续航结论，并处理上游链接例外。

## 推送前远端同步

推送前取得远端新增提交 `6397f8e`，其变化全部位于 `outputs/`，包含 Core 采购表、预览、辅助脚本和随输出保存的依赖目录。
该提交没有改变固件、三套硬件工程或原有项目文档，所以本页针对 `7312a23` 的硬件和构建证据仍适用。
文档提交保留这些新增内容，未清理或改写其脚本、表格和依赖；依赖自带的第三方文档不属于项目编写审查范围。
本页的 36 份原有／42 份总 Markdown 数量描述本次工程文档审查范围，不包含后来同步的依赖文档。
同步后另做本地机械扫描，共覆盖 463 份 Markdown、5757 处链接／资源引用，项目维护文档仍无本地断链。
新增依赖文档在 93 个文件中产生 323 条本地引用告警，涉及缺失目标、锚点和大小写；这些文档按上游包的语境编写，告警未逐条人工裁决，未改写第三方文件。
68 个外链的实际联网核验仅针对工程审查范围，不包含依赖文档后来引入的大量外链，不宣称整个依赖目录的外链均已通过。

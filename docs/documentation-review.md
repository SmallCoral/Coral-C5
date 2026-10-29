# Markdown 文档审查记录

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

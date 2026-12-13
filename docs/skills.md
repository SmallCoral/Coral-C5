# Skills 安装与使用记录

2026-10-29 按用户要求安装 [mthines/agent-skills](https://github.com/mthines/agent-skills)，固定在提交 `2b8d75d325c4816c4c1f5f3e982f682442b79c5d`。
递归发现并安装 **49 个 SKILL.md**，包含 `autonomous-workflow` 目录内的 `aw`、`aw-tester-chrome` 两个嵌套 Skill。
49 份入口文本均与该提交核对一致，安装使用 Codex 自带的 `skill-installer`，没有运行上游一键同步脚本或修改项目配置。

## 2026-12-13 Motor 合并时的可用性

本机可直接读取 `verify-behavior` 和 `review-loop`。当日默认目录下缺少 `docs` 入口及完整代理支持树。文档更新使用 `c5-car` 保存的 `docs` 副本，入口与[固定版本](https://github.com/mthines/agent-skills/tree/2b8d75d325c4816c4c1f5f3e982f682442b79c5d)的 SHA-256 一致。独立审查从同一版本的临时支持树读取 `agents/branch-reviewer.md`。本轮没有重新安装或修改全局技能。

下文保留 2026-10-29 的安装记录。运行前先检查实际路径，缺失时按固定提交核对来源。

## 2026-10-29 安装位置与支持文件

本机入口位于 `$CODEX_HOME/skills/<目录名>/SKILL.md`，默认是用户目录下的 `.codex/skills/`。
完整支持树另保存在 `$CODEX_HOME/skill-sources/mthines-agent-skills/`，包含 agents、共享规则、脚本和上游 MIT 许可证，提交与上述安装版本一致。
在默认配置下，这两个位置都位于本机用户目录。

上游某些规则按原仓库层级引用 `agents/` 或兄弟 Skill；扁平安装后不能盲目按相对路径读取。
遇到这类引用，应从完整支持树的原路径定位，不要从 Coral-C5 目录猜测同名文件。
换机需重新安装，同步本仓库不会自动复制本机 Skills。

安装的 Skills 在后续轮次可被发现；本轮已直接读取并执行适用入口及其规则。
长期约定写入 [AGENTS.md](../AGENTS.md)，不会仅依赖本次聊天上下文。

## 2026-10-29 适用性

全部 Skills 已逐项评估。
视频、UI、遥测、PR、TDD 等工作流的输入并不存在于本次文档任务，未制造无关工作，也不宣称这些流程已经运行。
上游工具名与模型名按当前 Codex 能力映射；独立审查使用本机可用的通用子代理读取原 branch-reviewer 定义。

| Skill | 上游位置 | 本轮处理 |
| --- | --- | --- |
| `ideate` | `skills/analysis/ideate` | 不适用：本次没有访谈缺口、视频、性能 trace 或产品遥测任务 |
| `interview` | `skills/analysis/interview` | 不适用：本次没有访谈缺口、视频、性能 trace 或产品遥测任务 |
| `playwright-trace-analyzer` | `skills/analysis/playwright-trace-analyzer` | 不适用：本次没有访谈缺口、视频、性能 trace 或产品遥测任务 |
| `profile-optimizer` | `skills/analysis/profile-optimizer` | 不适用：本次没有访谈缺口、视频、性能 trace 或产品遥测任务 |
| `rum-tracking` | `skills/analysis/rum-tracking` | 不适用：本次没有访谈缺口、视频、性能 trace 或产品遥测任务 |
| `screencast` | `skills/analysis/screencast` | 不适用：本次没有访谈缺口、视频、性能 trace 或产品遥测任务 |
| `video-analyser` | `skills/analysis/video-analyser` | 不适用：本次没有访谈缺口、视频、性能 trace 或产品遥测任务 |
| `youtube-transcript` | `skills/analysis/youtube-transcript` | 不适用：本次没有访谈缺口、视频、性能 trace 或产品遥测任务 |
| `create-skill` | `skills/authoring/create-skill` | 不适用：没有创建新 Skill、交接、Claude 配置优化或独立记忆存储任务 |
| `docs` | `skills/authoring/docs` | 采用：README、文档分层、漂移修正和最终审计 |
| `handoff` | `skills/authoring/handoff` | 不适用：没有创建新 Skill、交接、Claude 配置优化或独立记忆存储任务 |
| `optimize-claude-md` | `skills/authoring/optimize-claude-md` | 不适用：没有创建新 Skill、交接、Claude 配置优化或独立记忆存储任务 |
| `persistent-memory` | `skills/authoring/persistent-memory` | 不适用：没有创建新 Skill、交接、Claude 配置优化或独立记忆存储任务 |
| `attach-media` | `skills/delivery/attach-media` | 不适用：没有 PR、CI 工作流、媒体上传或合并冲突；按用户要求直接推送 |
| `ci-auto-fix` | `skills/delivery/ci-auto-fix` | 不适用：没有 PR、CI 工作流、媒体上传或合并冲突；按用户要求直接推送 |
| `create-pr` | `skills/delivery/create-pr` | 不适用：没有 PR、CI 工作流、媒体上传或合并冲突；按用户要求直接推送 |
| `github-actions-author` | `skills/delivery/github-actions-author` | 不适用：没有 PR、CI 工作流、媒体上传或合并冲突；按用户要求直接推送 |
| `resolve-conflicts` | `skills/delivery/resolve-conflicts` | 不适用：没有 PR、CI 工作流、媒体上传或合并冲突；按用户要求直接推送 |
| `animations` | `skills/design/animations` | 不适用：没有网页／移动 UI、动画、行为设计或 Storybook；架构使用静态图 |
| `animations-native` | `skills/design/animations-native` | 不适用：没有网页／移动 UI、动画、行为设计或 Storybook；架构使用静态图 |
| `behavioral-design` | `skills/design/behavioral-design` | 不适用：没有网页／移动 UI、动画、行为设计或 Storybook；架构使用静态图 |
| `charting` | `skills/design/charting` | 不适用：没有网页／移动 UI、动画、行为设计或 Storybook；架构使用静态图 |
| `storybook` | `skills/design/storybook` | 不适用：没有网页／移动 UI、动画、行为设计或 Storybook；架构使用静态图 |
| `ux` | `skills/design/ux` | 不适用：没有网页／移动 UI、动画、行为设计或 Storybook；架构使用静态图 |
| `visual-design` | `skills/design/visual-design` | 不适用：没有网页／移动 UI、动画、行为设计或 Storybook；架构使用静态图 |
| `ai-engineering` | `skills/quality/ai-engineering` | 不单独运行：没有应用代码变更；适用的事实验证与独立审查由上述流程完成 |
| `confidence` | `skills/quality/confidence` | 不单独运行：没有应用代码变更；适用的事实验证与独立审查由上述流程完成 |
| `critical` | `skills/quality/critical` | 不单独运行：没有应用代码变更；适用的事实验证与独立审查由上述流程完成 |
| `impact-map` | `skills/quality/impact-map` | 不单独运行：没有应用代码变更；适用的事实验证与独立审查由上述流程完成 |
| `jev-assert` | `skills/quality/jev-assert` | 不单独运行：没有应用代码变更；适用的事实验证与独立审查由上述流程完成 |
| `measurable` | `skills/quality/measurable` | 不单独运行：没有应用代码变更；适用的事实验证与独立审查由上述流程完成 |
| `optimize-approach` | `skills/quality/optimize-approach` | 独立审查自动选择并读取同名审查 lens；未另启应用架构优化任务 |
| `polish` | `skills/quality/polish` | 已检查适用条件：仅 Markdown 差异，按规则跳过代码简化 |
| `pr-review` | `skills/quality/pr-review` | 已检查适用条件：本次直接推送，无 PR；由本地审查替代 |
| `review-loop` | `skills/quality/review-loop` | 采用本地模式：独立 branch-reviewer 复核；不发布 GitHub 评论 |
| `tdd` | `skills/quality/tdd` | 不单独运行：没有应用代码变更；适用的事实验证与独立审查由上述流程完成 |
| `verify-behavior` | `skills/quality/verify-behavior` | 采用：源码核对、原生规则检查与固件实际构建 |
| `aw-verify` | `skills/testing/aw-verify` | 不适用：没有可运行网页、移动应用或遥测栈；不把硬件静态检查冒充端到端测试 |
| `e2e-testing` | `skills/testing/e2e-testing` | 不适用：没有可运行网页、移动应用或遥测栈；不把硬件静态检查冒充端到端测试 |
| `e2e-testing-mobile` | `skills/testing/e2e-testing-mobile` | 不适用：没有可运行网页、移动应用或遥测栈；不把硬件静态检查冒充端到端测试 |
| `telemetry-verify` | `skills/testing/telemetry-verify` | 不适用：没有可运行网页、移动应用或遥测栈；不把硬件静态检查冒充端到端测试 |
| `ui-verify` | `skills/testing/ui-verify` | 不适用：没有可运行网页、移动应用或遥测栈；不把硬件静态检查冒充端到端测试 |
| `aw` | `skills/workflow/autonomous-workflow/aw` | 不适用：用户已规定先报告、文档修改、复核、直接推送，不另建功能开发或 PR 流程 |
| `aw-tester-chrome` | `skills/workflow/autonomous-workflow/aw-tester-chrome` | 不适用：用户已规定先报告、文档修改、复核、直接推送，不另建功能开发或 PR 流程 |
| `autonomous-workflow` | `skills/workflow/autonomous-workflow` | 不适用：用户已规定先报告、文档修改、复核、直接推送，不另建功能开发或 PR 流程 |
| `aw-create-plan` | `skills/workflow/aw-create-plan` | 不适用：用户已规定先报告、文档修改、复核、直接推送，不另建功能开发或 PR 流程 |
| `aw-create-walkthrough` | `skills/workflow/aw-create-walkthrough` | 不适用：用户已规定先报告、文档修改、复核、直接推送，不另建功能开发或 PR 流程 |
| `fix-bug` | `skills/workflow/fix-bug` | 不适用：用户已规定先报告、文档修改、复核、直接推送，不另建功能开发或 PR 流程 |
| `implement-suggestion` | `skills/workflow/implement-suggestion` | 不适用：用户已规定先报告、文档修改、复核、直接推送，不另建功能开发或 PR 流程 |

## 后续使用

后续开发按任务选择入口，仅加载当前操作需要的规则、适用的安全约束和交付规范。若本机有经用户批准的本地调整，区分上游固定版本与本地差异。
硬件修改仍遵循工程本身的安全边界，应用开发再启用对应测试与交付流程。
用户已要求持续采用本套 Skills；这不等于每次都要运行全部 49 个工作流，也不自动授权对外发消息、改许可证或修改无关工程文件。
升级版本前检查上游差异并更新本记录，不能把当前固定版本称为永久最新版本。

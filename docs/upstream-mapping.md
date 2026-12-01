# 上游迁移映射

本页供 Harness Seed 维护者追溯发行内容。上游名称、平台名称和历史路径标识原始材料；派生项目的技术决定以该项目的要求和实现为准。应用中保留的能力由项目根入口列出。版权归属与许可见[第三方声明](../THIRD_PARTY_NOTICES.md)。

## 独立入口与条件方法

以下 22 项按 [DeepSeek Harness 的对照版本](https://github.com/deepseek-ai/deepseek-harness/tree/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills)列出。标题链接到该版本的原文。正文中的本地名称指 Seed 发行时的对应方法，使派生项目裁剪可选入口时仍能保留来源记录。初始化与六文档交接属于 Seed 自身设计。

## 全部 Skill

### [agent-experience](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/agent-experience/SKILL.md)

`seek-agent-experience` 处理模型如何发现工具、理解参数、取得所需结果，以及上下文变化的实际成本。

### [cordis-styling-nitpicking](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/cordis-styling-nitpicking/SKILL.md)

资源所有权和销毁顺序归入 `seek-code-review` 的资源生命周期参考。保留停止接收、等待在途工作、释放资源的因果关系。

### [dsh-archive-agent-notes](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-archive-agent-notes/SKILL.md)

`seek-notes` 按未来决策价值处理取代、保留、删除与归档。已封存记录的内容及其基准受检查器保护。

### [dsh-ci-test-reliability](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-ci-test-reliability/SKILL.md)

`seek-test-reliability` 保留确定性同步、测试隔离、资源清理和偶发失败诊断。

### [dsh-client-ui-ux](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-client-ui-ux/SKILL.md)

`seek-ui` 按交互影响选择实际使用场景，区分复用既有控件和设计新资产。对齐、间距、图标的参考按当前问题读取。

### [dsh-code-review](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-code-review/SKILL.md)

`seek-code-review` 从需求、变更入口、消费者和回归证据开始；副作用、资源和时序变化触发对应专项。

### [dsh-create-upgrade-guide](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-create-upgrade-guide/SKILL.md)

`seek-create-upgrade-guide` 面向需要采取迁移动作的使用者。保留版本边界、旧新行为、验证步骤和恢复条件。

### [dsh-cua-macos-signing](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-cua-macos-signing/SKILL.md)

未随 Seed 分发签名、凭据管理脚本及其测试。此流程依赖上游产品的发布环境。

### [dsh-doc](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-doc/SKILL.md)

`seek-doc` 提供事实归属、按影响核验和文档迁移方法。范围、出处与原始参考见下方「支撑文件去向」。

### [dsh-error-handling](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-error-handling/SKILL.md)

`seek-error-handling` 区分未执行、部分完成、已提交和结果未知，沿真实边界验证恢复和安全重试。

### [dsh-find-simplifications](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-find-simplifications/SKILL.md)

`seek-find-simplifications` 保留动态消费者、能力损失、替代成本和只读审查的判断。产品历史案例提炼为通用反例。

### [dsh-merging-stacked-prs](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-merging-stacked-prs/SKILL.md)

`seek-merging-stacked-prs` 处理有依赖关系的变更请求、重新定基后的审查和逐层合并验证。

### [dsh-official-plugin-artwork](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-official-plugin-artwork/SKILL.md)

未随 Seed 分发官方品牌素材或其制作流程。

### [dsh-pr-description](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-pr-description/SKILL.md)

`seek-pr-description` 根据项目已有格式说明变更和验证，保护人工维护的正文及附件。额外披露由目标项目的协作约定决定。

### [dsh-pre-push-checks](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-pre-push-checks/SKILL.md)

`seek-verify` 按真实差异选择证据，核对结果是否适用于最终版本，推送后检查对应提交。

### [dsh-prose-standard](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-prose-standard/SKILL.md)

`seek-prose` 保留使用者依赖的条件、时序、责任、例外和失败后果；文字确认有取舍时再查对照示例。

### [dsh-responsive-ui](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-responsive-ui/SKILL.md)

`seek-responsive-ui` 处理可用空间或输入方式改变时的操作可达性、焦点和草稿。支持范围由项目确定。

### [dsh-session-projection](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-session-projection/SKILL.md)

已有事件与派生状态的系统可使用 `seek-code-review` 的状态投影参考。保留重放等价、可恢复状态和消费者兼容的判断。

### [dsh-speed-up-perf](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-speed-up-perf/SKILL.md)

`seek-speed-up-perf` 从真实慢点和可重复输入开始。交付性能优化或设置预算时，比较等价负载、输出和资源成本。

### [dsh-translate-docs](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-translate-docs/SKILL.md)

`seek-translate-docs` 保留独立、显式按名调用的扩展翻译流程。普通语言同步遵循目标项目已有的发布约定。

### [dsh-trim-cot-leakage](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-trim-cot-leakage/SKILL.md)

`seek-trim-cot-leakage` 清理失效的会话与审查叙事，保留仍有意义的限制、未决选择、可核实的理由和反例。

### [record-browser-gif](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/record-browser-gif/SKILL.md)

`seek-record-browser-gif` 检查实际录制过程、编码结果及分享边界。上游编码器及其测试未随 Seed 分发。

## 支撑文件去向

| 原始材料 | Seed 中保留的内容 |
| --- | --- |
| [初始文档方法](https://github.com/deepseek-ai/deepseek-harness/blob/8bd073392eef6f54e921a093b95076248eb08cbb/.agents/skills/dsh-doc/SKILL.md)；[文档分层](https://github.com/deepseek-ai/deepseek-harness/blob/2e39e70496aa02986ca6a820c5d497e816b69d7e/docs/AGENTS.md)、[写作方法](https://github.com/deepseek-ai/deepseek-harness/blob/2e39e70496aa02986ca6a820c5d497e816b69d7e/.agents/skills/dsh-doc-writing/SKILL.md) | `docs/AGENTS.md` 定义文档职责；`seek-doc` 的参考分别处理读者任务、操作取证、迁移与生成物、实际渲染及交付回查。分组、模块参考和教程骨架按读者问题合并。 |
| [初始表达方法](https://github.com/deepseek-ai/deepseek-harness/blob/8bd073392eef6f54e921a093b95076248eb08cbb/.agents/skills/dsh-prose-standard/SKILL.md)、[原始示例](https://github.com/deepseek-ai/deepseek-harness/blob/8bd073392eef6f54e921a093b95076248eb08cbb/.agents/skills/dsh-prose-standard/references/examples.md)；[表达规范补充对照](https://github.com/deepseek-ai/deepseek-harness/blob/2e39e70496aa02986ca6a820c5d497e816b69d7e/.agents/skills/dsh-prose-standard/SKILL.md) | `seek-prose` 的覆盖参考按文字类型选择，示例保留会改变行为含义的正反例。过程残留清理另有按名入口。改编示例不约束应用的实现方式。 |
| 上游的文档站发布、元数据、翻译配对与模块模板 | 目标项目确有对应读者、生成器或站点时才核对其消费方式。升级步骤由 `seek-create-upgrade-guide` 负责。 |
| 上游的界面对齐、间距、图标、CI 偶发故障参考 | 对应方法保留可观测的几何、状态或时序判断。数值、资产规范、运行器和工具选择由项目已有约定决定。 |

## 事实归属、兼容与失败验证

[写作取证](https://github.com/deepseek-ai/deepseek-harness/blob/841f76d3c51966375ebed9b25512ebce4ac02079/.agents/skills/dsh-doc-writing/SKILL.md#fact-check-procedure-test-do-not-assume)和[变更审查](https://github.com/deepseek-ai/deepseek-harness/blob/841f76d3c51966375ebed9b25512ebce4ac02079/.agents/skills/dsh-code-review/SKILL.md#blocking-requirements)补充了对外行为变化后的实际入口验证。[持久化变更参考](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/.agents/skills/dsh-doc/templates/persistence-change.md)中的双向兼容判断仅用于存在跨版本读写方的场景。固定类型报告、产品目录及双语言制品由上游维护。

## 自动检查取舍

Notes 的[分类](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/scripts/verify-agent-note-classification.ts)、[格式](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/scripts/verify-agent-note-format.ts)和[归档封存](https://github.com/deepseek-ai/deepseek-harness/blob/fcc0ad462172522aaf5c93a7b2e01f6b9f0b0159/scripts/archived-agent-notes.ts)是检查器的来源。Seed 在自己的 Notes 目录验证这些规则，首次实际归档时生成清单，并核对已封存记录的基准。业务项目已有的提案目录可独立使用。六个文档入口、Skill 元数据和活跃文档链接的检查范围见[验证说明](testing.md)。

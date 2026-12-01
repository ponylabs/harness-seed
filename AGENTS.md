# 开发约定

## 开始工作

从 [README](README.md) 确认项目用途，核对分支、已有修改和本次验收目标。遵循宿主指令优先级，沿改动路径读取适用的子 AGENTS 和模块说明。审查交付发现，实施遵循用户授权范围。

## 始终适用

- 沿实际接口和调用方核实行为。实现与已确认的要求冲突时报告证据。新规则要有可追溯的需要和适用范围，可机械判断的规则接入实际检查，并用反例验证。
- 按风险验证改动，缺陷优先复现。保留测试和预算的约束，例外限定到有依据的范围。交付前核对最终差异，说明通过、失败、未运行及剩余责任，分别标明本地和远端结果。
- 现行说明按[文档约定](docs/AGENTS.md)原位更新，长期事实和引用都未变时允许零文档改动。中断时让后续会话能找回必要选择和阻塞。需要保留长期取舍时遵循 [Notes 规范](.agents/notes/README.md)。
- 提交前检查敏感信息和无关改动，使用项目约定的语言说明目的。推送、发布、历史重写、权限与生产操作按明确授权执行。

## 按任务读取 Skill

只读取与当前任务或风险匹配的入口，参考资料按需打开。

| 任务或风险 | 入口 |
| --- | --- |
| 新项目首次交接，或按要求为已有项目引入模板 | [初始化](.agents/skills/seek-initialize/SKILL.md) |
| 项目事实、结构或文档生命周期；发布切换、退役或对外行为改变（即使没改 Markdown） | [文档维护](.agents/skills/seek-doc/SKILL.md) |
| 撰写或重写说明、注释和提示词，精简契约，或专门审查表达质量 | [表达标准](.agents/skills/seek-prose/SKILL.md) |
| Notes 取代、保留、删除与归档 | [Agent Notes](.agents/skills/seek-notes/SKILL.md) |
| 实现、接口、测试、规则和文档变更审查 | [代码审查](.agents/skills/seek-code-review/SKILL.md) |
| 提交推送前检查与证据失效判断 | [验证](.agents/skills/seek-verify/SKILL.md) |
| 失败、副作用、重试、取消与降级 | [错误处理](.agents/skills/seek-error-handling/SKILL.md) |
| 并发、时序、资源与不稳定测试 | [测试可靠性](.agents/skills/seek-test-reliability/SKILL.md) |
| 界面、交互与视觉设计和审查 | [界面](.agents/skills/seek-ui/SKILL.md) |
| 设计 Skill、上下文加载、工作流或模型可见工具 | [Agent 体验](.agents/skills/seek-agent-experience/SKILL.md) |
| 不同屏幕、输入方式与响应式适配 | [响应式界面](.agents/skills/seek-responsive-ui/SKILL.md) |
| 有依据地寻找简化与删除机会 | [简化分析](.agents/skills/seek-find-simplifications/SKILL.md) |
| 清理文字中的会话、审查过程残留 | [过程残留清理](.agents/skills/seek-trim-cot-leakage/SKILL.md) |
| 性能定位、基准与优化 | [性能分析](.agents/skills/seek-speed-up-perf/SKILL.md) |
| 编写或更新 PR 说明 | [PR 说明](.agents/skills/seek-pr-description/SKILL.md) |
| 已授权的依赖 PR 链处理 | [依赖 PR](.agents/skills/seek-merging-stacked-prs/SKILL.md) |
| 对外破坏性变化与升级说明 | [升级指南](.agents/skills/seek-create-upgrade-guide/SKILL.md) |
| 录制真实界面演示 | [界面录制](.agents/skills/seek-record-browser-gif/SKILL.md) |

扩展翻译流程只允许用户明确按名称调用 [seek-translate-docs](.agents/skills/seek-translate-docs/SKILL.md)。其他 Skill 不得自动选择或加载它。普通多语言同步按项目已有文档约定处理，不因此启动扩展流程。

## 本仓库验证

维护模板时按[开发说明](docs/development.md)选择改动入口。结构检查、分发检查和实际 Agent 场景的运行方法及覆盖范围见[测试说明](docs/testing.md)。

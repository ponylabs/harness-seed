# Harness Seed

Harness Seed 为使用 Agent 协作的项目提供六个文档入口、按任务读取的 Skill 和可独立运行的结构检查。它可以接入已有项目，也可以作为新项目的起点。

## 使用模板

复制模板后，让 Agent 读取 [AGENTS.md](AGENTS.md) 和[初始化说明](.agents/skills/seek-initialize/SKILL.md)，从第一个交付目标开始。接入已有项目时，先核对现有约定、实现和可执行的验证入口。新项目尚未选定的界面形式、技术栈和部署环境可以保持待定，等具体需求需要时再作决定。

初始化完成后，本页写成目标项目自己的用途和使用入口。保留项目实际用得上的 Skill、适用的版权声明和许可，维护受影响的引用，并把业务验证接入项目自己的交付流程。Seed 分发测试只用于维护模板。

## 维护 Harness Seed

- [开发说明](docs/development.md)和[验证说明](docs/testing.md)记录本仓库实际使用的工具、命令和 CI。随附检查器使用 Python 3.10 或以上及标准库，派生项目按自己的实现选择业务工具。
- [文档约定](docs/AGENTS.md)定义六个入口及专题的创建条件，[架构说明](docs/architecture.md)解释文档、方法与检查器的职责。
- Skill 的文件入口为 `.agents/skills/<名称>/SKILL.md`。支持自动发现的宿主可以按任务加载，其他宿主可沿根 AGENTS 中的链接读取。项目需要宿主专用入口时，可以直接引用同一份方法。
- [迁移映射](docs/upstream-mapping.md)记录上游方法的来源与取舍。[第三方声明](THIRD_PARTY_NOTICES.md)及其引用的许可原文随适用的改编材料保留。Seed 自行新增部分的统一开源许可尚待所有者决定。

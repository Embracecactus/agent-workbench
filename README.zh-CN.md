# Agent Workbench

[English](README.md)

面向长期 AI 协作开发的可复用 Skills、提示词和工作流工具库。

首个 Skill 是 `maintain-project-memory`。它把长期项目事实、当前进展、重要决策、验证证据、阶段里程碑和 Agent 交接记录保存在目标仓库中，避免依赖冗长聊天记录恢复上下文。

## 已包含的 Skill

### maintain-project-memory

适用于：

- 安全初始化 `memory/` 与 `progress/`；
- 上下文丢失或更换 Agent 后恢复项目状态；
- 在实现、测试、提交和部署后建立可信检查点；
- 为测试、研究或开发 Agent 创建有明确边界的任务包；
- 将已完成阶段归档，并用 ADR 保存重要决策；
- 检查缺失文件、过期结论、状态冲突和敏感信息。

初始化脚本不会覆盖已有记忆文件，也不会替换已有 `AGENTS.md`，只会追加带边界标记的项目记忆规约。

## 安装

克隆仓库并复制 Skill：

```bash
git clone https://github.com/Embracecactus/agent-workbench.git
mkdir -p ~/.codex/skills
cp -R agent-workbench/skills/maintain-project-memory ~/.codex/skills/
```

重新启动一个 Codex 会话后即可自动发现。

如果需要持续开发 Skill，也可以使用符号链接：

```bash
ln -s /absolute/path/to/agent-workbench/skills/maintain-project-memory ~/.codex/skills/maintain-project-memory
```

目标路径已经存在时不要重复创建链接。

## 使用示例

初始化当前仓库：

```text
使用 $maintain-project-memory 预览并初始化当前仓库的项目记忆，然后只根据 Git、代码、测试和部署证据填写真实状态。
```

恢复中断项目，但不修改文件：

```text
使用 $maintain-project-memory 恢复项目上下文。读取记忆索引和当前进展，核对 Git 后告诉我当前状态、风险和下一步，不要修改代码。
```

更多提示词参见 [examples/prompts.md](examples/prompts.md)。

## 初始化后的结构

```text
目标仓库/
├── AGENTS.md
├── memory/
│   ├── INDEX.md
│   ├── PROJECT.md
│   ├── ARCHITECTURE.md
│   ├── RULES.md
│   ├── OPERATIONS.md
│   └── decisions/
└── progress/
    ├── CURRENT.md
    ├── ROADMAP.md
    ├── tasks/
    ├── verification/
    └── milestones/
```

## 验证

验证仓库内所有 Skill，并在临时 Git 仓库执行初始化端到端测试：

```bash
python3 scripts/validate_repository.py
```

## 安全边界

- 代码、Git、测试、配置和部署证据始终是事实来源。
- `memory/` 保存长期事实，`progress/` 保存短期状态。
- 默认由主协调 Agent 单独维护 `progress/CURRENT.md`。
- 记忆规约不会自动授予提交、推送、部署、删除或覆盖文件的权限。
- 严禁保存密码、令牌、密钥、个人信息和原始生产数据。

## 许可证

仓库所有者尚未选择开源许可证。在添加许可证之前保留所有权利。

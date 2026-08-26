# Agent Workbench

[English](README.md)

面向长期 AI 协作开发的可复用 Skills、提示词和工作流工具库。

本仓库提供用于持久化项目上下文和规范实现前设计讨论的 Codex Skills。

## 已包含的 Skill

### maintain-project-memory

适用于：

- 初始化精简的 `memory/` 与 `progress/` 结构；
- 仅在显式调用该 Skill 时，于上下文压缩、丢失或更换 Agent 后恢复项目；
- 仅通过显式调用该 Skill 为材料性变化建立 checkpoint；
- 保存已接受的长期规则和架构决策，不复制当前状态；
- 仅在交接需要跨会话保存时创建有边界的任务包；
- 检查过期结论、重复状态、证据冲突和敏感信息。

该 Skill 为 opt-in，不会注入普通任务。初始化脚本不会覆盖已有记忆文件；
它保留 `AGENTS.md` 标记块以外的内容，并把旧版受管区块刷新为简短的
opt-in 指针；该区块不会触发自动恢复或 checkpoint。

### clarify-requirements-and-architecture

适用于：

- 直接进入轻量的澄清、评审、方案比较、ADR 或交接操作；
- 将证据读取权限与修改、实现权限分开处理；
- 只解决会实质改变当前结果的不确定性；
- 评审已有方案时 findings-first，只比较真正存在的备选方案；
- 仅在需要时加载正式 baseline、ADR、风险评审和交接格式。

Skill 在用户要求的输出处停止，未经明确授权不会进入实现。

## 安装

克隆仓库并复制 Skill：

```bash
git clone https://github.com/Embracecactus/agent-workbench.git
mkdir -p ~/.codex/skills
cp -R agent-workbench/skills/maintain-project-memory ~/.codex/skills/
cp -R agent-workbench/skills/clarify-requirements-and-architecture ~/.codex/skills/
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
使用 $maintain-project-memory 预览并初始化最小项目记忆结构。保留已有指令，只填写恢复工作所需且已经验证的事实。
```

恢复中断项目，但不修改文件：

```text
使用 $maintain-project-memory 恢复项目上下文。执行任何操作前，依次核对 Git、INDEX.md、CURRENT.md 以及它链接的当前证据；随后回报包含当前目标、分支/HEAD、已完成工作、精确下一步或阻塞、禁止事项的恢复校验。不要用历史档案填补空白，也不要修改文件。
```

更多提示词参见 [examples/prompts.md](examples/prompts.md)。

## maintain-project-memory 初始化后的结构

```text
目标仓库/
├── AGENTS.md
├── memory/
│   ├── INDEX.md
│   ├── ARCHITECTURE.md
│   ├── RULES.md
│   └── decisions/
└── progress/
    ├── CURRENT.md
    └── verification/
```

Skill 内仍提供可选任务交接模板，但初始化不会创建任务文件、路线图、运维手册、里程碑、SOP 或测试计划。

## 验证

验证仓库内所有 Skill，并在临时 Git 仓库执行初始化端到端测试：

```bash
python3 scripts/validate_repository.py
```

项目记忆 checker 只验证自身最小结构。不得把它接入产品构建、固件构建、测试或发布门禁，使结果依赖文档措辞。

## 安全边界

- 代码、Git、测试、配置、制品和运行时证据始终是事实来源。
- 每个事实只有一个 canonical owner，其他文档只链接它。
- 长期规则和稳定架构保存在 `memory/`；`progress/CURRENT.md` 只保存当前快照。
- `memory/INDEX.md` 只保存链接，历史结果不得成为第二份当前状态。
- 当记忆与 Git、运行时证据或用户最新要求冲突时，必须在可见的恢复校验处停止并先解决冲突。
- 日常编辑、普通构建、小测试、重试和结论未变化的验证不触发 checkpoint。
- 项目记忆不扩展实现范围，也不定义额外验证工作。
- 初始化不会自动授予提交、推送、部署、删除或覆盖文件的权限。
- 严禁保存密码、令牌、密钥、个人信息和原始生产数据。

## 许可证

仓库所有者尚未选择开源许可证。在添加许可证之前保留所有权利。

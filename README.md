# Agent Workbench

[简体中文](README.zh-CN.md)

Reusable skills, prompts, and workflow assets for long-running AI-assisted software projects.

The repository starts with `maintain-project-memory`, a Codex skill that keeps durable project facts, current progress, decisions, verification evidence, milestones, and agent handoffs inside the target repository without relying on raw chat history.

## Included skills

### maintain-project-memory

Use it to:

- initialize a safe `memory/` and `progress/` structure;
- resume work after a context reset;
- checkpoint verified implementation, test, commit, and deployment state;
- prepare bounded task packets for specialist agents;
- archive completed phases and preserve material decisions as ADRs;
- audit memory for missing files, stale claims, conflicts, or secrets.

The initializer never overwrites existing memory files. It preserves existing `AGENTS.md` content and adds only a marked protocol block.

## Install

Clone the repository and copy the skill into your Codex skills directory:

```bash
git clone https://github.com/Embracecactus/agent-workbench.git
mkdir -p ~/.codex/skills
cp -R agent-workbench/skills/maintain-project-memory ~/.codex/skills/
```

Start a new Codex session so the installed skill is discovered.

For active skill development, use a symbolic link instead of copying:

```bash
ln -s /absolute/path/to/agent-workbench/skills/maintain-project-memory ~/.codex/skills/maintain-project-memory
```

Do not create the link if that destination already exists.

## Use

Initialize memory in the current repository:

```text
Use $maintain-project-memory to preview and initialize repository memory, then populate it only with facts verified from Git, code, tests, and deployment evidence.
```

Resume an interrupted project without modifying it:

```text
Use $maintain-project-memory to restore project context. Read the memory index and current progress, verify important claims against Git, and report the current state, risks, and next actions without changing files.
```

See [examples/prompts.md](examples/prompts.md) for more reusable prompts.

## Generated structure

```text
target-repository/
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

## Validate

Run the repository validator, including an end-to-end initialization test in a temporary Git repository:

```bash
python3 scripts/validate_repository.py
```

## Safety model

- Source code, Git, tests, configuration, and deployment evidence remain authoritative.
- Durable facts belong in `memory/`; volatile work state belongs in `progress/`.
- The coordinating agent is the default single writer for `progress/CURRENT.md`.
- Initialization does not grant authority to commit, push, deploy, delete, or overwrite work.
- Secrets, credentials, personal data, and raw production records must never be stored in project memory.

## License

No open-source license has been selected yet. All rights are reserved until the repository owner adds one.

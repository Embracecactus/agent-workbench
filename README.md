# Agent Workbench

[简体中文](README.zh-CN.md)

Reusable skills, prompts, and workflow assets for long-running AI-assisted software projects.

The repository contains Codex skills for durable project context and disciplined pre-implementation design work.

## Included skills

### maintain-project-memory

Use it to:

- initialize a small `memory/` and `progress/` structure;
- explicitly invoke the skill to resume after context compaction, a reset, or a new session;
- checkpoint material changes only through an explicit skill invocation;
- preserve accepted rules and architecture decisions without duplicating current status;
- prepare an optional bounded handoff packet when it must survive a session boundary;
- audit memory for stale claims, duplication, conflicts, or secrets.

The skill is opt-in and is not injected into ordinary tasks. The initializer
never overwrites existing memory files. It preserves content outside the marked
`AGENTS.md` block and refreshes older managed blocks to a short opt-in pointer;
the block never triggers automatic resume or checkpoint work.

### clarify-requirements-and-architecture

Use it to:

- route directly to lightweight clarification, review, comparison, ADR, or handoff work;
- keep evidence permissions separate from modification and implementation authority;
- resolve only uncertainties that can materially change the requested result;
- review existing proposals with findings first and compare only real alternatives;
- load formal baseline, ADR, risk-review, and handoff formats only when needed.

The skill stops at the requested output and never enters implementation without explicit authorization.

## Install

Clone the repository and copy the skill into your Codex skills directory:

```bash
git clone https://github.com/Embracecactus/agent-workbench.git
mkdir -p ~/.codex/skills
cp -R agent-workbench/skills/maintain-project-memory ~/.codex/skills/
cp -R agent-workbench/skills/clarify-requirements-and-architecture ~/.codex/skills/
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
Use $maintain-project-memory to preview and initialize the minimal repository memory structure. Preserve existing instructions and populate only verified facts needed to resume work.
```

Resume interrupted work without modifying it:

```text
Use $maintain-project-memory to restore project context. Before acting, inspect Git, INDEX.md, CURRENT.md, and only its active evidence links; then report a resume checksum with the objective, branch/HEAD, completed work, exact next action or blocker, and forbidden actions. Do not inspect archives to fill gaps or modify files.
```

See [examples/prompts.md](examples/prompts.md) for more reusable prompts.

## maintain-project-memory generated structure

```text
target-repository/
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

The skill includes an optional task-handoff template, but initialization does not add task files, roadmaps, operations manuals, milestones, SOPs, or test plans.

## Validate

Run the repository validator, including an end-to-end initialization test in a temporary Git repository:

```bash
python3 scripts/validate_repository.py
```

The project-memory checker validates its own minimal structure. It must not be used as a product build, firmware build, test, or release gate whose result depends on documentation wording.

## Safety model

- Source code, Git, tests, configuration, artifacts, and runtime evidence remain authoritative.
- Each fact has one canonical owner; other documents link to it.
- Durable rules and architecture belong in `memory/`; only the current snapshot belongs in `progress/CURRENT.md`.
- `memory/INDEX.md` stays link-only; historical results never become a second current-state owner.
- Resume must stop at a visible checksum when memory conflicts with Git, runtime evidence, or the latest user request.
- Routine edits, builds, small tests, retries, and unchanged verification do not trigger checkpoints.
- Project memory does not expand implementation scope or define additional verification work.
- Initialization does not grant authority to commit, push, deploy, delete, or overwrite work.
- Secrets, credentials, personal data, and raw production records must never be stored in project memory.

## License

No open-source license has been selected yet. All rights are reserved until the repository owner adds one.

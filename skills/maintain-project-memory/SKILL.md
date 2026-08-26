---
name: maintain-project-memory
description: Explicitly initialize, resume, checkpoint, hand off, decide, or audit a minimal version-controlled project memory layer. Use only when the user invokes this skill or directly asks to maintain project memory; do not use for ordinary coding, Git sync, builds, tests, task completion, new sessions, or generic continuation.
---

# Maintain Project Memory

Keep a small, verified context layer that helps a fresh agent resume work. Treat memory as an opt-in index and checkpoint mechanism, not as a mandatory phase of normal project work, a project-management system, testing policy, or substitute for code and existing project documentation.

## Default boundary

- Do not read or write memory files during ordinary implementation, debugging, review, builds, tests, Git operations, or completion summaries.
- A new session, context compaction, merge, deployment, hardware result, or completed task does not by itself trigger this skill.
- Do not run extra tests, builds, repository-wide searches, or history scans solely to update memory.
- When the user asks only to discuss or review the memory approach, make no file changes.

## Select the operation

- **Initialize**: create the minimal memory structure and add the managed protocol to `AGENTS.md`.
- **Resume**: reconstruct current context from the index, current snapshot, repository evidence, and only the linked files needed for the task.
- **Checkpoint**: update only the canonical records affected by a material change.
- **Decision**: record an accepted, durable architecture or project rule as an ADR.
- **Handoff**: prepare a bounded task packet; persist it only when a cross-session record is useful.
- **Audit**: find stale claims, duplication, secrets, or contradictions with authoritative evidence.

Do not initialize or modify files when the user requested discussion or review only.

## Use the minimal default

Give each fact one owner:

- `memory/INDEX.md`: links only.
- `memory/RULES.md`: durable accepted rules.
- `memory/ARCHITECTURE.md`: stable boundaries and interfaces.
- `memory/decisions/`: accepted material decisions and reversal signals.
- `progress/CURRENT.md`: the sole current-state snapshot, kept near 100 lines.
- `progress/verification/`: optional phase-level conclusions, not raw runs.

Link existing canonical documents instead of copying them. Replace stale
`CURRENT.md` state rather than appending history. Do not create parallel
roadmaps, task logs, SOPs, test plans, or status owners. Never delete legacy or
user-authored memory without authorization.

## Initialize safely

Inspect existing `AGENTS.md`, `memory/`, and `progress/`, then preview:

```bash
python3 <skill-dir>/scripts/project_memory.py init --repo <repository-root> --dry-run
```

If compatible and authorized, run without `--dry-run`, record only verified
facts needed for resumption, then check the structure:

```bash
python3 <skill-dir>/scripts/project_memory.py check --repo <repository-root>
```

Do not wire this documentation check into product builds or test gates.

## Resume only when requested

For an explicit memory resume, read applicable `AGENTS.md`, Git
root/branch/HEAD/dirty state, `memory/INDEX.md`, and `progress/CURRENT.md`.
Read only records directly linked for the active task and verify only claims
that affect the next action. Do not scan archives, old branches, or sibling
projects.

Before acting, give a short checksum: objective; repository/branch/HEAD;
completed baseline; next action or blocker; forbidden scope. Repository and
runtime evidence override stale memory. Report conflicts, but repair memory
only when requested.

## Checkpoint only on request

Checkpoint only when explicitly requested or required by a repository
instruction, and only for a durable milestone, accepted decision, changed
baseline, major risk, blocker, or scope change. Never auto-checkpoint routine
edits, builds, tests, retries, merges, deployments, hardware results, or task
completion.

Verify only facts being recorded. Update `CURRENT.md` by default; touch rules,
architecture, ADRs, verification records, or `INDEX.md` only when their own
canonical facts changed. Summarize existing evidence instead of copying logs;
reuse a verification record while its conclusion is unchanged. Use ISO 8601
dates and distinguish facts, decisions, assumptions, and questions. Report
changed files; do not commit or push unless authorized.

## Coordinate handoffs without extra bookkeeping

Keep handoffs in the conversation unless persistence is requested. Then use
`assets/optional/TASK-template.md`, link `CURRENT.md` instead of duplicating it,
and keep one writer unless ownership is explicitly delegated.

## Protect integrity and privacy

- Never store passwords, private keys, tokens, session cookies, personal data, or unredacted production records.
- Do not claim tests, commits, pushes, deployments, or backups without direct evidence.
- Do not silently convert a proposal into an accepted rule or decision.
- Do not overwrite user-authored instructions or unrelated repository changes.
- Do not let generated memory replace source code, migrations, tests, existing specifications, or operational logs.

## Completion criteria

Finish when the requested memory operation is complete and every changed claim has proportionate evidence. Require the structure checker only for initialization, repair, or an explicit structural audit; documentation wording is never a product-build criterion.

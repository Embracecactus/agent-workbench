---
name: maintain-project-memory
description: Opt-in initialization, resume, checkpointing, decisions, handoffs, and audits for minimal version-controlled project memory. Invoke only as $maintain-project-memory; ordinary work, task completion, new sessions, and generic continuation must not trigger it.
---

# Maintain Project Memory

Project memory is an optional cross-session index and snapshot, not part of
normal task execution.

## Core rules

- Perform only the requested memory operation. Discussion alone authorizes no
  writes, and memory maintenance must not cause extra searches, builds, or
  tests.
- Give each fact one owner: `INDEX.md` holds links; `RULES.md`,
  `ARCHITECTURE.md`, and `decisions/` hold durable facts; `CURRENT.md` is the
  sole current snapshot and has one writer unless delegated;
  `verification/` holds optional phase conclusions, never raw logs.
- Link existing documents instead of copying them. Replace stale `CURRENT.md`
  state; never append history or create parallel status, task, or test systems.

## Operations

- **Initialize:** inspect existing `AGENTS.md`, `memory/`, and `progress/`.
  Preview `project_memory.py init --repo <root> --dry-run`; if authorized, run
  it, then `project_memory.py check`. Its managed block is only an opt-in
  pointer.
- **Resume:** read applicable instructions, Git root/branch/HEAD/dirty state,
  `INDEX.md`, `CURRENT.md`, and only active links. Verify claims affecting the
  next action, then report objective, branch/HEAD, completed baseline, next
  action or blocker, and forbidden scope. Report conflicts without repairing
  them unless requested.
- **Checkpoint:** only for an explicitly requested durable milestone,
  decision, changed baseline, major risk, blocker, or scope change. Update
  `CURRENT.md` by default; touch other owners only when their facts changed.
  Reuse evidence and never auto-checkpoint task events.
- **Decision:** record an accepted durable choice, consequences, alternatives,
  and reversal signals; never turn a proposal into an accepted decision.
- **Handoff:** keep it in conversation unless persistence is requested; then
  use `assets/optional/TASK-template.md` and link rather than copy `CURRENT.md`.
- **Audit:** report stale, duplicate, contradictory, unnecessary, or sensitive
  content. Propose deletions separately.

## Integrity

Record verified facts, decisions, assumptions, and questions distinctly;
repository and runtime evidence override stale memory. Never store secrets or
unredacted records, remove user-authored files, or commit, push, or deploy
without authorization. Use the checker only for initialization, repair, or an
explicit audit—not as a product gate.

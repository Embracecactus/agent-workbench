---
name: maintain-project-memory
description: Initialize, repair, audit, or maintain version-controlled project memory and current-progress records for long-running work across context resets and multi-agent handoffs. Use when a user asks to prevent context loss, create repository memory, record current status or milestones, preserve decisions as ADRs, prepare or consume an agent handoff, resume a project, or coordinate multiple agents through durable repository context.
---

# Maintain Project Memory

Maintain a small, verified, repository-native context layer. Separate durable facts from volatile progress so a fresh agent can resume without loading raw conversation history.

## Select the operation

- **Initialize**: create the memory structure and add the managed protocol to `AGENTS.md`.
- **Resume**: rebuild task context from repository evidence and the memory index.
- **Checkpoint**: update current progress after a material implementation, test, commit, deployment, blocker, or decision.
- **Handoff**: create a bounded task packet or verification record for another agent.
- **Archive**: move completed phase details into a milestone and shrink current progress.
- **Audit**: detect missing structure, stale claims, duplication, secrets, or contradictions with Git and code.

Do not initialize or modify files when the user requested discussion or review only.

## Initialize safely

Locate the repository root and inspect any existing `AGENTS.md`, `memory/`, and `progress/` content first. Preserve project-specific instructions.

Run the bundled initializer in preview mode:

```bash
python3 <skill-dir>/scripts/project_memory.py init --repo <repository-root> --dry-run
```

If the proposed paths are compatible with the repository and mutation is authorized, run it without `--dry-run`. The initializer creates missing files only and appends a marked protocol block to `AGENTS.md`; it does not overwrite existing memory files.

Then replace template prompts with verified project facts. Keep unknown information explicitly marked `Unknown`; never invent historical state.

Validate the structure:

```bash
python3 <skill-dir>/scripts/project_memory.py check --repo <repository-root>
```

## Resume with progressive disclosure

Read in this order:

1. Repository and parent `AGENTS.md` instructions.
2. `memory/INDEX.md`.
3. `progress/CURRENT.md`.
4. Only the durable-memory, task, decision, or verification files routed by those documents.
5. Git status/log and relevant code or configuration to verify claims needed for the current task.

Treat repository evidence as authoritative when memory conflicts with code, Git, tests, or deployed state. Correct the stale memory during the next authorized checkpoint and record the evidence used.

## Maintain information boundaries

Store information according to its lifetime:

- `memory/`: durable product intent, architecture, business rules, conventions, operations, and accepted decisions.
- `progress/CURRENT.md`: concise present state, active scope, next actions, blockers, verification, deployment, and rollback information.
- `progress/tasks/`: bounded work packets for agents.
- `progress/verification/`: test, review, benchmark, and deployment evidence.
- `progress/milestones/`: completed phase summaries and historical checkpoints.

Do not copy the same fact into many files. Link to its canonical location. Do not use raw chat transcripts as memory.

Keep `memory/INDEX.md` and `progress/CURRENT.md` scannable, normally under 200 lines each. Archive completed details instead of letting `CURRENT.md` grow indefinitely.

## Checkpoint material changes

Checkpoint after any of these events:

- requirements or business rules become accepted;
- architecture or security decisions change;
- a meaningful feature or fix lands;
- tests reveal a regression, risk, or new baseline;
- a commit is created or pushed;
- a release is deployed or rolled back;
- work becomes blocked or ownership changes.

At a checkpoint:

1. Verify branch, commit, worktree, tests, and deployment facts that will be recorded.
2. Update durable files only for stable changes.
3. Update `progress/CURRENT.md` with timestamp, evidence, current state, next actions, and risks.
4. Add an ADR for a material decision with alternatives and reversal conditions.
5. Add a milestone when a phase completes, then remove finished detail from `CURRENT.md`.
6. Report memory changes with the implementation changes; do not commit or push unless authorized.

Use ISO 8601 dates and include a time zone for deployment or verification timestamps. Distinguish verified facts, decisions, assumptions, and open questions.

## Coordinate multiple agents

Use the primary agent as the single writer for `progress/CURRENT.md` unless file ownership is explicitly delegated. Multi-agent depth does not replace durable context.

Before delegation, create or provide a task packet containing:

- objective and user outcome;
- allowed and forbidden scope;
- exact context files to read;
- acceptance criteria and required evidence;
- mutation, commit, push, and deployment authority;
- expected handoff format.

Ask specialist agents to return results in a task or verification record. The primary agent validates and merges those results into current progress. Prefer one coordinator-to-specialist layer; add deeper delegation only for independently bounded work.

## Protect integrity and privacy

- Never store passwords, private keys, tokens, session cookies, personal data, or unredacted production records.
- Do not claim tests, commits, pushes, deployments, or backups without direct evidence.
- Do not silently convert a proposal into an accepted decision.
- Do not overwrite user-authored instructions or unrelated repository changes.
- Do not let generated memory become a substitute for source code, migrations, tests, or operational logs.

## Completion criteria

Finish only when the requested operation is complete, the checker passes or exceptions are explained, recorded facts have evidence, and the next agent can identify current state and next action without reading the prior conversation.

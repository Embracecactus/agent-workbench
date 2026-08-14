---
name: maintain-project-memory
description: Maintain a minimal, version-controlled project context layer for durable rules, architecture decisions, current progress, phase-level verification, and resumable handoffs. Use when a user asks to initialize or audit repository memory, resume after context compaction, context loss, or a new session, repair stale or conflicting current state, record a material checkpoint or ADR, or preserve a bounded cross-session handoff without duplicating project status across documents.
---

# Maintain Project Memory

Keep a small, verified context layer that helps a fresh agent resume work. Treat memory as an index and checkpoint mechanism, not as a project-management system, testing policy, or substitute for code and existing project documentation.

## Select the operation

- **Initialize**: create the minimal memory structure and add the managed protocol to `AGENTS.md`.
- **Resume**: reconstruct current context from the index, current snapshot, repository evidence, and only the linked files needed for the task.
- **Checkpoint**: update only the canonical records affected by a material change.
- **Decision**: record an accepted, durable architecture or project rule as an ADR.
- **Handoff**: prepare a bounded task packet; persist it only when a cross-session record is useful.
- **Audit**: find stale claims, duplication, secrets, or contradictions with authoritative evidence.

Do not initialize or modify files when the user requested discussion or review only.

## Use the minimal default

Assign one owner to each kind of information:

- `memory/INDEX.md`: links only; do not repeat project status, verification
  results, historical narratives, or a second "current baseline."
- `memory/RULES.md`: accepted rules and constraints expected to remain valid across work phases.
- `memory/ARCHITECTURE.md`: stable system boundaries, components, interfaces, and constraints.
- `memory/decisions/`: material accepted decisions, alternatives, consequences, and reversal signals.
- `progress/CURRENT.md`: the only owner of present implementation and
  verification state, active branch/commit, blockers, major risks, exact next
  step, and current prohibitions.
- `progress/verification/`: one evidence record per material phase or outcome, not one file per test run.

Link to existing canonical project documents rather than mirroring them. Do not create `PROJECT.md`, `OPERATIONS.md`, `ROADMAP.md`, task files, milestones, SOPs, or new test plans merely because this skill is active. Create an additional record only when the user requests it or it has a distinct lifetime and a clear canonical role.

Store each fact in one canonical location and link to it elsewhere. Keep `progress/CURRENT.md` near 100 lines or fewer. Replace stale snapshot content instead of appending history.

When auditing an older or expanded memory layout, identify parallel status owners before changing anything. Preserve existing project documents that have an independent purpose, replace duplicated status with canonical links, and propose removal of obsolete generated records separately. Never delete legacy memory files without user authorization.

## Initialize safely

Inspect existing `AGENTS.md`, `memory/`, `progress/`, and project documentation first. Preserve project-specific instructions and user-authored files.

Preview the minimal scaffold:

```bash
python3 <skill-dir>/scripts/project_memory.py init --repo <repository-root> --dry-run
```

If the paths are compatible and mutation is authorized, run the command without `--dry-run`. The initializer creates missing core files and appends or refreshes only the marked protocol block in `AGENTS.md`; it does not overwrite content outside the markers.

Populate only verified facts needed for resumption. Leave an empty or explicit `None recorded` section when no durable fact exists; do not invent content to fill a template.

Run the standalone structure check after initialization or repair:

```bash
python3 <skill-dir>/scripts/project_memory.py check --repo <repository-root>
```

Use this check only to maintain the memory structure. Do not wire it into product builds, firmware builds, test success, release gates, or other validators whose outcome should not depend on documentation layout.

## Resume through a hard gate

Treat context compaction, a new session, an explicit request to continue or
resume, or a mismatch between remembered and visible state as a resume. Do not
rely on the conversation summary alone.

Before the first code search, edit, build, deployment, or hardware action,
perform only the read-only work needed for this gate, in this order:

1. Read repository and parent `AGENTS.md` instructions.
2. Inspect the active repository's Git root, branch, `HEAD`, and dirty state.
3. Read `memory/INDEX.md`.
4. Read `progress/CURRENT.md`.
5. Read only the rule, decision, or verification record that `CURRENT.md`
   links for the active task.
6. Verify the material current-state claims against Git, code, configuration,
   artifacts, tests, or deployed state before acting.

Do not browse milestones, archived verification, old branches, sibling
projects, or unrelated trust domains to fill a context gap. Historical records
are eligible only when `CURRENT.md` links them for the active task or the user
explicitly asks for them.

Before continuing, send the user a concise **resume checksum** containing:

- current objective;
- repository, branch, and `HEAD`;
- material work already complete;
- exact next action and any blocker;
- actions and scope currently forbidden.

Do not proceed when this checksum conflicts with the latest user request or
authoritative evidence. Report the conflict and reconcile the snapshot first;
update files only when the requested operation authorizes a checkpoint or
repair. Repository and runtime evidence override stale memory, but never
silently.

## Checkpoint only material changes

Create a checkpoint only when the change materially affects what a future agent needs to know, such as:

- an accepted long-lived rule or architecture decision;
- completion of a meaningful phase or user-visible outcome;
- a commit, release, deployment, or rollback that serves as a durable handoff point;
- verification that establishes a new baseline or changes the accepted conclusion;
- a major risk, blocker, ownership change, or scope change.

Do not checkpoint routine edits, ordinary builds, small tests, debugging iterations, retries, or repeated verification with an unchanged conclusion. Do not expand implementation scope, invent a campaign, write a generic SOP, or multiply test runs to satisfy the memory system.

Create the checkpoint in the same work turn as a material build, hardware
result, merge, deployment, rollback, or newly confirmed blocker, before
starting a different phase. At a checkpoint:

1. Verify only the branch, commit, test, artifact, deployment, or runtime facts that will be recorded.
2. Update `RULES.md`, `ARCHITECTURE.md`, or an ADR only when a stable fact or accepted decision changed.
3. Replace `CURRENT.md` with a concise current snapshot; never append a
   chronological log or leave completed work phrased as the next action.
4. Create or update one phase-level verification record when detailed evidence is material; keep only its conclusion and link in `CURRENT.md`.
5. Update `INDEX.md` only when its links change.
6. Report the changed memory files with the work; do not commit or push unless authorized.

Use ISO 8601 dates. Include a time zone only when time-of-day matters. Distinguish verified facts, accepted decisions, assumptions, and open questions.

## Keep verification proportional

Use existing test reports, CI, logs, artifacts, or operational systems as the evidence source. Summarize their relevant conclusion and link or identify the source; do not copy raw logs into memory.

Reuse a phase verification record for repeated runs that support the same outcome. Create a new record only for a distinct phase, artifact, environment, or materially changed conclusion. Verification evidence records what happened; it does not define the project test matrix or require additional testing.

## Coordinate handoffs without extra bookkeeping

Use the primary agent as the single writer for `progress/CURRENT.md` unless ownership is explicitly delegated. Provide task packets in the conversation by default. Persist one with `assets/optional/TASK-template.md` only when the handoff must survive a context or session boundary.

A handoff packet should identify the objective, allowed and forbidden scope, exact context to read, acceptance criteria, required evidence, authority boundaries, and expected return format. Do not duplicate the full current status in the packet; link to its canonical source.

## Protect integrity and privacy

- Never store passwords, private keys, tokens, session cookies, personal data, or unredacted production records.
- Do not claim tests, commits, pushes, deployments, or backups without direct evidence.
- Do not silently convert a proposal into an accepted rule or decision.
- Do not overwrite user-authored instructions or unrelated repository changes.
- Do not let generated memory replace source code, migrations, tests, existing specifications, or operational logs.

## Completion criteria

Finish when the requested operation is complete, every changed claim has proportionate evidence, and a fresh agent can identify the current state and next step without reading prior conversation history. Require the structure checker only for initialization, repair, or an explicit structural audit; documentation wording is never a product-build criterion.

# Reusable prompts

## Initialize a repository

```text
Use $maintain-project-memory to initialize this repository's durable memory and current-progress system. Preview the changes first, preserve existing instructions, and populate files only from verified repository evidence.
```

```text
使用 $maintain-project-memory 初始化当前仓库。先 dry-run，保留已有 AGENTS.md，只根据代码、Git、测试和线上证据填写内容，不要保存聊天原文或敏感信息。
```

## Resume work

```text
Use $maintain-project-memory to resume this project after a context reset. Do not modify files yet. Summarize verified current state, active scope, blockers, risks, and the next three actions.
```

## Create a checkpoint

```text
Use $maintain-project-memory to checkpoint this completed change. Verify Git status, commit, tests, build, deployment, and rollback evidence; update only the canonical memory files affected by those facts.
```

## Delegate testing

```text
Use $maintain-project-memory to create a task packet for a testing agent. Include exact scope, prohibited changes, acceptance criteria, commands, evidence format, and commit/push/deploy authority. The coordinating agent remains the only writer of CURRENT.md.
```

## Record a decision

```text
Use $maintain-project-memory to record this accepted product or architecture decision as an ADR. Separate confirmed requirements from assumptions, compare real alternatives, state consequences, and include reversal signals.
```

## Audit memory

```text
Use $maintain-project-memory to audit repository memory without changing code. Find claims that conflict with Git, source, tests, configuration, or deployment evidence; also check duplication, stale progress, missing decisions, and sensitive data.
```

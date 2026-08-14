# Reusable prompts

## Initialize a repository

```text
Use $maintain-project-memory to preview and initialize this repository's minimal memory structure. Preserve existing instructions, reuse existing canonical documents, and populate only verified facts needed to resume work.
```

```text
使用 $maintain-project-memory 预览并初始化当前仓库的最小项目记忆结构。保留已有指令，复用已有 canonical 文档，只填写恢复工作所需且已经验证的事实。
```

## Resume work

```text
Use $maintain-project-memory to resume this project after context compaction or a new session. Do not modify files. Inspect Git, INDEX.md, CURRENT.md, and only its active evidence links, verify the material claims, then report a resume checksum with the objective, branch/HEAD, completed work, exact next action or blocker, and forbidden actions. Do not browse archives to fill gaps.
```

```text
使用 $maintain-project-memory 在上下文压缩或新会话后恢复项目。不要修改文件。依次核对 Git、INDEX.md、CURRENT.md 及其链接的当前证据，验证材料性结论，然后回报包含目标、分支/HEAD、已完成工作、精确下一步或阻塞、禁止事项的恢复校验。不要用历史档案填补上下文空白。
```

## Create a material checkpoint

```text
Use $maintain-project-memory to checkpoint this material outcome. Update only canonical files whose conclusions changed, keep CURRENT.md as a concise present-state snapshot, and use at most one verification record for this phase. Do not create records for routine or repeated tests.
```

## Prepare a handoff

```text
Use $maintain-project-memory to prepare a bounded handoff packet in your response. Include scope, acceptance criteria, evidence, and authority boundaries. Persist a task file only if the handoff must survive a session boundary, and link to current status instead of copying it.
```

## Record a decision

```text
Use $maintain-project-memory to record this accepted, durable architecture or project-rule decision as an ADR. Compare real alternatives, state consequences and reversal signals, and do not copy active progress into the decision.
```

## Audit memory

```text
Use $maintain-project-memory to audit repository memory without changing files. Find claims that conflict with authoritative evidence, duplicated state, historical debugging left in CURRENT.md, unnecessary records, and sensitive data.
```

## Clarify requirements without inspecting code

```text
Use $clarify-requirements-and-architecture to clarify this idea using only the information in our conversation. Do not inspect the repository or modify files. Separate confirmed facts, assumptions, open questions, and non-goals, then ask only questions that can materially change the requested decision.
```

## Review an architecture proposal

```text
Use $clarify-requirements-and-architecture to review the supplied requirements and architecture proposal. Lead with findings, verify material claims against confirmed requirements, compare alternatives only where a real choice remains, and stop without entering implementation.
```

## Prepare an ADR

```text
Use $clarify-requirements-and-architecture to draft an ADR for this material decision. Preserve unresolved issues, state the evidence and reversal signals, and do not mark it accepted without explicit decision-owner approval.
```

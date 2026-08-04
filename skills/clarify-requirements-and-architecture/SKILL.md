---
name: clarify-requirements-and-architecture
description: Clarify or review requirements and architecture with explicit evidence and action boundaries, material questions, option comparison, risk review, and ADRs. Use when users ask for 需求澄清、架构设计、方案评审、技术选型或 ADR, when they say 先讨论、不看代码、不改代码, or when a proposal needs a confirmed baseline before implementation.
---

# Clarify Requirements and Architecture

Use the smallest operation that satisfies the request. Do not force a full requirements-to-handoff workflow when the user only needs clarification, a review, an option comparison, or an ADR.

## Route the request

- **Clarify**: resolve only uncertainties that can materially change the requested outcome.
- **Baseline**: summarize confirmed requirements when the user requests a baseline or material uncertainty blocks a final design.
- **Review**: evaluate an existing requirement or architecture proposal and lead with findings.
- **Compare**: compare real alternatives against the same confirmed drivers.
- **ADR**: record one material decision and its consequences.
- **Handoff**: prepare implementation context only after the user requests implementation planning or code work.

Start from the evidence and approval state already supplied. Do not make the user repeat earlier stages. Stop after the requested output.

## Separate evidence from actions

Treat evidence access and mutation authority as independent boundaries:

- **Conversation only**: do not inspect the workspace, browse, or call discovery tools.
- **Do not inspect code**: do not read repository code; supplied documents or external research remain usable when separately allowed.
- **Do not modify**: read-only inspection remains allowed unless the user also restricts evidence access.
- **Discussion only**: do not create files or enter implementation; inspect sources only when the user permits it.

Do not import an unrelated repository or earlier task as the subject. Ask one concise boundary question only when ambiguity would change the evidence or actions used; otherwise proceed with the narrowest safe interpretation.

## Track only material uncertainty

Distinguish confirmed facts, explicit constraints, reversible assumptions, open questions, conflicts, and non-goals. Keep this distinction internally and surface only entries relevant to the current decision.

Ask a question only when its answer could change scope, external behavior, data or trust boundaries, architecture, cost, risk, or acceptance. Ask blocking questions first. Use a labeled reversible assumption for minor details when progress remains safe. Do not ask questions merely to fill a template.

Never convert an inference or recommendation into a requirement. Resolve ambiguous domain terms only when the ambiguity affects the result.

## Clarify and establish a baseline

Restate the problem, intended outcome, critical constraints, and non-goals in the user's language. Include only relevant actors, rules, data ownership, permissions, integrations, quality attributes, failure behavior, migration needs, and acceptance criteria.

Produce a formal baseline only when requested or needed to support a claimed final architecture. Omit inapplicable sections. Mark it approved only from explicit approval evidence; an existing approved artifact counts, while silence does not. Keep architecture-changing open questions visible and the baseline pending.

## Review and compare

For reviews, report correctness, scope, risk, and missing-evidence findings before proposing a replacement design. Trace material findings to a confirmed requirement, constraint, or explicit assumption.

Compare alternatives only when a meaningful choice remains. Use drivers that discriminate between options, such as correctness, security, delivery complexity, operability, cost, and reversibility. Recommend an option when the evidence supports one, state its accepted disadvantages, and identify evidence or changed conditions that would reverse the recommendation. Do not manufacture alternatives or numerical scores.

Express a critical quality requirement as a measurable scenario when a threshold matters. Identify a missing threshold instead of inventing one.

## Record decisions and proportional risks

Use an ADR only for a material decision. Keep one decision per ADR and mark it `Proposed` unless explicit decision-owner evidence supports `Accepted`. Record the context, drivers, real alternatives, decision, consequences, validation, reversal signals, and open issues.

Review only applicable risks. Consider ownership, partial failure and recovery, security and data boundaries, dependency failure, cost amplification, migration and rollback, and operability in proportion to the decision's impact. Classify material findings as blockers, accepted risks, validation work, or future concerns.

Do not reopen an accepted decision without new evidence or a changed requirement.

## Stop before implementation

Do not enter implementation planning, create files, modify code, or inspect sources beyond the user's evidence boundary. When handoff is requested, preserve traceability from major components and constraints to the confirmed requirements or ADRs.

Read [references/requirements-architecture-sop.md](references/requirements-architecture-sop.md) only when producing a formal baseline, comparison matrix, ADR, risk review, or implementation handoff. Use only the relevant format and omit empty sections.

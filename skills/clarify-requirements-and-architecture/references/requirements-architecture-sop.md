# Optional Requirements and Architecture Formats

Load only the format requested or needed for the current output. Omit irrelevant sections, do not create empty ceremony, and do not write a file unless authorized.

## Working boundaries

Record this only when the boundaries are not already clear:

| Subject | Allowed evidence | Allowed actions | Requested output |
|---|---|---|---|
|  | Conversation / supplied documents / repository / external research | Discuss / read / write documents / plan / implement |  |

## Requirements baseline

```markdown
# Requirements Baseline

## Problem and intended outcome

## Scope and non-goals

## Critical requirements and constraints
<!-- Include actors, rules, data, permissions, integrations, failure behavior, and quality attributes only when relevant. -->

## Acceptance evidence

## Assumptions and open decisions

## Approval
- Status: Pending / Approved / Superseded
- Evidence or decision owner:
- Date:
```

Do not mark the baseline approved while an unresolved issue could materially change the architecture.

For a critical quality attribute, use a measurable scenario when useful:

```text
Given <operating condition>, when <stimulus or failure> occurs,
the system must <observable response> within/while <threshold>.
```

## Architecture review

```markdown
# Architecture Review

## Findings
- Severity:
  - Evidence:
  - Impact:
  - Recommendation:

## Confirmed strengths

## Blocking questions or validation

## Decision status
Ready / Pending evidence / Not recommended
```

Report findings first. Do not require a replacement design when the reviewed proposal is sound or the user requested review only.

## Option comparison

Use qualitative comparison by default:

| Driver | Option A | Option B | Evidence or uncertainty |
|---|---|---|---|
| Requirement fit |  |  |  |
| Failure and recovery |  |  |  |
| Security and privacy |  |  |  |
| Delivery and operations |  |  |  |
| Cost and reversibility |  |  |  |

State the recommendation, accepted disadvantages, evidence still needed, and reversal conditions. Add another option or criterion only when it changes the decision.

## Architecture decision record

```markdown
# ADR-NNN: Decision title

- Status: Proposed / Accepted / Superseded
- Date:
- Decision owner or approval evidence:

## Context and drivers

## Considered options

## Decision

## Consequences and risks

## Validation

## Reversal signals

## Open issues
```

Keep one material decision per ADR. Record why it was reasonable at the time rather than turning it into a general design document.

## Proportional risk review

Select only relevant prompts:

- Is state ownership or a trust boundary ambiguous?
- Can retries or partial failures duplicate or lose effects?
- Can access be escalated or sensitive data cross an unintended boundary?
- Can dependency failure, growth, or usage amplify cost or support burden?
- Are migration, rollback, recovery, and diagnosis adequate for the impact?
- Which assumption needs evidence before commitment?

Classify material findings as blocker, accepted risk, validation work, or future concern.

## Implementation handoff

Create only after implementation planning or code work is requested:

```markdown
# Implementation Handoff

## Confirmed scope and non-goals

## Relevant requirements and ADRs

## Responsibilities, contracts, and invariants

## Data, failure, and security requirements

## Acceptance evidence

## Delivery slices and deferred decisions
```

Keep the handoff bounded. Link to canonical requirements and decisions instead of copying them.

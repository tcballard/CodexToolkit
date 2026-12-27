---
name: decision-log
description: "Use alongside an authorised task to log material judgement calls, changing assumptions and deviations, or retrospectively reconstruct them from evidence. Do not use for a general changelog or a chronological project history."
---

# Decision Log

Identify the actual brief, its revision and non-negotiable constraints. Continue the requested work within its existing authority. A request to keep notes grants no additional access. Keep the log in the requested destination or a private session note named `implementation-notes.md`. Use chat for read-only work. Never add the scratch log to a commit by default.

## At each consequential fork

- Record a choice when it affects behaviour, cost, compatibility, data handling, scope, evidence quality or another project. Exclude mechanical edits. Include explicit user decisions separately so they cannot be mistaken for agent choices.
- For a reversible choice within scope, choose a conservative path and keep moving. Hold only the affected step if the choice needs a grant or changes a firm constraint. Log the reason and continue independent work.
- Append an entry immediately. Reuse the same ID on updates, with a new revision. Preserve superseded entries and link the replacement. Record factual rationale and evidence, never private deliberation or secrets.

    D03 · revision 1 · date/time with zone · agent · open
    Plan → actual | trigger and evidence | alternative and trade-off
    Affected users or systems | reversibility and rollback | test result
    Owner and next decision | supersedes if applicable

Use open, accepted, reverted or superseded. Only record acceptance with evidence. If reconstructing, label inferred decisions, unknown authors and unknown times explicitly.

## Close

Reconcile against the final diff or artifact and original plan. Count distinct latest open agent decisions, link each to its evidence and show the highest-impact ones first. Include a one-sentence next-session warning for any temporary workaround. If nothing changed, say so. Never promote an exception into standing instructions.

## Optional local handoff

Only when the user asks for a Toolkit signal, follow [the opt-in protocol](../../docs/review-signals.md) with `decision-log`. Count distinct open agent decisions in their latest revision. Keep the underlying evidence on the host. If the protocol is unavailable, deliver the human report alone.

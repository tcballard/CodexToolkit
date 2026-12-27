---
name: review-me
description: "Use when someone wants to understand, defend or explain work through a teach-back, readiness quiz or rehearsal. For testing a person's understanding, not for reviewing a pull request or granting approval."
---

# Review Me

Choose the audience and decision being prepared for. Inspect the actual change, surrounding system, tests and limitations. If evidence is incomplete, teach the supported portion and identify what cannot be graded.

## Teach first

Explain the normal journey in ordinary language, then trace one failure and its recovery. Define unfamiliar terms in context. Separate what changed, what remained the same and what is still assumed. Give a short reading guide pointing to evidence.

## Quiz interactively

1. Plan a private rubric grounded in source locations. Default to five questions unless the user specifies a number. Cover the mechanism, dependency, trade-off, failure scenario and a claim the evidence cannot support. Set the required concepts before asking.
2. Ask **one** question and wait. Do not expose the key, answer it yourself or continue on silence. Prefer prediction over recall. Example: “The connection drops after a save but before confirmation. What will a retry do, and how would you verify that?”
3. Grade the reply as demonstrated, partial, missed or ungradable. Accept accurate paraphrases and justified uncertainty. Cite evidence, explain any gap and ask the next question. Correct the rubric when challenged by stronger evidence. Exclude ungradable items and disclose why.
4. Revisit missed concepts with a new situation. Track first attempts separately from eventual understanding. Pause on request with the current question and remaining topics. For a static study sheet, separate questions and key and record no grade.

Finish with first-pass and current counts, concepts still open, defensible claims and overclaims to avoid. A quiz never authorises a merge, deployment or publication.

## Optional local handoff

Only when the user asks for a Toolkit signal, follow [the opt-in protocol](../../docs/review-signals.md) with `review-me`. Count assessed concepts still missed or partial, excluding unanswered questions. Keep the underlying evidence on the host. If the protocol is unavailable, deliver the human report alone.

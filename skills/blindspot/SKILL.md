---
name: blindspot
description: "Use before committing to an unfamiliar design, migration or hardware target to identify missing questions, contrary evidence and cheap ways to disprove assumptions. For ranking unknowns, not implementing a proposed solution."
---

# Blindspot

Start with the user's objective, experience, constraints and the next hard-to-reverse decision. Name what success would look like to an observer. If no plan exists, reconstruct the smallest candidate from the brief and label it provisional.

1. Check the relevant instructions, existing behaviour and tests, prior attempts and authoritative documentation where available. Keep private context out of public queries. Distinguish documented support, observation on the target, substitutes and inference.
2. Trace one ordinary journey from input to result. Walk it again with the main dependency unavailable, an interrupted operation, a new user and a rollback. Look for an alternative that removes the dependency entirely.
3. For each assumption ask what result would change the plan. Discard trivia. Group correlated risks under their common cause. Rank irreversible harm first, then prerequisites with high impact and little evidence. Break ties by cheapest discriminating check. Explain uncertainty without invented probabilities.
4. Propose a bounded, reversible check with a pass observation, failure observation and next step for each branch. Flag checks needing hardware or authority. Stay in discovery unless execution was requested.

## Deliver

Give a recommendation (proceed, investigate first or revise), then up to five rows with assumption, evidence and location, consequence, cheapest check, and decision on failure. Put the first check and a revised task brief last. Ask only questions whose answers change a decision.

Example: two screens displaying a terminal may be mirrors. Show a separate clock on the first, move the terminal to the second, then disconnect. If both screens follow the window, withdraw the extension claim. If the window is lost, prioritise recovery before performance.

## Optional local handoff

Only when the user asks for a Toolkit signal, follow [the opt-in protocol](../../docs/review-signals.md) with `blindspot`. Count unresolved assumptions that would change the plan. Keep the underlying evidence on the host. If the protocol is unavailable, deliver the human report alone.

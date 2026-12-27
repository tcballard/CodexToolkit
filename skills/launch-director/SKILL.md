---
name: launch-director
description: "Use to order several releases or demonstrations into a coherent roadmap with dependencies, evidence gates and fallback plans. Leave assets and packaging for one release to launch-pack, and filming to product-demo."
---

# Launch Director

Establish audience, meaningful outcome, time horizon, deadlines, available people, shared hardware and review capacity. Inventory candidate releases and inspect actual implementation, tests, known gaps and previous public claims. Keep scheduling separate from authorisation to publish.

1. For each candidate write the smallest observable claim, a short proof sequence and a release gate with evidence, owner and remaining work. Mark demonstrated, simulated, blocked or unknown. Define what a failed demonstration would disprove.
2. Separate required dependencies from editorial preferences. Use [order.py](scripts/order.py) for a first pass. Run `python3 scripts/order.py plan.json` with e.g. `{"base":[],"extension":["base"],"standalone":[]}`. The result groups candidates by earliest dependency stage. Fix missing prerequisites or report cycles. An acyclic plan says nothing about readiness.
3. Build two feasible sequences, one for earliest useful proof and one for strongest cumulative story. Compare time to user value, burden, audience fit and risk using the same criteria. Do not double-book a shared device or owner. Reserve slack for retests. Use relative windows if dates are unknown.
4. Choose one sequence and remove a critical prerequisite in a rehearsal. Defer everything that relies on it. Identify an independent fallback or explicitly leave the slot open. Do not promote a simulation to a physical demonstration.

## Deliver

Show the recommended order, reason, timing, prerequisite, capacity, 20-second demonstration, evidence still needed and fallback for every slot. Include a deferred list and the first check to run. Give Launch Pack a short brief for the first eligible release. Do not schedule posts, publish, merge or tag.

## Optional local handoff

Only when the user asks for a Toolkit signal, follow [the opt-in protocol](../../docs/review-signals.md) with `launch-director`. Count launches blocked by unmet prerequisites or missing proof. Keep the underlying evidence on the host. If the protocol is unavailable, deliver the human report alone.

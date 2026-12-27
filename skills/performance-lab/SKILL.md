---
name: performance-lab
description: "Use to design and run reproducible performance experiments, isolate a bottleneck or compare latency, throughput, memory or resource regressions. Avoid speculative speed claims and cross-platform extrapolation."
---

# Performance Lab

State the user-visible operation, representative fixture, acceptance threshold if supplied, primary metric, units, direction and correctness check before measuring. Set a bounded runtime and resource budget. Use a safe environment. Never spend credits or stress a shared production service without authority.

1. Record revision, hardware or simulator, OS, runtime, dependencies, build mode, dataset size and repeatable command. Check that the output is correct. Separate cold start, warmed steady state and soak tests.
2. Capture traces or counters to identify actual expensive work. Account for process boundaries and distinguish peak resident memory from allocation totals. Pick one change. If edits are outside scope, compare supplied builds or report the baseline only.
3. Match workload and conditions, alternate baseline and candidate order, and record warm-up separately. Start with five or more pairs for short operations. Keep raw observations, units, failures and outliers. For long soaks, record duration and periodic samples. Avoid claiming significance from a single pair.
4. Use [compare.py](scripts/compare.py) for one comparable paired metric. Run `python3 scripts/compare.py samples.json` with e.g. `{"unit":"ms","better":"lower","pairs":[[10,9],[11,8],[9,9],[10,8],[12,10]]}`. Pairs are baseline then candidate. The helper gives descriptive statistics only. Do not label a noisy or mismatched result a win.
5. Rerun the correctness checks and relevant secondary metrics. Count a regression against agreed limits, or report uncertainty if limits or evidence are missing. Keep target-device checks distinct.

Return the reproducible command, controls, sample count, medians, range, absolute and percentage changes, correctness, trade-offs, rollback and recommendation. State unmeasured quantities. Never treat host timings as device measurements.

## Optional local handoff

Only when the user asks for a Toolkit signal, follow [the opt-in protocol](../../docs/review-signals.md) with `performance-lab`. Count confirmed regressions against agreed limits. Keep the underlying evidence on the host. If the protocol is unavailable, deliver the human report alone.

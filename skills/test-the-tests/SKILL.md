---
name: test-the-tests
description: "Use for a mutation audit of existing tests, spreadsheet checks or acceptance criteria. Introduce realistic defects in isolated copies, distinguish surviving defects from invalid experiments and report a defensible detection rate."
---

# Test the Tests

Agree the observable behaviour and identify the relevant existing checks. Use an offline disposable copy of the exact inputs, including relevant uncommitted work. Exclude credentials, production connections and unrelated files. Check that copy has independent storage, no live side effects and no writes through links. If safe isolation is unavailable, supply a proposed experiment only.

1. Record revision, environment, command, time budget and baseline result. Repeat flaky checks. Stop scoring a failing or unstable baseline. Do not weaken assertions.
2. List distinct realistic mistakes with an expected symptom and a way to prove the changed path was exercised. Aim for ten when useful. Include boundaries, state transitions and recovery. Example: accept a duplicate invoice after reconnect, then inspect the displayed total.
3. Start from the baseline for each mutation. Confirm just one change and demonstrate the symptom independently. Run the unchanged suite. Revert by discarding the copy. Confirm a clean baseline again at the end.
4. Classify as detected only for a relevant failing assertion, survived for a demonstrated defect with green checks, equivalent for unchanged observable behaviour, invalid for unrelated failure or broken setup, inconclusive for ambiguous evidence or timeout. Retain test names, output excerpt and reproduction steps privately.
5. If fixes are authorised, add minimal behaviour checks in the requested work area. Demonstrate failure against the same bad cases and success on clean code. Compare like-for-like IDs. Keep deliberate defects out of the real worktree.

## Deliver

Use [score.py](scripts/score.py) with a JSON file like `{"baseline":"pass","restored":"pass","cases":[{"id":"M1","result":"survived"}]}`. Run `python3 scripts/score.py results.json` relative to this skill. It computes counts only. Verify classifications yourself. Report the case ledger, excluded reasons, detected / (detected + survived), survivors in risk order, proposed fixes and any comparable rerun. Zero eligible cases gives an unknown rate. State exactly which environments were exercised.

## Optional local handoff

Only when the user asks for a Toolkit signal, follow [the opt-in protocol](../../docs/review-signals.md) with `test-the-tests`. Count confirmed surviving defects in the latest valid run. Keep the underlying evidence on the host. If the protocol is unavailable, deliver the human report alone.

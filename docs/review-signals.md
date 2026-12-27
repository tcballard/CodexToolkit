# Local review signals · v1

Every skill produces a human report. The optional helper emits a separate, closed summary on stdout. Use it only on explicit request and after checking the evidence. It installs no hooks, monitors no sessions, and never sends data. A consumer must be separately configured. Run from the plugin root with Python 3.9+.

```sh
python3 -I scripts/review_signal.py --skill decision-log --outcome review --count 2
python3 -I scripts/review_signal.py --skill feature-map --outcome blocked --hardware
python3 -I scripts/review_signal.py --skill test-the-tests --outcome review --count 1 | python3 -I scripts/review_signal.py --check
```

The last example returns one JSON line.

```json
{"v":1,"skill":"test-the-tests","outcome":"review","count":1,"hardware":false}
```

## Meaning

Choose one outcome for the stated scope. A blocked prerequisite takes precedence. Keep known counts on blocked work where possible.

- `blocked` requires something external before the assessment can finish. Count can be null.
- `unknown` means insufficient evidence to score. Omit the count to emit null. A skipped check, no valid mutations or an unanswered quiz cannot earn clear.
- `review` means one or more documented findings merit attention. Supply the positive count.
- `clear` means the assessment finished with zero findings in its declared scope. Supply zero. It cannot certify a release, authorise an action, or include pending hardware.

Use `--hardware` only for an explicitly outstanding physical check. Count distinct current items in the table below. Missing values are never silently zero. Keep detailed reports, evidence and examples private.

| Skill | Count |
| --- | --- |
| `blindspot` | unresolved assumptions that would change the plan |
| `decision-log` | distinct open agent decisions in their latest revision |
| `test-the-tests` | confirmed surviving defects in the latest valid run |
| `feature-map` | stale or blocked mapped journeys needing a fresh check |
| `performance-lab` | confirmed regressions against agreed limits |
| `project-historian` | unresolved contradictions material to the next step |
| `review-me` | assessed concepts still missed or partial, excluding unanswered questions |
| `portfolio-review` | projects whose recommendation is insufficient evidence |
| `launch-director` | launches blocked by unmet prerequisites or missing proof |

## Consumer contract

Accept one UTF-8 line of at most 512 bytes including any final newline, exactly these five fields, integer version 1, listed skill and outcome, integer count 0–9999 or null, and a boolean hardware flag. Reject duplicates, malformed data, extra fields, unknown versions and inconsistent combinations. The checker exits 2 for invalid input and emits no stdout. Never echo rejected data. Use a dedicated opt-in channel, never parse conversation text or relay raw output.

Attach identity, sequence, expiry and an approved alias on the trusted host. Each update replaces the previous summary for that assessment. Reject replay and hide expired results. Never add counts across different metrics. Keep observer lifecycle, permission requests and review outcomes independent. A review is not a permission request. Missing data means unavailable. A valid signal is a self-report, not proof. No control or approval path is defined here.

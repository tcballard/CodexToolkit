"""Score documented mutations without executing the tested project."""
import argparse
import json
from collections import Counter
from pathlib import Path

RESULTS = ("detected", "survived", "equivalent", "invalid", "inconclusive")


def score(report):
    if not isinstance(report, dict) or any(
        report.get(k) != "pass" for k in ("baseline", "restored")
    ):
        raise ValueError("need passing baseline and restored suite")
    cases = report.get("cases")
    if not isinstance(cases, list):
        raise ValueError("cases must be a list")
    seen, totals = set(), Counter()
    for item in cases:
        if not isinstance(item, dict) or item.get("result") not in RESULTS:
            raise ValueError("invalid outcome")
        key = item.get("id")
        if not isinstance(key, str) or not key.strip() or key.strip() in seen:
            raise ValueError("need a distinct nonblank id per case")
        seen.add(key.strip())
        totals[item["result"]] += 1
    eligible = totals["detected"] + totals["survived"]
    return {
        **{key: totals[key] for key in RESULTS},
        "eligible": eligible,
        "detection_rate": totals["detected"] / eligible if eligible else None,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    try:
        print(json.dumps(score(json.loads(parser.parse_args().file.read_text()))))
    except (OSError, ValueError, RecursionError) as exc:
        parser.error(str(exc))

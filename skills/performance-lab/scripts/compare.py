"""Describe comparable nonnegative measurements. No significance inference."""
import argparse
import json
import math
from pathlib import Path
from statistics import median


def compare(sample):
    if not isinstance(sample, dict) or sample.get("better") not in ("higher", "lower"):
        raise ValueError("better must be higher or lower")
    unit, pairs = sample.get("unit"), sample.get("pairs")
    if not isinstance(unit, str) or not unit.strip():
        raise ValueError("supply a unit")
    if not isinstance(pairs, list) or not pairs:
        raise ValueError("need paired samples")
    for pair in pairs:
        if not isinstance(pair, list) or len(pair) != 2 or not all(
            type(v) in (int, float) and 0 <= v <= 1e100 and math.isfinite(v)
            for v in pair
        ):
            raise ValueError("each pair needs two finite nonnegative measurements")
    a, b = zip(*pairs)
    old, new = median(a), median(b)
    sign = 1 if sample["better"] == "higher" else -1
    result = {
        "unit": unit, "better": sample["better"], "pairs": len(pairs),
        "baseline": {"median": old, "range": [min(a), max(a)]},
        "candidate": {"median": new, "range": [min(b), max(b)]},
        "delta": new - old,
        "delta_percent": 100 * (new - old) / old if old else None,
        "pairs_improved": sum((y - x) * sign > 0 for x, y in pairs),
        "pairs_tied": sum(x == y for x, y in pairs),
    }
    if result["delta_percent"] is not None and not math.isfinite(result["delta_percent"]):
        raise ValueError("percentage outside numeric range")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    try:
        print(json.dumps(compare(json.loads(parser.parse_args().file.read_text())), allow_nan=False))
    except (OSError, ValueError, RecursionError) as exc:
        parser.error(str(exc))

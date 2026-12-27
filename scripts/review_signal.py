"""Produce or check a single opt-in review summary. No file or network writes."""
import argparse
import json
import sys

SKILLS = (
    "blindspot", "decision-log", "test-the-tests", "feature-map",
    "performance-lab", "project-historian", "review-me",
    "portfolio-review", "launch-director",
)
OUTCOMES = ("clear", "review", "blocked", "unknown")
FIELDS = {"v", "skill", "outcome", "count", "hardware"}


def validate(row):
    if not isinstance(row, dict) or set(row) != FIELDS:
        raise ValueError
    if type(row["v"]) is not int or row["v"] != 1 or row["skill"] not in SKILLS:
        raise ValueError
    outcome, count = row["outcome"], row["count"]
    if outcome not in OUTCOMES or type(row["hardware"]) is not bool:
        raise ValueError
    if count is not None and (type(count) is not int or not 0 <= count <= 9999):
        raise ValueError
    if outcome == "clear" and (count != 0 or row["hardware"]):
        raise ValueError
    if outcome == "unknown" and count is not None:
        raise ValueError
    if outcome == "review" and not count:
        raise ValueError
    return {k: row[k] for k in ("v", "skill", "outcome", "count", "hardware")}


def distinct(items):
    if len(dict(items)) != len(items):
        raise ValueError
    return dict(items)


def parse(raw):
    if len(raw) > 512 or len(raw.splitlines()) != 1:
        raise ValueError
    return validate(json.loads(raw.decode("utf-8"), object_pairs_hook=distinct))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check one line on stdin")
    parser.add_argument("--skill", choices=SKILLS)
    parser.add_argument("--outcome", choices=OUTCOMES)
    parser.add_argument("--count", type=int)
    parser.add_argument("--hardware", action="store_true")
    args = parser.parse_args()
    try:
        if args.check:
            if any((args.skill, args.outcome, args.count is not None, args.hardware)):
                raise ValueError
            row = parse(sys.stdin.buffer.read(513))
        else:
            row = validate(dict(v=1, skill=args.skill, outcome=args.outcome,
                                count=args.count, hardware=args.hardware))
    except (ValueError, RecursionError):
        parser.exit(2, "Invalid review signal. No summary emitted.\n")
    print(json.dumps(row, separators=(",", ":")))


if __name__ == "__main__":
    main()

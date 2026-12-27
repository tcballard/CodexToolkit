"""Offline checks for the toolkit's review workflows."""
import json
import re
import runpy
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SIGNAL = ROOT / "scripts/review_signal.py"
signals = runpy.run_path(str(SIGNAL))
parse = signals["parse"]
validate = signals["validate"]
skills = signals["SKILLS"]
score = runpy.run_path(str(ROOT / "skills/test-the-tests/scripts/score.py"))["score"]
compare = runpy.run_path(str(ROOT / "skills/performance-lab/scripts/compare.py"))["compare"]
order = runpy.run_path(str(ROOT / "skills/launch-director/scripts/order.py"))["order"]


class Packaging(unittest.TestCase):
    def test_discovery(self):
        manifest = json.loads((ROOT / ".codex-plugin/plugin.json").read_text())
        catalogue = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        self.assertIn(manifest["name"], [p["name"] for p in catalogue["plugins"]])
        root = ROOT / manifest["skills"]
        readme = (ROOT / "README.md").read_text()
        protocol = (ROOT / "docs/review-signals.md").read_text()
        self.assertEqual(len(set(skills)), 9)
        for name in skills:
            with self.subTest(name=name):
                path = root / name
                body = (path / "SKILL.md").read_text()
                self.assertTrue(body.startswith(f"---\nname: {name}\ndescription: "))
                self.assertIn(f"${name}", readme)
                self.assertIn(name, manifest["keywords"])
                self.assertIn(f"`{name}`", protocol)
                ui = (path / "agents/openai.yaml").read_text()
                self.assertIn(f"Use ${name} ", ui)
                self.assertIn("allow_implicit_invocation: true", ui)
                for link in re.findall(r"\]\(([^)]+)\)", body):
                    if "://" not in link:
                        self.assertTrue((path / link).is_file(), link)


class Signals(unittest.TestCase):
    row = dict(v=1, skill="decision-log", outcome="review", count=2, hardware=False)

    def test_roundtrip_all(self):
        for name in skills:
            for outcome, count, hardware in [
                ("clear", 0, False), ("review", 2, True), ("unknown", None, False),
                ("blocked", None, True), ("blocked", 0, False),
            ]:
                row = dict(self.row, skill=name, outcome=outcome, count=count, hardware=hardware)
                self.assertEqual(parse((json.dumps(row) + "\n").encode()), row)

    def test_rejects(self):
        for change in [
            dict(v=True), dict(v=2), dict(skill="fake"), dict(skill=[]),
            dict(outcome="waiting"), dict(count=True), dict(count=-1), dict(count=1.0),
            dict(count=10000), dict(count=None), dict(count=0), dict(hardware=1),
            dict(outcome="clear"), dict(outcome="clear", count=0, hardware=True),
            dict(outcome="unknown"), dict(prompt="SECRET"), dict(alias="tests"),
        ]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                validate(dict(self.row, **change))

    def test_stream_limits(self):
        raw = json.dumps(self.row).encode()
        for unsafe in [b"{}", b"\xff", b"null", b'{"v":1,' + raw[1:],
                       raw + b"\n" + raw, raw + b"\n\n", raw + b" " * 513]:
            with self.assertRaises(ValueError):
                parse(unsafe)

    def test_cli(self):
        cmd = [sys.executable, "-I", str(SIGNAL)]
        raw = subprocess.check_output(cmd + ["--skill", "decision-log", "--outcome",
                                             "review", "--count", "2"])
        self.assertEqual(json.loads(raw), self.row)
        self.assertEqual(subprocess.check_output(cmd + ["--check"], input=raw), raw)
        bad = subprocess.run(cmd + ["--check"], capture_output=True,
                             input=json.dumps(dict(self.row, path="PRIVATE")).encode())
        self.assertEqual(bad.returncode, 2)
        self.assertEqual(bad.stdout, b"")
        self.assertNotIn(b"PRIVATE", bad.stderr)


class Helpers(unittest.TestCase):
    report = dict(baseline="pass", restored="pass", cases=[])

    def test_exclusions(self):
        labels = ["detected", "detected", "survived", "equivalent", "invalid", "inconclusive"]
        cases = [dict(id=str(i), result=v) for i, v in enumerate(labels)]
        summary = score(dict(self.report, cases=cases))
        self.assertEqual(summary["detection_rate"], 2/3)
        self.assertEqual(summary["survived"], 1)
        self.assertIsNone(score(dict(self.report, cases=cases[3:]))["detection_rate"])

    def test_bad_ledger(self):
        one = dict(id="a", result="detected")
        for change in [dict(restored="fail"), dict(baseline="flaky"),
                       dict(cases=[one, one]), dict(cases=[dict(id="1", result="error")])]:
            with self.assertRaises(ValueError):
                score(dict(self.report, **change))

    def test_pairing(self):
        sample = dict(unit="ms", better="lower", pairs=[[10, 9], [12, 7], [9, 8]])
        result = compare(sample)
        self.assertEqual(result["delta_percent"], -20)
        self.assertEqual(result["pairs_improved"], 3)
        self.assertEqual(compare(dict(sample, better="higher"))["pairs_improved"], 0)
        self.assertIsNone(compare(dict(sample, pairs=[[0, 1]]))["delta_percent"])

    def test_bad_measurements(self):
        for pairs in [[], [[1]], [[True, 0]], [[1, -1]], [[1, float("nan")]], [[1, "2"]]]:
            with self.assertRaises(ValueError):
                compare(dict(unit="ms", better="lower", pairs=pairs))

    def test_order(self):
        plan = {"b": ["a"], "a": [], "other": [], "c": ["b", "other"]}
        self.assertEqual(order(plan), [["a", "other"], ["b"], ["c"]])

    def test_broken_graph(self):
        for plan in [{"a": ["a"]}, {"a": ["b"], "b": ["a"]}, {"a": ["missing"]},
                     {"a": [], "b": ["a", "a"]}]:
            with self.assertRaises(ValueError):
                order(plan)

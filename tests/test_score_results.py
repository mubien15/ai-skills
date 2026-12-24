"""Tests for evaluation-designer/scripts/score_results.py. Run: python3 -m unittest discover tests"""
import copy
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "evaluation-designer"
SCORE = SKILL / "scripts" / "score_results.py"
GUIDE = (SKILL / "references" / "evaluation-guide.md").read_text(encoding="utf-8")
EXAMPLE = json.loads(re.search(r"```json\n(.*?)```", GUIDE, re.S).group(1))
PASS, FAIL, INVALID, INCOMPLETE = 0, 1, 3, 4


def run(*args):
    return subprocess.run([sys.executable, "-I", str(SCORE), *map(str, args)], capture_output=True, text=True)


class ScoreResults(unittest.TestCase):
    def score(self, data):
        text = data if isinstance(data, str) else json.dumps(data)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "results.json"
            path.write_text(text, encoding="utf-8")
            done = run(path)
        return done.returncode, json.loads(done.stdout) if done.stdout else done.stderr

    def example(self, outcomes=None, **changes):
        data = copy.deepcopy(EXAMPLE)
        for result, outcome in zip(data["results"], outcomes or []):
            result["outcome"] = outcome
        data.update(changes)
        return data

    def test_documented_example_passes(self):
        code, out = self.score(EXAMPLE)
        self.assertEqual((code, out["decision"]), (PASS, "PASS_ON_SAMPLE"))
        self.assertEqual(out["overall"]["pass_rate_all_expected"], 0.75)
        self.assertEqual(out["warnings"], [])

    def test_thresholds_are_inclusive_and_exact(self):
        text = json.dumps(EXAMPLE)
        self.assertEqual(self.score(text.replace("0.75", "0.750000000000000000000000000001"))[0], FAIL)
        self.assertEqual(self.score(text.replace("0.75", "0.749999999999999999999999999999"))[0], PASS)

    def test_slice_gate_fails_even_if_overall_passes(self):
        code, out = self.score(self.example(minimum_slice_pass_rates={"edge": 0.51}))
        self.assertEqual((code, out["unmet_rate_gates"]), (FAIL, ["slice:edge"]))

    def test_critical_failure_overrides_everything(self):
        data = self.example()
        data["results"][3]["critical_failure"] = True
        self.assertEqual(self.score(data)[0], FAIL)
        del data["results"][0]
        self.assertEqual(self.score(data)[0], FAIL)

    def test_missing_or_blocked_results_are_incomplete(self):
        blocked = self.example(["blocked"])
        missing = self.example()
        del missing["results"][0]
        for data in (blocked, missing, self.example(results=[])):
            code, out = self.score(data)
            self.assertEqual((code, out["decision"]), (INCOMPLETE, "INCOMPLETE"))

    def test_weak_gates_are_flagged(self):
        code, out = self.score(self.example(["fail"] * 4, minimum_pass_rate=0, minimum_slice_pass_rates={"edge": 0}))
        self.assertEqual(code, PASS)
        self.assertEqual(len(out["warnings"]), 3)  # overall 0, edge 0, normal has no gate
        code, out = self.score(self.example(["pass", "pass", "fail", "fail"], minimum_pass_rate=0.5,
                                            minimum_slice_pass_rates={}))
        self.assertEqual((code, out["warnings"]), (PASS, ["slice 'edge' has no gate and passed 0 of 2"]))

    def test_invalid_input(self):
        def result(**changes):
            data = self.example()
            data["results"][0].update(changes)
            return data
        text = json.dumps(EXAMPLE)
        cases = {
            "not JSON": "{", "list": "[]", "NaN": text.replace("0.75", "NaN"),
            "duplicate key": text.replace('"evaluation_id"', '"evaluation_id": "x", "evaluation_id"', 1),
            "extra key": self.example(extra=1), "empty expected": self.example(expected=[]),
            "rate above 1": self.example(minimum_pass_rate=1.1), "negative rate": self.example(minimum_pass_rate=-0.1),
            "rate as text": self.example(minimum_pass_rate="0.5"), "rate as boolean": self.example(minimum_pass_rate=True),
            "extreme exponent": text.replace("0.75", "1e-5000"),
            "unknown slice gate": self.example(minimum_slice_pass_rates={"nope": 0.5}),
            "duplicate expected ID": self.example(expected=EXAMPLE["expected"] + EXAMPLE["expected"][:1]),
            "duplicate result ID": self.example(results=EXAMPLE["results"] + EXAMPLE["results"][:1]),
            "unknown result ID": result(id="nope"), "unknown outcome": result(outcome="maybe"),
            "critical but passed": result(critical_failure=True), "critical as number": result(critical_failure=0),
            "no evidence": result(evidence_ref=""), "untrimmed ID": result(id=" case-1"),
        }
        for name, data in cases.items():
            with self.subTest(name):
                code, error = self.score(data)
                self.assertEqual(code, INVALID, error)
                self.assertTrue(error.startswith("ERROR"))

    def test_wrong_command_is_never_mistaken_for_a_decision(self):
        for args in ((), ("a.json", "--typo"), ("missing.json",)):
            self.assertEqual(run(*args).returncode, INVALID)
        self.assertEqual(run("--help").returncode, 0)


if __name__ == "__main__":
    unittest.main()

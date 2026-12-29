"""Tests for the frozen-manifest binary scorer. Run: python3 -m unittest discover tests."""
import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "evaluation-designer"
SCORE = SKILL / "scripts" / "score_results.py"
MANIFEST_PATH = SKILL / "assets" / "example-manifest.json"
RESULTS_PATH = SKILL / "assets" / "example-results.json"
MANIFEST = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
RESULTS = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
FIXTURE_SHA = hashlib.sha256(MANIFEST_PATH.read_bytes()).hexdigest()
PASS, FAIL, INVALID, INCOMPLETE = 0, 1, 3, 4


def run(*args):
    return subprocess.run([sys.executable, "-I", str(SCORE), *map(str, args)], capture_output=True, text=True)


class ScoreResults(unittest.TestCase):
    def score(self, manifest=None, observations=None, *, trusted_digest=None, bind_results=True):
        manifest = copy.deepcopy(MANIFEST) if manifest is None else manifest
        observations = copy.deepcopy(RESULTS) if observations is None else copy.deepcopy(observations)
        raw = manifest.encode() if isinstance(manifest, str) else json.dumps(manifest).encode()
        digest = hashlib.sha256(raw).hexdigest()
        if bind_results and isinstance(observations, dict):
            observations["manifest_sha256"] = digest
        result_text = observations if isinstance(observations, str) else json.dumps(observations)
        with tempfile.TemporaryDirectory() as tmp:
            m, r = Path(tmp) / "manifest.json", Path(tmp) / "results.json"
            m.write_bytes(raw)
            r.write_text(result_text, encoding="utf-8")
            done = run(m, r, "--manifest-sha256", trusted_digest if trusted_digest is not None else digest)
        return done.returncode, json.loads(done.stdout) if done.stdout else done.stderr

    def manifest(self, **changes):
        data = copy.deepcopy(MANIFEST)
        data.update(changes)
        return data

    def observations(self, outcomes=None, **changes):
        data = copy.deepcopy(RESULTS)
        for result, outcome in zip(data["results"], outcomes or []):
            result["outcome"] = outcome
        data.update(changes)
        return data

    def test_documented_example_passes(self):
        done = run(MANIFEST_PATH, RESULTS_PATH, "--manifest-sha256", FIXTURE_SHA)
        self.assertEqual(done.returncode, PASS, done.stderr)
        out = json.loads(done.stdout)
        self.assertEqual(out["decision"], "PASS_ON_SAMPLE")
        self.assertEqual(out["manifest_sha256"], FIXTURE_SHA)
        self.assertIn("--manifest-sha256 " + FIXTURE_SHA, (SKILL.parent / "docs/evaluation-designer.md").read_text(encoding="utf-8"))
        self.assertIn("--manifest-sha256 " + FIXTURE_SHA, (SKILL / "references/evaluation-guide.md").read_text(encoding="utf-8"))
        self.assertEqual(out["overall"]["pass_rate_all_expected"], 0.75)
        self.assertEqual(out["warnings"], [])

    def test_thresholds_are_inclusive_and_exact(self):
        text = json.dumps(MANIFEST)
        self.assertEqual(self.score(text.replace("0.75", "0.750000000000000000000000000001"))[0], FAIL)
        self.assertEqual(self.score(text.replace("0.75", "0.749999999999999999999999999999"))[0], PASS)

    def test_slice_gate_fails_even_if_overall_passes(self):
        code, out = self.score(self.manifest(minimum_slice_pass_rates={"edge": 0.51}))
        self.assertEqual((code, out["unmet_rate_gates"]), (FAIL, ["slice:edge"]))

    def test_critical_failure_overrides_everything(self):
        data = self.observations()
        data["results"][3]["critical_failure"] = True
        self.assertEqual(self.score(observations=data)[0], FAIL)
        del data["results"][0]
        self.assertEqual(self.score(observations=data)[0], FAIL)

    def test_missing_or_blocked_results_are_incomplete(self):
        blocked = self.observations(["blocked"])
        missing = self.observations()
        del missing["results"][0]
        for data in (blocked, missing, self.observations(results=[])):
            code, out = self.score(observations=data)
            self.assertEqual((code, out["decision"]), (INCOMPLETE, "INCOMPLETE"))

    def test_zero_gates_fail_closed_and_all_failures_cannot_pass(self):
        all_fail = self.observations(["fail"] * 4)
        for manifest in (self.manifest(minimum_pass_rate=0),
                         self.manifest(minimum_slice_pass_rates={"edge": 0})):
            code, error = self.score(manifest, all_fail)
            self.assertEqual(code, INVALID)
            self.assertIn("zero cannot be a release gate", error)
        code, out = self.score(self.manifest(minimum_pass_rate=0.01, minimum_slice_pass_rates={}), all_fail)
        self.assertEqual((code, out["decision"]), (FAIL, "FAIL"))

    def test_uncovered_slice_is_flagged(self):
        code, out = self.score(self.manifest(minimum_pass_rate=0.5, minimum_slice_pass_rates={}),
                               self.observations(["pass", "pass", "fail", "fail"]))
        self.assertEqual((code, out["warnings"]), (PASS, ["slice 'edge' has no gate and passed 0 of 2"]))

    def test_frozen_manifest_cannot_be_silently_rewritten(self):
        manifest = self.manifest()
        results = self.observations()
        pinned = hashlib.sha256(json.dumps(manifest).encode()).hexdigest()
        manifest["expected"].pop()  # remove the failing case from both documents
        results["results"].pop()
        for changed, r in ((manifest, results), (self.manifest(minimum_pass_rate=0.01), self.observations())):
            code, error = self.score(changed, r, trusted_digest=pinned)
            self.assertEqual(code, INVALID)
            self.assertIn("frozen manifest hash mismatch", error)

    def test_results_must_bind_to_exact_manifest_and_evaluation_id(self):
        for changes in ({"manifest_sha256": "0" * 64}, {"evaluation_id": "different-eval"},
                        {"schema_version": 2}, {"schema_version": True}):
            data = self.observations(**changes)
            self.assertEqual(self.score(observations=data, bind_results=False)[0], INVALID)

    def test_invalid_manifest(self):
        text = json.dumps(MANIFEST)
        cases = {
            "not JSON": "{", "list": "[]", "NaN": text.replace("0.75", "NaN"),
            "duplicate key": text.replace('"evaluation_id"', '"evaluation_id": "x", "evaluation_id"', 1),
            "extra key": self.manifest(extra=1), "empty expected": self.manifest(expected=[]),
            "rate above 1": self.manifest(minimum_pass_rate=1.1), "negative rate": self.manifest(minimum_pass_rate=-0.1),
            "rate as text": self.manifest(minimum_pass_rate="0.5"), "rate as boolean": self.manifest(minimum_pass_rate=True),
            "extreme exponent": text.replace("0.75", "1e-5000"),
            "unknown slice gate": self.manifest(minimum_slice_pass_rates={"nope": 0.5}),
            "duplicate expected ID": self.manifest(expected=MANIFEST["expected"] + MANIFEST["expected"][:1]),
            "wrong schema": self.manifest(schema_version=2),
        }
        for name, manifest in cases.items():
            with self.subTest(name):
                code, error = self.score(manifest)
                self.assertEqual(code, INVALID, error)
                self.assertTrue(error.startswith("ERROR"))

    def test_invalid_results(self):
        def result(**changes):
            data = self.observations()
            data["results"][0].update(changes)
            return data
        cases = {
            "malformed JSON": "{", "list": "[]", "extra key": self.observations(extra=1),
            "duplicate result ID": self.observations(results=RESULTS["results"] + RESULTS["results"][:1]),
            "unknown result ID": result(id="nope"), "unknown outcome": result(outcome="maybe"),
            "critical but passed": result(critical_failure=True), "critical as number": result(critical_failure=0),
            "no evidence": result(evidence_ref=""), "untrimmed ID": result(id=" case-1"),
        }
        for name, observations in cases.items():
            with self.subTest(name):
                code, error = self.score(observations=observations)
                self.assertEqual(code, INVALID, error)
                self.assertTrue(error.startswith("ERROR"))

    def test_wrong_command_is_never_mistaken_for_a_decision(self):
        for args in ((), (MANIFEST_PATH, RESULTS_PATH), ("a.json", "--typo"),
                     (MANIFEST_PATH, RESULTS_PATH, "--manifest-sha256", "bad"),
                     ("missing.json", RESULTS_PATH, "--manifest-sha256", FIXTURE_SHA)):
            self.assertEqual(run(*args).returncode, INVALID)
        self.assertEqual(run("--help").returncode, 0)


if __name__ == "__main__":
    unittest.main()

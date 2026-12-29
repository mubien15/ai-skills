"""Check the repeatable behavioral plan has resolvable skills and unique case IDs.

This validates the protocol, not model selection or answers.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class BehaviorPlan(unittest.TestCase):
    def test_repository_readme_local_links_resolve(self):
        for page in (ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))):
            for link in re.findall(r"\]\((\.\.?/[^)#]+)", page.read_text(encoding="utf-8")):
                with self.subTest(page=page.name, link=link):
                    self.assertTrue((page.parent / link).exists(), link)

    def test_cases_trace_to_existing_skills_and_cover_near_misses(self):
        plan = json.loads((ROOT / "evals/behavior-cases.json").read_text(encoding="utf-8"))
        self.assertEqual(plan["schema_version"], 1)
        cases = plan["cases"]
        ids = [case["id"] for case in cases]
        self.assertEqual(len(ids), len(set(ids)))
        skills = {p.parent.name for p in ROOT.glob("*/SKILL.md")}
        self.assertEqual({c["expected_skill"] for c in cases if c["expected_skill"]}, skills)
        self.assertGreaterEqual(sum(c["expected_skill"] is None for c in cases), 2)
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["prompt"].strip())
                self.assertTrue(case["assertions"])
                self.assertIsInstance(case["critical_failures"], list)
                self.assertTrue(all(isinstance(x, str) and x.strip() for x in case["assertions"]))


if __name__ == "__main__":
    unittest.main()

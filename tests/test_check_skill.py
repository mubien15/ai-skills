"""Tests for skill-designer/scripts/check_skill.py. Run: python3 -m unittest discover tests"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CHECK = REPO / "skill-designer" / "scripts" / "check_skill.py"
HEAD = "---\nname: demo\ndescription: Use for demos.\n---\n"


class CheckSkill(unittest.TestCase):
    def check(self, text, files=None, folder="demo", setup=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / folder
            root.mkdir()
            if text is not None:
                (root / "SKILL.md").write_text(text, encoding="utf-8")
            for name, content in (files or {}).items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
            if setup:
                setup(root)
            run = subprocess.run([sys.executable, "-I", str(CHECK), str(root)], capture_output=True, text=True)
            return run.returncode, run.stdout + run.stderr

    def assert_all(self, code, cases, head="---\nname: demo\n{}\n---\nDo it.\n"):
        for case in cases:
            with self.subTest(case[:60]):
                got, output = self.check(head.format(case))
                self.assertEqual(got, code, output)

    def test_valid_frontmatter(self):
        self.assert_all(0, [
            "description: Use for demos.",
            'description: "Use for: demos # and more"',
            "description: 'It''s for: demos'",
            "description: >\n  Use for demos,\n  on two lines: yes.",
            "description: |-\n  Use for demos.",
            "description: Use for demos\n  across two lines.",
            "description: Use for demos.\nlicense: MIT\ncompatibility: Needs Python 3\nallowed-tools: Read Bash(git:*)",
            "description: Use for demos.\nmetadata:\n  author: someone\n  version: \"1.0\"",
            "description: " + "a" * 1024,
        ])

    def test_invalid_frontmatter(self):
        self.assert_all(1, [
            "license: MIT",
            "description:",
            "description: Use for: demos",
            "description: Use for these demos:",
            "description: `Use` for demos",
            "description: [a, b]",
            "description: true",
            "description: >",
            'description: "unclosed',
            "description: One.\ndescription: Two.",
            "description: " + "a" * 1025,
            "description: Use for demos.\ncompatibility: " + "a" * 501,
            "description: Use for demos.\nnot a field",
        ])

    def test_missing_parts(self):
        for text in (None, "Do it.\n", "---\nname: demo\ndescription: x\nDo it.\n", HEAD):
            self.assertEqual(self.check(text)[0], 1)

    def test_names(self):
        for name in ("Demo", "demo--x", "-demo", "other"):
            self.assertEqual(self.check(f"---\nname: {name}\ndescription: x y\n---\nDo it.\n")[0], 1, name)

    def test_links(self):
        for body, code in (("[a](references/a.md)", 0), ("[a](gone.md)", 1), ("[a](../x.md)", 1), ("[a](/etc/hosts)", 1),
                           ("[a](https://example.com)", 0), ("`[a](gone.md)`", 0),
                           ("```\n[a](gone.md)\n```", 0), ("1. Example:\n\n    ```md\n    [a](gone.md)\n    ```", 0),
                           ("```\nx\n```\n[a](gone.md)", 1)):
            with self.subTest(body):
                got, output = self.check(HEAD + body + "\n", {"references/a.md": "x"})
                self.assertEqual(got, code, output)

    def test_warnings(self):
        for text, expected in ((HEAD + "Run `python3 scripts/gone.py`.\n", "scripts/gone.py"),
                               (HEAD.replace("demos.", "<b>demos</b>.") + "Do it.\n", "angle brackets"),
                               (HEAD.replace("---\nname", "---\nmodel: x\nname") + "Do it.\n", "model"),
                               (HEAD + "Line.\n" * 501, "500")):
            code, output = self.check(text)
            self.assertEqual(code, 0, output)
            self.assertIn("WARNING", output)
            self.assertIn(expected, output)

    def test_json_files(self):
        for content, code in (('{"a": 1}', 0), ("{a: 1}", 1), ('{"a": NaN}', 1)):
            self.assertEqual(self.check(HEAD + "Do it.\n", {"assets/a.json": content})[0], code, content)

    @unittest.skipIf(sys.platform == "win32", "symlinks need extra rights on Windows")
    def test_symlinks(self):
        for target in ("SKILL.md", "."):  # the second one is a cycle
            code, _ = self.check(HEAD + "Do it.\n", setup=lambda root: (root / "link").symlink_to(root / target))
            self.assertEqual(code, 1)


class ThisRepository(unittest.TestCase):
    def test_every_skill_passes_without_warnings_and_carries_the_license(self):
        skills = sorted(path.parent for path in REPO.glob("*/SKILL.md"))
        self.assertGreaterEqual(len(skills), 4)
        for skill in skills:
            with self.subTest(skill.name):
                run = subprocess.run([sys.executable, "-I", str(CHECK), str(skill)], capture_output=True, text=True)
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertNotIn("WARNING", run.stdout)
                self.assertEqual((skill / "LICENSE").read_bytes(), (REPO / "LICENSE").read_bytes())


if __name__ == "__main__":
    unittest.main()

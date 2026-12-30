"""Checks for scripts/build-skills.py: local-path leakage and invalid-skill reporting.

No packaging step needed.
"""

import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/build-skills.py"

FRONTMATTER = (
    "---\n"
    "name: sample-skill\n"
    "description: A sample skill used when the user asks for a sample skill validation check.\n"
    "license: MIT\n"
    "---\n\n"
)


def load_build_skills():
    spec = importlib.util.spec_from_file_location("build_skills", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class AbsolutePathCheckTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.build = load_build_skills()

    def check(self, body):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        path = Path(scratch.name) / "sample-skill"
        (path / "SKILL.md").parent.mkdir(parents=True)
        (path / "SKILL.md").write_text(FRONTMATTER + body, encoding="utf-8")
        return self.build.check_skill(path)

    def path_errors(self, errors):
        return [error for error in errors if "absolute local path" in error]

    def test_machine_specific_paths_are_rejected(self):
        for body in ("Run `C:\\Users\\me\\tools\\run.py` here.\n",
                     "Start `C:/projects/app` from the drive root.\n",
                     "Install to `/home/me/bin/tool` first.\n"):
            errors, _, _ = self.check(body)
            self.assertTrue(self.path_errors(errors), f"not flagged: {body!r}")

    def test_urls_and_portable_paths_are_not_flagged(self):
        for body in ("See https://github.com/mdadeel/OmniAgent-OS for details.\n",
                     "Open `~/projects/my-app` in the editor.\n",
                     "Run `https://domain.com/sitemap.xml` through the crawler.\n"):
            errors, _, _ = self.check(body)
            self.assertEqual(self.path_errors(errors), [], f"false positive: {body!r}")


class InvalidSkillTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.build = load_build_skills()

    def test_skill_without_frontmatter_fails_validation_without_crashing(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        skill = Path(scratch.name) / "sample-skill"
        skill.mkdir()
        (skill / "SKILL.md").write_text("# Sample skill\n\nNo frontmatter here.\n", encoding="utf-8")
        with patch.object(self.build, "SRC", Path(scratch.name)), \
                patch("sys.argv", ["build-skills.py", "--check"]), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(self.build.main(), 1)
        self.assertIn("sample-skill: SKILL.md has no YAML frontmatter", out.getvalue())


    def test_script_without_shebang_is_a_warning(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        skill = Path(scratch.name) / "sample-skill"
        (skill / "scripts").mkdir(parents=True)
        (skill / "SKILL.md").write_text(FRONTMATTER + "Run `scripts/a.py` or `scripts/b.py`.\n", encoding="utf-8")
        (skill / "scripts/a.py").write_text("#!/usr/bin/env python3\nprint('a')\n", encoding="utf-8")
        (skill / "scripts/b.py").write_text("print('b — no shebang')\n", encoding="utf-8")
        errors, warnings, _ = self.build.check_skill(skill)
        self.assertEqual(errors, [])
        self.assertEqual([w for w in warnings if "shebang" in w], ["sample-skill: scripts/b.py has no shebang"])

if __name__ == "__main__":
    unittest.main()

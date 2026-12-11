"""Local-path leakage checks in scripts/build-skills.py; no packaging step needed."""

import importlib.util
import tempfile
import unittest
from pathlib import Path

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


if __name__ == "__main__":
    unittest.main()

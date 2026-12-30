"""Checks for skills-market/agent-context-audit/scripts/audit.py on throwaway repos."""

import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills-market/agent-context-audit/scripts/audit.py"


def load_audit():
    spec = importlib.util.spec_from_file_location("context_audit", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def snapshot(root):
    return {path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in sorted(root.rglob("*")) if path.is_file()}


class ContextAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = load_audit()

    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.scratch = Path(scratch.name).resolve()

    def make_repo(self, *parents):
        repo = self.scratch.joinpath(*parents, "app")
        repo.mkdir(parents=True)
        return repo

    def write(self, repo, rel, text):
        path = repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def discovered(self, repo):
        return [path.relative_to(repo).as_posix() for path, _tool, _always in self.audit.discover(repo)]

    def run_cli(self, repo, *args):
        return subprocess.run([sys.executable, "-B", str(SCRIPT), str(repo), *args],
                              capture_output=True, text=True, check=False)

    def test_finds_instruction_files_across_tools(self):
        repo = self.make_repo()
        for rel in ("AGENTS.md", "CLAUDE.md", ".cursorrules", ".github/copilot-instructions.md",
                    ".ai/context.md", ".claude/skills/review/SKILL.md"):
            self.write(repo, rel, "# rules\n")
        self.write(repo, "README.md", "# not an instruction file\n")
        self.assertEqual(sorted(self.discovered(repo)),
                         sorted([".ai/context.md", ".claude/skills/review/SKILL.md", ".cursorrules",
                                 ".github/copilot-instructions.md", "AGENTS.md", "CLAUDE.md"]))

    def test_repo_under_a_skipped_folder_name_is_still_audited(self):
        for parent in ("build", "vendor", "dist"):
            with self.subTest(parent=parent):
                repo = self.make_repo(parent)
                self.write(repo, "CLAUDE.md", "# rules\n")
                self.assertEqual(self.discovered(repo), ["CLAUDE.md"])

    def test_skipped_folders_inside_the_repo_are_ignored(self):
        repo = self.make_repo()
        self.write(repo, "CLAUDE.md", "# rules\n")
        self.write(repo, "node_modules/pkg/.claude/skills/x.md", "# vendored\n")
        self.write(repo, "build/.claude/skills/y.md", "# generated\n")
        self.assertEqual(self.discovered(repo), ["CLAUDE.md"])

    def test_broken_references_are_reported_and_existing_ones_are_not(self):
        repo = self.make_repo()
        self.write(repo, "docs/present.md", "# here\n")
        self.write(repo, "CLAUDE.md",
                   "Read `docs/present.md` before editing.\n"
                   "Then follow `docs/missing.md` for releases.\n"
                   "Bare names like `notes.md` and URLs like `https://example.invalid/a/b.md` are skipped.\n")
        report = self.audit.audit(repo, 4000, 30)
        self.assertEqual([item["ref"] for item in report["broken_refs"]], ["docs/missing.md"])
        self.assertEqual(report["broken_refs"][0]["locations"], ["CLAUDE.md:2"])

    def test_absolute_paths_are_flagged_including_windows_drives(self):
        repo = self.make_repo()
        self.write(repo, "CLAUDE.md",
                   "Run /home/someone/tools/run.sh first.\n"
                   "On Windows use C:\\Users\\someone\\tools\\run.py instead.\n"
                   "System paths such as /usr/bin/env are fine.\n")
        found = [item["path"] for item in self.audit.audit(repo, 4000, 30)["absolute_paths"]]
        self.assertEqual(found, ["/home/someone/tools/run.sh", "C:\\Users\\someone\\tools\\run.py"])

    def test_old_verified_dates_are_stale(self):
        repo = self.make_repo()
        self.write(repo, "CLAUDE.md", "Last verified 2001-01-01 against the build.\n")
        stale = self.audit.audit(repo, 4000, 30)["stale"]
        self.assertEqual([(item["location"], item["date"]) for item in stale], [("CLAUDE.md:1", "2001-01-01")])

    def test_cli_json_budget_exit_codes_and_read_only(self):
        repo = self.make_repo()
        self.write(repo, "CLAUDE.md", "# rules\n" + "Keep every change small and reviewed.\n" * 40)
        before = snapshot(repo)

        within = self.run_cli(repo, "--json")
        self.assertEqual(within.returncode, 0, within.stderr)
        report = json.loads(within.stdout)
        self.assertFalse(report["over_budget"])
        self.assertEqual([item["path"] for item in report["files"]], ["CLAUDE.md"])

        self.assertEqual(self.run_cli(repo, "--max-tokens", "10").returncode, 0)
        over = self.run_cli(repo, "--json", "--max-tokens", "10", "--fail-over-budget")
        self.assertEqual(over.returncode, 1)
        self.assertTrue(json.loads(over.stdout)["over_budget"])

        self.assertEqual(snapshot(repo), before)

    def test_cli_rejects_a_missing_folder(self):
        result = self.run_cli(self.scratch / "nope")
        self.assertEqual(result.returncode, 2)
        self.assertIn("not a directory", result.stderr)


if __name__ == "__main__":
    unittest.main()

"""Installer and Git transport checks; no model account or network needed."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOTSTRAP = ROOT / "scripts/bootstrap-project.py"
SESSION = ".ai/session.md"


class BootstrapTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.workspace = Path(workspace.name)
        self.project = self.workspace / "project"

    def bootstrap(self, *args):
        return subprocess.run(
            [sys.executable, str(BOOTSTRAP), "--target", str(self.project), "--non-interactive", *args],
            capture_output=True, text=True, check=True,
        ).stdout

    def git(self, *args, cwd=None, check=True):
        return subprocess.run(
            ["git", "-c", "user.name=Handoff Test", "-c", "user.email=handoff@example.invalid",
             "-c", "commit.gpgsign=false", *args],
            cwd=cwd or self.project, capture_output=True, text=True, check=check,
        )

    def init_git(self):
        self.project.mkdir()
        self.git("init", "--quiet")

    def test_new_install_has_one_tracked_checkpoint(self):
        self.init_git()
        self.bootstrap("--name", "Sample Project")
        for name in ("CLAUDE.md", "AGENTS.md"):
            entry = (self.project / name).read_text(encoding="utf-8")
            self.assertIn(f"Read `{SESSION}` first", entry)
            self.assertNotIn(".claude/skills", entry)
        self.assertFalse((self.project / ".ai/handoff.md").exists())
        self.assertEqual(self.git("check-ignore", "--no-index", SESSION, check=False).returncode, 1)
        self.assertEqual(self.git("check-ignore", "--no-index", ".ai/tasks.md").returncode, 0)
        checkpoint = (self.project / SESSION).read_text(encoding="utf-8")
        self.assertEqual(checkpoint.count("## Current task\n"), 1)
        for field in ("Goal", "Branch", "Checkpoint", "Changed", "Tests actually run", "Blocker", "Next step"):
            self.assertIn(f"**{field}:**", checkpoint)
        self.assertIn("If the note is missing, on a different branch", checkpoint)
        self.assertIn("never guess which tests passed", checkpoint)

    def test_legacy_upgrade_warns_and_preserves_existing_files(self):
        self.init_git()
        (self.project / ".ai").mkdir()
        existing = {
            "CLAUDE.md": b"# My project rules\r\n",
            "AGENTS.md": b"# My existing agent rules\n",
            SESSION: b"# Existing checkpoint\nDo not overwrite.\n",
            ".ai/handoff.md": b"# Older handoff\nKeep this for migration.\n",
            ".gitignore": b".ai/session.md\n.ai/tasks.md\n",
        }
        for name, data in existing.items():
            (self.project / name).write_bytes(data)
        preview = self.bootstrap("--dry-run")
        self.assertIn("Keep: CLAUDE.md", preview)
        self.assertIn(f"{SESSION} is Git-ignored", preview)
        self.assertFalse((self.project / "docs").exists())
        result = self.bootstrap()
        self.assertIn(f"{SESSION} is Git-ignored", result)
        self.assertIn("Existing AGENTS.md kept", result)
        self.assertIn("Move the active work into one 'Current task' section", result)
        for name, data in existing.items():
            self.assertEqual((self.project / name).read_bytes(), data, name)

    def test_adds_missing_entrypoint_without_replacing_existing_rules(self):
        self.init_git()
        claude = self.project / "CLAUDE.md"
        claude.write_text("# Existing custom rules\n", encoding="utf-8")
        self.bootstrap()
        self.assertEqual(claude.read_text(encoding="utf-8"), "# Existing custom rules\n")
        self.assertIn(SESSION, (self.project / "AGENTS.md").read_text(encoding="utf-8"))

    def test_stack_table_puts_javascript_in_the_frontend_row(self):
        self.init_git()
        self.bootstrap("--stack", "HTML, CSS, JavaScript, Node.js, Express")
        table = (self.project / ".ai/architecture.md").read_text(encoding="utf-8")
        self.assertIn("| Frontend | JavaScript |", table)
        self.assertIn("| Backend | Express |", table)

    def test_freshness_tooling_is_copied_only_on_request(self):
        tooling = ("scripts/check-memory-freshness.py", "scripts/pre-commit", "scripts/install-hooks.sh",
                   ".github/workflows/memory-freshness.yml")
        self.init_git()
        self.bootstrap()
        self.assertFalse(any((self.project / rel).exists() for rel in tooling))

        kept = self.project / "scripts/pre-commit"
        kept.parent.mkdir()
        kept.write_text("#!/bin/sh\n# project's own hook\n", encoding="utf-8")
        self.bootstrap("--with-freshness")
        self.assertEqual(kept.read_text(encoding="utf-8"), "#!/bin/sh\n# project's own hook\n")
        for rel in tooling[:1] + tooling[2:]:
            with self.subTest(rel=rel):
                self.assertEqual((self.project / rel).read_bytes(), (ROOT / rel).read_bytes())
        if os.name == "posix":
            self.assertTrue(os.access(self.project / "scripts/install-hooks.sh", os.X_OK))

    def test_copied_checker_and_hook_installer_work_in_the_target(self):
        self.init_git()
        self.bootstrap("--with-freshness")
        checker = subprocess.run(
            [sys.executable, "-B", "scripts/check-memory-freshness.py", "--json"],
            cwd=self.project, capture_output=True, text=True, encoding="utf-8", check=True,
        )
        report = json.loads(checker.stdout)
        self.assertEqual(Path(report["file"]), (self.project / ".ai/memory.md").resolve())
        self.assertGreater(report["total_sections"], 0)
        if os.name != "posix" or not shutil.which("sh"):
            self.skipTest("hook installer needs a POSIX shell")
        subprocess.run(["sh", "scripts/install-hooks.sh"], cwd=self.project, capture_output=True, check=True)
        hook = self.project / ".git/hooks/pre-commit"
        self.assertTrue(hook.is_symlink())
        self.assertEqual(hook.resolve(), (self.project / "scripts/pre-commit").resolve())

    def test_effective_git_ignore_respects_negation_and_directory_patterns(self):
        self.init_git()
        ignore = self.project / ".gitignore"
        ignore.write_text(".ai/\n", encoding="utf-8")
        self.assertIn(f"{SESSION} is Git-ignored", self.bootstrap("--dry-run"))
        ignore.write_text(".ai/session.md\n!.ai/session.md\n", encoding="utf-8")
        self.assertNotIn(f"{SESSION} is Git-ignored", self.bootstrap("--dry-run"))

    def test_dry_run_without_git_does_not_create_target(self):
        preview = self.bootstrap("--dry-run")
        self.assertIn("Create: AGENTS.md", preview)
        self.assertFalse(self.project.exists())

    def test_file_handoff_survives_same_folder_and_clone(self):
        self.init_git()
        self.bootstrap()
        code = self.project / "sample.py"
        code.write_text("def total(items):\n    return 0\n", encoding="utf-8")
        self.git("add", "--", ".")
        self.git("commit", "--quiet", "-m", "Initialize disposable relay fixture")
        branch = self.git("branch", "--show-current").stdout.strip()
        self.assertTrue(branch)

        code.write_text("def total(items):\n    return sum(items)\n", encoding="utf-8")
        handoff = self.project / SESSION
        note = f"""# Session handoff

## Current task

- **Goal:** Fix the total calculation.
- **Branch:** `{branch}`
- **Checkpoint:** Code saved; verification pending.
- **Changed:** `sample.py` now sums the input.
- **Tests actually run:** None.
- **Blocker:** None.
- **Next step:** Check the empty-list case before finalizing.
"""
        handoff.write_text(note, encoding="utf-8")
        status = self.git("status", "--short", "--branch").stdout
        self.assertIn(" M sample.py", status)
        self.assertIn(f" M {SESSION}", status)
        self.assertEqual(handoff.read_text(encoding="utf-8"), note)
        self.assertIn("+    return sum(items)", self.git("diff", "--", "sample.py").stdout)

        self.git("add", "--", SESSION, "sample.py")
        self.git("commit", "--quiet", "-m", "Checkpoint the unfinished change")
        replica = self.workspace / "other-checkout"
        self.git("clone", "--quiet", str(self.project), str(replica), cwd=self.workspace)
        self.assertEqual(self.git("branch", "--show-current", cwd=replica).stdout.strip(), branch)
        self.assertEqual(self.git("status", "--porcelain", cwd=replica).stdout, "")
        self.assertEqual((replica / SESSION).read_text(encoding="utf-8"), note)
        self.assertEqual((replica / "sample.py").read_bytes(), code.read_bytes())
        self.assertIn("+    return sum(items)", self.git("show", "HEAD", "--", "sample.py", cwd=replica).stdout)


if __name__ == "__main__":
    unittest.main()

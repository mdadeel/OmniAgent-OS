"""Local Explorer integration tests against disposable workspaces."""

import json
import socket
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import serve


class LocalExplorerTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.alpha = self.project("alpha", "Alpha desk")
        self.beta = self.project("beta", "Beta dashboard")

    def project(self, name, title):
        project = self.root / name
        (project / ".ai").mkdir(parents=True)
        (project / ".ai/context.md").write_text(f"**Project:** {title} — workspace context\n", encoding="utf-8")
        (project / ".ai/session.md").write_text(f"# Current task\n\nWork on {title}.\n", encoding="utf-8")
        return project

    def git(self, root, *args):
        return subprocess.run(["git", "-c", "core.autocrlf=false", "-c", "user.name=Explorer Test", "-c", "user.email=explorer@example.invalid",
                               "-c", "commit.gpgsign=false", "-C", str(root), *args],
                              check=True, capture_output=True, text=True)

    def commit(self, root, message):
        self.git(root, "add", "--", ".")
        self.git(root, "commit", "-qm", message)

    def test_workspace_git_state_and_diff_are_read_live(self):
        self.git(self.alpha, "init", "-q")
        self.commit(self.alpha, "Add Alpha memories")
        (self.alpha / "app.txt").write_text("Project file outside memory\n", encoding="utf-8")
        self.commit(self.alpha, "Add unrelated app code")
        session = self.alpha / ".ai/session.md"
        session.write_text("# Current task\n\nCheckpoint staged.\n", encoding="utf-8")
        self.git(self.alpha, "add", ".ai/session.md")
        session.write_text("# Current task\n\nCheckpoint saved again.\n", encoding="utf-8")
        (self.alpha / ".ai/new.md").write_text("New file\n", encoding="utf-8")
        (self.alpha / ".ai/context.md").unlink()
        alpha = serve.project_snapshot(self.alpha, "session.md")
        notes = {note["path"]: note for note in alpha["notes"]}
        self.assertEqual(notes["session.md"]["status"], "MM")
        self.assertEqual(notes["new.md"]["status"], "??")
        self.assertEqual(notes["context.md"]["status"], " D")
        self.assertIn("+Checkpoint saved again.", alpha["note"]["diff"])
        self.assertIn("-Work on Alpha desk.", alpha["note"]["diff"])
        self.assertEqual([entry["subject"] for entry in alpha["history"]], ["Add Alpha memories"])
        fresh = serve.project_snapshot(self.alpha, "new.md")
        self.assertIn("+New file", fresh["note"]["diff"])
        deleted = serve.project_snapshot(self.alpha, "context.md")
        self.assertFalse(deleted["note"]["available"])
        self.assertIn("-**Project:** Alpha desk — workspace context", deleted["note"]["diff"])

    def test_subproject_does_not_inherit_parent_notes(self):
        self.git(self.root, "init", "-q")
        self.commit(self.root, "Start both projects")
        session = self.beta / ".ai/session.md"
        session.write_text("Beta changed\n", encoding="utf-8")
        self.assertEqual(serve.project_snapshot(self.alpha, "session.md")["note"]["diff"], [])
        self.assertIn("+Beta changed", serve.project_snapshot(self.beta, "session.md")["note"]["diff"])

    def test_http_projects_are_isolated_and_changes_need_no_rebuild(self):
        server = serve.ExplorerServer(("127.0.0.1", 0), [self.alpha, self.beta])
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        base = f"http://127.0.0.1:{server.server_port}"

        def get(path):
            with urlopen(base + path, timeout=5) as response:
                self.assertEqual(response.headers.get("Cache-Control"), "no-store")
                return json.load(response)

        self.assertEqual([p["id"] for p in get("/api/projects")], [0, 1])
        self.assertEqual(get("/api/workspace?project=0")["title"], "Alpha desk")
        beta = get("/api/workspace?project=1")
        self.assertEqual(beta["title"], "Beta dashboard")
        self.assertIn("Work on Beta dashboard", beta["note"]["content"])
        self.assertIsNone(beta["git"])
        (self.beta / ".ai/session.md").write_text("Saved again while Explorer runs.\n", encoding="utf-8")
        self.assertIn("Saved again", get("/api/workspace?project=1")["note"]["content"])
        self.assertIn("Alpha desk", get("/api/workspace?project=0")["note"]["content"])
        for path, code in [("/api/workspace?project=2", 404), ("/api/workspace?note=..%2Fcontext.md", 400),
                           ("/.ai/session.md", 404)]:
            with self.assertRaises(HTTPError) as error:
                get(path)
            self.assertEqual(error.exception.code, code)
            error.exception.close()
        with self.assertRaises(HTTPError) as error:
            urlopen(Request(base + "/api/workspace", headers={"Host": "other.test"}), timeout=5)
        self.assertEqual(error.exception.code, 403)
        error.exception.close()

    def test_loose_notes_are_bounded_to_markdown_inside_ai(self):
        (self.alpha / ".ai/notes.txt").write_text("not Markdown", encoding="utf-8")
        try:
            (self.alpha / ".ai/link.md").symlink_to(self.beta / ".ai/session.md")
            (self.alpha / ".ai/alias").symlink_to(self.beta / ".ai", target_is_directory=True)
        except OSError as error:
            self.skipTest(f"symlinks are not permitted on this host: {error}")
        path = self.alpha / ".ai/guides"
        path.mkdir()
        (path / "flow.md").write_text("# Project walkthrough", encoding="utf-8")
        data = serve.project_snapshot(self.alpha, "guides/flow.md")
        self.assertEqual({note["path"] for note in data["notes"]}, {"session.md", "context.md", "guides/flow.md"})
        self.assertEqual(data["note"]["content"], "# Project walkthrough")

    def test_project_without_notes_still_returns_a_workspace(self):
        empty = self.root / "empty"
        (empty / ".ai").mkdir(parents=True)
        bare = self.root / "bare"
        bare.mkdir()
        for project in (empty, bare):
            with self.subTest(project=project.name):
                data = serve.project_snapshot(project, "session.md")
                self.assertIsNone(data["note"])
                self.assertEqual(data["notes"], [])
                self.assertIsNone(data["summary"])

    def test_snapshot_exposes_modified_author_and_handoff_summary(self):
        self.git(self.alpha, "init", "-q")
        self.commit(self.alpha, "Add Alpha memories")
        data = serve.project_snapshot(self.alpha, "session.md")
        for item in data["notes"]:
            self.assertIn("modified", item)
            if item["available"]:
                # Three fraction digits are all that new Date() on the page is guaranteed to parse.
                self.assertRegex(item["modified"], r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}\+00:00$")
        self.assertTrue(data["history"])
        self.assertIn("author", data["history"][0])
        self.assertEqual(data["history"][0]["author"], "Explorer Test")
        session_path = self.alpha / ".ai/session.md"
        session_path.write_text(
            "# Current task\n\n"
            "- **Goal:** Ship the thing\n"
            "- **Branch:** `main`\n"
            "- **Next step:** Run tests\n"
            "- **Blocker:** None\n"
            "- **Checkpoint:** 2026-12-11 — started\n",
            encoding="utf-8",
        )
        self.commit(self.alpha, "Update handoff")
        data2 = serve.project_snapshot(self.alpha, "session.md")
        # Two commits: every field must stay with its own entry.
        self.assertEqual([entry["subject"] for entry in data2["history"]], ["Update handoff", "Add Alpha memories"])
        self.assertEqual(data2["history"][0]["sha"], self.git(self.alpha, "rev-parse", "--short", "HEAD").stdout.strip())
        self.assertEqual([entry["author"] for entry in data2["history"]], ["Explorer Test"] * 2)
        self.assertIsNotNone(data2["summary"])
        self.assertEqual(data2["summary"]["goal"], "Ship the thing")
        self.assertEqual(data2["summary"]["next_step"], "Run tests")
        self.assertEqual(data2["summary"]["blocker"], "None")
        self.assertEqual(data2["summary"]["checkpoint"], "2026-12-11 — started")
        self.assertNotIn("branch", data2["summary"])
        # A full timestamp with its offset: the page shows how long ago each commit happened.
        self.assertRegex(data2["history"][0]["date"], r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}[+-]\d{2}:\d{2}$")

    def test_handoff_summary_skips_blank_labels_and_examples_outside_the_task(self):
        session = self.alpha / ".ai/session.md"
        for newline, line_endings in (("\n", "LF"), ("\r\n", "CRLF")):
            with self.subTest(line_endings=line_endings):
                session.write_bytes(
                    newline.join([
                        "# Session handoff",
                        "",
                        "Example of a line:",
                        "",
                        "  - **Goal:** <one sentence>",
                        "",
                        "## Current task",
                        "",
                        "- **Goal:** Ship the thing",
                        "- **Blocker:**",
                        "- **Next step:** Run tests",
                        "",
                    ]).encode("utf-8")
                )
                summary = serve.project_snapshot(self.alpha, "session.md")["summary"]
                self.assertEqual(summary, {"goal": "Ship the thing", "next_step": "Run tests"})

    def test_serving_on_all_interfaces_requires_insecure(self):
        base = [sys.executable, str(Path(serve.__file__)), "--project", str(self.alpha), "--host", "0.0.0.0"]
        refused = subprocess.run(base, capture_output=True, text=True, timeout=30)
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn("--insecure", refused.stderr)
        with socket.socket() as probe:
            probe.bind(("0.0.0.0", 0))
            port = probe.getsockname()[1]
        with self.assertRaises(subprocess.TimeoutExpired):
            subprocess.run(base + ["--insecure", "--port", str(port)],
                           capture_output=True, text=True, timeout=10)


if __name__ == "__main__":
    unittest.main()

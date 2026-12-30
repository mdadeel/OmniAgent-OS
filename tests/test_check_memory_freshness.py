"""Checks for scripts/check-memory-freshness.py on throwaway memory files."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "scripts/check-memory-freshness.py"
REF_DATE = "2026-06-30"


def section(heading, *, updated=None, confidence="FACT", stale_since=None, body="Some note.", level="##"):
    lines = [f"{level} {heading}", "", body, ""]
    if updated:
        lines.append(f"*Last Updated:* {updated}")
    if confidence:
        lines.append(f"*Confidence:* {confidence}")
    if stale_since:
        lines.append(f"*Stale Since:* {stale_since}")
    return "\n".join(lines) + "\n"


def memory(*sections):
    return "# Project Memory\n\n> Intro.\n\n---\n\n" + "\n---\n\n".join(sections)


class FreshnessCheckerTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.folder = Path(scratch.name)
        self.path = self.folder / "memory.md"

    def write(self, text):
        self.path.write_text(text, encoding="utf-8")

    def run_checker(self, *args, path=None):
        return subprocess.run(
            [sys.executable, "-B", str(CHECKER), "--path", str(path or self.path), "--ref-date", REF_DATE, *args],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )

    def report(self, *args):
        result = self.run_checker("--json", *args)
        return result.returncode, json.loads(result.stdout)

    def statuses(self, report):
        return {row["heading"]: row["status"] for row in report["sections"]}

    def test_sections_are_classified(self):
        self.write(memory(
            section("Thirty days", updated="2026-05-31"),
            section("Thirty-one days", updated="2026-05-30"),
            section("No date", updated=None),
            section("Unverified", updated="2026-06-29", confidence="UNKNOWN — needs verification"),
            section("Tagged", updated="2026-01-01", stale_since="2026-02-01"),
        ))
        code, report = self.report()
        self.assertEqual(code, 0)
        self.assertEqual(self.statuses(report), {
            "Thirty days": "FRESH", "Thirty-one days": "STALE", "No date": "NO_DATE",
            "Unverified": "UNKNOWN", "Tagged": "ALREADY_STALE",
        })
        self.assertEqual(
            {key: report[key] for key in ("total_sections", "fresh", "stale", "missing_date", "unknown")},
            {"total_sections": 5, "fresh": 1, "stale": 1, "missing_date": 1, "unknown": 1},
        )

    def test_threshold_is_configurable(self):
        self.write(memory(section("Old", updated="2026-04-01")))
        self.assertEqual(self.statuses(self.report()[1]), {"Old": "STALE"})
        self.assertEqual(self.statuses(self.report("--days", "120")[1]), {"Old": "FRESH"})

    def test_frontmatter_and_comments_are_ignored(self):
        self.write("---\ntitle: Memory\n---\n" + memory(section(
            "Commented", updated="2026-06-20",
            body="<!--\n*Last Updated:* 2001-01-01\n*Confidence:* UNKNOWN\n-->",
        )))
        code, report = self.report("--ci")
        self.assertEqual((code, self.statuses(report)), (0, {"Commented": "FRESH"}))

    def test_ci_exit_codes(self):
        self.write(memory(section("Fresh", updated="2026-06-29")))
        self.assertEqual(self.run_checker("--ci").returncode, 0)
        self.write(memory(section("Fresh", updated="2026-06-29"), section("Old", updated="2025-01-01")))
        self.assertEqual(self.run_checker().returncode, 0)
        self.assertEqual(self.run_checker("--ci").returncode, 1)
        self.assertEqual(self.report("--ci")[0], 1)

    def test_missing_file_and_bad_date(self):
        missing = self.folder / "absent.md"
        self.assertEqual(self.run_checker(path=missing).returncode, 0)
        self.assertEqual(self.run_checker("--ci", path=missing).returncode, 1)
        self.write(memory(section("Fresh", updated="2026-06-29")))
        bad = subprocess.run([sys.executable, "-B", str(CHECKER), "--path", str(self.path), "--ref-date", "June"],
                             capture_output=True, text=True, check=False)
        self.assertEqual(bad.returncode, 2)

    def test_dry_run_changes_nothing(self):
        text = memory(section("Old", updated="2025-01-01"))
        self.write(text)
        result = self.run_checker("--fix", "--dry-run")
        self.assertIn("Old", result.stdout)
        self.assertEqual(self.path.read_text(encoding="utf-8"), text)

    def test_fix_tags_each_issue_once(self):
        self.write(memory(
            section("Fresh", updated="2026-06-29"),
            section("Old", updated="2025-01-01"),
            section("No date", updated=None, confidence=None),
        ))
        code, report = self.report("--fix")
        self.assertEqual((code, report["fixed"]), (0, 2))
        self.assertEqual(self.statuses(report), {"Fresh": "FRESH", "Old": "ALREADY_STALE",
                                                 "No date": "ALREADY_STALE"})
        text = self.path.read_text(encoding="utf-8")
        self.assertEqual(text.count(f"*Stale Since:** {REF_DATE}"), 2)
        self.assertIn("## Fresh\n\nSome note.\n\n*Last Updated:* 2026-06-29\n*Confidence:* FACT\n", text)

        code, again = self.report("--fix")
        self.assertEqual(again["fixed"], 0)
        self.assertEqual(self.path.read_text(encoding="utf-8"), text)
        self.assertEqual(sorted(p.name for p in self.folder.iterdir()), ["memory.md"])

    def test_fix_tags_the_exact_heading(self):
        self.write(memory(
            section("API Conventions Extra", updated="2026-06-29"),
            section("Overview", updated="2026-06-29", body="### API Conventions\n\nA sub-heading."),
            section("API Conventions", updated="2025-01-01"),
        ))
        self.report("--fix")
        parts = self.path.read_text(encoding="utf-8").split("\n---\n")
        tagged = [part.strip().splitlines()[0] for part in parts if "Stale Since" in part]
        self.assertEqual(tagged, ["## API Conventions"])

    def test_fix_without_ci_flag_reports_the_tagged_sections(self):
        self.write(memory(section("Old", updated="2025-01-01")))
        result = self.run_checker("--fix")
        self.assertEqual(result.returncode, 0)
        self.assertIn("1 section(s) marked for review", result.stdout)
        self.assertIn("Old", result.stdout)
        self.assertIn("no new sections to mark", self.run_checker("--fix").stdout)

    def test_marked_sections_keep_failing_ci_until_reviewed(self):
        self.write(memory(section("Old", updated="2025-01-01")))
        self.assertEqual(self.run_checker("--ci").returncode, 1)
        result = self.run_checker("--fix", "--ci")
        self.assertEqual(result.returncode, 1)
        self.assertIn("marked for review", result.stdout)
        code, report = self.report("--ci")
        self.assertEqual((code, report["already_stale"], report["needs_attention"]), (1, 1, 1))
        self.assertEqual(self.run_checker().returncode, 0)

        # A person verifies the note, re-dates it and deletes the lines --fix added.
        lines = self.path.read_text(encoding="utf-8").splitlines(keepends=True)
        kept = [line.replace("2025-01-01", "2026-06-29") for line in lines
                if "Stale Since" not in line and "needs verification" not in line]
        self.path.write_text("".join(kept), encoding="utf-8")
        code, report = self.report("--ci")
        self.assertEqual((code, self.statuses(report)), (0, {"Old": "FRESH"}))

if __name__ == "__main__":
    unittest.main()

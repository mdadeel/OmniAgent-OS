"""Regression checks for the source-pinned Explorer build."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build


class ExplorerBuildTests(unittest.TestCase):
    def test_report_matches_the_pinned_checker(self):
        guide = build.collect("2026-12-08")
        report = guide["report"]
        self.assertEqual(report["file"], ".ai/memory.md")
        self.assertEqual(report["reference_date"], "2026-12-08")
        self.assertEqual(report["threshold_days"], 30)
        self.assertEqual(report["exit_code"], 1)
        self.assertEqual((report["total_sections"], report["stale"], report["unknown"]), (17, 14, 3))
        self.assertEqual(report["total_sections"], len(report["sections"]))
        self.assertEqual(report["needs_attention"], 17)
        earlier = build.collect("2026-10-27")["report"]
        self.assertGreater(earlier["fresh"], 0)

    def test_citations_contain_the_exact_pinned_lines(self):
        guide = build.collect("2026-12-08")
        self.assertEqual(len(guide["steps"]), 4)
        refs = [ref for step in guide["steps"] for ref in step["sources"]]
        refs.extend(guide["decisions"])
        for ref in refs:
            with self.subTest(ref=ref["label"]):
                path, start, end = ref["path"], ref["start"], ref["end"]
                pinned = build.git("show", f"{guide['commit']}:{path}").splitlines()
                self.assertEqual(ref["lines"], pinned[start - 1:end])
                self.assertTrue(ref["url"].endswith(f"/{guide['commit']}/{path}#L{start}-L{end}"))

    def test_bad_citation_fails_build(self):
        with tempfile.TemporaryDirectory() as directory:
            guide = Path(directory) / "guide.md"
            guide.write_text(build.GUIDE.read_text(encoding="utf-8").replace("#L104-L120", "#L104-L9999"),
                             encoding="utf-8")
            with patch.object(build, "GUIDE", guide), self.assertRaisesRegex(ValueError, "Invalid line range"):
                build.collect("2026-12-08")

    def test_static_build_is_self_contained(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            subprocess.run([sys.executable, str(build.HERE / "build.py"), "--date", "2026-12-08",
                            "--output", directory], check=True, capture_output=True)
            self.assertEqual({item.name for item in target.iterdir()},
                             {"index.html", "app.js", "styles.css", "assets", "guide.json", build.GUIDE.name})
            self.assertEqual(json.loads((target / "guide.json").read_text())["title"], "Memory Freshness")
            self.assertEqual((target / build.GUIDE.name).read_bytes(), build.GUIDE.read_bytes())


if __name__ == "__main__":
    unittest.main()

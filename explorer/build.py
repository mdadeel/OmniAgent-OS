#!/usr/bin/env python3
"""Build OmniAgent Explorer as a static site from a pinned repository snapshot."""

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
GITHUB = "https://github.com/mdadeel/OmniAgent-OS"
GUIDE = ROOT / ".ai/guides/memory-freshness.md"
MEMORY = ".ai/memory.md"
CHECKER = "scripts/check-memory-freshness.py"
LINK = re.compile(r"^- \[([^\]]+)\]\(([a-zA-Z0-9_./-]+)#L(\d+)-L(\d+)\)$", re.M)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).rstrip("\n")


def collect(date):
    guide = GUIDE.read_text(encoding="utf-8")
    header, _, body = guide.partition("\n## How it works\n\n")
    title, category, revision, entry, description = (line for line in header.splitlines() if line)
    commit = revision.removeprefix("Verified commit: ")
    if not re.fullmatch(r"[a-f0-9]{40}", commit):
        raise ValueError("Guide needs a full verified commit SHA")
    overview, *blocks = re.split(r"^### ", body, flags=re.M)
    last, _, limit = blocks[-1].partition("\n## What it cannot verify\n\n")
    blocks[-1] = last
    limit, _, why = limit.partition("\n## Why it exists\n\n")
    sources = {}
    cited_ranges = {}

    def source_text(path):
        if path not in sources:
            sources[path] = git("show", f"{commit}:{path}")
        return sources[path]

    def read_block(text):
        content, _, citations = text.strip().partition("\n\n- ")
        if not citations:
            raise ValueError(f"Missing citations in {content!r}")
        refs = []
        for line in ("- " + citations).splitlines():
            match = LINK.fullmatch(line)
            if not match:
                raise ValueError(f"Invalid citation: {line}")
            label, path, first, last = match.groups()
            start, end = int(first), int(last)
            if Path(path).is_absolute() or ".." in Path(path).parts:
                raise ValueError(f"Invalid source path: {path}")
            lines = source_text(path).splitlines()
            if not 1 <= start <= end <= len(lines):
                raise ValueError(f"Invalid line range: {line}")
            cited_ranges.setdefault(path, []).append((start, end))
            refs.append({"label": label, "path": path, "start": start, "end": end,
                         "url": f"{GITHUB}/blob/{commit}/{quote(path)}#L{start}-L{end}",
                         "lines": lines[start - 1:end]})
        return content, refs

    steps = []
    for block in blocks:
        name, _, detail = block.strip().partition("\n\n")
        text, refs = read_block(detail)
        steps.append({"name": name, "text": text, "sources": refs})
    reason, decisions = read_block(why)

    # Run the committed checker on the matching memory snapshot, never the worktree.
    with tempfile.TemporaryDirectory() as tmp:
        checker, memory = (Path(tmp) / Path(path).name for path in (CHECKER, MEMORY))
        checker.write_text(source_text(CHECKER), encoding="utf-8")
        memory.write_text(source_text(MEMORY), encoding="utf-8")
        args = [sys.executable, str(checker), "--path", str(memory), "--ref-date", date, "--json", "--ci"]
        run = subprocess.run(args, capture_output=True, text=True, check=False)
        if run.returncode not in (0, 1):
            raise RuntimeError(run.stderr or run.stdout)
        report = json.loads(run.stdout)
        report.update(file=MEMORY, exit_code=run.returncode)

    activity_paths = [CHECKER, MEMORY, "scripts/pre-commit", ".github/workflows/memory-freshness.yml"]
    history = []
    shallow = git("rev-parse", "--is-shallow-repository") == "true"
    shallow_file = ROOT / git("rev-parse", "--git-path", "shallow")
    boundary = set(shallow_file.read_text(encoding="utf-8").splitlines()) if shallow and shallow_file.exists() else set()
    log = git("log", "--no-merges", "-8", "--format=%H%x09%cs%x09%s", commit, "--", *activity_paths)
    for row in log.splitlines():
        sha, day, message = row.split("\t", 2)
        if sha in boundary:
            continue
        paths = git("diff-tree", "--root", "--no-commit-id", "--name-only", "-r", sha, "--", *activity_paths)
        history.append({"sha": sha, "day": day, "message": message, "paths": paths.splitlines(),
                        "url": f"{GITHUB}/commit/{sha}"})
        if len(history) == 5:
            break

    # Treat implementation changes as potentially affecting behavior, even outside
    # the excerpts. For living Markdown files, check only the cited passages.
    changed = []
    for path in git("diff", "--no-renames", "--name-only", commit, "--", *sources).splitlines():
        if not path.endswith(".md") or not (ROOT / path).is_file():
            changed.append(path)
            continue
        pinned = sources[path].splitlines()
        current = (ROOT / path).read_text(encoding="utf-8").splitlines()
        if any(current[start - 1:end] != pinned[start - 1:end] for start, end in cited_ranges.get(path, ())):
            changed.append(path)
    return {"title": title.removeprefix("# "), "category": category.removeprefix("Category: "),
            "entry": entry.removeprefix("Entry point: "), "commit": commit, "repo": GITHUB,
            "description": description, "overview": overview.strip(), "steps": steps,
            "limit": limit.strip(), "reason": reason, "decisions": decisions, "report": report,
            "changes": history, "shallow": shallow, "changedSources": changed}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "dist")
    parser.add_argument("--date", type=lambda value: datetime.strptime(value, "%Y-%m-%d").date().isoformat(),
                        default=datetime.now(timezone.utc).date().isoformat())
    args = parser.parse_args()
    output = args.output.resolve()
    site = HERE / "site"
    if output.is_relative_to(site) or site.is_relative_to(output):
        parser.error("Output must not overlap the source site")
    data = collect(args.date)
    shutil.copytree(site, output, dirs_exist_ok=True)
    shutil.copyfile(GUIDE, output / GUIDE.name)
    (output / "guide.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Explorer built at {output}")


if __name__ == "__main__":
    main()

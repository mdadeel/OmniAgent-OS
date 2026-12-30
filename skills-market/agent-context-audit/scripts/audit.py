#!/usr/bin/env python3
"""Agent context audit — measure the token cost of the files that steer coding agents.

Read-only. Stdlib only. Python 3.8+.

    python scripts/audit.py .
    python scripts/audit.py . --json
    python scripts/audit.py . --max-tokens 4000 --stale-days 30

Exit code is 0 unless --fail-over-budget is passed and the budget is exceeded.
"""

import argparse
import json
import math
import re
import sys
from datetime import date, datetime
from pathlib import Path

SKIP_DIRS = {
    ".git", "node_modules", "dist", "build", "out", "target", "vendor",
    ".venv", "venv", "env", "__pycache__", ".next", ".nuxt", ".cache",
    ".turbo", ".svelte-kit", "coverage", ".mypy_cache", ".pytest_cache",
}

# (glob, tool, always_loaded)
INSTRUCTION_FILES = [
    ("AGENTS.md", "agents", True),
    ("CLAUDE.md", "claude-code", True),
    ("GEMINI.md", "gemini-cli", True),
    ("CODEBASE.md", "agents", True),
    (".cursorrules", "cursor", True),
    (".windsurfrules", "windsurf", True),
    (".github/copilot-instructions.md", "copilot", True),
    (".github/instructions/*.md", "copilot", True),
    (".cursor/rules/*.md", "cursor", True),
    (".windsurf/rules/*.md", "windsurf", True),
    (".ai/context.md", "memory-layer", True),
    (".ai/architecture.md", "memory-layer", True),
    (".ai/decisions.md", "memory-layer", False),
    (".ai/memory.md", "memory-layer", False),
    (".ai/session.md", "memory-layer", False),
    (".claude/skills/**/SKILL.md", "claude-code", False),
    (".claude/skills/*.md", "claude-code", False),
]

# Files that hold task state rather than instructions; counted separately.
STATE_FILES = {".ai/session.md", ".ai/decisions.md"}

PATH_RE = re.compile(r"`([^`\n]{3,120})`")
ISO_DATE_RE = re.compile(r"(20\d{2})-(\d{2})-(\d{2})")
ABS_PATH_RE = re.compile(r"(^|[\s`(\"'])(/(?:home|Users|root|mnt|opt)/[^\s`)\"']+|[A-Za-z]:\\[^\s`)\"']+)")
POLARITY = {
    "always": 1, "must": 1, "required": 1, "require": 1, "never": -1,
    "avoid": -1, "don't": -1, "do not": -1, "skip": -1, "no": -1,
}
PATHLIKE_EXT = (".md", ".py", ".js", ".ts", ".tsx", ".jsx", ".sh", ".json", ".yml",
                ".yaml", ".toml", ".csv", ".rb", ".go", ".rs", ".java", ".html")


def tokens(text):
    """Rough token estimate. ~4 characters per token for English prose and code."""
    return max(1, math.ceil(len(text) / 4))


def discover(root):
    found = []
    for pattern, tool, always in INSTRUCTION_FILES:
        for path in sorted(root.glob(pattern)):
            # Only folders inside the audited repo count; a parent folder named
            # "build" or "vendor" must not hide the whole repo.
            inside = path.relative_to(root).parts
            if path.is_file() and not any(p in SKIP_DIRS for p in inside):
                found.append((path, tool, always))
    seen, unique = set(), []
    for path, tool, always in found:
        if path not in seen:
            seen.add(path)
            unique.append((path, tool, always))
    return unique


def read(path):
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def normalise(line):
    return re.sub(r"[^a-z0-9 ]+", " ", line.lower()).strip()


def informative(line):
    s = line.strip()
    if len(s) < 25 or s.startswith("#"):
        return False
    if s in ("---", "```"):
        return False
    return True


def find_duplicates(docs):
    """Lines that appear in more than one instruction file."""
    index = {}
    for path, text, _tool in docs:
        for no, line in enumerate(text.splitlines(), 1):
            if not informative(line):
                continue
            key = normalise(line)
            if len(key.split()) < 4:
                continue
            index.setdefault(key, []).append((path, no, line.strip()))
    dups = []
    for key, hits in index.items():
        files = {h[0] for h in hits}
        if len(files) > 1:
            dups.append({"line": hits[0][2], "locations": hits, "savings": tokens(hits[0][2])})
    dups.sort(key=lambda d: -d["savings"])
    return dups


def find_contradictions(docs):
    """Near-identical lines that prescribe opposite behaviour."""
    candidates = []
    for path, text, _tool in docs:
        for no, line in enumerate(text.splitlines(), 1):
            if not informative(line):
                continue
            keys = set(normalise(line).split())
            if len(keys) < 4:
                continue
            polarity = [v for k, v in POLARITY.items() if k in line.lower()]
            if not polarity:
                continue
            candidates.append((path, no, line.strip(), keys, polarity[0]))
    out = []
    for i, a in enumerate(candidates):
        for b in candidates[i + 1:]:
            if a[0] == b[0] and abs(a[1] - b[1]) < 3:
                continue
            if a[4] == b[4]:
                continue
            overlap = len(a[3] & b[3]) / max(1, len(a[3] | b[3]))
            if overlap >= 0.6:
                out.append({
                    "a": f"{a[0]}:{a[1]}", "a_text": a[2],
                    "b": f"{b[0]}:{b[1]}", "b_text": b[2],
                    "similarity": round(overlap, 2),
                })
    return out[:10]


def find_stale(docs, stale_days):
    today = date.today()
    out = []
    for path, text, _tool in docs:
        for no, line in enumerate(text.splitlines(), 1):
            low = line.lower()
            if not any(k in low for k in ("last updated", "verified", "as of", "last verified")):
                continue
            for m in ISO_DATE_RE.finditer(line):
                try:
                    when = datetime.strptime(m.group(0), "%Y-%m-%d").date()
                except ValueError:
                    continue
                age = (today - when).days
                if age > stale_days:
                    out.append({"location": f"{path}:{no}", "date": m.group(0), "age_days": age})
    return out


def find_broken_refs(docs, root):
    out = []
    for path, text, _tool in docs:
        for no, line in enumerate(text.splitlines(), 1):
            if "http://" in line or "https://" in line:
                line = re.sub(r"https?://\S+", "", line)
            for m in PATH_RE.finditer(line):
                ref = m.group(1).strip()
                if not ref or ref.startswith("-") or " " in ref and not ref.endswith(PATHLIKE_EXT):
                    continue
                # Only check path-like references (must contain a slash). Bare filenames
                # are usually "look for this file in the project" guidance, not real links.
                if "/" not in ref or not ref.endswith(PATHLIKE_EXT):
                    continue
                if ref.startswith(("$", "~", "/", "http", "<", "*")):
                    continue
                if "*" in ref or "<" in ref or ">" in ref or "://" in ref:
                    continue
                base = (root / path).parent
                candidates = [root / ref, base / ref, root / ".claude" / "skills" / ref]
                if not any(c.exists() for c in candidates):
                    out.append({"location": f"{path}:{no}", "ref": ref, "savings": 0})
    grouped = {}
    for item in out:
        grouped.setdefault(item["ref"], []).append(item["location"])
    return [{"ref": ref, "locations": locs, "count": len(locs)}
            for ref, locs in sorted(grouped.items(), key=lambda kv: -len(kv[1]))]


def find_absolute_paths(docs):
    out = []
    for path, text, _tool in docs:
        for no, line in enumerate(text.splitlines(), 1):
            for m in ABS_PATH_RE.finditer(line):
                value = m.group(2)
                if value.startswith(("/usr/", "/bin/", "/etc/", "/tmp/", "/dev/")):
                    continue
                out.append({"location": f"{path}:{no}", "path": value})
    return out


def audit(root, max_tokens, stale_days):
    found = discover(root)
    docs = []
    for path, tool, always in found:
        text = read(path)
        rel = path.relative_to(root).as_posix()
        state = rel in STATE_FILES
        docs.append({
            "path": rel, "tool": tool, "always_loaded": always and not state,
            "state": state, "lines": text.count("\n") + 1,
            "tokens": tokens(text), "text": text,
        })

    triples = [(d["path"], d["text"], d["tool"]) for d in docs]
    always = [d for d in docs if d["always_loaded"]]
    on_demand = [d for d in docs if not d["always_loaded"]]

    duplicates = find_duplicates(triples)
    contradictions = find_contradictions(triples)
    stale = find_stale(triples, stale_days)
    broken = find_broken_refs(triples, Path(root))
    absolute = find_absolute_paths(triples)

    cuts = []
    for d in always:
        if d["lines"] > 500:
            cuts.append({
                "savings": int(d["tokens"] * 0.6), "action": "Split into on-demand skills",
                "location": d["path"], "why": f"{d['lines']} lines always loaded",
            })
        elif d["tokens"] > 1200:
            cuts.append({
                "savings": int(d["tokens"] * 0.5), "action": "Move procedures out to skills",
                "location": d["path"], "why": f"~{d['tokens']} tokens on every turn",
            })
    for dup in duplicates[:10]:
        cuts.append({
            "savings": dup["savings"], "action": "Delete duplicate rule",
            "location": ", ".join(f"{p}:{n}" for p, n, _ in dup["locations"]),
            "why": dup["line"][:70],
        })
    for item in stale[:10]:
        cuts.append({"savings": 0, "action": "Re-verify or delete stale fact",
                     "location": item["location"], "why": f"dated {item['date']} ({item['age_days']}d ago)"})
    for item in broken[:10]:
        cuts.append({"savings": 0, "action": f"Fix broken reference ({item['count']}x)",
                     "location": ", ".join(item["locations"][:3]), "why": item["ref"]})
    for item in absolute[:10]:
        cuts.append({"savings": 0, "action": "Replace absolute path with repo-relative",
                     "location": item["location"], "why": item["path"]})
    for c in contradictions[:5]:
        cuts.append({"savings": 0, "action": "Resolve contradiction",
                     "location": f"{c['a']} vs {c['b']}", "why": "opposite prescriptions"})

    cuts.sort(key=lambda c: -c["savings"])

    return {
        "root": str(root),
        "date": date.today().isoformat(),
        "always_loaded_tokens": sum(d["tokens"] for d in always),
        "max_tokens": max_tokens,
        "over_budget": sum(d["tokens"] for d in always) > max_tokens,
        "files": docs,
        "on_demand_count": len(on_demand),
        "on_demand_tokens": sum(d["tokens"] for d in on_demand),
        "duplicates": [{"line": d["line"], "locations": [f"{p}:{n}" for p, n, _ in d["locations"]]}
                       for d in duplicates],
        "contradictions": contradictions,
        "stale": stale,
        "broken_refs": broken,
        "absolute_paths": absolute,
        "cuts": cuts,
    }


def render(report):
    out = []
    out.append(f"AGENT CONTEXT AUDIT — {report['root']}")
    out.append(f"{report['date']}")
    out.append("")
    status = "OVER BUDGET" if report["over_budget"] else "within budget"
    out.append(f"Always-loaded: {report['always_loaded_tokens']:,} tokens "
               f"(budget {report['max_tokens']:,}) [{status}]")
    out.append(f"On-demand:     {report['on_demand_count']} files, "
               f"{report['on_demand_tokens']:,} tokens total, not loaded until triggered")
    out.append("")

    out.append("FILES")
    out.append(f"  {'tokens':>7}  {'lines':>6}  {'load':<8} path")
    for d in sorted(report["files"], key=lambda x: -x["tokens"]):
        load = "state" if d["state"] else ("always" if d["always_loaded"] else "on-demand")
        out.append(f"  {d['tokens']:>7,}  {d['lines']:>6}  {load:<8} {d['path']}")
    out.append("")

    total_savings = sum(c["savings"] for c in report["cuts"])
    out.append(f"RANKED CUTS — {len(report['cuts'])} findings, ~{total_savings:,} tokens recoverable")
    if not report["cuts"]:
        out.append("  Nothing flagged. Your instruction set is lean.")
    for i, c in enumerate(report["cuts"], 1):
        saving = f"~{c['savings']} tk" if c["savings"] else "   —"
        out.append(f"  {i:>2}. {saving:>9}  {c['action']}")
        out.append(f"      {c['location']}")
        if c["why"]:
            out.append(f"      {c['why'][:96]}")
    out.append("")

    if report["stale"]:
        out.append(f"STALE FACTS ({len(report['stale'])})")
        for s in report["stale"][:10]:
            out.append(f"  {s['location']}  dated {s['date']} ({s['age_days']}d)")
        out.append("")
    if report["broken_refs"]:
        total = sum(b["count"] for b in report["broken_refs"])
        out.append(f"BROKEN REFERENCES ({total} across {len(report['broken_refs'])} targets)")
        for b in report["broken_refs"][:10]:
            out.append(f"  {b['ref']}  ({b['count']}x)")
            out.append(f"      {', '.join(b['locations'][:4])}")
        out.append("")
    if report["absolute_paths"]:
        out.append(f"ABSOLUTE PATHS ({len(report['absolute_paths'])})")
        for a in report["absolute_paths"][:10]:
            out.append(f"  {a['location']}  ->  {a['path']}")
        out.append("")
    if report["contradictions"]:
        out.append(f"CONTRADICTIONS ({len(report['contradictions'])}) — review manually")
        for c in report["contradictions"]:
            out.append(f"  {c['a']}: {c['a_text'][:70]}")
            out.append(f"  {c['b']}: {c['b_text'][:70]}")
            out.append(f"  similarity {c['similarity']}")
            out.append("")

    out.append("NEXT: cut the largest row first. Move procedures to skills, delete what stopped")
    out.append("being true, and re-run until always-loaded fits the budget.")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Audit the context cost of coding-agent instruction files.")
    ap.add_argument("root", nargs="?", default=".", help="repository root")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--max-tokens", type=int, default=4000, help="always-loaded token budget")
    ap.add_argument("--stale-days", type=int, default=30, help="age threshold for stale facts")
    ap.add_argument("--fail-over-budget", action="store_true", help="exit 1 when over budget")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"not a directory: {root}", file=sys.stderr)
        return 2

    report = audit(root, args.max_tokens, args.stale_days)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(render(report))
    return 1 if (args.fail_over_budget and report["over_budget"]) else 0


if __name__ == "__main__":
    sys.exit(main())

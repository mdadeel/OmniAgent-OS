#!/usr/bin/env python3
"""Validate and package the marketplace skills in skills-market/.

Checks every skill against the Agent Skills open standard, then writes a zip per skill
into skills-market/dist/ with the skill folder at the archive root (name must match the
folder name, which is only true if the folder is inside the zip).

    python scripts/build-skills.py              # validate, then build
    python scripts/build-skills.py --check      # validate only, no zips
    python scripts/build-skills.py --skill agent-memory-os

Exit code 1 on any validation error.
"""

import argparse
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "skills-market"
DIST = SRC / "dist"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REQUIRED = ("name", "description")
MAX_DESC = 1024
MAX_NAME = 64
MAX_BODY_LINES = 500
MAX_COMPAT = 500

EXCLUDE = {".DS_Store", "__pycache__", ".git"}

# Bundled into every zip so the licence travels with the artefact.
LICENCE_FILES = {
    "Proprietary": SRC / "LICENSE-COMMERCIAL.txt",
    "MIT": SRC / "LICENSE-MIT.txt",
}


def parse_frontmatter(text):
    """Minimal YAML frontmatter parser: flat keys, plus a nested metadata map."""
    if not text.startswith("---"):
        return None, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, text
    raw, body = parts[1], parts[2]
    data, key = {}, None
    for line in raw.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line.startswith("  ") and key:
            sub = line.strip()
            if ":" in sub:
                k, v = sub.split(":", 1)
                data.setdefault(key, {})
                if isinstance(data[key], dict):
                    data[key][k.strip()] = v.strip().strip("\"'")
            continue
        if ":" in line:
            k, v = line.split(":", 1)
            key = k.strip()
            value = v.strip().strip("\"'")
            data[key] = value if value else {}
    return data, body


def check_skill(path):
    errors, warnings = [], []
    name = path.name
    skill_md = path / "SKILL.md"

    if not skill_md.exists():
        return [f"{name}: missing SKILL.md"], [], ""

    text = skill_md.read_text()
    fm, body = parse_frontmatter(text)

    if fm is None:
        return [f"{name}: SKILL.md has no YAML frontmatter"], [], ""

    for field in REQUIRED:
        if not fm.get(field):
            errors.append(f"{name}: missing required frontmatter field '{field}'")

    fm_name = fm.get("name", "")
    if fm_name:
        if not NAME_RE.match(fm_name):
            errors.append(f"{name}: name must be lowercase-hyphen, got '{fm_name}'")
        if len(fm_name) > MAX_NAME:
            errors.append(f"{name}: name exceeds {MAX_NAME} chars")
        if fm_name != name:
            errors.append(f"{name}: name '{fm_name}' does not match folder name")

    desc = fm.get("description", "")
    if isinstance(desc, str) and desc:
        if len(desc) > MAX_DESC:
            errors.append(f"{name}: description is {len(desc)} chars (max {MAX_DESC})")
        if len(desc) < 80:
            warnings.append(f"{name}: description is short ({len(desc)} chars); "
                            "it drives skill selection, be specific")
        if not re.search(r"use (when|for|before|after|on|during|in)|when the user", desc.lower()):
            warnings.append(f"{name}: description does not say when to use the skill")
    else:
        errors.append(f"{name}: description must be a string")

    compat = fm.get("compatibility", "")
    if isinstance(compat, str) and len(compat) > MAX_COMPAT:
        errors.append(f"{name}: compatibility exceeds {MAX_COMPAT} chars")

    lic = fm.get("license", "")
    if not isinstance(lic, str) or not lic:
        errors.append(f"{name}: missing 'license' in frontmatter (MIT for free, Proprietary for paid)")
    elif not any(lic.startswith(prefix) for prefix in LICENCE_FILES):
        errors.append(f"{name}: license must start with one of {list(LICENCE_FILES)}; got '{lic}'")

    if not isinstance(fm.get("metadata"), dict):
        warnings.append(f"{name}: no metadata map (version/category recommended)")

    body_lines = len(body.strip().splitlines())
    if body_lines > MAX_BODY_LINES:
        warnings.append(f"{name}: body is {body_lines} lines (recommended max {MAX_BODY_LINES})")

    # every referenced file must exist
    for ref in re.findall(r"`((?:references|scripts|assets)/[^`\s]+)`", body):
        if "*" in ref:  # glob in prose, not a concrete file
            continue
        if not (path / ref).exists():
            errors.append(f"{name}: references missing file '{ref}'")

    # no local absolute paths or home directories
    for match in re.findall(r"(/home/[^`\s\"']+|/Users/[^`\s\"']+|(?<![\w.])[A-Za-z]:[\\/][^`\s\"']*)", text):
        errors.append(f"{name}: contains an absolute local path '{match}'")

    # scripts must be executable python or clearly documented
    for script in (path / "scripts").glob("*.py") if (path / "scripts").exists() else []:
        src = script.read_text()
        if "#!/usr/bin/env python" not in src.splitlines()[0:1] and not src.startswith("#!"):
            warnings.append(f"{name}: scripts/{script.name} has no shebang")

    # size sanity: a marketplace skill should stay well under a few MB
    total = sum(f.stat().st_size for f in path.rglob("*") if f.is_file())
    if total > 5_000_000:
        warnings.append(f"{name}: {total/1e6:.1f} MB total; large skills upload slowly")

    return errors, warnings, fm.get("license", "")


def build(path, out_dir, licence=""):
    """Zip the skill with the skill folder at the archive root, licence included."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{path.name}.zip"
    source = next((f for k, f in LICENCE_FILES.items() if licence.startswith(k)), None)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in sorted(path.rglob("*")):
            if not file.is_file() or any(p in EXCLUDE for p in file.parts):
                continue
            if file.name == "LICENSE.txt":
                continue  # always injected from skills-market/, never hand-maintained
            arc = Path(path.name) / file.relative_to(path)
            zf.write(file, arc.as_posix())
        if source and source.exists():
            zf.writestr(f"{path.name}/LICENSE.txt", source.read_text())
    # verify the licence actually landed in the archive
    with zipfile.ZipFile(target) as zf:
        names = zf.namelist()
    if source and f"{path.name}/LICENSE.txt" not in names:
        raise RuntimeError(f"licence missing from {target.name}")
    return target


def main():
    ap = argparse.ArgumentParser(description="Validate and package marketplace skills.")
    ap.add_argument("--check", action="store_true", help="validate only")
    ap.add_argument("--skill", help="build a single skill by folder name")
    args = ap.parse_args()

    if not SRC.is_dir():
        print(f"no skills-market/ directory at {SRC}", file=sys.stderr)
        return 2

    skills = sorted(p for p in SRC.iterdir()
                    if p.is_dir() and p.name != "dist" and (p / "SKILL.md").exists())
    if args.skill:
        skills = [p for p in skills if p.name == args.skill]
        if not skills:
            print(f"no such skill: {args.skill}", file=sys.stderr)
            return 2

    all_errors, all_warnings, built = [], [], []
    for path in skills:
        errors, warnings, licence = check_skill(path)
        all_errors += errors
        all_warnings += warnings
        status = "FAIL" if errors else "ok  "
        print(f"[{status}] {path.name}  [{licence or 'no license'}]")
        for err in errors:
            print(f"         error: {err}")
        for warn in warnings:
            print(f"         warn:  {warn}")
        if not errors and not args.check:
            target = build(path, DIST, licence)
            built.append(target)
            print(f"         built: {target.relative_to(ROOT)} "
                  f"({target.stat().st_size/1024:.0f} KB)")

    print()
    print(f"{len(skills)} skills · {len(all_errors)} errors · {len(all_warnings)} warnings · "
          f"{len(built)} packaged")
    if built:
        print(f"output: {DIST.relative_to(ROOT)}/")
    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main())

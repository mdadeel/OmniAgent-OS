#!/usr/bin/env python3
"""Read-only local Explorer for one or more explicitly selected project folders."""

import argparse
import difflib
import json
import mimetypes
import os
import re
import subprocess
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path, PurePosixPath
from urllib.parse import parse_qs, urlsplit

HERE = Path(__file__).resolve().parent
LIMIT = 256 * 1024
MAX_NOTES = 250
PREFERRED = ["session.md", "context.md", "memory.md", "architecture.md", "decisions.md"]
ASSETS = {
    "/": HERE / "local/index.html",
    "/workspace.js": HERE / "local/workspace.js",
    "/workspace.css": HERE / "local/workspace.css",
    "/styles.css": HERE / "site/styles.css",
    "/assets/inter-latin.woff2": HERE / "site/assets/inter-latin.woff2",
    "/assets/mark.svg": HERE / "site/assets/mark.svg",
}


def git(root, *args):
    try:
        return subprocess.run(["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-C", str(root), *args],
                              env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
                              capture_output=True, timeout=4, check=False)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return subprocess.CompletedProcess(args, 1, b"", b"")


def text(data):
    return data.decode("utf-8", errors="replace")


def note_name(name):
    path = PurePosixPath(name)
    return (bool(path.parts) and path.suffix.lower() == ".md" and not path.is_absolute()
            and "\\" not in name and all(not part.startswith(".") for part in path.parts)
            and str(path) == name)


def note_files(root):
    folder = root / ".ai"
    if not folder.is_dir() or folder.is_symlink():
        return {}
    notes = {}
    for base, dirs, files in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and not (Path(base) / d).is_symlink())
        for name in sorted(files):
            path = Path(base) / name
            relative = path.relative_to(folder).as_posix()
            if not note_name(relative) or path.is_symlink() or not path.is_file():
                continue
            if len(notes) == MAX_NOTES:
                return notes
            notes[relative] = path
    return notes


def excerpt(path):
    with path.open("rb") as source:
        content = source.read(LIMIT + 1)
    return text(content[:LIMIT]), len(content) > LIMIT


def git_details(root):
    prefix = git(root, "rev-parse", "--show-prefix")
    if prefix.returncode:
        return None, {}, set(), []
    scope = text(prefix.stdout).rstrip("\n") + ".ai/"
    branch = text(git(root, "symbolic-ref", "--quiet", "--short", "HEAD").stdout).strip()
    revision = text(git(root, "rev-parse", "--short", "HEAD").stdout).strip()
    tracked = set()
    changes = {}
    for path in text(git(root, "ls-files", "-z", "--full-name", "--", ".ai/").stdout).split("\0"):
        if path.startswith(scope) and note_name(path[len(scope):]):
            tracked.add(path[len(scope):])
    status = git(root, "status", "--porcelain=v1", "-z", "--no-renames", "--untracked-files=all", "--", ".ai/")
    for item in text(status.stdout).split("\0"):
        state, path = item[:2], item[3:]
        if path.startswith(scope) and note_name(path[len(scope):]):
            changes[path[len(scope):]] = state
    log = git(root, "log", "-12", "--format=%h%x00%cI%x00%an%x00%s%x00", "--", ".ai/")
    fields = text(log.stdout).strip("\n").removesuffix("\0").split("\0")
    history = [{"sha": sha.strip(), "date": day, "author": author, "subject": subject}
               for sha, day, author, subject in zip(fields[::4], fields[1::4], fields[2::4], fields[3::4])]
    return {"branch": branch or "Detached HEAD", "revision": revision, "scope": scope}, changes, tracked, history


def project_snapshot(root, requested):
    files = note_files(root)
    repo, changes, tracked, history = git_details(root)
    metadata = []
    for name in sorted(set(files) | set(changes),
                       key=lambda n: (PREFERRED.index(n) if n in PREFERRED else len(PREFERRED), n))[:MAX_NOTES]:
        modified = None
        if name in files:
            try:
                # Milliseconds only: the page parses this with new Date().
                modified = datetime.fromtimestamp(files[name].stat().st_mtime, timezone.utc).isoformat(timespec="milliseconds")
            except OSError:
                pass
        metadata.append({"path": name, "status": changes.get(name, ""), "tracked": name in tracked,
                         "available": name in files, "modified": modified})
    available = {item["path"] for item in metadata}
    name = requested if requested in available else (metadata[0]["path"] if metadata else None)
    title = root.name
    context = files.get("context.md")
    if context:
        try:
            content, _ = excerpt(context)
            match = re.search(r"^\*\*(?:Project|Repository):\*\*\s*([^\n]+)", content, re.M)
            if match:
                title = re.split(r"\s[—–]\s", match[1], maxsplit=1)[0].strip(" *`\r")[:100] or title
        except OSError:
            pass
    note = None
    summary = None
    session = files.get("session.md")
    if session:
        try:
            content, _ = excerpt(session)
            # Read the Current task section only, so an example bullet elsewhere cannot win.
            section = re.search(r"^## Current task[ \t]*\r?$(.*?)(?=^## |\Z)", content, re.M | re.S)
            fields = {}
            for key in ("Goal", "Checkpoint", "Next step", "Blocker"):
                # Stay on the bullet's own line: a blank label must not pick up the next bullet.
                match = re.search(r"^[ \t]*-[ \t]*\*\*" + re.escape(key) + r":\*\*[ \t]*(\S.*)$",
                                  section.group(1) if section else content, re.M)
                if match:
                    fields[key.lower().replace(" ", "_")] = match.group(1).strip()
            if fields:
                summary = fields
        except OSError:
            pass
    if name:
        current, truncated, modified, error = "", False, None, None
        if name in files:
            try:
                current, truncated = excerpt(files[name])
                modified = datetime.fromtimestamp(files[name].stat().st_mtime, timezone.utc).isoformat(timespec="milliseconds")
            except OSError:
                error = "This note could not be read. Refresh to try again."
        baseline = None
        if repo and (name in tracked or name in changes and changes[name] != "??"):
            ref = f"HEAD:{repo['scope']}{name}"
            size = git(root, "cat-file", "-s", ref)
            if size.returncode == 0 and size.stdout.strip().isdigit():
                if int(size.stdout) <= LIMIT:
                    previous = git(root, "show", ref)
                    if previous.returncode == 0:
                        baseline = text(previous.stdout)
                else:
                    truncated = True
        if baseline is None and name in changes and (changes[name] == "??" or changes[name].startswith("A")):
            baseline = ""
        patch = []
        if baseline is not None and not truncated and not error and baseline != current:
            for line in difflib.unified_diff(baseline.splitlines(keepends=True), current.splitlines(keepends=True),
                                             fromfile="HEAD", tofile="Working copy", lineterm=""):
                patch.append(line.rstrip("\r\n"))
                if len(patch) == 500:
                    break
        note = {"path": name, "content": current, "modified": modified, "truncated": truncated,
                "available": name in files, "error": error, "diff": patch,
                "diffTruncated": len(patch) == 500}
    return {"title": title, "git": repo, "notes": metadata, "note": note,
            "history": history, "limited": len(metadata) == MAX_NOTES, "summary": summary}


class ExplorerServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address, projects):
        self.projects = projects
        self.local = address[0] in ("127.0.0.1", "localhost")
        super().__init__(address, ExplorerHandler)


class ExplorerHandler(BaseHTTPRequestHandler):
    def send_content(self, status, content, mime):
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; object-src 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(content)

    def send_json(self, status, body):
        self.send_content(status, json.dumps(body).encode(), "application/json; charset=utf-8")

    def do_GET(self):
        if self.server.local and self.headers.get("Host", "").split(":")[0].lower() not in ("127.0.0.1", "localhost"):
            self.send_json(403, {"error": "Use the local Explorer URL printed in the terminal."})
            return
        url = urlsplit(self.path)
        if url.path in ASSETS:
            asset = ASSETS[url.path]
            mime = mimetypes.guess_type(asset.name)[0] or "application/octet-stream"
            self.send_content(200, asset.read_bytes(), mime)
        elif url.path == "/api/projects":
            self.send_json(200, [{"id": i, "label": f"{path.name} — {path.parent.name}"}
                                 for i, path in enumerate(self.server.projects)])
        elif url.path == "/api/workspace":
            query = parse_qs(url.query)
            project = query.get("project", ["0"])[0]
            if not re.fullmatch(r"[0-9]{1,5}", project) or int(project) >= len(self.server.projects):
                self.send_json(404, {"error": "Unknown project."})
                return
            selected = query.get("note", ["session.md"])[0]
            if not note_name(selected):
                self.send_json(400, {"error": "Invalid note path."})
                return
            self.send_json(200, project_snapshot(self.server.projects[int(project)], selected))
        else:
            self.send_json(404, {"error": "Not found."})

    def log_message(self, _format, *_args):
        pass  # Do not log note names from browser requests.


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", action="append", type=Path, metavar="PATH",
                        help="Project folder; repeat to add several (default: current folder)")
    parser.add_argument("--port", type=int, default=4173)
    parser.add_argument("--host", choices=("127.0.0.1", "0.0.0.0"), default="127.0.0.1",
                        help="Keep the loopback default for private projects")
    parser.add_argument("--insecure", action="store_true",
                        help="Required with --host 0.0.0.0: any host on your network can then read the notes")
    args = parser.parse_args()
    if args.host == "0.0.0.0" and not args.insecure:
        parser.error("--host 0.0.0.0 exposes the selected project notes to your network; "
                     "pass --insecure to acknowledge this")
    projects = list(dict.fromkeys(path.expanduser().resolve() for path in args.project or [Path.cwd()]))
    for path in projects:
        if not path.is_dir():
            parser.error(f"Not a directory: {path}")
    try:
        with ExplorerServer((args.host, args.port), projects) as server:
            if not server.local:
                print("Warning: anyone who can reach this server can read the selected project notes.", flush=True)
            print(f"OmniAgent Explorer: http://127.0.0.1:{server.server_port} ({len(projects)} projects)", flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
    except OSError as error:
        parser.exit(1, f"Could not start Explorer: {error}\n")


if __name__ == "__main__":
    main()

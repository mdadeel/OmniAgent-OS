<div align="center">
  <h1>🧠 OmniAgent OS</h1>
  <p><strong>Shared project memory for coding agents.</strong></p>

  [![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
  [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
  [![AI Compatible](https://img.shields.io/badge/AI-Cursor%20%7C%20Claude%20%7C%20Gemini%20%7C%20Codex-success.svg)](#)

  <p>
    Switch between Claude Code, Antigravity, and OpenCode with a shared <code>.ai/session.md</code> handoff. No hosted memory service or extra model subscription required.
  </p>
</div>

---

## Why OmniAgent OS?

Switching tools starts a new conversation. OmniAgent keeps the important project
state in files the next agent can read: what's in progress, what changed, which
checks ran, and what to do next. It does not transfer chat history or extend tool
usage limits.

- **Current work:** `.ai/session.md` holds one active task and the next action.
- **Long-term knowledge:** Read context, architecture, decisions, and memory only
  when the task needs them.
- **Freshness checks:** Optional CI and Git hooks flag aging notes. A recent date
  does not prove a note is accurate.

## Quick start

From a clone of OmniAgent OS, scaffold your project (existing files are kept):

```bash
python3 scripts/bootstrap-project.py --target ~/projects/my-awesome-app --non-interactive
```

Open the same project folder in each tool. Claude Code can use `CLAUDE.md`;
Antigravity and OpenCode can use `AGENTS.md`. Both point to `.ai/session.md`.

**Before switching**, tell the current agent:

> Checkpoint the current task in `.ai/session.md`: goal, branch, checkpoint, files changed, checks actually run, blocker, and exact next step.

**In the next tool**, start with:

> Resume from `.ai/session.md`. Check the branch and relevant Git changes, then tell me the next step before editing. Flag any mismatch or unverified test result.

Saved files work immediately in the same checkout. On another machine, sync the
relevant code and the handoff on the same branch. If a limit hits before a
checkpoint, the next agent can inspect saved changes but cannot recover decisions
that lived only in the chat. See [setup, migration, and relay testing](CLAUDE-PROJECT-TEMPLATE.md).

## OmniAgent Explorer: view your own project

From the OmniAgent OS checkout (Python 3.9+), point Explorer at a project where
OmniAgent is set up:

```bash
python3 explorer/serve.py --project ~/projects/my-awesome-app
```

Open [http://127.0.0.1:4173](http://127.0.0.1:4173). The UI shows the selected
project's current handoff, Markdown memory, local note changes, and Git history
for `.ai/`. It refreshes saved changes automatically. Repeat `--project` to
switch between several local projects in the same browser tab:

```bash
python3 explorer/serve.py --project ~/projects/my-awesome-app --project ~/projects/my-other-app
```

You only need one OmniAgent OS checkout to serve all your projects. The
[Explorer guide](explorer/README.md) also describes the separate, pinned
Memory Freshness walkthrough.

## How a handoff works

```mermaid
flowchart LR
    A[Outgoing agent] -->|Writes a checkpoint| B[.ai/session.md]
    C[Incoming agent] -->|Reads current task| B
    C -->|Verifies against| D[Git and saved files]
    C -->|Loads only as needed| E[Project memory and decisions]
```

## 🛒 Packaged Skills

The framework is also packaged as standalone, installable skills in [`skills-market/`](skills-market/) —
one skill folder per product, validated against the [Agent Skills](https://agentskills.io) open standard
and zipped for distribution:

```bash
python scripts/build-skills.py          # validate + package
python scripts/build-skills.py --check  # validate only
```

| Skill | What it does |
|---|---|
| `agent-memory-os` | Installs the `.ai/` memory layer and the handoff protocol into any repo |
| `production-readiness-audit` | One ranked pre-launch audit across 14 engineering domains |
| `agent-context-audit` | Measures the context cost of your rules files and ranks what to cut |

Only original content is packaged — the vendored third-party skills under `.claude/skills/`
(`ponytail`, `anti-slop`, `ui-ux-pro-max`) stay under their own licences (see `LICENSE`).
Packaging strategy, listing copy and licensing notes: [`docs/marketplace/`](docs/marketplace/).

---

## 🔒 Built for Production

### Memory Freshness Checker
Use the Git hook to check memory freshness when `.ai/memory.md` has staged changes:

```bash
# Installs a pre-commit hook that aborts if .ai/memory.md is stale
bash scripts/install-hooks.sh
```

### Continuous Integration
Integrate `python scripts/check-memory-freshness.py --ci` directly into your GitHub Actions workflow (example provided in `.github/workflows`).

---

<div align="center">
  <p>Built with ❤️ for the future of AI-assisted Engineering.</p>
</div>

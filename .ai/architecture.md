# Workspace Architecture

## System Overview

This workspace root contains the **Layer 1** tool entry points and behavior rules (`CLAUDE.md`, `AGENTS.md`) and **Layer 2** shared knowledge (`.ai/`) for a multi-tool AI development environment. Individual projects live as siblings under `projects/` and each may have its own `.ai/` directory for project-specific knowledge.

## Key Boundaries

| Layer | Location | Purpose | Mutability |
|-------|----------|---------|------------|
| Layer 1 (Behavior) | `CLAUDE.md`, `AGENTS.md` | How to load context and follow repo rules | Rarely — only when workflow changes |
| Layer 2 (Knowledge) | `.ai/*.md` | What is true about this workspace/projects | Per-file triggers (see CLAUDE.md) |
| Project Layer | `projects/<name>/.ai/` | Project-specific architecture/decisions | Same triggers, scoped to project |

## Data Flow

```
User request → Tool entry point → .ai/session.md Current task
    → Verify against Git and load relevant files → Work and validate
    → Refresh the checkpoint after meaningful progress or before switching
```

## Explorer modes

- Local workspace: `explorer/serve.py` serves the project folders explicitly selected at startup. File reads are limited to their `.ai/` Markdown; Git status and history are scoped to `.ai/`.
- Static walkthrough: `explorer/build.py` uses the pinned OmniAgent OS revision and stays independent of the local workspace view.

## What NOT to Touch Without Asking

- `CLAUDE.md` — Changing behavior rules affects all tools/projects. Requires explicit approval.
- `.ai/decisions.md` — Append-only. Never delete or rewrite entries.
- Other projects' `.ai/` directories — Each project owns its knowledge.

## Per-Project Architecture

When a project is created under `projects/<name>/`, it should have:
- `projects/<name>/.ai/architecture.md` — System overview, boundaries, data flow
- `projects/<name>/.ai/decisions.md` — Project-specific ADR log
- `projects/<name>/.ai/session.md` — Current session state
- `projects/<name>/.ai/tasks.md` — Cross-session task tracking
- `projects/<name>/.ai/context.md` — Project index (optional, for complex projects)

---

*Updated when agent's own changes invalidate what's written here. Hard requirement of finishing the task.*


# Workspace Architecture

## System Overview

This workspace root contains the **Layer 1** behavior rules (`CLAUDE.md`) and **Layer 2** shared knowledge (`.ai/`) for a multi-tool AI development environment. Individual projects live as siblings under `projects/` and each may have its own `.ai/` directory for project-specific knowledge.

## Key Boundaries

| Layer | Location | Purpose | Mutability |
|-------|----------|---------|------------|
| Layer 1 (Behavior) | `CLAUDE.md` | How any agent behaves on any task | Rarely — only when workflow changes |
| Layer 2 (Knowledge) | `.ai/*.md` | What is true about this workspace/projects | Per-file triggers (see CLAUDE.md) |
| Project Layer | `projects/<name>/.ai/` | Project-specific architecture/decisions | Same triggers, scoped to project |

## Data Flow

```
User request → Agent reads CLAUDE.md → Loads required .ai/ files per triggers
    → Understands context → Plans in .ai/session.md → Implements
    → Validates → Self-critiques → Updates .ai/ files per ownership rules
```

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


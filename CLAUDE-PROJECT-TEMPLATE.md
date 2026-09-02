# Bootstrap a New Project with AI Workspace OS

This guide explains how to create a new project so that every AI agent follows the same lifecycle. The authoritative behavior rules live in [`CLAUDE.md`](./CLAUDE.md) — copy it, do **not** duplicate its rules here.

## 1. Copy the Operating System

Copy `CLAUDE.md` into the new project's root:

```
<your-project>/CLAUDE.md
```

This single file defines the agent's identity, priorities, startup sequence, memory hierarchy, task tracking, agent routing, and continuity rules.

## 2. Scaffold Memory (`.ai/`)

Create the project's memory directory. Each file owns one responsibility; never duplicate information across them:

| File | Owns |
|------|------|
| `.ai/context.md` | Project purpose, core requirements, constraints, business rules |
| `.ai/architecture.md` | Frontend, backend, auth, database, external services, infrastructure |
| `.ai/decisions.md` | Architectural decisions (ADR log — append only) |
| `.ai/memory.md` | Persistent project knowledge (conventions, patterns, modules, issues) |
| `.ai/handoff.md` | Session handoff record (durable, versioned) |
| `.ai/tasks.md` | Master task list |
| `.ai/session.md` | Session history (ephemeral, gitignored) |

## 3. Scaffold Agent Routing (`.claude/skills/`) — Optional

Copy specialized guidance the project needs so the routing triggers in `CLAUDE.md` resolve:

- `.claude/skills/security.md` — Security audit and hardening
- `.claude/skills/optimization.md` — Performance optimization
- `.claude/skills/ui-design.md` — UI design audit and anti-patterns
- `.claude/skills/accessibility.md` — WCAG compliance and accessibility
- `.claude/skills/seo-metadata.md` — SEO metadata audit
- `.claude/skills/seo-crawlability.md` — SEO crawlability audit
- `.claude/skills/engineering-standards.md` — Senior engineering governance
- `.claude/skills/persistence.md` — Memory maintenance and freshness

## 4. Optionally Copy Scripts

For automation (freshness checking, git hooks):

```bash
cp -r <os-repo>/scripts/ <your-project>/scripts/
cp -r <os-repo>/.github/ <your-project>/.github/
```

## 5. Start Working

Agents read `CLAUDE.md`, then load `.ai/` per the startup sequence on every session. At the end of each task they update `.ai/session.md`, `.ai/handoff.md`, and `.ai/memory.md` so the next session (or a different AI entirely) can continue with zero context loss.


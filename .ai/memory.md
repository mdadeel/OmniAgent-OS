# Project Memory

> **Purpose:** Persistent project knowledge that accumulates across sessions and AI tools.
> **Freshness:** Each section carries verification metadata. Stale entries are flagged.
> **Confidence tags:** FACT | INFERENCE | UNKNOWN (see CLAUDE.md Confidence Labeling)

---

## Project Summary

OmniAgent-OS — a framework for coordinating behaviour rules and persistent memory across multiple AI tools (Claude Code, Cursor, Gemini CLI, Copilot, OpenCode, Codex). The bootstrap installs `CLAUDE.md` and `AGENTS.md` as entry points to one `.ai/session.md` checkpoint. Agents verify it against saved work and read longer project memory as needed. The same protocol is packaged as standalone marketplace skills under `skills-market/`.

*Last Updated:* 2026-12-08
*Confidence:* FACT
*Verified By:* bootstrap smoke tests

---

## Architecture Summary

Two tool entry points (`CLAUDE.md` and `AGENTS.md`) point to the same handoff. `.ai/` provides the memory layer (context, architecture, decisions, memory, session). `.claude/skills/` holds on-demand skills, some vendored from third parties (ponytail, anti-slop, ui-ux-pro-max) and therefore not packaged or resold. `scripts/` holds automation (bootstrap, freshness checker, hooks, skill packaging). `skills-market/` holds the three standalone skills built for the Agensi marketplace, with their own build and validation pipeline. `.github/workflows/` provides CI integration.

*Last Updated:* 2026-12-08
*Confidence:* FACT
*Verified By:* bootstrap smoke tests

---

## Business Domains

| Domain | Description | Key Module(s) |
|--------|-------------|---------------|
| Agent Behavior | How AI tools behave on projects | `CLAUDE.md` |
| Project Memory | Persistent knowledge across sessions | `.ai/memory.md` |
| Agent Routing | Load skills only when triggered | `.claude/skills/` |
| Automation | Bootstrap, freshness, hooks | `scripts/` |
| CI/CD | GitHub Actions freshness check | `.github/workflows/` |

*Last Updated:* 2026-09-02
*Confidence:* FACT

---

## Coding Conventions

- Markdown-only for all `.ai/` and skill files (no YAML/JSON for content)
- Skills use YAML frontmatter (`---` delimited) with `name` and `description`
- ADR format: `## YYYY-MM-DD: Title` with Decision/Why/Alternatives/Status/Consequences
- Task format: tracked in `.ai/session.md` (Status/Goal/Plan/Risks + handoff record)
- Bootstrap script: Python 3.8+, stdlib only, no external dependencies
- Freshness checker: Python 3.8+, stdlib only, supports both `*italic*` and `**bold**` metadata

*Last Updated:* 2026-09-02
*Confidence:* FACT

### Naming Conventions

- Files: kebab-case for scripts and skills, PascalCase for markdown templates
- Functions: snake_case (Python)
- Constants: UPPER_SNAKE_CASE (Python)

### File Organization

```
OmniAgent-OS/
├── CLAUDE.md                    ← Behaviour spec (portable)
├── AGENTS.md                    ← Same rules for non-Claude tools
├── LICENSE                      ← MIT, with a carve-out for vendored skills
├── .ai/                         ← Memory layer (commit it, including session.md)
├── .claude/skills/              ← On-demand skills; three are vendored, do not resell
├── skills-market/               ← Packaged products (own licences, own build)
│   ├── agent-memory-os/         ← paid
│   ├── production-readiness-audit/  ← paid
│   ├── agent-context-audit/     ← free, MIT
│   ├── LICENSE-COMMERCIAL.txt   ← injected into every paid zip
│   └── dist/                    ← build output, git-ignored
├── scripts/                     ← Automation + build-skills.py
├── docs/marketplace/            ← Strategy, listing copy, submission fields
└── .github/workflows/           ← CI
```

---

## Discovered Patterns

*Last Updated:* 2026-12-08
*Confidence:* FACT

| Pattern | Purpose | First Used | File Reference |
|---------|---------|------------|----------------|
| Agent Routing | Load skills only on trigger keywords | 2026-09-01 | slim `CLAUDE.md` (ROUTING) + targeted skill |
| Session-first context | Confirm the current checkpoint and load only relevant project notes | 2026-12-08 | `.ai/session.md` (Resume and checkpoint) |
| Confidence Labeling | FACT/INFERENCE/UNKNOWN tagging | 2026-07-15 | slim `CLAUDE.md` (WORKFLOW claims line) |
| Freshness Metadata | Last Updated + Verified Commit + Confidence | 2026-07-15 | `.claude/skills/persistence.md` |
| Append-Only ADRs | Never delete, mark superseded | 2026-07-10 | `.ai/decisions.md` |

---

## Authentication Flow

*Last Updated:* 2026-09-02
*Confidence:* UNKNOWN — no auth in this project (template repo, not an app)

N/A — this is a template/tooling repository, not a user-facing application. No authentication system exists.

---

## API Conventions

*Last Updated:* 2026-09-02
*Confidence:* UNKNOWN — no API in this project

N/A — this is a template/tooling repository. No API endpoints exist.

---

## UI Conventions

*Last Updated:* 2026-12-12
*Confidence:* FACT

OmniAgent Explorer has a local read-only workspace viewer (`explorer/serve.py`) for each explicitly selected project and a separate static Memory Freshness walkthrough (`explorer/build.py`). The live viewer rereads Markdown notes under each project’s `.ai/` and displays Git status, per-note diffs, and `.ai/` commit history, plus a badge for uncommitted and conflicted notes, a parsed handoff summary, and a list of notes that need attention. The static build stays pinned and does not include a live workspace.

The live viewer uses a compact tool layout rather than a landing page: no hero, kicker, or introductory copy above the notes, and the open note starts on the first screen at laptop sizes. The owner rejected an earlier hero layout as not production grade (2026-12-12). There is no JavaScript test harness; check layout changes in a browser from 320 to 1920 px wide, and syntax-check `explorer/local/workspace.js` by copying it to a `.mjs` file and running `node --check` on the copy.

---

## Backend Conventions

*Last Updated:* 2026-09-02
*Confidence:* FACT

- Python scripts use stdlib only (no pip dependencies)
- Scripts use `argparse` for CLI, `pathlib` for file operations
- Scripts use color output with tty detection
- Scripts use `sys.exit()` for exit codes

---

## Important Modules

| Module | Purpose | Entry Points | Dependencies | Key Files |
|--------|---------|--------------|--------------|-----------|
| CLAUDE.md | Behavior spec (portable, copied per project) | Read at session start | None | `CLAUDE.md` |
| Skills | Agent routing guidance (15 skills, loaded on trigger) | Loaded by routing table | CLAUDE.md | `.claude/skills/*.md` |
| Scripts | Automation (bootstrap, freshness, hooks) | CLI invocation | Python 3.8+ | `scripts/*` |
| Memory | Project knowledge persistence | Read at session start | None | `.ai/memory.md` |
| CI | GitHub Actions freshness check | Push/PR/schedule | Python 3.8+ | `.github/workflows/memory-freshness.yml` |

*Last Updated:* 2026-09-02
*Confidence:* FACT

### Module: Skills (15 files)

**Purpose:** Focused guidance loaded only when task triggers match, saving tokens per session.

**Entry Points:** CLAUDE.md routing table triggers

**Dependencies:** None (standalone markdown files)

**Public APIs:** Each skill has YAML frontmatter with `name` and `description`

**Key Files:**
- `security.md` — Secrets, auth, injection, uploads, API, headers
- `optimization.md` — Profiling, bundles, caching, N+1, deletion-first, backlog
- `ui-design.md` — Anti-patterns, visual hierarchy, enterprise design, responsive
- `accessibility.md` — WCAG 2.1 AA, keyboard, screen reader, ARIA
- `seo-metadata.md` — Titles, OG, structured data, canonical URLs
- `seo-crawlability.md` — Sitemap, robots.txt, llms.txt, crawl budget
- `engineering-standards.md` — Discovery, consistency, ADRs, blast radius, review
- `persistence.md` — Freshness checking, pattern library, module knowledge
- `bug-hunting.md` — Race conditions, async bugs, null refs, edge cases
- `state-management.md` — Duplicate state, prop drilling, stale cache, sync
- `error-recovery.md` — API failures, retry, rollback, stuck scenarios
- `observability.md` — Logging, monitoring, tracing, metrics, audit logs
- `testing.md` — Coverage, unit/integration/E2E, mocking, high-risk areas
- `saas-logic.md` — Payments, subscriptions, billing, trial, onboarding
- `scalability.md` — Bottlenecks, horizontal scaling, caching, capacity

**Known Limitations:** Skills are markdown-only, no executable validation

**Implementation Patterns Used:** YAML frontmatter for metadata, trigger-based routing

---

## Reusable Implementation Patterns

*Last Updated:* 2026-09-02
*Confidence:* FACT

### Pattern: Agent Routing

**Purpose:** Load specialized guidance only when task triggers match, saving tokens per session.

**When to use:** When the project has multiple specialized knowledge domains that shouldn't all be loaded for every task.

**Implementation sketch:**
```markdown
## AGENT ROUTING SYSTEM
### Security Tasks
Load: `.claude/skills/security.md`
Triggers: auth, api, secret, token, payment
```

**File references:** slim `CLAUDE.md` (ROUTING)

**Confidence:** FACT

### Pattern: Freshness Metadata

**Purpose:** Track when knowledge was last verified and prevent stale information from being trusted.

**When to use:** On every entry in `.ai/memory.md` that records project knowledge.

**Implementation sketch:**
```markdown
*Last Updated:* YYYY-MM-DD
*Confidence:* FACT | INFERENCE | UNKNOWN
*Verified By:* [Agent/Tool Name]
```

**File references:** `.claude/skills/persistence.md`, `scripts/check-memory-freshness.py`

**Confidence:** FACT

---

## Known Issues

| Issue | Area | Status | Discovered |
|-------|------|--------|------------|
| codebase-audit.md was deleted but still referenced in old decisions | Docs | CLOSED 2026-10-27 — references removed | 2026-09-02 |
| Absolute local paths in CLAUDE.md and .ai/context.md | Docs | FIXED 2026-10-27 | 2026-10-27 |
| Duplicate `.claude/skills/ui-ux-pro-max.md` (104 duplicated lines) | Docs | FIXED 2026-10-27 | 2026-10-27 |
| CLAUDE.md size | Slimmed 2026-09-04 (907→63 lines), details in skills | DONE | 2026-09-04 |

*Last Updated:* 2026-10-27
*Confidence:* FACT

---

## Technical Debt

| Area | Description | Priority |
|------|-------------|----------|
| Deep-research-report.md was project-specific | Already deleted, no action needed | DONE |
| CLAUDE.md | Slimmed 2026-09-04, details live in skills | DONE |

*Last Updated:* 2026-09-04
*Confidence:* FACT

---

## Discovered Assumptions

| Assumption | Source | Confidence | Last Verified |
|------------|--------|------------|---------------|
| Python 3.8+ available on target systems | Scripts use f-strings, typing | FACT | 2026-09-02 |
| Markdown is human-editable without parsers | Core design decision | FACT | 2026-07-10 |
| YAML frontmatter is widely supported by tools | Skill metadata format | FACT | 2026-09-01 |

*Last Updated:* 2026-09-02

---

## Things Already Explored

| Approach | Area | Tried | Result | Why Rejected |
|----------|------|-------|--------|--------------|
| JSON for .ai/ files | Memory format | 2026-07-10 | Works but less readable | Markdown is human-editable without parsers |
| Single CLAUDE.md with everything | Architecture | 2026-07-10 | Too large, mixes concerns | Behavior and knowledge should separate |
| 16-file audit folder system | Audit docs | 2026-09-02 | Documented in codebase-audit.md | Contradicts anti-sprawl philosophy, deleted |
| Monolithic skills (500-line files) | Skill design | 2026-09-01 | Loaded unnecessary rules | Refactored into 15 focused skills |

*Last Updated:* 2026-09-02
*Confidence:* FACT

---

## Things Intentionally Not Explored

| Skip | Area | Rationale | When Reconsidered |
|------|------|-----------|-------------------|
| Executable skill validation | Testing | No testing framework for markdown skills yet | When skill count exceeds 20 |
| Multi-language support | i18n | English-only is sufficient for now | When non-English users need support |
| Skill versioning | Versioning | Skills evolve with the project | When breaking changes are needed |

*Last Updated:* 2026-09-02
*Confidence:* FACT

---

## Tool Compatibility Notes

*Last Updated:* 2026-09-02
*Confidence:* FACT

- **Claude Code:** Full support (CLAUDE.md native)
- **Cursor:** Supports via .cursorrules or CLAUDE.md
- **Windsurf:** Supports CLAUDE.md
- **Gemini CLI:** Supports AGENTS.md convention
- **Codex:** Supports CLAUDE.md
- **Copilot:** Limited — reads CLAUDE.md but doesn't enforce routing

---

<!--
Maintenance Rules:
1. Update metadata (Last Updated, Confidence) on every change.
2. Code wins over memory — if code contradicts memory, update memory.
3. Append new entries, do not delete old ones unless they are confirmed wrong.
4. Tag stale entries (>30 days without verification) as UNKNOWN.
5. Cross-reference with .ai/decisions.md for architectural decisions.
-->

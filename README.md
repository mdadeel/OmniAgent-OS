# AI Workspace OS

A framework for coordinating behavior rules and persistent memory across multiple AI tools (Claude Code, ChatGPT, Gemini, Codex, Cursor, Qwen, Copilot, etc.) in any project.

Drop `CLAUDE.md` + `.ai/` into any repository and every AI tool follows the same rules, shares the same memory, and never re-discovers what's already known.

---

## Quick Start

### Option A: Bootstrap script (recommended)

```bash
# Clone this repo, then run the bootstrap on any target project:
python scripts/bootstrap-project.py --target ~/projects/my-app

# Or run interactively (prompts for project name, stack, description):
python scripts/bootstrap-project.py
```

This generates:

```
my-app/
├── CLAUDE.md                   ← Behavior rules for AI tools
├── .ai/
│   ├── context.md              ← Project overview (name, stack, priorities filled in)
│   ├── architecture.md         ← Architecture overview (tech stack table filled in)
│   ├── memory.md               ← Persistent knowledge template (16 sections, ready to populate)
│   ├── decisions.md            ← ADR log (append-only, ready to go)
│   ├── session.md              ← (gitignored) Active session state
│   └── tasks.md                ← (gitignored) Cross-session task tracking
├── docs/                       ← Active task documentation
└── .gitignore                  ← Updated with .ai/ session entries
```

> **Prerequisite:** Python 3.8+ is required for all scripts in this repository.

### Option B: Manual copy

Copy these **3 files** from this repository into your target project root:

| File | What it does |
|------|-------------|
| `CLAUDE.md` | Behavior rules — how AI agents work on this project |
| `.ai/memory.md` | Knowledge template — what agents know about the project |
| `.ai/decisions.md` | ADR log — architectural decisions (append-only) |

Then create `.ai/context.md` and `.ai/architecture.md` manually (2 lines each).

---

## System Architecture

The system uses a **deterministic memory hierarchy** to resolve context in order, preventing wasteful repository-wide scans:

```
User Request
    │
    ▼
1. .ai/session.md          ← Most recent session activity, handoff notes
    │
    ▼
2. .ai/memory.md           ← Persistent project knowledge (conventions, patterns, modules, issues)
    │
    ▼
3. .ai/context.md           ← Project overview, scope, current priorities
    │
    ▼
4. .ai/architecture.md      ← System architecture, layer boundaries, data flow
    │
    ▼
5. .ai/decisions.md         ← Architectural Decision Record (append-only log)
    │
    ▼
6. Relevant module files    ← Targeted reading (guided by .ai/memory.md module entries)
    │
    ▼
7. Related implementation   ← Adjacent source files for implementation context
    │
    ▼
8. Repository-wide scan     ← Last resort (explicitly discouraged)
```

```mermaid
graph TD
    Request[User Request] --> Rules[CLAUDE.md Behavior Rules]
    Rules --> Hierarchy[Memory Hierarchy<br/>session.md → memory.md<br/>→ context.md → architecture.md<br/>→ decisions.md → modules]
    Hierarchy --> Memory[.ai/ Shared Memory]
    Memory --> Action[Agent Execution]
    Action --> Review[Engineering Review<br/>Architecture • Consistency<br/>Security • Performance<br/>Documentation]
    Review --> Handoff[AI Handoff Record]
    Handoff --> MemoryUpdate[.ai/memory.md Update]
    MemoryUpdate --> SessionUpdate[.ai/session.md Update]
```

---

## Scripts

| Script | Purpose |
|--------|---------|
| `scripts/bootstrap-project.py` | Generate a complete CLAUDE.md + .ai/ for any project |
| `scripts/check-memory-freshness.py` | Scan `.ai/memory.md` for stale entries (>30 days) |
| `scripts/install-hooks.sh` | Install git hooks (pre-commit freshness check) |
| `scripts/pre-commit` | Git pre-commit hook — runs freshness check on staged changes |

### `bootstrap-project.py` — Project Scaffold Generator

```bash
python scripts/bootstrap-project.py                           # Interactive (prompts you)
python scripts/bootstrap-project.py --target ~/projects/my-app  
python scripts/bootstrap-project.py --name MyApp --desc "..." --non-interactive
python scripts/bootstrap-project.py --dry-run --name Test --non-interactive
```

**Flags:**

| Flag | Default | Description |
|------|---------|-------------|
| `--target DIR` | `.` (current dir) | Where to create the project scaffold |
| `--name NAME` | (prompted) | Project name |
| `--desc DESC` | (prompted) | One-line project description |
| `--stack STACK` | (prompted) | Tech stack (e.g. "React, Node.js, PostgreSQL") |
| `--priority PRIO` | "Initial project setup" | Current development priority |
| `--non-interactive` | off | Skip prompts, use flags or defaults |
| `--dry-run` | off | Preview what would be created without writing |

### `check-memory-freshness.py` — Memory Freshness Checker

```bash
python scripts/check-memory-freshness.py                      # Basic check
python scripts/check-memory-freshness.py --ci                 # Exit 1 if stale (CI mode)
python scripts/check-memory-freshness.py --fix                # Auto-tag stale sections
python scripts/check-memory-freshness.py --dry-run            # Preview without writing
python scripts/check-memory-freshness.py --json               # Machine-readable output
python scripts/check-memory-freshness.py --days 60            # Custom staleness threshold
```

**Flags:**

| Flag | Default | Description |
|------|---------|-------------|
| `--days N` | 30 | Staleness threshold in days |
| `--path PATH` | `.ai/memory.md` | Path to memory.md file |
| `--ci` | off | Exit code 1 if stale entries found |
| `--fix` | off | Auto-tag stale sections with UNKNOWN + Stale Since |
| `--dry-run` | off | Preview --fix output without writing |
| `--verbose` | off | Show all sections including fresh ones |
| `--json` | off | Output results as JSON |
| `--ref-date DATE` | today | Reference date for testing reproducibility |

### Git Hooks

```bash
# Install the pre-commit hook (runs freshness check on staged .ai/memory.md changes):
bash scripts/install-hooks.sh

# Install for all projects/ subdirectories:
bash scripts/install-hooks.sh --all

# List available hooks:
bash scripts/install-hooks.sh --list

# Remove installed hooks (restores backups if any):
bash scripts/install-hooks.sh --uninstall
```

The pre-commit hook:
- Only fires when `.ai/memory.md` has staged changes
- Aborts the commit if stale entries are found
- Bypass with `git commit --no-verify`

---

## Key Features

- **Memory Hierarchy:** Deterministic 8-level search order prevents unnecessary repository scanning.
- **Persistent Project Memory:** `.ai/memory.md` accumulates conventions, patterns, modules, issues, and assumptions across sessions.
- **Pattern Library:** Reusable engineering patterns documented for immediate reuse.
- **Module Knowledge:** Each major module records purpose, entry points, dependencies, and limitations.
- **Agent Routing:** Load specialized skills only when task triggers match — saves tokens per session.
- **Confidence Labeling:** FACT / INFERENCE / UNKNOWN tags prevent agents from presenting guesses as facts.
- **AI Handoff Protocol:** Every completed task leaves a structured handoff record for zero-context continuation.
- **Memory Freshness:** Entries carry verification metadata; stale entries are flagged and auto-taggable.
- **Engineering Review:** 6-axis review (architecture, consistency, maintainability, security, performance, documentation) before task completion.
- **Self-Learning:** Knowledge accumulates across the project lifetime — never re-discover what's already known.
- **Bootstrap Script:** Generate a complete project scaffold in one command.
- **Pre-commit Hook:** Prevent stale memory from being committed.
- **CI Integration:** GitHub Actions workflow + CLI flags for any CI system.

---

## Agent Routing

Do not load every rule for every task. `.claude/skills/` contains focused guidance loaded only when task triggers match:

| Skill | Triggers | Purpose |
|-------|----------|---------|
| `security.md` | auth, api, secret, token, payment, admin | Security audit and hardening |
| `optimization.md` | performance, slow, bundle, caching, query | Performance profiling and optimization |
| `ui-design.md` | design, layout, component, responsive, mobile | UI design audit and anti-pattern fixes |
| `accessibility.md` | accessibility, wcag, keyboard, screen reader | WCAG compliance and accessibility remediation |
| `seo-metadata.md` | seo, metadata, og, structured-data | SEO metadata audit (titles, OG, schema) |
| `seo-crawlability.md` | sitemap, robots, crawlability | SEO crawlability audit (sitemap, robots.txt) |
| `engineering-standards.md` | architecture, refactor, standards, conventions | Senior engineering governance |
| `persistence.md` | memory, freshness, stale, pattern-library | Memory maintenance and freshness checking |
| `bug-hunting.md` | bug, crash, race-condition, null, edge-case | Systematic bug detection |
| `state-management.md` | state, context, zustand, redux, prop-drilling | State management audit |
| `error-recovery.md` | error-handling, retry, rollback, api-failure | Error recovery and resilience |
| `observability.md` | logging, monitoring, tracing, metrics | Observability and incident readiness |
| `testing.md` | test, coverage, unit, integration, e2e | Testing audit and coverage |
| `saas-logic.md` | payment, subscription, billing, trial | SaaS business logic audit |
| `scalability.md` | scale, bottleneck, horizontal, caching | Scalability and capacity planning |
| `ponytail.md` | **ALWAYS ON** (coding tasks) | Lazy senior dev — YAGNI, stdlib first, shortest path |
| `ponytail-review.md` | ponytail-review, over-engineering | Review diff for over-engineering |
| `ponytail-audit.md` | ponytail-audit, find bloat | Audit whole repo for over-engineering |
| `ponytail-debt.md` | ponytail-debt, shortcuts | Harvest deferred shortcuts into ledger |
| `ponytail-gain.md` | ponytail-gain, impact | Show measured impact scoreboard |
| `ponytail-help.md` | ponytail-help | Quick reference for all commands |
| `ux-audit.md` | ux-audit, heuristic-evaluation, nielsen | Heuristic UX audit from screenshots (16 frameworks) |
| `ui-ux-runtime-audit.md` | audit-ui-ux, lighthouse-audit, a11y-audit | Playwright + Lighthouse + axe-core runtime audit |
| `ai-code-audit.md` | ai-code-audit, dead-code, hallucinated | AI-generated code issue detection |

See the `AGENT ROUTING SYSTEM` section in `CLAUDE.md` for trigger details.

---

## Repository Structure

```
ai-workspace-os/
├── CLAUDE.md                          ← Standalone project template (copy to any repo)
├── CLAUDE-PROJECT-TEMPLATE.md         ← How to bootstrap a new project
├── AGENTS.md                          ← Cross-tool entry point for non-Claude agents
├── .ai/
│   ├── context.md                     ← Project overview (generic template)
│   ├── architecture.md                ← Architecture overview (generic template)
│   ├── memory.md                      ← Persistent project knowledge (16-section template)
│   ├── decisions.md                   ← ADR log (append-only)
│   ├── handoff.md                     ← Session handoff record
│   ├── session.md                     ← Active session state (gitignored)
│   └── tasks.md                       ← Cross-session task tracking (gitignored)
├── .claude/skills/
│   ├── security.md                    ← Security audit and hardening
│   ├── optimization.md                ← Performance optimization (incl. deletion-first, backlog)
│   ├── ui-design.md                   ← UI design audit, anti-patterns, enterprise design
│   ├── accessibility.md               ← WCAG compliance and accessibility
│   ├── seo-metadata.md                ← SEO metadata audit
│   ├── seo-crawlability.md            ← SEO crawlability audit
│   ├── engineering-standards.md       ← Senior engineering governance
│   ├── persistence.md                 ← Memory maintenance and freshness
│   ├── bug-hunting.md                 ← Systematic bug detection
│   ├── state-management.md            ← State management audit
│   ├── error-recovery.md              ← Error recovery and resilience
│   ├── observability.md               ← Observability and incident readiness
│   ├── testing.md                     ← Testing audit and coverage
│   ├── saas-logic.md                  ← SaaS business logic audit
│   ├── scalability.md                 ← Scalability and capacity planning
│   ├── ponytail.md                    ← Lazy senior dev (ALWAYS ON for coding)
│   ├── ponytail-review.md             ← Review for over-engineering
│   ├── ponytail-audit.md              ← Audit repo for over-engineering
│   ├── ponytail-debt.md               ← Harvest deferred shortcuts
│   ├── ponytail-gain.md               ← Show impact scoreboard
│   ├── ponytail-help.md               ← Quick reference
│   ├── ux-audit.md                    ← Heuristic UX audit (16 frameworks)
│   ├── ui-ux-runtime-audit.md         ← Playwright + Lighthouse runtime audit
│   └── ai-code-audit.md               ← AI-generated code issue detection
├── scripts/
│   ├── bootstrap-project.py           ← Generate scaffold for any project
│   ├── check-memory-freshness.py      ← Scan memory.md for stale entries
│   ├── install-hooks.sh               ← Install git hooks
│   └── pre-commit                     ← Pre-commit hook script
├── .github/workflows/
│   └── memory-freshness.yml           ← GitHub Actions: weekly freshness check
└── README.md
```

---

## File Quick Reference

| File | Purpose | Read On | Update Pattern |
|------|---------|---------|----------------|
| `CLAUDE.md` | Behavior rules for AI tools | Every session start | Rare — update when workflow changes |
| `.ai/session.md` | Active session state, handoff records | Every task | Overwrite per task (keep last handoff) |
| `.ai/memory.md` | Persistent project knowledge | Every task | Overwrite per section |
| `.ai/context.md` | Project overview, scope, priorities | Every task | Overwrite when changed |
| `.ai/architecture.md` | System architecture, boundaries, data flow | Before touching project files | Overwrite when invalidated |
| `.ai/decisions.md` | Architectural Decision Record | Before contradicting or making ADR | Append only |
| `.ai/tasks.md` | Cross-session task tracking | When tasks span sessions | Overwrite |

---

## .gitignore

Add these lines to any project using this system:

```gitignore
# AI Workspace OS — ephemeral session state
.ai/session.md
.ai/tasks.md
```

The bootstrap script does this automatically.

---

## CI Integration

A GitHub Actions workflow is provided at `.github/workflows/memory-freshness.yml` that:

- Runs on push/PR to `main` affecting `.ai/memory.md`
- Runs weekly on schedule (Mondays 09:00 UTC)
- Fails the pipeline if stale entries are detected
- Uploads `memory.md` as artifact on failure

```bash
# Or run manually in any CI system:
python scripts/check-memory-freshness.py --ci
```

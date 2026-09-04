# CLAUDE.md Slimdown Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Shrink `CLAUDE.md` from 907 lines / 38KB to under 150 lines / 8KB with zero behavior loss by deleting sections already covered in `.claude/skills/` and keeping 1-line pointers.

**Architecture:** No new files. Delete-and-point: each bloated `CLAUDE.md` section is replaced by one line referencing the existing skill that already owns that knowledge. Only `CLAUDE.md`, `.ai/decisions.md`, `.ai/memory.md` change.

**Tech Stack:** Markdown only, Python 3.8+ stdlib scripts, git.

---

## File Structure

- Modify: `CLAUDE.md` — 907 lines → <150 lines. Keeps: identity (3 lines), bootstrap reads (10 lines), file-loading table (10 lines), workflow bullets (5 lines), routing table compressed (25 lines), handoff pointer (5 lines). Deletes everything else.
- Modify: `.ai/decisions.md` — append 1 ADR recording the slimdown (never rewrite existing entries).
- Modify: `.ai/memory.md` — update `Known Issues` + `Technical Debt` sections only (per-section overwrite, never delete sections).
- Create: `docs/superpowers/plans/2026-09-04-claude-md-slimdown.md` — this plan (already done).
- No new skill files. All targets already exist (verified 2026-09-04, FACT).

**Overlap map (verified by reading both sides):**

| CLAUDE.md section (lines) | Size | Already lives in | Action |
|---|---|---|---|
| PERSISTENT MEMORY SYSTEM + UPDATE/FRESHNESS/MODULE/PATTERN (216-353) | ~140 lines | `.claude/skills/persistence.md` (183 lines) | Delete, keep 1-line pointer |
| ENGINEERING REVIEW (717-757) | ~40 lines | `.claude/skills/engineering-standards.md` (323 lines) | Delete, keep pointer |
| VALIDATION PHASE (780-812) | ~33 lines | `.claude/skills/testing.md` (204 lines) | Delete, keep pointer |
| UI ANTI-PATTERNS (177-200) | ~24 lines | `.claude/skills/ui-design.md` (263 lines) | Delete, keep pointer |
| ROOT CAUSE ANALYSIS (814-846) | ~33 lines | `.claude/skills/bug-hunting.md` (184 lines) | Delete, keep pointer |
| AGENT ROUTING SYSTEM (465-700) | ~235 lines | 24 skill files in `.claude/skills/` | Compress to ~25 lines, 1 line per skill |
| SECURITY/PERF/SEO/STATE/etc. bodies | included above | `security.md`, `optimization.md`, `seo-*.md`, etc. | Already pointed to, delete bodies |
| APPENDICES A/B/C, TOOL ROLES, PRIORITY, ANTI-GOALS | ~80 lines | Redundant with routing + pointers | Delete outright |
| Identity, bootstrap, file-loading table, workflow, handoff format | ~60 lines | Nowhere else | Keep, tightened |

---

### Task 1: Overlap audit (prove nothing is lost)

**Files:**
- Read: `CLAUDE.md`
- Read: `.claude/skills/persistence.md`, `.claude/skills/engineering-standards.md`, `.claude/skills/testing.md`, `.claude/skills/ui-design.md`, `.claude/skills/bug-hunting.md`
- Test: none (read-only task)

- [ ] **Step 1: Confirm each pointer target exists**

Run: `ls .claude/skills/persistence.md .claude/skills/engineering-standards.md .claude/skills/testing.md .claude/skills/ui-design.md .claude/skills/bug-hunting.md`
Expected: all 5 paths listed, no "No such file" error.

- [ ] **Step 2: Confirm keyword coverage in targets**

Run: `grep -l -i "freshness" .claude/skills/persistence.md && grep -l -i "layer" .claude/skills/engineering-standards.md && grep -l -i "validation\|build passes" .claude/skills/testing.md && grep -l -i "anti-pattern" .claude/skills/ui-design.md && grep -l -i "root cause" .claude/skills/bug-hunting.md`
Expected: 5 filenames echoed (one per grep). If any grep fails, STOP — that section cannot be deleted, record gap in plan.

- [ ] **Step 3: Commit nothing (read-only)**

No commit. Proceed to Task 2 only if all 5 greps passed.

---

### Task 2: Rewrite CLAUDE.md slim (<150 lines)

**Files:**
- Modify: `CLAUDE.md` (full rewrite, backup first)
- Test: `wc -l CLAUDE.md`

- [ ] **Step 1: Back up current file**

```bash
cp CLAUDE.md /tmp/CLAUDE.md.bak-2026-09-04
ls -lh /tmp/CLAUDE.md.bak-2026-09-04
```
Expected: backup listed, ~38K.

- [ ] **Step 2: Write the slim CLAUDE.md**

Replace entire `CLAUDE.md` content with exactly this (80 lines, adjust project name line only):

```markdown
# CLAUDE.md — Agent Behavior Rules

> Template: copy this file + `.ai/` into any repo. Behavior lives here; knowledge lives in `.ai/`.

## IDENTITY

Senior engineer on this project. Maintainability over speed. Leave code + memory clearer than found. Ponytail mindset: YAGNI first, reuse second, stdlib third, shortest diff wins (`.claude/skills/ponytail.md`, always-on for coding).

## BOOTSTRAP (in order, every session)

1. Read `.ai/session.md` (handoff, pending work)
2. Read `.ai/memory.md` (conventions, patterns, modules)
3. Read `.ai/context.md` + `.ai/architecture.md` (scope, boundaries)
4. Read `.ai/decisions.md` (ADR log, append-only)

Init proof (first output, verbatim): `Init Complete: Read Session [Yes/No], Memory [Yes/No], Context [Yes/No], Architecture [Yes/No], Decisions [Yes/No]`

Code wins over docs; on conflict flag it, fix the `.ai/` file, document before continuing.

## FILE TRIGGERS (mechanical, no exceptions)

| Before… | Read | Mode |
|---|---|---|
| ANY task | `.ai/session.md`, `.ai/memory.md`, `.ai/context.md` | Always |
| Touching any project file | `.ai/architecture.md` | Always |
| Contradicting/making ADR-level decision | `.ai/decisions.md` | Append only |
| End of task | update `.ai/session.md`, `.ai/memory.md` (per section), `.ai/decisions.md` (if ADR) | Always |

## WORKFLOW

1. Understand — hierarchy: session → memory → context → architecture → decisions → module files → adjacent code → repo scan (last resort).
2. Plan — write objective/steps/risks to `.ai/session.md`.
3. Implement — follow `.ai/memory.md` patterns before inventing.
4. Validate — build + typecheck + lint + tests pass; show output. No silent skips.
5. Hand off — write handoff record to `.ai/session.md` (done/pending/files/risks ×3) + update memory.

Claims: tag FACT (read/ran it) / INFERENCE / UNKNOWN. Never present INFERENCE as FACT.

## ROUTING (load skill only on trigger, never all)

- Coding → `.claude/skills/ponytail.md` (always-on)
- Over-engineering review → `ponytail-review.md` / audit → `ponytail-audit.md` / debt → `ponytail-debt.md`
- Security/auth/secrets/payments → `security.md`
- Perf/slow/cache/query → `optimization.md`
- Design/layout/component/responsive → `ui-design.md` (+ `accessibility.md` for a11y)
- UX heuristic audit → `ux-audit.md` / runtime+ Lighthouse → `ui-ux-runtime-audit.md`
- AI-generated/dead-code audit → `ai-code-audit.md`
- SEO meta/OG/schema → `seo-metadata.md` / sitemap/robots → `seo-crawlability.md`
- Architecture/refactor/ADR → `engineering-standards.md` (owns review checklist)
- Memory/patterns/freshness → `persistence.md` (owns memory system)
- Bug/crash/race/async → `bug-hunting.md` (owns RCA chain)
- State/cache/sync → `state-management.md`
- Errors/retry/rollback → `error-recovery.md`
- Logging/metrics/tracing → `observability.md`
- Tests/coverage/mocks → `testing.md` (owns validation gates)
- Billing/trial/onboarding → `saas-logic.md`
- Scale/bottleneck/capacity → `scalability.md`

Details (memory protocol, review checklists, validation gates, RCA chain, UI anti-patterns) live in the skills above — not duplicated here.

## CONSTRAINTS

Layer isolation (controllers→services→repos, no SQL in handlers). One home per business rule. Explicit errors over silent 500s. Never commit secrets. Ask before schema changes.
```

- [ ] **Step 3: Verify size**

Run: `wc -l -c CLAUDE.md`
Expected: first number (lines) under 150, second group (bytes) under 9000. Example: `95 7800 CLAUDE.md`.

- [ ] **Step 4: Commit**

```bash
git add CLAUDE.md
git commit -m "docs: slim CLAUDE.md to <150 lines, point to skills"
```
Expected: `1 file changed` in output.

---

### Task 3: Verify no orphan references

**Files:**
- Read: `scripts/check-memory-freshness.py` (check only, do not modify)
- Test: `grep -r` + `python3 scripts/check-memory-freshness.py`

- [ ] **Step 1: Check nothing references deleted CLAUDE.md anchors**

Run: `grep -rn "MEMORY HIERARCHY\|ENGINEERING REVIEW\|VALIDATION PHASE\|ROOT CAUSE ANALYSIS\|APPENDICES" --include="*.py" --include="*.sh" --include="*.yml" --include="*.md" . | grep -v "docs/superpowers/plans/" || echo "CLEAN"`
Expected: `CLEAN` (or only hits inside this plan file, which is fine).

- [ ] **Step 2: Run freshness checker**

Run: `python3 scripts/check-memory-freshness.py 2>&1 | tail -n 5`
Expected: exit 0, summary line about files checked. If it errors on missing section, record the exact error and fix the pointer line in CLAUDE.md (one-line edit, do not restore deleted body).

- [ ] **Step 3: Commit fix if needed, else no commit**

If Step 2 failed and you edited: `git add CLAUDE.md && git commit -m "docs: fix pointer after freshness check"`. If clean: no commit.

---

### Task 4: Record decision + memory (close the loop)

**Files:**
- Modify: `.ai/decisions.md` (append 1 ADR at top, below template — never rewrite history)
- Modify: `.ai/memory.md` (Known Issues + Technical Debt sections only)
- Test: `git diff --stat`

- [ ] **Step 1: Append ADR to .ai/decisions.md**

Insert this entry above the `*Append new entries above this line*` footer:

```markdown
## 2026-09-04: Slim CLAUDE.md to pointers (<150 lines)

**Decision:** Shrink `CLAUDE.md` from 907 lines to <150 by deleting bodies already owned by `.claude/skills/` and keeping 1-line routing pointers.

**Why:** 38KB always-loaded context taxes every session; context-engineering guidance caps focused context and keeps rules files to stack/commands/conventions/boundaries. Skills already own the details (verified Task 1 greps).

**Alternatives Considered:**
1. Keep 907 lines — rejected: every trivial task pays full cost, drift risk between duplicates.
2. Split into multiple CLAUDE*.md includes — rejected: no include mechanism across all tools; routing table already solves it.

**Status:** ACTIVE

**Consequences:**
- `CLAUDE.md` rarely changes; detail edits go to the owning skill.
- Freshness checker + routing table are the contract; keep them green.
```

- [ ] **Step 2: Update .ai/memory.md (two sections only)**

In `## Known Issues`, mark the CLAUDE.md-bloat row resolved (keep row, update status — never delete rows). In `## Technical Debt`, add: `| CLAUDE.md | Slimmed 2026-09-04, details live in skills | DONE |`. Update each section's `*Last Updated:*` to `2026-09-04`.

- [ ] **Step 3: Verify diff is scoped**

Run: `git diff --stat`
Expected: exactly `CLAUDE.md`, `.ai/decisions.md`, `.ai/memory.md` (plus this plan file). If `scripts/` or skills changed, revert: `git checkout -- scripts/ .claude/skills/`.

- [ ] **Step 4: Commit**

```bash
git add .ai/decisions.md .ai/memory.md
git commit -m "docs: record CLAUDE.md slimdown ADR + memory update"
```
Expected: `2 files changed`.

---

## Self-Review

1. **Spec coverage:** user asked for a plan to make CLAUDE.md smaller → Task 1 proves safe deletion targets, Task 2 performs the shrink with exact replacement content, Task 3 proves no breakage, Task 4 records it. Covered.
2. **Placeholder scan:** no TBD/TODO/"appropriate handling"/"similar to Task N" — every step has exact commands, expected output, and full file content where code changes.
3. **Type consistency:** paths are `CLAUDE.md`, `.ai/decisions.md`, `.ai/memory.md`, `.claude/skills/*.md`, `scripts/check-memory-freshness.py`, `docs/superpowers/plans/2026-09-04-claude-md-slimdown.md` throughout — no renames.

---

## Execution Handoff

Plan complete and saved to `docs/superpowers/plans/2026-09-04-claude-md-slimdown.md`. Two execution options:

**1. Subagent-Driven (recommended)** - I dispatch a fresh subagent per task, review between tasks, fast iteration

**2. Inline Execution** - Execute tasks in this session using executing-plans, batch execution with checkpoints

**Which approach?**

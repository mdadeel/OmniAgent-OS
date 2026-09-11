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
- UI UX / Design/layout/component/responsive → `/home/adeel/Documents/projects/ai-workspace-os/.claude/skills/ui-ux-system.md`, `ui-ux-pro-max` (https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git / `.claude/skills/ui-ux-pro-max.md`), `anti-slop` (https://github.com/dmmulroy/anti-slop.git / `.claude/skills/anti-slop.md`) (+ `accessibility.md` for a11y)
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

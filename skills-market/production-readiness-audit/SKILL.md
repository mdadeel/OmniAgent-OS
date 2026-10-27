---
name: production-readiness-audit
description: Run a full pre-launch audit of a codebase across security, accessibility, performance, testing, observability, error recovery, state management, SEO, billing logic, scalability, bug hunting and AI-generated code. Produces one ranked, deduplicated findings report with severity, file and line evidence, and a concrete fix for each item, then optionally applies the fixes with approval. Use before launching, before a funding or enterprise review, after an AI agent wrote a large amount of code, or when the user says "audit this codebase", "is this production ready", "pre-launch check", "security review", "find what will break", "review this before we ship", or "check the code my agent wrote".
license: Proprietary (commercial licence in LICENSE.txt)
compatibility: Any language or framework. Read-only by default; fix mode edits files in the current repository. No network access required.
metadata:
  author: Shahnawas
  support: https://github.com/mdadeel/OmniAgent-OS
  version: "1.0.0"
  category: code-audit
---

# Production Readiness Audit

Most audits produce a wall of generic advice. This one produces a **short, ranked list of
things that are actually wrong in this repository**, each with evidence and a fix.

The rule that makes it useful: **no finding without a file and a line.** If you cannot
point at the code, it is not a finding — it is a suspicion, and it goes in a separate
"unverified" section at the bottom or nowhere at all.

---

## Operating rules

1. **Discover the stack first.** Never audit against a framework you assumed. Read the
   manifest, the entry points, and the config before judging anything.
2. **Audit read-only by default.** Do not edit files unless the user asked for fixes, or
   switched to fix mode after seeing the report.
3. **Evidence or silence.** Every finding cites `path:line` and quotes the relevant code.
4. **Rank by blast radius × likelihood**, not by category order.
5. **Deduplicate ruthlessly.** The same missing validation found in four handlers is one
   finding with four locations, not four findings.
6. **Fix the highest-severity item first**, verify it, then move on. A half-applied audit
   leaves the codebase in a state nobody understands.
7. **Never introduce a dependency to fix an audit finding.** The fix uses what is already
   in the project or the standard library.

---

## The four passes

Run the passes in this order. Later passes assume the earlier ones did not change the
code — if a fix does change shared code, re-run the affected checks.

### Pass 1 — Money and access

Load: `references/security.md`, `references/saas-logic.md`

What breaks here costs money, trust, or the company. Authentication bypass, secrets in
bundles, missing authorisation checks, price computed client-side, trial logic that grants
paid access, webhook handlers without signature verification, refund and cancellation edge
cases, account deletion that orphans data.

Anything in this pass that is real is **CRITICAL** by default.

### Pass 2 — Data and failure

Load: `references/error-recovery.md`, `references/state-management.md`,
`references/observability.md`

What breaks here loses data or leaves users stuck. Partial writes with no transaction,
retries without idempotency, uploads that vanish on failure, cache that never invalidates,
state duplicated across three stores, failures that produce no log and no trace, errors
swallowed by an empty `catch`.

### Pass 3 — Users and interface

Load: `references/accessibility.md`, `references/performance.md`,
`references/testing.md`

What breaks here fails a law, a reviewer, or a real user's device. Missing focus states,
keyboard traps, contrast failures, unlabeled controls, unoptimised images, N+1 queries on
a hot path, three untested critical paths, tests that assert on implementation detail.

### Pass 4 — Growth and durability

Load: `references/seo-metadata.md`, `references/seo-crawlability.md`,
`references/scalability.md`, `references/bug-hunting.md`
and, if the codebase was largely agent-written, `references/ai-code-audit.md`.

What breaks here costs reach or caps growth. Missing or duplicate titles, a sitemap that
lists 404s, a query that is fine at 100 rows and dies at 10,000, an unindexed foreign key,
a race condition between two writers, dead abstractions left behind by a previous agent.

**Scope control:** audit what the product actually ships. A static marketing site does not
need `scalability.md` or `saas-logic.md`. Say which passes you skipped and why.

---

## Report format

Put the report in the chat, and write a copy to `AUDIT.md` at the repository root if the
user wants it persisted. Structure:

```markdown
# Production Readiness Audit — <repo> — <date>

**Stack:** <detected, with the file you detected it from>
**Scope:** <passes run, passes skipped and why>
**Verdict:** NOT READY | READY WITH FIXES | READY
**Blockers:** <n critical, n high, n medium>

## Blockers

### 1. [CRITICAL] Unverified webhook lets anyone grant a subscription
`src/api/webhooks/stripe.ts:34`
> const event = JSON.parse(body)  // no signature check

An attacker can POST a forged event and mark any account as paid.
**Fix:** verify with `stripe.webhooks.constructEvent(body, sig, secret)` before parsing;
reject with 400 on failure. (~5 lines)

### 2. ...

## Should fix before launch
### 5. [HIGH] ...

## Worth doing
### 12. [MEDIUM] ...

## Unverified suspicions
- <thing that looked wrong but could not be confirmed from code alone>

## What is already good
- <3-5 genuine strengths, with evidence>
```

The "already good" section is not padding. It tells the reader where the audit looked and
found nothing, which is what makes the rest of the report credible.

---

## Severity

| Level | Test | Example |
|---|---|---|
| **CRITICAL** | Exploitable, or loses money or user data | Auth bypass, forged webhook, unverified payment state |
| **HIGH** | Breaks a core flow for some users, or fails a legal requirement | Data lost on retry, WCAG A failure on checkout |
| **MEDIUM** | Degrades quality, reach, or maintainability | N+1 query, duplicated state, missing test on a paid path |
| **LOW** | Polish | Inconsistent spacing, unhelpful log message |

A finding is only CRITICAL if you can describe the attack or the loss concretely. "Could be
a problem" is MEDIUM at best.

---

## Fix mode

Only when the user asks, or approves the report:

1. Fix in severity order, one finding at a time.
2. After each fix, run the project's own checks — build, typecheck, lint, test. Show the
   actual output. No silent skips, no "should pass".
3. If the project has no test that would catch the regression, say so; add one only if the
   user wants it.
4. If a fix requires a schema change, an API contract change, or a dependency: **stop and
   ask.** Those are decisions, not fixes.
5. Mark each finding resolved in `AUDIT.md` with the commit or diff that resolved it.

---

## Anti-patterns this audit must not commit

- Listing every item from a checklist as "reviewed" without checking the code.
- Finding the same bug five times under five headings to look thorough.
- Reporting style preferences as defects.
- Recommending a rewrite when a ten-line fix exists.
- Reporting a vulnerability that cannot actually be reached from an entry point.
- Padding the report to look expensive.

---

## Reference

| File | Covers |
|---|---|
| `references/security.md` | Secrets, auth, authz, injection, uploads, headers, dependencies |
| `references/saas-logic.md` | Payments, subscriptions, trials, permissions, deletion, invitations |
| `references/error-recovery.md` | Retries, rollback, timeouts, stuck states, data loss |
| `references/state-management.md` | Duplicate state, prop drilling, cache staleness, races |
| `references/observability.md` | Logging, metrics, tracing, error reporting, audit trails |
| `references/accessibility.md` | WCAG 2.1 AA, keyboard, focus, ARIA, contrast, motion |
| `references/performance.md` | Profiling, bundles, caching, lazy loading, N+1 |
| `references/testing.md` | Coverage gaps, critical paths, mocking, flake |
| `references/seo-metadata.md` | Titles, descriptions, Open Graph, canonicals, structured data |
| `references/seo-crawlability.md` | Sitemap, robots, indexability, internal linking |
| `references/scalability.md` | Database limits, connection pools, caching, horizontal scale |
| `references/bug-hunting.md` | Races, async, null refs, stale closures, edge cases |
| `references/ai-code-audit.md` | Hallucinated wiring, dead abstractions, unused config, orphan TODOs |
| `references/engineering-standards.md` | Review checklist, blast radius, definition of done |

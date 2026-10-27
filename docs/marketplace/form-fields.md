# Form fields — categories, tags, use cases, permissions

Paste-ready values for everything below the description: categories, tags, use cases, required
tools, tools used, services, file scopes and notes. Descriptions, FAQs, demo requests and logos
live in `submission-form.md`.

Rules that apply to all three:

- **The first category is the primary one** — that is the marketplace page the skill is listed
  on. Pick the page a buyer would actually browse, not the most prestigious one.
- **Take 3 categories, not 1.** Each is another page the skill can surface on. The primary does
  the ranking work; the other two pick up adjacency traffic.
- **Untick anything the skill does not need.** Permissions are auto-detected from the ZIP, so the
  form will usually over-select. An over-declared permission is a Trust & Safety warning to the
  buyer, and removing it costs nothing.
- **Needs access to secrets: No**, on all three. State it in the notes — it is the strongest
  trust signal on the page and almost nobody uses it.

---

### `agent-memory-os`

**Categories** (first = primary, that is the page it lists on)
```
Agents & Orchestration   (primary)
Prompt & Skill Engineering
Workflow Automation
```

**Tags** — paste as one string, comma separated
```
shared-memory, context-management, multi-agent, handoff, claude-code, cursor, agents-md, context-engineering
```

**Use cases** — one per line, the form accepts a list
```
- Keep Cursor, Claude Code and Copilot on the same context in one repo
- Hand a task between agents without losing state
- Set up agent rules for a new or existing project
- Stop agents re-discovering the same codebase every session
- Carry one task across multiple sessions
```

**Required tools & software**

_Leave empty — no extra software needed._

**Tools Used**

Read Files [x]   Write Files [x]   Terminal/Shell [ ]   Browser [ ]   Network [ ]   Environment Variables [ ]

**Needs access to (services)**

_None — leave empty. No account or API key needed._

**File scopes** — one glob per line

```
AGENTS.md
CLAUDE.md
GEMINI.md
.cursorrules
.cursor/**
.windsurf/**
.ai/**
```

**Notes**

```
Creates only markdown under .ai/ plus the boot block in the existing rules file. No shell, no network, no secrets, no build step. No account to connect.
```

---

### `production-readiness-audit`

**Categories** (first = primary, that is the page it lists on)
```
Code Quality & Review   (primary)
Testing & Debugging
Security
```

**Tags** — paste as one string, comma separated
```
code-audit, security, accessibility, testing, seo, production-readiness, code-review, ai-code
```

**Use cases** — one per line, the form accepts a list
```
- Check a codebase before launch
- Review code an AI agent wrote
- Pre-funding or enterprise security review
- Find what will break at scale
- A prioritised fix list instead of a generic checklist
```

**Required tools & software**

_Leave empty — works with any repo._

**Tools Used**

Read Files [x]   Write Files [x]   Terminal/Shell [x]   Browser [ ]   Network [ ]   Environment Variables [ ]

**Needs access to (services)**

_None._

**File scopes** — one glob per line

```
**/*        (read-only)
AUDIT.md   (report, if you ask for it to be saved)
src/**, app/**, lib/**   (writes, fix mode only)
```

**Notes**

```
Read-only unless you ask for fixes. In fix mode it edits source files and runs your own build, lint, typecheck and test commands. It never installs dependencies, never reads secrets, and never changes a schema without asking.
```

---

### `agent-context-audit`

**Categories** (first = primary, that is the page it lists on)
```
Prompt & Skill Engineering   (primary)
Agents & Orchestration
Code Quality & Review
```

**Tags** — paste as one string, comma separated
```
context-management, claude-code, cursor, agents-md, debugging, prompt-engineering, context-budget, free
```

**Use cases** — one per line, the form accepts a list
```
- Find out why an agent ignores its instructions
- Trim a rules file that grew too large
- Check a CLAUDE.md or AGENTS.md setup for errors
- Gate agent config in CI with a token budget
- Migrate agent rules to a new tool
```

**Required tools & software**

Python 3.8 or newer

**Tools Used**

Read Files [x]   Terminal/Shell [x]   Write Files [ ]   Browser [ ]   Network [ ]   Environment Variables [ ]

**Needs access to (services)**

_None._

**File scopes** — one glob per line

```
AGENTS.md
CLAUDE.md
GEMINI.md
.cursorrules
.windsurfrules
.github/copilot-instructions.md
.ai/**
.claude/**
.cursor/**
```

**Notes**

```
Read-only. Runs one local Python script (standard library only) that scans instruction files and prints a report. Writes nothing, makes no network calls, reads no secrets.
```

---

## Demo results

The form asks for the **complete** output, 700+ characters, structured as: short summary →
deliverable → next steps. These follow that shape exactly. The versions in `submission-form.md`
were deliverable-only and should not be used for this field.

### `agent-memory-os`

```
SUMMARY
Set up a shared memory layer for a Next.js + Prisma repo. Created 5 files under
.ai/, appended the boot block to AGENTS.md, added no dependencies and no config
outside the repo.

DELIVERABLE

  .ai/context.md        38 words   scope, stack, what is out of scope
  .ai/architecture.md   layers + module map, read from the actual tree
  .ai/decisions.md      template only — fills as decisions are made
  .ai/memory.md         6 conventions, each with the file it came from
  .ai/session.md        seeded with the current goal
  AGENTS.md             boot block appended (no existing rules overwritten)

Every line came from reading package.json, the entry points and the directory
tree. Two things I could not verify are marked UNKNOWN rather than guessed.

Agent rules now active:

  ## START OF EVERY SESSION
  1. Read .ai/session.md   2. Read .ai/memory.md
  3. Read .ai/context.md   4. Read .ai/architecture.md
  First output line, verbatim:
  Init Complete: Read Session [Yes/No], Memory [Yes/No], Context [Yes/No],
  Architecture [Yes/No], Decisions [N/A or Yes/No]

  ## END OF EVERY TASK
  1. Update .ai/session.md   2. Update invalidated parts of .ai/memory.md
  3. Append to .ai/decisions.md for hard-to-reverse choices

Verify: opened a fresh session. First line produced:

  Init Complete: Read Session [Yes], Memory [Yes], Context [Yes],
  Architecture [Yes], Decisions [N/A]

The handoff it now writes when it stops early:

  ## Handoff — 14 Mar 16:20 — Claude Code
  Goal: add per-workspace rate limiting to the ingest API
  Done: token bucket in src/ratelimit/bucket.ts, tests pass
  Pending: apply migration 0042 to staging, then enable the flag
  Traps: in-memory store resets on restart — do not enable in prod yet
  Verify by: npm test -- bucket && npm run typecheck

NEXT STEPS
- Commit .ai/ — it is your memory, and it must not be git-ignored
- Gemini or Cursor can now pick up that handoff, run the verify command, and
  continue without re-reading the repository
- Nothing else to configure: no daemon, no service, no account
```

### `production-readiness-audit`

```
SUMMARY
Pre-launch audit of a Next.js 14 + Prisma + Stripe app. Read-only, no code
changed. 2 critical, 3 high, 6 medium, all with file:line evidence.

DELIVERABLE

# Production Readiness Audit — acme-app — 27 Oct 2026
Stack: Next.js 14, Prisma, Stripe (package.json, prisma/schema.prisma)
Scope: passes 1-3. Pass 4 skipped — no public pages yet.
Verdict: NOT READY

## Blockers

### 1. [CRITICAL] Forged webhook can grant a paid subscription
src/api/webhooks/stripe/route.ts:31
> const event = JSON.parse(await req.text())
No signature check — anyone can POST a forged customer.subscription.updated
and mark any account paid. Fix: stripe.webhooks.constructEvent(body, sig,
secret) first; 400 on failure.

### 2. [CRITICAL] Price comes from the request body
src/api/checkout/route.ts:22
> const { priceId, amount } = await req.json()
The client chooses what it pays. Fix: resolve the amount server-side from
priceId against your own price table; reject unknown ids.

## Should fix before launch

### 3. [HIGH] Retry on failed upload creates duplicate invoices
src/lib/upload.ts:88 — retries without an idempotency key; two timeouts made two
invoices. Fix: Idempotency-Key from the upload id; upsert.

### 4. [HIGH] Keyboard trap in the plan picker
src/components/plan-picker.tsx:64 — focus enters the modal and never returns
(WCAG 2.1.2). Fix: restore focus to the trigger on close.

### 5. [HIGH] No test on the paid path
0 tests touch checkout, webhook or invoice. Both criticals would have been
caught by one integration test.

## Already good
- Every API route validates its body with zod
- Secrets are server-only; no key reaches a client bundle

NEXT STEPS
1. Fix #1 and #2 before launch — both are exploitable today
2. Say "apply the fixes" and I work in severity order, running build, lint and
   tests after each, stopping before schema or API changes
3. Add the integration test in #5, then re-run pass 1 to confirm clean
```

### `agent-context-audit`

```
SUMMARY
Audited a repo's agent instruction files before they are loaded on every turn.
Found 6,412 tokens of always-loaded context against a 4,000 budget, one
contradiction, stale facts and dead references. Read-only, nothing modified.

DELIVERABLE

AGENT CONTEXT AUDIT — acme-app — 2026-10-27

Always-loaded: 6,412 tokens (budget 4,000) [OVER BUDGET]
On-demand:     18 files, 41,200 tokens total, not loaded until triggered

FILES
   tokens   lines  load     path
    4,870     612  always   CLAUDE.md
    1,542      91  always   AGENTS.md
      905     120  state    .ai/session.md
      612      48  always   .ai/context.md

RANKED CUTS — 9 findings, ~3,180 tokens recoverable
   1. ~2,900 tk  Split into on-demand skills
      CLAUDE.md — 612 lines always loaded
   2.   ~410 tk  Delete duplicate rule
      AGENTS.md:34, CLAUDE.md:88
      run the full test suite before every commit
   3.   ~180 tk  Move procedures out to skills
      CLAUDE.md:112-189 — the deployment runbook

CONTRADICTIONS (1)
  CLAUDE.md:88   skip tests for small changes
  AGENTS.md:34   always run the full suite before committing
  similarity 0.71 — pick one; your agent is flipping a coin

STALE FACTS (4)
  CLAUDE.md:201  dated 2026-06-02 (147d)
  CLAUDE.md:244  dated 2026-06-02 (147d)

BROKEN REFERENCES (3)
  .claude/skills/deploy.md   (1x)  CLAUDE.md:156
  docs/style-guide.md        (1x)  CLAUDE.md:317

ABSOLUTE PATHS (1)
  CLAUDE.md:45  ->  /home/you/projects/web/.claude/skills/ui.md

NEXT STEPS
1. Move the deployment runbook and testing playbook to skills: 2,900 of your
   6,412 always-loaded tokens, and neither is needed while fixing a bug
2. Resolve the contradiction at CLAUDE.md:88 — it is why behaviour feels random
3. Delete the two dead references, re-run until always-loaded fits the budget
```

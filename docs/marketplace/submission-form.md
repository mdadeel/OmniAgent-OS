# Agensi submission form — field-by-field copy

Paste-ready text for every field on the New Skill screen. Character limits are the ones shown
in the form: name 60 (keep under 40 for the card), summary 370, demo request 500, demo result
2000. Counts are given where they are close to a limit.

Upload the matching zip from `skills-market/dist/`.

---

# A. `agent-memory-os` — one-time, $5

### Skill Name
```
Agent Memory OS
```

### Summary (card text — 214 chars)
```
Gives Cursor, Claude Code, Copilot and Gemini one shared memory per repo. Installs a small .ai/ layer every agent reads before working and updates before stopping — no re-explaining your codebase.
```

### Install prompts (put these on the left side of the form)

**Primary prompt — the one to show first:**
```
Use the agent-memory-os skill to set up shared memory for this repo.
```

**For a repo that already has a rules file:**
```
Use the agent-memory-os skill. I already have an AGENTS.md — amend it, don't
create a competing rules file.
```

**For a monorepo:**
```
Use the agent-memory-os skill, but put .ai/ at the repo root only. Per-package
context files later, not now.
```

**To verify a fresh install:**
```
Run the agent-memory-os verification checklist against this repo and show me
what fails.
```

### Compatibility
- [x] Universal SKILL.md Standard
- Note: `Works with any agent that can read and write files. No dependencies, no shell, no network, no build step.`

### Skill logo
`docs/marketplace/logos/agent-memory-os.png` — 512×512, cropped and centred, verified legible at
96px. Upload that file directly.

### Full description
```
Your agent forgets everything between sessions — and completely when you switch tools. You re-explain the stack, re-list the conventions, re-read the same files. Then you open a different agent and do it again.

Agent Memory OS installs a shared memory layer in the repository itself: five plain markdown files in .ai/ that every agent reads before it works, and updates before it stops.

WHAT IT INSTALLS

  .ai/context.md        what the project is, the stack, what is out of scope
  .ai/architecture.md   layers, boundaries, module map, external services
  .ai/decisions.md      append-only log of choices that are expensive to undo
  .ai/memory.md         conventions, gotchas, module knowledge
  .ai/session.md        current state and the handoff record between agents

Plus the boot block for your rules file (AGENTS.md, CLAUDE.md, .cursorrules — instructions for all three) and five starter templates.

WHY THIS ISN'T JUST "WRITE A CLAUDE.MD"

Three mechanisms do the work:

1. An init-proof line. The agent's first output must be `Init Complete: Read Session [Yes]…`. If it skipped the bootstrap, you see it in the transcript instead of finding out three hours later.

2. A verify-by command in every handoff. Work moves between agents only with the exact command that proves the state is real, so an agent never builds on an unverified handoff.

3. One home per fact. A rule that lives in two files eventually contradicts itself — and when it does, your agent follows whichever copy it read last, so behaviour changes at random.

WHAT YOU GET

- SKILL.md — install procedure, boot block, file triggers, search-order ladder, verification checklist, and troubleshooting for the five failures that actually happen
- references/handoff.md — handoff schema, resume procedure, multi-agent routing, conflict cases
- references/memory-rules.md — what belongs in which file, freshness rules, pruning, migration for existing repos and monorepos
- assets/ — five starter files, ready to fill in

PERMISSIONS

Reads and writes markdown. No shell, no network access, no secrets, no build step. The only files it creates live under .ai/ plus the boot block in your existing rules file.

LICENCE

The OmniAgent-OS repository is MIT. This packaged skill is licensed to you for use in unlimited projects, including client work. It may not be resold or redistributed.

BEST FOR

Anyone running more than one agent on one repo, long-running projects, and anyone who has watched an agent confidently break something a previous agent had already fixed.

NOT FOR

Throwaway scripts, or repos small enough that an agent can read the whole thing in one pass.
```

### Demo — The request (buyer types this, 214 chars)
```
Set up shared memory for this repo so Cursor, Claude Code and Copilot work from the same context. Keep it lightweight — no dependencies, no services, no config files outside the repo.
```

### Demo — The result (1,540 chars)
```
Created the memory layer and wired the boot sequence. No dependencies added.

  .ai/context.md        38 words    scope, stack, out of scope
  .ai/architecture.md   layers + module map, read from the actual tree
  .ai/decisions.md      template only — fills as decisions are made
  .ai/memory.md         6 real conventions, each with source file
  .ai/session.md        seeded with the current goal
  AGENTS.md             boot block appended

Everything in those files came from reading package.json, the entry points and
the directory tree. Two lines I could not verify are marked UNKNOWN rather than
guessed.

Agent rules, now active:

  ## START OF EVERY SESSION
  1. Read .ai/session.md   2. Read .ai/memory.md
  3. Read .ai/context.md   4. Read .ai/architecture.md
  First output line, verbatim:
  Init Complete: Read Session [Yes/No], Memory [Yes/No], Context [Yes/No],
  Architecture [Yes/No], Decisions [N/A or Yes/No]

  ## END OF EVERY TASK
  1. Update .ai/session.md  2. Update invalidated parts of .ai/memory.md
  3. Append to .ai/decisions.md for hard-to-reverse choices

Next session, in any of the three tools, opens with:

  Init Complete: Read Session [Yes], Memory [Yes], Context [Yes],
  Architecture [Yes], Decisions [N/A]

The handoff record it writes before stopping looks like this:

  ## Handoff — 14 Mar 16:20 — Claude Code
  Goal: add per-workspace rate limiting to the ingest API
  Done: token bucket in src/ratelimit/bucket.ts, tests pass
  Pending: apply migration 0042 to staging, then enable the flag
  Traps: in-memory store resets on restart — do not enable in prod yet
  Verify by: npm test -- bucket && npm run typecheck

Gemini picks that up, runs the verify command, and continues — instead of
re-reading the repository from scratch.
```

### Permissions
| Field | Value |
|---|---|
| Required tools & software | *(none)* |
| Read Files | ☑ |
| Write Files | ☑ |
| Terminal / Shell | ☐ |
| Internet Access | ☐ |
| Browser | ☐ |
| Environment Variables | ☐ |
| Needs access to secrets | No |
| File scopes | `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `.cursor/**`, `.ai/**` |
| Notes (required) | `Creates only markdown under .ai/ plus the boot block in the existing rules file. No shell, no network, no secrets, no build step.` |

### FAQ
- **What does this skill do?** Installs a shared memory layer (`.ai/`) plus a read-before-work
  and write-after-work protocol, so every agent on the repo starts from the same context and
  hands work off in a verifiable form.
- **Which AI agents support it?** Any agent that can read and write files: Claude Code, Cursor,
  Copilot, Gemini CLI, Windsurf, Codex, OpenCode. Install instructions cover AGENTS.md,
  CLAUDE.md and .cursorrules.
- **Will it bloat my context?** No. Always-loaded rules stay around 500–900 tokens; everything
  else loads only when a trigger fires.
- **Can I use it in client work?** Yes — unlimited projects, commercial and client work
  included. It cannot be resold or redistributed.
- **How do I install it?** Ask your agent to "set up Agent Memory OS in this repo", or run
  `Use the agent-memory-os skill to install shared memory here`.

---

# B. `production-readiness-audit` — one-time, $5

### Skill Name
```
Production Readiness Audit
```

### Summary (219 chars)
```
One ranked, deduplicated pre-launch audit across security, billing, accessibility, performance, tests and SEO. Every finding cites a file and a line, with a concrete fix. Built for codebases written largely by AI agents.
```

### Install prompts (put these on the left side of the form)

**Primary prompt — the one to show first:**
```
Use the production-readiness-audit skill on this repo. Audit only, no code
changes. Start with payments and auth.
```

**Full pre-launch sweep:**
```
Use the production-readiness-audit skill. Run all four passes and give me the
ranked report.
```

**Scoped to one concern:**
```
Use the production-readiness-audit skill, pass 1 only — money and access.
```

**After reading the report:**
```
Apply the blockers from the audit in severity order. Run build and tests after
each fix, and stop before anything that touches the schema.
```

### Compatibility
- [x] Universal SKILL.md Standard
- Note: `Any language or framework. Read-only by default. Fix mode edits files in your repo. No network access required.`

### Skill logo
`docs/marketplace/logos/production-readiness-audit.png` — 512×512, verified at 96px.

### Full description
```
Most audits produce a wall of generic advice. This one produces a short, ranked list of things that are actually wrong in your repository, each with a file, a line, and a fix.

It was built for the specific problem of code that was largely written by agents: code that looks right, compiles, and is quietly not connected to anything.

THE RULE THAT MAKES IT USEFUL

No finding without a file and a line. If it cannot be pointed at in the code, it is not a finding — it goes in a separate "unverified" section or nowhere at all. No checklist theatre, no padding to look thorough, no reporting the same bug five times under five headings.

FOUR PASSES, ORDERED BY WHAT BREAKS YOU

1. Money and access — auth bypass, secrets in bundles, price computed client-side, forged webhooks, trial logic that grants paid access. Anything real here is CRITICAL.
2. Data and failure — partial writes, retries without idempotency, lost uploads, stale caches, duplicate state, errors swallowed by an empty catch.
3. Users and interface — keyboard traps, contrast failures, unlabelled controls, N+1 queries on hot paths, untested critical paths.
4. Growth and durability — missing or duplicate titles, sitemaps listing 404s, unindexed foreign keys, races between writers, dead abstractions left behind by a previous agent.

Output is a verdict (NOT READY / READY WITH FIXES / READY), blockers first, then should-fix, then worth-doing — plus a "what is already good" section with evidence, which is what makes the rest of the report credible.

WHAT YOU GET

- SKILL.md — operating rules, the four passes, report format, severity definitions, fix mode
- 14 reference files (2,500 lines): security, SaaS billing logic, error recovery, state management, observability, accessibility, performance, testing, SEO metadata, SEO crawlability, scalability, bug hunting, AI code audit, engineering standards

Each reference loads only when its pass runs, so a 2,500-line audit costs a fraction of that in context.

FIX MODE

After the report, ask for fixes and it applies them in severity order — one finding at a time, running your build, typecheck, lint and tests after each, and stopping to ask before anything that touches a schema, an API contract, or a dependency.

ADVISORY

The output is a prioritised review to accelerate your own judgement. It is not a substitute for a professional security or compliance review.

LICENCE

The OmniAgent-OS repository is MIT. This packaged skill is licensed to you for use in unlimited projects, including client work. It may not be resold or redistributed.

BEST FOR

Pre-launch checks, pre-funding and enterprise security reviews, and any repo where an agent wrote a large share of the code.
```

### Demo — The request (168 chars)
```
We launch next week. Audit this repo for anything that would embarrass us in a security review — payments, auth, data loss. Don't change any code yet.
```

### Demo — The result (1,610 chars)
```
# Production Readiness Audit — acme-app — 27 Oct 2026

Stack: Next.js 14 + Prisma + Stripe (from package.json, prisma/schema.prisma)
Scope: passes 1, 2, 3. Pass 4 skipped — no public marketing pages yet.
Verdict: NOT READY
Blockers: 2 critical, 3 high, 6 medium

## Blockers

### 1. [CRITICAL] Forged webhook can grant a paid subscription
src/api/webhooks/stripe/route.ts:31
> const event = JSON.parse(await req.text())

No signature verification. Anyone who finds the endpoint can POST a forged
`customer.subscription.updated` and mark any account as paid.
Fix: stripe.webhooks.constructEvent(body, sig, secret) before parsing; return
400 on failure. ~6 lines.

### 2. [CRITICAL] Price is taken from the request body
src/api/checkout/route.ts:22
> const { priceId, amount } = await req.json()

The client chooses what it pays. Fix: resolve amount server-side from priceId
against your own price table; reject unknown ids.

## Should fix before launch

### 3. [HIGH] Retry on failed upload creates duplicate invoices
src/lib/upload.ts:88 — retries POST without an idempotency key. Two retries on a
timeout produced two invoices in staging. Fix: send Idempotency-Key derived from
the upload id; make the handler upsert.

### 4. [HIGH] Keyboard trap in the plan picker
src/components/plan-picker.tsx:64 — focus moves into the modal and never returns.
WCAG 2.1.2 failure. Fix: store the trigger element, restore focus on close,
trap only while open.

### 5. [HIGH] No test on the paid path
0 tests touch checkout, webhook or invoice. The two criticals above would both
have been caught by one integration test.

## Worth doing
6. [MEDIUM] N+1 query on the dashboard (48 queries per load, src/app/dashboard/page.tsx:31)
7. [MEDIUM] Errors swallowed in three catch blocks (src/lib/*.ts)
8. [MEDIUM] Duplicate plan state in context and URL

## What is already good
- Every API route validates its body with zod before use
- Secrets are server-only; no key reaches a client bundle (checked .next/static)
- Prisma migrations are committed and reversible

## Unverified
- Rate limiting appeared to be absent but may sit in the edge middleware I could
  not read from the repo alone.

No files were changed. Say "apply the fixes" and I will work through them in
severity order, running build + tests after each.
```

### Permissions
| Field | Value |
|---|---|
| Required tools & software | *(none)* |
| Read Files | ☑ |
| Write Files | ☑ |
| Terminal / Shell | ☑ |
| Internet Access | ☐ |
| Browser | ☐ |
| Environment Variables | ☐ |
| Needs access to secrets | No |
| File scopes | repo-wide read; writes limited to source files in fix mode plus `AUDIT.md` |
| Notes (required) | `Read-only unless you ask for fixes. In fix mode it edits source files and runs your own build, lint, typecheck and test commands. It never installs dependencies, never touches secrets, and never changes a schema without asking.` |

### FAQ
- **What does this skill do?** Runs a four-pass audit ordered by blast radius and returns one
  ranked findings report — verdict, blockers, should-fix, worth-doing — with a file and a line
  for every finding.
- **Does it change my code?** Not unless you ask. The default is read-only. Fix mode applies
  fixes in severity order and stops before anything that touches a schema, an API contract or a
  dependency.
- **Is this a replacement for a security review?** No. It is a prioritised engineering review
  that finds the common, expensive mistakes early. For regulated or high-value systems, still
  commission a professional review.
- **Which languages and frameworks?** Any. It reads your manifest and entry points first and
  audits what is actually there instead of assuming a stack.
- **Can I use it on client projects?** Yes — unlimited projects, commercial and client work
  included. It cannot be resold or redistributed.

---

# C. `agent-context-audit` — Free

### Skill Name
```
Agent Context Audit
```

### Summary (198 chars)
```
If your agent ignores your CLAUDE.md, the file is usually too big, duplicated, stale or self-contradictory. This measures the context cost of your rules files and ranks exactly what to cut.
```

### Install prompts (put these on the left side of the form)

**Primary prompt — the one to show first:**
```
Use the agent-context-audit skill on this repo and show me the ranked cuts.
```

**When the agent feels like it ignores instructions:**
```
My agent keeps ignoring my rules file. Use the agent-context-audit skill, then
fix the top finding.
```

**As a CI gate:**
```
Use the agent-context-audit skill with --max-tokens 4000 --fail-over-budget and
set it up as a CI check.
```

### Compatibility
- [x] Universal SKILL.md Standard
- Note: `Requires Python 3.8+. Standard library only. Read-only — it never modifies your files.`

### Skill logo
`docs/marketplace/logos/agent-context-audit.png` — 512×512, verified at 96px.

### Full description
```
Instruction files are loaded on every single message. A 900-line CLAUDE.md is a tax you pay on every turn — and the duplicated, stale and contradictory parts of it actively make the agent worse, not just slower.

This skill finds the five failure modes that actually degrade agent behaviour and ranks the cuts by tokens recovered.

WHAT IT FLAGS

1. Bloat — procedures sitting in always-loaded context that should be on-demand skills
2. Duplication — the same rule in two files, which will eventually disagree
3. Staleness — dated facts older than the threshold, i.e. unverified facts the agent still trusts
4. Contradiction — near-identical lines with opposite prescriptions ("always test" vs "skip tests for small changes") that leave the agent a coin flip
5. Broken references — paths that point at files that no longer exist

It also catches absolute local paths like /home/you/... that are dead on every other machine.

WHAT YOU GET

- SKILL.md — the five failure modes, how to act on each, the target shape of a healthy setup
- scripts/audit.py — working auditor, Python 3.8+, standard library only, read-only
- references/interpreting-results.md — what each finding means, and the false positives to expect

USAGE

  python scripts/audit.py .
  python scripts/audit.py . --json
  python scripts/audit.py . --max-tokens 4000 --stale-days 30 --fail-over-budget

Output: a table of always-loaded versus on-demand context, then a ranked cut list with the savings per change.

WHY IT'S FREE

Because it is the best way to show how the rest of this framework works. Run it on your own repo, see what it finds, then decide whether the paid skills are worth your money.

LICENCE

MIT. Use it, fork it, ship it.

BEST FOR

Anyone whose agents feel like they are not reading the instructions, anyone whose rules file has grown past a screen, and anyone setting up agent rules for the first time.
```

### Demo — The request (86 chars)
```
My agent keeps ignoring my CLAUDE.md. Audit it and tell me what to cut.
```

### Demo — The result (1,470 chars)
```
AGENT CONTEXT AUDIT — acme-app
2026-10-27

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
      CLAUDE.md
      612 lines always loaded
   2.   ~410 tk  Delete duplicate rule
      AGENTS.md:34, CLAUDE.md:88
      run the full test suite before every commit
   3.   ~180 tk  Move procedures out to skills
      CLAUDE.md:112-189
      the deployment runbook

STALE FACTS (4)
  CLAUDE.md:201  dated 2026-06-02 (147d)
  CLAUDE.md:244  dated 2026-06-02 (147d)

BROKEN REFERENCES (3 across 3 targets)
  .claude/skills/deploy.md  (1x)
      CLAUDE.md:156
  docs/style-guide.md  (1x)
      CLAUDE.md:317

ABSOLUTE PATHS (1)
  CLAUDE.md:45  ->  /home/you/projects/web/.claude/skills/ui.md

NEXT: cut the largest row first. Move procedures to skills, delete what stopped
being true, and re-run until always-loaded fits the budget.

---

What this means for your setup:

- 2,900 of your 6,412 always-loaded tokens are a deployment runbook and a
  testing playbook. Both are useful. Neither is needed while fixing a bug.
  Move them to skills; the content survives, the per-turn cost goes to zero.
- CLAUDE.md:88 says "skip tests for small changes". AGENTS.md:34 says the
  opposite. That contradiction is why your agent's behaviour feels random.
- Two references point at files that no longer exist, so your agent has been
  searching the repo for them and finding nothing.
```

### Permissions
| Field | Value |
|---|---|
| Required tools & software | `Python 3.8+` |
| Read Files | ☑ |
| Terminal / Shell | ☑ |
| Write Files | ☐ |
| Internet Access | ☐ |
| Browser | ☐ |
| Environment Variables | ☐ |
| Needs access to secrets | No |
| File scopes | `**/AGENTS.md`, `**/CLAUDE.md`, `**/GEMINI.md`, `.ai/**`, `.claude/**`, `.cursor/**` |
| Notes (required) | `Read-only. Runs one local Python script (standard library only) that scans instruction files and prints a report. Writes nothing, makes no network calls, reads no secrets.` |

### FAQ
- **What does this skill do?** Measures the token cost of your agent instruction files and flags
  bloat, duplication, staleness, contradictions and broken references, ranked by tokens saved.
- **Does it edit my files?** No. It is read-only and prints a report.
- **Which agents?** Any — it reads AGENTS.md, CLAUDE.md, GEMINI.md, .cursorrules, .windsurfrules,
  Copilot instructions, .ai/ and .claude/skills/.
- **Why is it free?** Because it is the fastest way to show whether the paid skills are useful
  to you.

---

# D. Before you press "Submit for Review"

- [ ] The zip is the one from `skills-market/dist/` — folder at root, `SKILL.md` inside,
      `LICENSE.txt` included
- [ ] Logo is the ready-made 512×512 from `docs/marketplace/logos/` — not the raw generation
- [ ] Install prompt is filled in on the left side (the form requires a demo request there)
- [ ] Skill Name under 40 characters (the card truncates past that)
- [ ] Summary is one sentence, no markdown, under 370
- [ ] Demo result is **real output**, not a description of output
- [ ] `Universal SKILL.md Standard` checked on all three
- [ ] Permissions reflect reality — unticked what is not needed; the notes say "no secrets"
      where true
- [ ] FAQ answers the licence question without a follow-up email
- [ ] Documentation link points at the repo docs, not a personal drive
- [ ] Price set to **$5 / $5 / Free**, one-time (see `pricing.md` — $5 is the lowest price that pays out on a single sale)
- [ ] The listing never claims "zero hallucinations", "guaranteed", or "mathematically" anything

Review time is quoted at 24–48 hours. If a listing is rejected, it is almost always the zip
structure or a permission declaration that does not match what the skill actually does — fix
that first, not the copy.

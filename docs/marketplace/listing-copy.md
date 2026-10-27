# Agensi listing copy — ready to paste

Each block is: card copy (what the store shows), long description, tags, price, then the
questions buyers will ask. Keep card copy under ~160 characters — that is what actually shows
in search results.

The SKILL.md `description` field is deliberately *different* from the card copy: that one is
read by the agent to decide when to trigger, this one is read by a human deciding to click.

---

## 1. agent-memory-os — $5

**Title (≤60 chars)**

```
Agent Memory OS — shared context for every coding agent
```

**Card subtitle (≤160 chars)**

```
Drop a .ai/ folder into any repo and Cursor, Claude Code, Copilot and Gemini all work from the same memory. No more re-explaining your codebase.
```

**Long description**

```
Your agent forgets everything between sessions — and completely when you switch tools. You
re-explain the stack, re-list the conventions, re-read the same files. Then you open a different
agent and do it again.

Agent Memory OS installs a small shared memory layer in the repository itself: five plain
markdown files in .ai/ that every agent reads before it works, and updates before it stops.

WHAT IT INSTALLS

  .ai/context.md        what the project is, the stack, what is out of scope
  .ai/architecture.md   layers, boundaries, module map, external services
  .ai/decisions.md      append-only log of choices that are expensive to undo
  .ai/memory.md         conventions, gotchas, module knowledge
  .ai/session.md        current state and the handoff record between agents

Plus the boot block for your rules file (AGENTS.md, CLAUDE.md, .cursorrules — instructions for
all three) and five starter templates.

WHY THIS ISN'T JUST "WRITE A CLAUDE.MD"

Three mechanisms do the work:

1. An init-proof line. The agent's first output must be `Init Complete: Read Session [Yes]…`.
   If it skipped the bootstrap, you see it in the transcript instead of finding out three
   hours later.

2. A verify-by command in every handoff. Work moves between agents only with the exact command
   that proves the state is real. An agent never builds on an unverified handoff.

3. One home per fact. A rule that lives in two files eventually contradicts itself; when it
   does, your agent follows whichever copy it read last, so behaviour changes at random.

WHAT YOU GET

- SKILL.md — full install procedure, boot block, file triggers, search-order ladder,
  verification checklist, troubleshooting for the 5 failures that actually happen
- references/handoff.md — handoff schema, resume procedure, multi-agent routing, conflict cases
- references/memory-rules.md — what belongs in which file, freshness rules, pruning, migration
  for existing repos and monorepos
- assets/ — five starter files, ready to fill in

WORKS WITH

Claude Code, Cursor, Copilot, Gemini CLI, Windsurf, Codex, OpenCode and any agent that can read
and write files. No dependencies, no daemon, no network access, no build step.

LICENCE

The OmniAgent-OS repository is MIT. This packaged skill is licensed to you for use in unlimited
projects, including client work. It may not be resold or redistributed.

BEST FOR

Teams and solo devs running more than one agent on one repo, long-running projects, and anyone
who has watched an agent confidently break something a previous agent had already fixed.

NOT FOR

Throwaway scripts, or repos small enough that an agent can read the whole thing in one pass.
```

**Tags:** `context-management`, `multi-agent`, `claude-code`, `cursor`, `copilot`, `memory`,
`agents-md`, `developer-workflow`

**Requirements:** any repo with git. No install step beyond adding files.

---

## 2. production-readiness-audit — $5

**Title (≤60 chars)**

```
Production Readiness Audit for AI-Written Codebases
```

**Card subtitle (≤160 chars)**

```
One ranked, deduplicated pre-launch audit across security, billing, a11y, performance, tests, SEO and scale. Every finding cites a file and a line.
```

**Long description**

```
Most audits produce a wall of generic advice. This one produces a short, ranked list of things
that are actually wrong in your repository, each with a file, a line, and a fix.

It was built for the specific problem of code that was largely written by agents: code that
looks right, compiles, and is quietly not connected to anything.

THE RULE THAT MAKES IT USEFUL

No finding without a file and a line. If it can't be pointed at in the code, it is not a
finding — it goes in a separate "unverified" section or nowhere at all. No checklist theatre,
no padding to look thorough, no reporting the same bug five times under five headings.

FOUR PASSES, ORDERED BY WHAT BREAKS YOU

1. Money and access — auth bypass, secrets in bundles, price computed client-side, forged
   webhooks, trial logic that grants paid access. Anything real here is CRITICAL.
2. Data and failure — partial writes, retries without idempotency, lost uploads, stale caches,
   duplicate state, errors swallowed by an empty catch.
3. Users and interface — keyboard traps, contrast failures, unlabelled controls, N+1 queries on
   hot paths, untested critical paths.
4. Growth and durability — missing or duplicate titles, sitemaps listing 404s, unindexed foreign
   keys, races between writers, dead abstractions left behind by a previous agent.

Output is a verdict (NOT READY / READY WITH FIXES / READY), blockers first, then should-fix,
then worth-doing — plus a "what is already good" section with evidence, which is what makes the
rest of the report credible.

WHAT YOU GET

- SKILL.md — operating rules, the four passes, report format, severity definitions, fix mode
- 14 reference files (2,500 lines): security, SaaS billing logic, error recovery, state
  management, observability, accessibility, performance, testing, SEO metadata, SEO
  crawlability, scalability, bug hunting, AI code audit, engineering standards

Each reference loads only when its pass runs, so a 2,500-line audit costs you a fraction of that
in context.

FIX MODE

After the report, ask for fixes and it applies them in severity order — one finding at a time,
running your build, typecheck, lint and tests after each, and stopping to ask before anything
that touches a schema, an API contract, or a dependency.

WORKS WITH

Any language, any framework. It reads the manifest and entry points first and audits what is
actually there, rather than assuming a stack.

BEST FOR

Pre-launch checks, pre-funding and enterprise security reviews, and any repo where an agent
wrote a large share of the code.
```

**Tags:** `code-audit`, `security`, `accessibility`, `testing`, `seo`, `production-readiness`,
`code-review`, `ai-code`

---

## 3. agent-context-audit — Free

**Title (≤60 chars)**

```
Agent Context Audit — fix rules your agent ignores
```

**Card subtitle (≤160 chars)**

```
If your agent ignores your CLAUDE.md, the file is usually too big, duplicated, stale or self-contradictory. This measures the cost and shows what to cut.
```

**Long description**

```
Instruction files are loaded on every single message. A 900-line CLAUDE.md is a tax you pay on
every turn — and the duplicated, stale and contradictory parts of it actively make the agent
worse, not just slower.

This skill finds the five failure modes that actually degrade agent behaviour and ranks the cuts
by tokens recovered.

WHAT IT FLAGS

1. Bloat — procedures sitting in always-loaded context that should be on-demand skills
2. Duplication — the same rule in two files, which will eventually disagree
3. Staleness — dated facts older than the threshold, i.e. unverified facts the agent still trusts
4. Contradiction — near-identical lines with opposite prescriptions ("always test" vs "skip
   tests for small changes") that leave the agent a coin flip
5. Broken references — paths that point at files that no longer exist

It also catches absolute local paths like /home/you/... that are dead on every other machine.

WHAT YOU GET

- SKILL.md — the five failure modes, how to act on each, target shape of a healthy setup
- scripts/audit.py — working auditor, Python 3.8+, standard library only, read-only
- references/interpreting-results.md — what each finding means and the false positives to expect

USAGE

  python scripts/audit.py .
  python scripts/audit.py . --json
  python scripts/audit.py . --max-tokens 4000 --stale-days 30 --fail-over-budget

Output: a table of always-loaded versus on-demand context, then a ranked cut list with the
savings per change.

WHY IT'S FREE

Because it is the best way to show you how this works. Run it on your own repo, see what it
finds, decide whether the rest is worth your money.

BEST FOR

Anyone whose agents feel like they are not reading the instructions, anyone whose rules file has
grown past a screen, and anyone setting up agent rules for the first time.
```

**Tags:** `context-management`, `claude-code`, `cursor`, `agents-md`, `debugging`,
`prompt-engineering`, `free`

---

## 4. Bundle — not recommended at this price (kept for reference)

**Card subtitle**

```
The two halves of a working agent setup: give every agent the same memory, then audit what the last one shipped.
```

**Long description**

```
Agent Memory OS keeps context from being lost between sessions and tools.
Production Readiness Audit finds what the agents got wrong before you ship.

Skip the bundle at $5 per skill: it saves cents, and it is one more listing to maintain.

Start with the memory layer — it makes every later audit cheaper, because the audit begins with
context instead of rediscovery.
```

---

## Pricing notes

- $19–29 is the impulse band on this marketplace; the listings visible on Agensi cluster at
  $2.99–$29.99, with one flagship at $29.99.
- Undercutting hard hurts you: at $9 you need 3× the volume for the same money, and the low
  price signals "prompt dump" rather than "protocol".
- The free listing is the growth engine. Do not skip it, and do not hide it behind the paid ones.
- Run one time-boxed discount on the flagship after week 2 to measure price sensitivity with a
  real baseline rather than a guess.

---

## Questions buyers will ask — answer them in the listing, not in DMs

**"Is this just a CLAUDE.md I could write myself?"**
It is a protocol with enforcement: an init-proof line, a verify-by command per handoff, and
ownership rules that stop two files disagreeing. Writing it yourself is possible; consistently
writing it correctly, and keeping it correct for months, is the part people fail.

**"Does it work with <tool>?"**
Any agent that can read and write files. Install instructions cover AGENTS.md, CLAUDE.md and
.cursorrules.

**"Will it bloat my context?"**
Always-loaded rules are ~500–900 tokens. Everything else loads only when triggered.

**"What do I actually receive?"**
The skill text loads in your agent through Agensi. Runs inside your agent and updates
automatically; nothing to download or maintain.

**"Refunds?"**
Agensi handles refunds and taxes. Do not promise more than they do.

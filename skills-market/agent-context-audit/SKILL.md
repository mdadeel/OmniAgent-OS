---
name: agent-context-audit
description: Audit the instruction files that steer coding agents (AGENTS.md, CLAUDE.md, .cursorrules, copilot-instructions, .ai/, .claude/skills) for token cost, duplication, contradictions, stale facts, broken file references and absolute paths. Produces a ranked trim list showing what to delete, merge or move out of always-loaded context, with the estimated context saved per change. Use when an agent ignores instructions, when a rules file has grown large, when setup feels slow or expensive, or when the user says "audit my CLAUDE.md", "my agent ignores my rules", "context bloat", "why is my agent forgetting", or "clean up my agent config".
license: MIT
compatibility: Requires Python 3.8+. Read-only; makes no changes without --apply-less flag. No network access.
metadata:
  author: Shahnawas
  support: https://github.com/mdadeel/OmniAgent-OS
  version: "1.0.0"
  category: agent-workflows
---

# Agent Context Audit

Instruction files are loaded on **every** message. A 900-line `CLAUDE.md` is a tax paid on
every turn of every session — and the parts that are duplicated, stale, or contradictory
actively make the agent worse, not just slower.

This skill measures the tax and shows the cut.

---

## What it does

1. Finds every file that a coding agent would load, across tools and formats.
2. Estimates the context cost of each one.
3. Flags the five failure modes that actually degrade agent behaviour.
4. Ranks recommended cuts by tokens saved, biggest first.

---

## Run it

From the repository root:

```bash
python scripts/audit.py .
```

Options:

```bash
python scripts/audit.py . --json        # machine-readable output
python scripts/audit.py . --max-tokens 4000   # budget for always-loaded files
python scripts/audit.py . --stale-days 30     # age threshold for stale facts
```

No dependencies. Read-only — the script never modifies your files.

---

## Files it looks for

| Pattern | Tool |
|---|---|
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | Most agents, Claude Code, Gemini CLI |
| `.cursorrules`, `.cursor/rules/**` | Cursor |
| `.windsurfrules`, `.windsurf/rules/**` | Windsurf |
| `.github/copilot-instructions.md` | GitHub Copilot |
| `.ai/**/*.md` | Shared memory layers |
| `.claude/skills/**/SKILL.md` | Claude Code skills |

---

## The five failure modes

### 1. Bloat — instructions that are always loaded and rarely needed

A file loaded on every turn should hold only what applies to every task. Procedures,
checklists, and domain playbooks belong in skills or referenced files that load on demand.

### 2. Duplication — the same rule in two places

Two copies of a convention will eventually disagree. When they do, the agent follows
whichever it read last, so behaviour changes at random.

### 3. Staleness — facts that were true last quarter

A dated claim older than 30 days is unverified. A stale fact is worse than a missing one,
because the agent trusts it.

### 4. Contradiction — two rules that cannot both be followed

"Always add tests" in one file and "ship fast, skip tests for small changes" in another
gives the agent a coin flip. The audit flags near-duplicate lines that differ in
prescriptive language (`always`/`never`/`must`/`avoid`).

### 5. Broken references — paths that no longer exist

`See .claude/skills/deploy.md` when the file was deleted sends the agent hunting through
the repo, burning context to discover nothing is there.

---

## Report format

```
AGENT CONTEXT AUDIT — <repo>
Always-loaded: 3,410 tokens across 2 files (budget 4,000)  [over by 0]
On-demand:     18 skills, 41,200 tokens total, not loaded until triggered

## Ranked cuts
| # | Savings | Action | Location |
|---|---------|--------|----------|
| 1 |  ~780 tk | Move the deployment playbook to a skill | CLAUDE.md:112-189 |
| 2 |  ~410 tk | Delete duplicate test rule | AGENTS.md:34 vs CLAUDE.md:88 |
...

## Stale facts
## Contradictions
## Broken references
## Absolute paths
```

Every row answers: how much context does this free, and what exactly do I touch.

---

## How to act on the report

1. **Cut the largest row first.** Context savings compound on every turn; there is no
   reason to start small.
2. **Move, do not delete, procedural content.** A deployment runbook is valuable — it just
   does not belong in an always-loaded file. Move it to a skill or a referenced doc.
3. **Delete, do not move, anything that stopped being true.**
4. **Resolve contradictions by choosing.** Never keep both and add "use judgement" — that
   is how the coin flip survives.
5. **Re-run until the always-loaded set fits the budget.** A typical good target is under
   1,500 tokens for always-loaded rules, with everything else on demand.

---

## Reference

`references/interpreting-results.md` — what each finding means, false positives, and the
target shape of a well-structured instruction set.

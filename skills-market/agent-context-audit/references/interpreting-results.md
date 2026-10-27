# Interpreting the results

What each finding means, when it is a false positive, and what a healthy instruction set
looks like.

---

## The numbers

**Always-loaded tokens** — the cost paid on every single turn. Files here are the root
rules file (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `copilot-instructions.md`), the
`.ai/` context and architecture files, and any always-on rules directory.

This is the only number that matters for latency and cost. Everything else is amortised.

**On-demand tokens** — skills and referenced docs. These cost nothing until a trigger
fires, so a large total here is fine. A skill of 900 lines is only a problem if its
description fires on tasks that do not need it.

**Budget guidance**

| Project size | Always-loaded target |
|---|---|
| Small (< 20k LOC) | 600–1,200 tokens |
| Medium | 1,200–2,500 tokens |
| Large / monorepo | 2,500–4,000 tokens, split by nested rules files |

Above 4,000 tokens of always-loaded rules, most models start losing fidelity on the middle
of the instruction set — instructions get skipped, not obeyed.

---

## False positives to expect

**Duplicate detection.** Boilerplate that legitimately repeats, such as a licence header or
a standard "run the tests before committing" line in two different files. If both copies are
identical and neither will change, joining them into one file is still an improvement —
fewer places to update, one source of truth.

**Contradiction detection.** The heuristic compares lines with high word overlap and
opposite prescriptive words, so it will fire on legitimate pairs such as "never commit
secrets" vs "always check for secrets first". Read the pair before acting; the point is the
review, not the verdict.

**Broken references.** Only path-like references are checked — anything containing a slash
and a known file extension. Bare filenames and directory hints are skipped on purpose,
because they usually describe files to look for in the target project rather than links.

A reference can be broken for a good reason: the file is generated at build time, or it is
gitignored session state. Both are worth a one-line note in the file so the next audit does
not re-flag it.

**Stale facts.** A date line older than the threshold means "unverified", not "wrong". A
stable architectural fact can be verified once and left alone for a year — the fix is to
re-confirm and update the date, not to delete the fact.

---

## What a good instruction set looks like

```
Always loaded (~800 tokens)
├── AGENTS.md          identity, 5 rules, the boot sequence, pointers
└── .ai/context.md     what the project is and what is out of scope

Loaded per session (~1,500 tokens)
├── .ai/session.md     current state and handoff record
├── .ai/memory.md      conventions and gotchas
└── .ai/architecture.md boundaries and module map

Loaded on trigger (varies)
├── .claude/skills/    one skill per job
└── references/        deep detail, one level deep
```

Three properties distinguish this from a rules file that has gone feral:

1. **Every always-loaded line applies to every task.** If a line only matters for
   deployment, it belongs in a deployment skill.
2. **Procedures are on demand.** Multi-step playbooks are the single largest source of
   bloat, and the least useful thing to load while writing a bug fix.
3. **One home per fact.** No rule appears twice, so no rule can drift apart from itself.

---

## Acting on the report

Cut in this order, because each step removes the most tokens for the least risk:

1. **Delete what stopped being true.** Free, immediate, strictly improves agent behaviour.
2. **Delete exact duplicates.** Keep the copy in the file that owns the topic.
3. **Move procedures to skills.** The content survives; the always-loaded cost goes to zero.
4. **Fix broken references.** Small win, but it stops an agent from hunting for files that
   do not exist.
5. **Resolve contradictions.** Highest behavioural impact, needs a decision from a human.

Re-run after each pass. The second run usually finds the duplicates that the first pass
created when content moved.

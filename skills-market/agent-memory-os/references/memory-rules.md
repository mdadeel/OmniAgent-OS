# Memory Rules

What goes where, and how to keep it from rotting.

---

## Ownership matrix

| File | Holds | Never holds | Changed when |
|---|---|---|---|
| `context.md` | What the project is, who it serves, stack, scope, key links | Conventions, gotchas, history | Scope, stack, or priority shifts |
| `architecture.md` | Boundaries, layers, data flow, module map, external services | Implementation detail, task state | A boundary, dependency, or module changes |
| `decisions.md` | Append-only record of expensive-to-reverse choices, with reasons | Reversible preferences, meeting notes | A hard-to-reverse decision is made |
| `memory.md` | Conventions, patterns, gotchas, per-module knowledge, known issues | Anything the code makes obvious | A task produced a durable lesson |
| `session.md` | Current state, plan, handoff record | Conventions, architecture | Every task start and end |

**The test for a fact:** would a competent engineer arriving cold get this wrong without
being told? If no, it does not belong in the memory layer. Documenting the obvious is how
these systems die — the files bloat, nobody reads them, and they go stale together.

---

## Where a given fact goes

| Fact | Home |
|---|---|
| "Every query goes through `db.query()`, never the client directly" | `memory.md` → Conventions |
| "Money is integer cents everywhere; never floats" | `memory.md` → Conventions (and it is a decision: also log an ADR) |
| "`billing/` owns all plan logic; the API layer never computes prices" | `architecture.md` → Boundaries |
| "We chose Postgres over SQLite because of concurrent writers" | `decisions.md` |
| "`npm run test:e2e` is flaky on cold caches" | `memory.md` → Known issues |
| "Migration 0042 is applied to staging only" | `session.md` → State |
| "The client wants dark mode by Q3" | `session.md` → Plan |

---

## Granularity rule

One fact, one line, in one place. If the same convention appears in two files, the next
agent to update it will update one of them, and the system will start contradicting itself.

When you find a duplicate: keep the copy in the file that owns it, replace the other with a
one-line pointer (`See memory.md → Conventions`), and note the dedupe in `session.md`.

---

## Freshness

Every non-trivial section in `memory.md` carries:

```markdown
*Last Updated:* 2026-03-14 · *Confidence:* FACT · *Verified By:* Claude Code
```

- **FACT** — verified against the code in this session.
- **INFERENCE** — reasoned from evidence, not confirmed.
- **UNKNOWN** — recorded but unverified. Say so plainly; do not upgrade it by silence.

Staleness thresholds:

| Age | Action |
|---|---|
| < 7 days | Trust it. Do not re-verify — that is wasted work. |
| 7–30 days | Verify only the sections the current task depends on. |
| > 30 days, or the code changed since | Re-verify before relying on it. Mark `UNKNOWN` until you do. |
| Code contradicts it | The code is right. Fix the entry immediately. |

Verification per section:

| Section | How to check |
|---|---|
| Project summary | README, manifest file, entry point |
| Architecture | Directory tree, key config, imports at the boundaries |
| Conventions | Sample 5–10 files; does the code actually follow the stated rule? |
| Patterns | Does the referenced implementation still exist and match? |
| Modules | Entry points, exports, dependency edges |
| Known issues | Is it still reproducible? |
| Technical debt | Does the debt still exist, or was it paid down? |

---

## Pruning

`memory.md` past ~400 lines has stopped being memory and become an archive. Prune:

1. **Delete what the code states clearly.** If the types say it, the file does not need to.
2. **Delete what stopped being true.** Stale knowledge is worse than missing knowledge,
   because agents trust it and act on it.
3. **Collapse history into the decision log.** "We used to use X" belongs in `decisions.md`
   as a superseded entry, not in `memory.md` as narrative.
4. **Push module detail outward.** Per-module knowledge for a large module belongs next to
   that module (`src/billing/README.md`), loaded only when the agent works there.

---

## Conventions section — what earns a line

Worth recording:

- Rules the code cannot enforce and a linter does not catch.
- Choices that are surprising but deliberate ("we deliberately do not use an ORM here").
- Naming or placement rules that are not obvious from one example.
- Anything a previous agent has already gotten wrong once.

Not worth recording:

- Standard language idioms.
- Anything a type checker, linter, or formatter already enforces.
- Aspirational rules nobody follows. If the code does not do it, either fix the code or
  delete the rule — do not keep a rule that lies.

---

## Migration notes

**Adopting into an existing repo:** do not attempt a complete historical memory on day one.
Seed `context.md` and `architecture.md` from the code, put 5–10 real conventions into
`memory.md`, leave `decisions.md` empty with the template intact, and let it fill in as
work happens. A big upfront dump will be wrong within a week.

**Splitting a monorepo:** keep one `.ai/` at the repo root for shared rules and boundaries;
give each package its own `.ai/context.md` only when it has knowledge that would be wrong
if applied to its siblings.

**Multiple tools, one repo:** exactly one rules file is authoritative. Everything else
points at it in one line. Two authoritative rule files drift within a week and the agent
follows whichever it read first — which means behaviour changes at random.

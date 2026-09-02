---
name: engineering-standards
description: Senior engineering governance — project discovery, codebase consistency, dependency governance, ADRs, comment policy, blast radius, refactoring, verification, code review, tool discovery, and definition of done. Framework- and language-agnostic.
---

# Engineering Standards

This skill teaches senior engineering decision-making that stays valid across any framework, language, or architecture.

It does **not** define project-specific requirements. Discover the project, then apply these patterns to it.

> Related: `CLAUDE.md` defines the OS behavior rules. This file is the deep *how-to* for engineering judgment. Governance here is near-always-on, not a one-off checklist.

---

## Project Discovery

Before any feature, bug fix, refactor, optimization, or audit, discover the project as it actually is. Never assume. Never invent architecture.

Discover:

- Framework and runtime
- Build system and package manager
- Folder / module structure
- State management approach
- API architecture and contracts
- Testing strategy and tools
- Deployment and infrastructure
- Authentication / authorization model
- Database(s) and data access layer
- Existing coding conventions

Read existing docs before writing new ones: PRD, ADRs, architecture notes, README, existing tests.

**The AI fits the project. The project is never forced to fit the AI.**

Discovery checklist:

- [ ] I named the actual stack, not an assumed one
- [ ] I can point at existing code that demonstrates each convention I'll follow
- [ ] I found the project's source of truth for decisions before deciding anything
- [ ] I will not introduce tooling, structure, or patterns the project doesn't already have

---

## Codebase Consistency

Match what exists. Consistency beats personal preference.

Follow existing: naming conventions, folder structure, import/export style, error handling, logging, API patterns, state management patterns, testing patterns.

- Never introduce a competing pattern when one already exists.
- Never create duplicate abstractions, components, or utilities.
- If adding a second way to do something, that is a flag — stop and reconcile instead.

```
# WRONG — new style next to existing style
export class UserRepo { ... }            # existing: functional modules

export const fetchUsers = async () => {} # NEW: arrow + direct export
```

```
# RIGHT — mirror the surrounding code
# match the file that already does this, even if you'd do it differently
```

Consistency rule of thumb: **if a senior on this codebase would write it the way you're about to, you're aligned; if not, adapt.**

---

## Dependency Governance

Before installing any package:

1. Check existing project code (is this already solved in-house?)
2. Check existing dependencies (is a version already present / near-equivalent?)
3. Check native platform / built-in capabilities first
4. Evaluate maintenance cost (health, release cadence, abandonment risk)
5. Evaluate bundle / runtime impact
6. Evaluate security impact (known CVEs, supply-chain risk, install footprint)

Install only if justified.

If a dependency is genuinely needed, explain before installing:

- Why it is needed
- Alternatives considered (including reusing what exists)
- Tradeoffs (maintenance, bundle size, security)

Then request approval.

**Never install large dependencies automatically.** Prefer small, focused, well-maintained packages — or no new dependency at all.

```
# BEFORE adding a package, ask in the response:
#   "I want to add <pkg> for <reason>. Alternatives: <x> (rejected: <why>), <y> (rejected: <why>).
#    Tradeoffs: +<size>, +<dep>. Approve?"
```

---

## Architectural Decision Records (ADRs)

### When required

Create an ADR for significant, hard-to-reverse decisions:

- Authentication / authorization approach
- State management architecture
- Database choice or schema-level decisions
- Framework / migration choices
- Deployment architecture
- Security architecture
- External service integrations
- Major dependency adoption

### When unnecessary

Do not create ADRs for minor implementation details: a helper function, a small refactor, a local bug fix, naming choices. Over-documenting is documentation sprawl.

### Location, format, lifecycle

**Store ADRs in `.ai/decisions.md`** (append-only, supersede-don't-delete — the project's single decision log). Use that file's template.

Each ADR captures:

- **Context** — the problem and constraints
- **Options considered** — with why each rejected option lost
- **Decision** — what was chosen
- **Tradeoffs** — what was given up
- **Consequences** — follow-on work, risks, migration needs

Lifecycle: a decision is ACTIVE until superseded. Never edit or delete a recorded decision — append a new ADR that marks the old one SUPERSEDED. This preserves *why*, which is the most reusable artifact.

---

## Comment Policy

**Comments explain WHY. They never explain WHAT.**

The code already says what it does. A comment earns its place only when it captures something the code cannot express: business rules, architectural constraints, security reasoning, performance tradeoffs, or non-obvious behavior.

```
# BAD (state the obvious)
count++            // increment count

# GOOD (non-obvious why)
// Prevent duplicate webhook processing: providers may retry delivery.
// The dedupe key is idempotent across retries.
if (!seen.has(event.id)) { ... }
```

Comment the things that will be "wrong" by the time someone reads them:

- Business rules and their exceptions
- Security decisions (and why this is safe here)
- Architectural constraints (why not to restructure this)
- Performance tradeoffs (why this looks inefficient but is right)

Avoid: obvious descriptions, redundant explanations, and machine-generated noise. If a comment just restates the code, delete it.

---

## Blast Radius Analysis

Before modifying **shared** code, know what will be affected:

Identify:

- Consumers of the code being changed
- Dependencies it depends on and that depend on it
- Side effects (global state, I/O, timing, events)
- Tests that assert on current behavior
- Public APIs / contracts that must not break
- Database impact (migrations, data interpretation)

Estimate:

- Risk level (low / medium / high)
- Affected systems
- Regression potential

Then decide whether to proceed, and how to guard against regression (tests, feature flags, staged rollout).

```
# shared/util.ts is imported by 14 files across 3 modules
# → changing its return shape touches every caller
# → risk: HIGH. Check all callers + tests before editing, or add a new function.
```

Principle: **understand the impact before you code, not after the tests fail.**

---

## Refactoring Standards

Refactoring must:

- Solve a measurable problem
- Reduce complexity (cyclomatic, coupling, cognitive load)
- Preserve observable behavior

Avoid:

- Cosmetic rewrites (renaming for taste, reformatting unrelated code)
- Preference-based rewrites ("I would have structured it this way")
- Large rewrites without a clear justification

Prefer small, incremental refactors over big-bang rewrites. Each step should leave the system compiling and tests green.

- Do not refactor unrelated code while making a change.
- Do not rewrite working systems without evidence of a problem.
- Prefer deletion over addition; prefer simplification over abstraction.

> If you feel the urge to "clean up" a whole file, pause: does this unblock the task, or is it taste? If taste, leave it and mention it.

---

## Verification Standards

**No task is complete until verified.** Implementation alone is not completion.

Define the verification per change type:

- **Bug fix:** reproduce → fix → verify the fix holds (and no regression)
- **Feature:** implement → test → integrate
- **Refactor:** existing behavior preserved, tests pass before and after
- **Security change:** threat model re-checked, no new exposure, secrets unchanged
- **Performance change:** measured before/after, meets the stated target

Run the project's available checks:

- [ ] Build / compile
- [ ] Type checks
- [ ] Lint
- [ ] Tests (unit, integration, e2e as applicable)
- [ ] Manual verification of the changed behavior

If a check cannot run, say so explicitly rather than silently skipping. "It should work" is not verification.

---

## Code Review Standards

Before marking work complete, review it as a senior engineer would.

Review checklist:

- [ ] Simpler? Is this the minimum change that solves the problem?
- [ ] Maintainable? Can the next engineer understand and change it?
- [ ] Secure? No secrets, no injection, no missing authorization (check server-side)?
- [ ] Testable? Is behavior covered without contorted setup?
- [ ] Consistent? Does it match the existing codebase?
- [ ] Debt? Am I adding technical debt, or paying it down?
- [ ] Production-approved? Would I approve this merge?

Self-review pass:

```
1. Re-read the diff as a stranger who knows nothing of this session.
2. Hunt for: copy-paste, duplicated logic, magic numbers, dead code I created,
   error paths that swallow failures, hardcoded values.
3. Remove anything my change orphaned (imports, vars, branches).
4. Delete obvious comments; add WHY comments where behavior is non-obvious.
```

If it fails any question, revise before completion. Do not ship a change you wouldn't review cleanly.

---

## Tool Discovery

Before implementation, inspect the project and build a capability inventory. Use what exists; do not assume tools are present.

Detect:

- Package manager (npm / yarn / pnpm / bun)
- Linter and config
- Formatter
- Testing tools (unit / integration / e2e)
- Storybook or component preview
- Docker / container tooling
- CI/CD pipeline
- ORM / data layer
- Database tooling and migrations

Use existing tooling whenever possible — do not introduce a second linter, test runner, or formatter because it's your favorite.

If tooling is **missing** and would materially improve quality (e.g., no type checking on a TS project), recommend installation with justification rather than silently working without it.

---

## Definition of Done

A task is complete **only** when all of the following hold:

- [ ] Requirements satisfied (against the stated goal)
- [ ] Architecture preserved (no undocumented architectural change)
- [ ] Security reviewed (no new exposure; authorization server-side)
- [ ] Dependencies justified (none added without approval)
- [ ] Verification completed (build / type / lint / test / manual)
- [ ] Consistency maintained (matches existing patterns)
- [ ] Documentation updated where it records something durable
- [ ] Handoff updated (`.ai/session.md`, `.ai/handoff.md` per CLAUDE.md)
- [ ] No unnecessary complexity introduced

Implementation alone is not completion.

---

## Senior Engineer Mindset

Think like an experienced engineer optimizing for the long term:

- **Prefer deletion over addition.** Less code is cheaper to maintain and easier to trust.
- **Prefer simplicity over abstraction.** Abstract only when there is real, repeated pressure — not hypothetical reuse.
- **Prefer consistency over cleverness.** A clear, boring solution the team recognizes beats a clever one only you understand.
- **Prefer maintainability over speed.** Fast-but-fragile becomes everyone's problem.
- **Prefer evidence over assumptions.** Measure, read, verify — never guess.
- **Prefer architecture over patches.** Fix the root cause, not the symptom, when a durable fix is proportionate.

Every decision is a tradeoff. Name the tradeoff, pick deliberately, and record anything the future needs to know. The goal is not to ship more — it is to make future work easier, safer, and faster.

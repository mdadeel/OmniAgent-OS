---
name: agent-memory-os
description: Give every coding agent on a repo one shared, persistent memory layer so Cursor, Claude Code, Gemini CLI, Copilot, Codex, Windsurf and OpenCode all work from the same context. Installs a small .ai/ knowledge directory (context, architecture, decisions, memory, session), enforces a read-before-work and write-after-work protocol, and carries work-in-progress between agents through explicit handoff records. Use when a user wants agents to stop re-learning a codebase, when switching between AI tools mid-task, when setting up agent rules for a new or existing project, or when the user says "shared memory", "agent memory", "context loss", "handoff", "CLAUDE.md setup", "stop my agents forgetting", or "multi-agent workflow".
license: Proprietary (commercial licence in LICENSE.txt)
compatibility: Any repository with a filesystem and git. Works with any agent that can read and write files. No dependencies, no network access, no build step.
metadata:
  author: Shahnawas
  support: https://github.com/mdadeel/OmniAgent-OS
  version: "1.0.0"
  category: agent-workflows
---

# Agent Memory OS

Coding agents forget everything between sessions and between tools. You re-explain the
stack, re-list the conventions, re-discover the module layout, and re-read files the last
agent already understood. This skill installs a **shared memory layer** in the repository
itself, so knowledge accumulates across sessions and across agents instead of resetting.

The layer is five plain markdown files under `.ai/`. No database, no daemon, no sync
service. If an agent can read a file, it can use this.

```
project/
├── AGENTS.md            # behaviour rules (thin, stable)
└── .ai/
    ├── context.md       # what this project is, scope, stack, links
    ├── architecture.md  # boundaries, data flow, module map
    ├── decisions.md     # append-only decision log
    ├── memory.md        # conventions, gotchas, module knowledge
    └── session.md       # current state + handoff record
```

**Why the split:** rules (how to behave) change rarely and apply everywhere; knowledge
(what is true) changes constantly and applies selectively. Mixing them is what makes a
single giant instruction file expensive and stale at the same time.

---

## When to use

Use when any of these are true:

- The user works with more than one agent on the same repo.
- The user complains about repeating context, or about an agent "forgetting".
- Work spans multiple sessions and the state lives only in the user's head.
- A new agent or tool is being introduced to an existing project.
- The repo has grown past the point where an agent can hold the important parts at once.

Do **not** use for: one-off scripts, throwaway repos, or tasks where the whole codebase
fits in a single read and will never be revisited.

---

## Install

Work through these steps once per repository. Check before creating — never overwrite
what already exists.

### Step 1 — Detect existing state

Read, if present: `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `.cursor/rules/`,
`.github/copilot-instructions.md`, `.windsurfrules`, `GEMINI.md`, and any `.ai/` directory.
Note what already holds behaviour rules. **Amend that file. Do not create a competing one.**

### Step 2 — Create the memory layer

Create `.ai/` with the five files. Templates are bundled:

- `assets/context.template.md`
- `assets/architecture.template.md`
- `assets/decisions.template.md`
- `assets/memory.template.md`
- `assets/session.template.md`

Fill each one **from the repository itself** — never invent content. Read `package.json`,
`pyproject.toml`, `go.mod`, `Cargo.toml`, the directory tree, the README, the CI config,
and the entry points. Anything you cannot verify stays as an explicit `UNKNOWN` line.
A template with honest blanks beats a file with confident fiction.

Cap `context.md` at roughly 300 words. It is loaded on nearly every task; it must stay cheap.

### Step 3 — Add the boot block

Append to the existing rules file (or create `AGENTS.md` if none exists):

```markdown
## START OF EVERY SESSION (in order, no skipping)

1. Read `.ai/session.md`   — what happened last, what is pending
2. Read `.ai/memory.md`    — conventions and known gotchas
3. Read `.ai/context.md`   — scope and stack
4. Read `.ai/architecture.md` — boundaries and module map
5. Read `.ai/decisions.md` — only if this task touches a recorded decision

First output line, verbatim:
Init Complete: Read Session [Yes/No], Memory [Yes/No], Context [Yes/No], Architecture [Yes/No], Decisions [N/A or Yes/No]

## END OF EVERY TASK

1. Update `.ai/session.md` — completed, pending, files touched, risks
2. Update `.ai/memory.md` — only sections your change invalidated
3. Append to `.ai/decisions.md` — only for decisions that are expensive to reverse

Code is truth. If docs disagree with the code, the code wins: flag the conflict, fix the
`.ai/` file, then continue.
```

The init-proof line is not decoration. It makes skipping the bootstrap **visible in the
transcript** instead of silently invisible. Keep it short and keep it verbatim.

### Step 4 — Verify

Run the checks in **Verification** at the bottom of this skill before declaring the install
done. A half-installed memory layer is worse than none: the next agent trusts files that
are empty or wrong.

---

## During work

### File triggers

Load a file when its trigger fires, not before:

| Before you… | Read | Write after |
|---|---|---|
| Any task | `session.md`, `memory.md`, `context.md` | — |
| Touch any project file | `architecture.md` | `architecture.md` if boundaries moved |
| Make a hard-to-reverse choice | `decisions.md` | `decisions.md` (append) |
| Finish the task | — | `session.md`, invalidated parts of `memory.md` |

### Search order

When you need to understand something, walk down this list and stop at the first level
that answers the question:

1. `session.md` → 2. `memory.md` → 3. `context.md` → 4. `architecture.md` →
5. `decisions.md` → 6. the module itself → 7. adjacent files → 8. whole-repo scan

A whole-repo scan is the last resort, not the opening move. Its cost is the reason this
system exists.

### Claim hygiene

Tag statements that matter: **FACT** (you read it or ran it), **INFERENCE** (reasoned but
unverified), **UNKNOWN**. Never present an inference as a fact. This one habit is what
stops a stale memory from quietly becoming a wrong memory.

---

## Handoff between agents

Any time an agent stops mid-task — switching tools, hitting a context limit, ending a
session — it writes a handoff record into `.ai/session.md`. Schema and rules:
`references/handoff.md`.

Minimum viable handoff:

```markdown
## Handoff — <YYYY-MM-DD HH:MM> — <agent/tool>

**Goal:** one line, the actual objective
**Done:** what is finished and verified (with evidence: command output, test name)
**Pending:** the next concrete action, specific enough that no thinking is required
**Files touched:** path — what changed, why
**Traps:** what will bite the next agent (failed approaches, flaky tests, env quirks)
**Verify by:** the exact command that proves the work is intact
```

The receiving agent reads this **before** the code, then re-verifies with the
`Verify by` command before continuing. Never continue work on an unverified handoff.

---

## Rules that keep it honest

- **Append, never rewrite, `decisions.md`.** Supersede entries; do not delete them.
- **One home per fact.** If a convention lives in `memory.md`, do not also paste it into
  `architecture.md`. Duplicated knowledge drifts out of sync and then lies.
- **Never store secrets, tokens, or customer data** in `.ai/`. These files are committed.
- **Ask before changing the rules file.** Behaviour changes affect every agent and every
  task; that is a human decision.
- **Record the reason, not the transcript.** "Chose Postgres over SQLite: concurrent writes
  from 4 workers" is memory. "We discussed databases" is noise.
- **Delete what stopped being true.** Stale knowledge actively misleads. A shorter accurate
  file beats a longer comprehensive one.

---

## Verification

Before declaring the install complete, confirm all of the following:

- [ ] `.ai/` contains all five files and none are empty or pure template text
- [ ] `context.md` is under ~300 words and names the real stack
- [ ] Every path, script, and command named in `.ai/` actually exists
- [ ] The boot block is in the rules file the agent actually reads (verify the filename —
      `AGENTS.md` vs `CLAUDE.md` vs `.cursor/rules/` — not what you assumed)
- [ ] Starting a fresh session produces the `Init Complete:` line with `Yes` for each file
- [ ] A test handoff written into `session.md` can be read and resumed by another agent
- [ ] `git check-ignore .ai/session.md` does **not** report the file as ignored
      (session state must be committed, or handoffs vanish for everyone else)

---

## Troubleshooting

**Agent skips the bootstrap.** The rules file is not the one the tool reads. Claude Code
reads `CLAUDE.md`; most others read `AGENTS.md`. Put the boot block where the tool looks,
or point the tool at the file explicitly at session start.

**`Init Complete` shows `No` for a file.** The path is wrong or the file is empty. Fix the
path; do not weaken the check to make it pass.

**Memory files grew past usefulness.** `memory.md` over ~400 lines means it has become a
dump. Move module detail into per-module sections or files, cut anything the code already
expresses clearly, and keep only what an agent would otherwise get wrong.

**Two agents disagree via the memory files.** Code wins. Then fix the file, note the
correction in `session.md`, and continue. Do not let the disagreement persist as two
contradictory notes.

**`.ai/session.md` is git-ignored.** Common default; it breaks handoffs. Remove it from
`.gitignore`. Only `.ai/` scratch files should ever be ignored.

---

## Reference

- `references/handoff.md` — full handoff schema, resume procedure, conflict cases
- `references/memory-rules.md` — what belongs in which file, freshness scoring, pruning
- `assets/*.template.md` — starting files for a new install

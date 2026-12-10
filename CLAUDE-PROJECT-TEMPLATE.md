# Set up a shared agent handoff

Run `python3 scripts/bootstrap-project.py --target /path/to/project --non-interactive`
from the OmniAgent OS checkout. Add `--dry-run` to preview. The script creates
missing files and does not replace existing project instructions or notes.

| File | What it holds |
|------|---------------|
| `CLAUDE.md`, `AGENTS.md` | Project rules and a pointer to the same handoff |
| `.ai/session.md` | One current task: goal, branch, checkpoint, changes, tests actually run, blocker, next step |
| `.ai/context.md`, `.ai/architecture.md` | Project scope and technical boundaries, read when needed |
| `.ai/decisions.md`, `.ai/memory.md` | Durable decisions and conventions, read when relevant |

## Upgrade an existing project

1. Rerun the installer to add missing entry points. If you already have `CLAUDE.md`
   or `AGENTS.md`, keep your project rules and replace any conflicting handoff or
   bulk-loading directions with:
   > Read `.ai/session.md` first. Confirm the current branch and saved changes before editing. Load project notes only as needed, and refresh Current task after a meaningful change, test run, blocker, or before switching agents.
2. Move the active work into one `## Current task` section in `.ai/session.md`.
   Preserve needed history below it. Older installs may also have `.ai/handoff.md`;
   migrate any still-relevant notes once, then use `.ai/session.md` going forward.
3. Run `git check-ignore --no-index -- .ai/session.md`. If it prints the path, run
   the same command with `-v` to locate the rule. Remove the old session rule or
   adjust the matching rule so the file can be tracked. Leave `.ai/tasks.md`
   ignored if you use it as a local list.
4. Review the handoff before committing it. Use repo-relative paths and don't
   put secrets, private chat, or unsanitized logs into a shared note.

## Try a relay

1. Open the **same Git checkout** in Claude Code. Start a small fix and save a
   checkpoint before the task is done. Record an exact next action and explicitly
   mark any test that hasn't run.
2. Open the same folder in Antigravity and ask it to resume from the handoff. It
   should confirm the goal, branch, saved changes, and next action before editing.
3. Repeat in OpenCode. For a second checkout, commit the sanitized note and the
   relevant work together, then clone or pull the correct branch. A local diff
   may be empty; inspect the recent commit instead.
4. Try removing the note or making it point to a different branch in a disposable
   checkout. The incoming agent should flag the missing or stale context, inspect
   the available work, and ask if the next step is unclear.

A web chat without access to the checkout needs you to provide the handoff and
relevant files. The handoff protocol needs no model credentials of its own.

The maintainers' installer and Git transport checks run with
`python3 -B -m unittest discover -s tests`. These do not exercise any AI client.

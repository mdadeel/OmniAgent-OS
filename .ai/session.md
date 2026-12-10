# Session handoff

Use **Current task** to resume. [Archived handoffs](session-history.md) are reference only.

## Current task

- **Goal:** Make Explorer show the actual local project and its `.ai/` updates, with independent workspaces for multiple projects.
- **Branch:** `main`
- **Checkpoint:** Requested patch applied; overlapping checkpoint-installer, Explorer-pilot, and local-Explorer changes merged without discarding existing work. No commit created.
- **Changed:** `explorer/serve.py`, `explorer/local/`, `explorer/test_serve.py`, shared Explorer assets, Explorer documentation, `.ai/` checkpoint/history, and patch-listed installer/docs updates.
- **Tests actually run:** Seven relevant Explorer checks passed in this checkout; six installer tests passed; `python scripts/build-skills.py --check` passed; `git diff --check` passed. `PYTHONUTF8=1` was used on Windows; `core.autocrlf=false` was supplied for the CRLF test and the symlink test was excluded. Full Windows Explorer run attempted: six passed, one CRLF failure, one symlink-permission error. Chromium checks not run. Full Python test run: `PYTHONUTF8=1 python -B -m unittest test_build test_serve` in `explorer/`. Installer test run: `PYTHONUTF8=1 python -B -m unittest discover -s tests -p "test_*.py"`.
- **Blocker:** Full Windows tests need symlink privilege and `core.autocrlf=false`; relevant checks otherwise pass. A real relay across the three AI clients is still unverified.
- **Next step:** Point the local viewer at a personal project, save a handoff in it, and verify that the update appears without rebuilding.

## Resume and checkpoint

1. Confirm the workspace and branch with `git status --short --branch`. Inspect staged and unstaged diff summaries and relevant paths before editing; check recent commits if resuming in a fresh clone. Never discard existing changes just to match the note.
2. If the note is missing, on a different branch, or disagrees with saved work, flag the mismatch. Reconstruct only what Git and the files show. Ask if the goal or next step is unclear; never guess which tests passed.
3. Open only the files needed for the next action. Read `.ai/context.md`, `.ai/architecture.md`, `.ai/decisions.md`, or `.ai/memory.md` on demand.
4. Refresh **Current task** at natural breaks (after a change, test run, blocker, or before switching). Keep one task and one concrete next step. Record actual commands/outcomes or “not run.” Use repo-relative paths and leave secrets or private chat out of the note.
5. In the same checkout, saved edits and this note are enough. For a separate checkout, commit the handoff and the relevant saved work on the branch you will open. Do not commit or push without the user's permission.

# Session handoff

Use **Current task** to resume. [Archived handoffs](session-history.md) are reference only.

## Current task

- **Goal:** Engineering modernization from the 2026-12-29 audit: bring in the stranded script fixes, test the freshness checker and the context-audit script, run the tests in CI, make `--fix` honest, and correct the docs.
- **Branch:** `chore/engineering-modernization`, from `main` at `32d791a`. Local only, not pushed; waits for the owner's review.
- **Checkpoint:** 2026-12-30 — committed. f7d755b and 851a596 from `explorer-dashboard` were cherry-picked (the Explorer dashboard commits 960deb9 and 531dd20 were not; that branch is still unmerged).
- **Changed:** `scripts/build-skills.py`, `scripts/bootstrap-project.py` (`--with-freshness`), `scripts/check-memory-freshness.py` (behaviour change: sections marked by `--fix` keep failing `--ci` until reviewed), `scripts/pre-commit`, `scripts/install-hooks.sh`, `skills-market/agent-context-audit/` (script fixes, SKILL.md), `explorer/build.py`, `.github/workflows/` (new `test.yml`), `.github/dependabot.yml`, `pyproject.toml` (ruff), new `tests/test_check_memory_freshness.py` and `tests/test_context_audit.py`, `README.md`, `explorer/README.md`, `.gitignore`.
- **Tests actually run:** On Python 3.11, 3.12 and 3.13: `python3 -B -m unittest discover -s tests` → 31 OK; `python3 -B -m unittest discover -s explorer -p 'test_*.py'` → 9 OK; `python3 -B scripts/build-skills.py --check` → 3 skills, 0 errors. `ruff check .` → clean; `actionlint` → clean. Python 3.9 not run locally (CI matrix only).
- **Blocker:** None for the branch. `.ai/memory.md` still fails its own `--ci` check (11 stale, 2 UNKNOWN sections); only the owner can re-verify those notes.
- **Next step:** Owner reviews `git diff main...chore/engineering-modernization`, then merges or opens a pull request.
- **Open, left for the owner:** re-verify `.ai/memory.md`; de-duplicate the skill copies in `.claude/skills/` and `production-readiness-audit/references/`; licence notices for vendored skills; move `docs/marketplace/` drafts out of the repo; re-pin `.ai/guides/memory-freshness.md` (it describes the checker at `79380c6`, before the `--fix` change); the broken `anti-slop` gitlink; `install-hooks.sh --all` loops over a `projects/` folder that does not exist; `scripts/pre-commit` calls `python3`, which on some Windows machines is the Microsoft Store stub; the context-audit contradiction detector matches keywords as substrings.

## Resume and checkpoint

1. Confirm the workspace and branch with `git status --short --branch`. Inspect staged and unstaged diff summaries and relevant paths before editing; check recent commits if resuming in a fresh clone. Never discard existing changes just to match the note.
2. If the note is missing, on a different branch, or disagrees with saved work, flag the mismatch. Reconstruct only what Git and the files show. Ask if the goal or next step is unclear; never guess which tests passed.
3. Open only the files needed for the next action. Read `.ai/context.md`, `.ai/architecture.md`, `.ai/decisions.md`, or `.ai/memory.md` on demand.
4. Refresh **Current task** at natural breaks (after a change, test run, blocker, or before switching). Keep one task and one concrete next step. Record actual commands/outcomes or “not run.” Use repo-relative paths and leave secrets or private chat out of the note.
5. In the same checkout, saved edits and this note are enough. For a separate checkout, commit the handoff and the relevant saved work on the branch you will open. Do not commit or push without the user's permission.

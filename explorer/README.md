# OmniAgent Explorer

## View your own local projects

Run this from the OmniAgent OS checkout, not from your app checkout:

```bash
python3 explorer/serve.py --project ~/projects/my-app --project ~/projects/another-app
```

Open [http://127.0.0.1:4173](http://127.0.0.1:4173) and choose a project in the
header. `--project` is repeatable. Alternatively, from your app directory, run
`python3 /path/to/OmniAgent-OS/explorer/serve.py --project .`. Use `--port 4174`
if another service is on 4173.

- **Active handoff:** opens the selected project's `.ai/session.md`. While
  another note is open, a side card summarizes the handoff lines written as
  `- **Goal:**` bullets (goal, next step, blocker, checkpoint). Notes that need
  attention are listed above the note: merge conflicts and deletions in any
  note, and an unreadable or oversized open note.
- **Status badge:** beside the project name, a badge counts uncommitted and
  conflicted Markdown notes under `.ai/`. It says nothing about the rest of
  the repository.
- **Memory files:** browse Markdown notes (including notes under `.ai/guides/`).
  Explorer reads what agents saved; it doesn't generate feature explanations.
- **Local changes:** see staged, unstaged, and untracked Markdown notes. Select
  a change to see the saved working copy versus `HEAD`. The diff is combined;
  the status labels distinguish staged and unstaged changes.
- **Commit history:** shows commits affecting `.ai/` on the selected branch.
  A project without Git still shows its notes, but not Git changes or history.

Files are reread every five seconds while the tab is visible. You can also
click **Refresh**. No rebuild is needed after an agent saves a note. The UI
is read-only. It serves only the explicitly selected projects, reads Markdown
under `.ai/`, and skips symlinks. It listens on `127.0.0.1` by default;
`--host 0.0.0.0` additionally requires `--insecure`, since any host on your
network can then read the selected project notes. The default viewer is
not a hosted service and does not make model calls.

## Pinned Memory Freshness walkthrough

A separate static teaching view over the repository, starting with one curated feature.
It needs Git and Python 3.9+ to build, and no application server, AI service, or
client-side package install to run.

```bash
python3 explorer/build.py
python3 -m http.server 4173 --bind 127.0.0.1 --directory explorer/dist
```

Open `http://127.0.0.1:4173`. To reproduce the same checker results on another day,
build with `--date YYYY-MM-DD` (the default is the current UTC date).

## Maintainer workflow

- Edit `.ai/guides/memory-freshness.md` to update the walkthrough. Each flow step
  has a heading, a plain-language paragraph, and one or more source links in the
  form `[Label](path#L12-L24)`. Keep the overview, limits, and decision sections.
- To reverify, review the explanation against the new revision and update its
  full `Verified commit` SHA and source ranges. The build validates every range
  at that commit. It flags changes to implementation files and to cited line
  ranges in Markdown when comparing against the checkout.
- The builder runs the pinned checker against the pinned `.ai/memory.md`.
  “Check results” describes that run only. “Recent changes” is path-scoped Git
  history, not a log of agent actions or test outcomes. Use a full clone for
  complete history.

Run the build tests with `python3 -B -m unittest discover -s explorer -p 'test_*.py'`.

If publishing the static walkthrough, deploy only `explorer/dist/`, not the repo root. The output includes the guide,
its cited excerpts, checker results, and commit messages. Review that content
before sharing a build from a private repository. Build only from a trusted
checkout: the builder executes the pinned checker locally.

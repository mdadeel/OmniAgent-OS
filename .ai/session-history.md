# Archived session handoffs

Reference only. Resume from [the current task](session.md), not these notes.

## 2026-12-11 — Explorer local workspaces (superseded)

- **Goal:** Make Explorer show the actual local project and its `.ai/` updates, with independent workspaces for multiple projects.
- **Branch:** `main`
- **Checkpoint:** Work landed in `main` (e892978 and merge commits; the active handoff still said "No commit created" when archived — treat the Git log as authoritative).
- **Left open:** Real relay across the three AI clients unverified; Windows full-suite run needs symlink privilege.

## 2026-12-08 — Cross-tool checkpoint installer

- **Goal:** Make project handoffs reliable and lightweight across Claude Code, Antigravity, and OpenCode.
- **Branch:** `arena/36646fb9-omniagent-os`
- **Checkpoint:** 2026-12-08 — installer and Git relay verified.
- **Changed:** `scripts/bootstrap-project.py`, both agent entry points, and session/migration docs now use one tracked checkpoint.
- **Tests actually run:** Bootstrap integration suite (6), Explorer build suite (4), Explorer build, and marketplace skill validation passed. No live AI-client relay run.
- **Blocker:** Claude Code, Antigravity, and OpenCode are not installed in this sandbox.
- **Next step:** Try the real Claude Code → Antigravity → OpenCode relay in a shared checkout using `CLAUDE-PROJECT-TEMPLATE.md`, then decide whether to add an Active Handoff view.

### Paused — Agensi marketplace submission

**Goal:** Publish the packaged skills to the Agensi marketplace.
**State:** in progress — packaging complete, submission pending
**Plan:**
1. Build the three SKUs in `skills-market/` — done, validator clean, licences bundled
2. Repo hygiene — done: no absolute paths, duplicate skill removed, docs reorganized
3. Upload the free skill, then `agent-memory-os`, then `production-readiness-audit`
4. Send the reply draft with the ownership and delivery questions

**Risks:**
- Vendored skills (`.claude/skills/ponytail*`, `anti-slop`, `ui-ux-pro-max/`) must never enter a
  marketplace zip — the build only packages `skills-market/`, but any manual zip would break this
- Agensi's creator terms need reading for the copyright-assignment question before uploading
- At $5 a refund claws back a full $3.50 (30-day money-back window), and discounts below $3.50 net
  fall under the payout minimum — do not run a launch deal at this price

---

### Handoff — 2026-12-08 — Explorer pilot

**Done:** Built the read-only Memory Freshness walkthrough, cited source panel, report chart/table, and path-scoped Git history. The source guide lives in `.ai/guides/memory-freshness.md`.
**Run:** `python3 explorer/build.py` and serve only `explorer/dist/`.
**Verified:** Four build tests, skill validation, and Chromium interaction checks at six viewport widths passed. Automated axe scans found no WCAG A/AA violations in the tested views.
**Pending:** Review the first screen with the user before adding other guides or automated discovery.
**Limits:** One curated guide; report is a pinned snapshot, not a live monitor; commit history does not establish what tests were run.

---

### Handoff — 2026-10-27 — Arena agent

**Goal:** Package OmniAgent-OS as marketplace skills with a clean licence position.
**Done:**
- Three skills in `skills-market/`, validated against the Agent Skills spec: `agent-memory-os`
  and `production-readiness-audit` (proprietary), `agent-context-audit` (MIT)
- `scripts/build-skills.py` injects the matching `LICENSE.txt` into every zip and fails the build
  if it is missing. 3 skills, 0 errors, 3 packaged.
- Licensing, pricing and submission-form docs written in `docs/marketplace/`
- Repo hygiene: MIT `LICENSE` with a vendored-content carve-out, absolute paths replaced,
  duplicate `ui-ux-pro-max.md` deleted, `docs/superpowers/` archived, `.ai/session.md` un-ignored

**Pending:**
- Read the Agensi creator terms for the copyright-assignment clause
- Decide whether to keep the README claims ("Zero Hallucination Freshness", "mathematically
  minimizes") — marketplace reviews punish unprovable claims
- Upload three zips and set pricing: **$5 / $5 / free** — no bundle at this price level
- Payout facts confirmed from Agensi docs: 70% of net, USDC on Solana via Zoneless, payable 72h
  after each sale, **$3.50 minimum** — so one $5 sale clears it. A payout method must be set in
  Creator Studio before a paid skill can be published.

- Logos generated and normalised to 512×512 in `docs/marketplace/logos/`, checked at 96px
- Paste-ready text for every submission field, including install prompts, in
  `docs/marketplace/submission-form.md`
- Categories, tags, use cases, permissions and 700+ char demo results (summary → deliverable →
  next steps) in `docs/marketplace/form-fields.md`. Demo result lengths: 2,056 / 1,931 / 1,794
  chars — the form caps that field at 2,000, so the audit one was trimmed twice.

**Files touched:**
- `skills-market/**` — the packaged product, licences, `dist/` build output
- `docs/marketplace/**` — strategy, licensing, pricing, listing copy, submission form, reply draft
- `LICENSE`, `scripts/build-skills.py` — new
- `skills-market/LICENSE-COMMERCIAL.txt`, `LICENSE-MIT.txt` — bundled into every zip at build time
- `docs/marketplace/{licensing,pricing,submission-form}.md` — new
- `CLAUDE.md`, `AGENTS.md`, `.ai/context.md`, `.ai/memory.md`, `README.md` — hygiene and accuracy
- `.gitignore` — session state tracked, build output ignored

**Traps:**
- Do not put `license: MIT` on a paid skill; the validator now requires a licence field
- `ui-ux-pro-max` now exists only as a directory; the flat copy was deleted deliberately
- The audit tool's own broken-reference check will flag prose paths in this file. That is a tool
  limitation, not a defect — it only checks path-like tokens ending in a known extension

**Verify by:** `python3 scripts/build-skills.py && python3 skills-market/agent-context-audit/scripts/audit.py . | head -6`
**Confidence:** Done items are FACT (commands run). Marketplace mechanics and terms are INFERENCE
from public pages — verify against the creator agreement before uploading.

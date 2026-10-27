# Session

Newest entry at the top. This file is the handoff surface between agents and sessions.
Commit it — an ignored session file means handoffs vanish for everyone else.

---

## Current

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

## Handoff — 2026-10-27 — Arena agent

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

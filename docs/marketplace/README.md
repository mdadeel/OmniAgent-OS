# Packaging OmniAgent-OS for the Agensi marketplace

What the email is really offering, what in this repo can be sold, what cannot, and the exact
packaging that is now built and ready to ship.

---

## 1. Read the email correctly

It is a **creator-acquisition template**, not a partnership offer. Evidence: the compliment is
generic ("we like the harness you built"), the claim "developers search Agensi for exactly that"
is marketing, and the terms are the same ones every creator gets — non-exclusive, free to list,
70% of net. There is no deal to negotiate. There is a **distribution channel to test**.

That is still worth doing, because:

- The marketplace is real. Their site currently claims 15,000+ skills, 13,000+ users, 1,800+
  creators, and describes an 8-point security scan plus AI and human review before listing.
- Listing costs nothing and is non-exclusive, so the downside is bounded by the hours you put in.
- Traffic is organic-search driven, which means listing copy is doing real SEO work — and your
  repo currently ranks for nothing.

But be honest about the expected return. Agensi's own example table is "$29 × 100 sales =
$2,030" — that is the *illustrative* case, not a median. A first month with two or three
listings and no audience is realistically **$0–200**. Treat this as a cheap channel
experiment that also produces reusable packaging, not as a revenue plan.

**Payouts: verified.** Agensi's own docs state the payout minimum is **$3.50**, paid as **USDC on
Solana** through Zoneless, becoming payable 72 hours after each sale. At $5 you keep $3.50, so a
single sale clears it. You must set the payout method in Creator Studio → Payouts before a paid
skill can be published at all.

---

## 2. The three constraints that decide the packaging

### Constraint 1 — a third of this repo is not yours to sell

| Skill | Upstream | Sellable? |
|---|---|---|
| `ponytail*.md` | `github.com/DietrichGebert/ponytail` | No |
| `anti-slop.md` | `github.com/dmmulroy/anti-slop` (vendored by design) | No |
| `ui-ux-pro-max/` + `ui-ux-pro-max.md` | `github.com/nextlevelbuilder/ui-ux-pro-max-skill` | No |
| `ux-audit.md`, `ui-ux-runtime-audit.md`, `ui-ux-system.md` | derived / unattributed | Check before use |

These are vendored copies with their upstream URLs still in the frontmatter. Reselling them is
an IP problem and a review-rejection problem — Agensi runs an automated scan plus AI and human
review, and a reviewer who searches a distinctive phrase will find the original repo in seconds.

**Rule: a marketplace zip contains only text you wrote.** `build-skills.py` packages from
`skills-market/` only, which is why that directory is separate from `.claude/skills/`. Keep it
that way.

### Constraint 2 — you currently cannot license anything cleanly

README says MIT. There is **no LICENSE file**. That means the repo is technically
all-rights-reserved by default, and a buyer has no clean statement of what they own.

Fix before the first listing:

- Add `LICENSE` (MIT) covering the repository.
- Marketplace zips are separate, paid artefacts — set `license: Proprietary` in their
  frontmatter, which is legitimate because you own the copyright and the repo licence governs
  the repo, not the packaged product.
- Say so in each listing: "Repo is MIT. This packaged skill is licensed to you for use, not
  redistribution." One line, ends most arguments.

### Constraint 3 — the repo as shipped is broken in ways buyers will notice

Verified with `skills-market/agent-context-audit/scripts/audit.py` against this repo:

| Defect | Location | Why it matters |
|---|---|---|
| Absolute local path `/home/adeel/...` | `CLAUDE.md:45`, `.ai/context.md:3` | Dead on every machine except yours |
| Points at `.ai/session.md` (7 references) | `AGENTS.md`, `CLAUDE.md` | File is gitignored, so step 1 of the boot sequence reads nothing |
| Points at `.ai/handoff.md` (2 references) | `AGENTS.md:5`, `engineering-standards.md` | File has never existed in the design |
| `ui-ux-pro-max.md` duplicates `ui-ux-pro-max/SKILL.md` | 104 duplicated lines | Double maintenance, drift guaranteed |
| No `LICENSE` | repo root | See constraint 2 |

The `.ai/session.md` issue is the serious one. Your product's value proposition is "the agent
boots from the memory layer" — and the memory layer ships without the file the boot sequence
reads first. A buyer hits that in the first five minutes.

---

## 3. What is actually worth money here

Ranked by how defensible it is against free alternatives.

### Tier 1 — genuinely differentiated: the memory + handoff protocol

Nobody in this category is selling this coherently. The value is not the markdown files — it is:

- The **init-proof line** (`Init Complete: Read Session [Yes]…`) that makes a skipped bootstrap
  *visible in the transcript* instead of silently invisible.
- The **verify-by command** in every handoff, which prevents an agent from building on stale state.
- **One home per fact**, which is what stops a memory layer from becoming two contradicting files.
- The **search-order ladder**, which turns "how much should I read" into a rule instead of a guess.

That is engineering judgment compressed into a protocol, and it maps exactly onto the search
intent the email describes ("shared memory layer for coding agents").

### Tier 2 — sells well, but commodity content: the audit collection

Security, a11y, SEO, testing, observability checklists are **not** differentiated — Anthropic
ships skills, skills.sh and agentskills.io are full of them, and most are free. What is
differentiated is the **operating discipline** you can add on top:

- "No finding without a file and a line" — evidence or silence.
- Four ordered passes by blast radius, instead of a flat checklist.
- Ruthless deduplication, so the report is short enough to act on.

Sold as **one** pre-launch audit product, 24 checklist files become depth. Sold as 24 separate
listings, they become a content farm competing with free.

### Tier 3 — worth building later: instruction design

"My CLAUDE.md is 800 lines and my agent ignores it" is a real, common, painful query, and it is
exactly what the free audit tool diagnoses. That is the natural fourth SKU and the best upsell
funnel you have.

### Not worth selling

- Individual checklists as standalone listings.
- The bootstrap script (`scripts/bootstrap-project.py`) as a product. Agents can generate the
  files from a written spec, and Agensi's model loads skill text into an agent rather than
  executing your filesystem scripts — so a script-dependent product is fragile there.
- Anything that needs a server, an API key, or ongoing support.

---

## 4. The packaging model: three listings, not twenty-four

Marketplace search surface comes from **description keywords**, not listing count. One skill
with 20 reviews outranks five with 4, and support load multiplies per listing. Three is the
right number to test the channel.

| # | Listing | Price | Role |
|---|---|---|---|
| 1 | `agent-memory-os` | $5 | Flagship. Matches the inbound intent exactly. |
| 2 | `production-readiness-audit` | $5 | Highest perceived value, broadest buyer pool. |
| 3 | `agent-context-audit` | Free (MIT) | Lead magnet. Builds the creator profile, feeds 1 and 2. |
| 4 | `agent-instructions` | later | Second wave, once the $5 listings have reviews. |

All three above are built and validated in `skills-market/`. See §6.

**Why a free listing leads.** Agensi is organic-search driven, and free items gather users and
reviews far faster than paid ones. The free audit also *demonstrates* the framework on the
buyer's own repo in 30 seconds — a far better sales pitch than any description, and it is the
tool that finds exactly the defects listed in §2.

**Why not a subscription.** $19/mo × 100 is tempting, but a subscription is a promise to ship
updates and answer support every month, for a product that is mostly prose. One-time pricing
with an occasional paid v2 is the honest model for a solo creator.

---

## 5. What Agensi's delivery model changes

Two facts from their documentation change how you write the skills:

1. **Skills are never downloaded; the text loads into the buyer's agent through MCP.**
   So the SKILL.md must be **self-sufficient as prose**. A product that depends on
   `python scripts/bootstrap.py` running from the skill folder is fragile by design. Packaged
   skills here are instruction-first; scripts are accelerators, never the only path.

2. **"20+ agents" means one standard, several install locations.** The open standard
   (agentskills.io) is `name/` + `SKILL.md` + optional `references/`, `scripts/`, `assets/`,
   with `name` matching the folder. But where an agent *looks* differs:
   Claude Code → `.claude/skills/<name>/SKILL.md`, Cursor → `.cursor/rules/`,
   Copilot → `.github/copilot-instructions.md`. **Every listing must give install instructions
   for all three**, or "works with 20+ agents" turns into a refund request.

Also from the spec: the `description` is the *only* thing loaded up front (~100 tokens) and is
what drives selection. It is the most important sentence in the product. Write it for the agent
("Use when…", with concrete trigger words), not for a human skimming a store page — the store
page has its own copy in `listing-copy.md`.

---

## 6. What is built

```
skills-market/
├── agent-memory-os/                     $5  flagship
│   ├── SKILL.md                        install, boot block, triggers, verification
│   ├── references/handoff.md           handoff schema, resume procedure, conflict cases
│   ├── references/memory-rules.md      ownership matrix, freshness, pruning, migration
│   └── assets/*.template.md            5 starter files for a clean install
├── production-readiness-audit/          $5
│   ├── SKILL.md                        4 ordered passes, report format, severity, fix mode
│   └── references/*.md                 14 audit domains, progressive disclosure
├── agent-context-audit/                free
│   ├── SKILL.md                        the 5 failure modes and how to fix them
│   ├── scripts/audit.py                working auditor, stdlib, tested on this repo
│   └── references/interpreting-results.md
└── dist/*.zip                          built, folder-at-root, ready to upload
```

Build and validate:

```bash
python scripts/build-skills.py           # validates against the open standard, then zips
python scripts/build-skills.py --check   # validate only
```

The validator enforces: frontmatter present, `name` matches folder and charset, description
≤1024 chars and states when to use the skill, compatibility ≤500, every `references/…`,
`scripts/…`, `assets/…` link resolves, no absolute local paths, body under 500 lines, and
archive under 5 MB.

Current state: **3 skills, 0 errors, 0 warnings, 3 packaged.**

Self-audit of this repo, for reference — the tool works on real code:

```
Always-loaded: 2,057 tokens (budget 4,000) [within budget]
On-demand:     30 files, 75,195 tokens total
RANKED CUTS — 32 findings, ~1,050 tokens recoverable
BROKEN REFERENCES (23 across 8 targets)   ABSOLUTE PATHS (2)   STALE FACTS (18)
```

---

## 7. Sequencing

**Before any listing (half a day).**

1. Add `LICENSE` (MIT) and the "repo MIT / packaged skill proprietary" line to the README.
2. Fix `CLAUDE.md:45` and `.ai/context.md:3` absolute paths.
3. Un-ignore `.ai/session.md`, or ship a tracked `session.example.md` and point the boot
   sequence at it. Either is fine; the current state is not.
4. Remove the `.ai/handoff.md` references, or create that file.
5. Delete the duplicate `.claude/skills/ui-ux-pro-max.md`, or regenerate it from the directory.

**Week 1.** Publish the free `agent-context-audit`. It is the cheapest credibility you can buy,
and every download is a warm lead for the other two.

**Week 2.** List `agent-memory-os` at $5 — no launch deal, because a discount below $3.50 nets
under the payout minimum. Reply to Joeri with the listing links (draft in
`reply-to-agensi.md`) and ask for the payout confirmation in the same message — not later.

**Week 3.** List `production-readiness-audit` at $5.

**Week 4.** Read the funnel in Creator Studio. Views without add-to-cart is a copy problem;
add-to-cart without purchase is a price or trust problem; purchases without reviews is a
follow-up problem. Fix one thing based on the data.

**Then.** Mirror everything on your own GitHub + `npx skills add` + agentskills.io. Agensi is a
channel; the repo is the asset. Never let the marketplace be the only place the product exists.

---

## 8. Companion documents

| File | Purpose |
|---|---|
| `licensing.md` | How to license work you already own, and why repo-MIT + product-proprietary is the right split |
| `pricing.md` | The case against "cheapest on the market", with the arithmetic and a launch-deal alternative |
| `submission-form.md` | Paste-ready text for the description, demo, FAQ and permission fields |
| `form-fields.md` | Categories, tags, use cases, permissions and the 700+ character demo results |
| `listing-copy.md` | Long-form store copy, titles, tags, FAQ |
| `reply-to-agensi.md` | Draft reply, with the questions worth asking before you upload |

---

## 9. Claims to stop making before a reviewer notices

The README currently says **"Zero Hallucination Freshness"** and **"mathematically minimizes
token bloat"**. Both are unprovable, and marketplace reviews punish exactly this. Rewrite to
what the system actually does:

> "Staleness you can see: every memory section carries a verification date and a confidence
> tag, and CI can fail the build when it goes stale."

That is a true statement, and it is a better pitch than the one that cannot be defended.

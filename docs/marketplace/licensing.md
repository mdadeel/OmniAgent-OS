# Licensing — how to license something you already own

Short answer: **you already own it, and you do not need to register anything to sell it.**
Copyright exists from the moment you write the text. What you are choosing is not *whether*
it is yours, but **which rights you grant to whom** — the free repo and the paid package need
different answers.

---

## 1. You own the copyright by default

Under the Berne Convention (Bangladesh is a signatory), copyright attaches automatically on
creation. No filing, no fee, no registration. Your git history — dated commits with your name —
is already good evidence of authorship, which is why it is worth keeping the repo public even
though the paid skills are proprietary.

Registration (in Bangladesh, via the Copyright Office) only becomes useful if you need to sue
someone. It is not a prerequisite for selling, and no marketplace will ask for it.

**What you cannot claim:** the vendored skills (`ponytail`, `anti-slop`, `ui-ux-pro-max`) and
any text copied from them. That is why `skills-market/` contains only what you wrote, and why
`LICENSE` now carries an explicit carve-out for the vendored files.

---

## 2. Two artefacts, two licences — and that is normal

This is the standard open-core split, used by every company that has a free repo and a paid
product:

| Artefact | Where it lives | Licence | Why |
|---|---|---|---|
| The framework / repo | GitHub, public | **MIT** | Adoption, credibility, inbound traffic |
| `agent-memory-os` package | Agensi zip | **Proprietary** | Paid, licensed per buyer, no redistribution |
| `production-readiness-audit` package | Agensi zip | **Proprietary** | Same |
| `agent-context-audit` package | Agensi zip | **MIT** | Free lead magnet — must spread freely |

MIT on the repo does **not** force MIT on the packaged product, because they are different
artefacts with different contents. The repo licence governs the repo. The zip is a separate
delivery that you license on your own terms. This is settled practice, not a loophole — but it
only works cleanly if the zip genuinely contains work you own, which is exactly why the
vendored skills are excluded.

The one rule to respect: **do not sell a copy of something you already gave away under MIT.**
The paid package must be a different, better artefact — installation procedure, templates,
references, support notes. It is. It is not the repo zipped.

---

## 3. What is now wired into the build

Three places carry the licence, and `scripts/build-skills.py` keeps them consistent:

**a) Frontmatter** — what automated scanners read:

```yaml
license: Proprietary (commercial licence in LICENSE.txt)   # paid
license: MIT                                               # free
```

**b) `LICENSE.txt` inside every zip** — what buyers and human reviewers read. Injected at build
time from `skills-market/LICENSE-COMMERCIAL.txt` or `LICENSE-MIT.txt`, so it can never drift
out of date or go missing from one skill. The build fails loudly if it is absent.

**c) The listing and FAQ** — what the buyer reads before paying. One line, in the description:

> The OmniAgent-OS repository is MIT. This packaged skill is licensed to you for use — in
> unlimited projects, including client work — and may not be resold or redistributed.

That sentence prevents almost every licensing question you would otherwise answer by email.

---

## 4. What the commercial licence actually grants

Deliberately short and readable — a 20-page EULA signals either a lawyer you do not have or a
product you do not trust. Current terms:

**They can:** use it in unlimited projects, commercial and client work included; modify it for
their own use; share it across their own team.

**They cannot:** resell, redistribute, publish, or embed it in a product whose users see the
instruction text.

**Plus:** provided as-is, no warranty, no support SLA, updates at your discretion, and — for the
audit skill specifically — the output is **advisory**, so a missed vulnerability does not become
your liability. That last clause is the one that matters most; an audit product without it is a
standing invitation to a dispute.

---

## 5. Things not to do

- **Do not put `license: MIT` on a paid skill.** A scanner reads it, a reviewer believes it, and
  a buyer is then legally free to redistribute what they paid for.
- **Do not use "personal use only"** if you want teams to buy. It reads as a trap, and it caps
  your price at hobbyist level.
- **Do not promise support you will not give.** "Email me anytime" in a listing becomes an
  obligation. Write "issues via the repository" and stop there.
- **Do not renumber someone else's work.** If you ever add a vendored file to a zip, the licence
  and the review both break.
- **Do not rely on obscurity.** Agensi says files are never downloaded and they monitor for
  piracy, but assume a determined buyer can reproduce the text. Your protection is price and
  speed of updates, not DRM.

---

## 6. Read the creator agreement before you upload

Two things to confirm in Agensi's terms, and neither is negotiable at your size:

1. **You keep ownership.** A marketplace takes a distribution licence, not your copyright. If
   the agreement reads as an assignment of rights, that is a reason to stop.
2. **Non-exclusive stays non-exclusive.** The email says it, but confirm the terms match, so you
   can also list on skills.sh, agentskills.io, or your own site later.

Ask both in the same reply as the payout question — it is one message either way, and it is
easier to ask before your first listing than after.

---

## 7. The one-line version

> You wrote it, so you own it. Put `MIT` on the repo, `Proprietary` plus a bundled `LICENSE.txt`
> on the paid zips, keep the free one MIT, and state the split in one sentence on every listing.

That is a complete, defensible licensing position for a solo creator, and it costs you nothing
to maintain.

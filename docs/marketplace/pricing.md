# Pricing — the $5 decision and what it actually pays

**Decision taken: $5.** The case against a low price is kept below, because you should see the
trade-off you are accepting. The payout facts, confirmed from Agensi's own docs, come first —
they change the maths in your favour.

---

## 0. What you actually get paid

Source: `agensi.io/docs/earnings-and-payouts`.

| Rule | Detail |
|---|---|
| Your share | **70% of the net price, excluding VAT.** Agensi's 30% covers payment fees, so Stripe's cut does not come out of your share. |
| Merchant of record | Agensi. It adds, collects and pays the VAT — you do not register for tax in buyers' countries. |
| Payout route | **Zoneless** outside the EEA / UK / Switzerland / Gibraltar / US / Canada. Paid in **USDC on Solana**. |
| Timing | Each sale becomes **payable 72 hours after the sale**, then releases at the next payout run. |
| **Minimum** | **$3.50.** Once your payable balance reaches $3.50 it is released. There is no larger threshold. |
| Precondition | A payout method must be set in **Creator Studio → Payouts**, or you cannot publish a paid skill at all. |
| Refunds | Your share is clawed back on a refund inside the **30-day money-back guarantee**, a chargeback, or fraud. |

**The $3.50 minimum is the number that sets your floor.** At $5 you keep **$3.50** — exactly one
sale clears the threshold, so every sale can pay out. At $4 you keep $2.80 and need two sales
before anything moves. **$5 is the lowest price that pays out on the first sale**, which makes it
a reasoned floor rather than an arbitrary discount.

---

## 1. What is actually on the market

Prices visible on Agensi today:

| Listing | Price |
|---|---|
| znvm (Zig node version manager) | Free |
| skill miner | $2.99 |
| SEO Change Impact Checker | $7 |
| modern_ui_system_kit | $9 |
| Game Design Blueprint Architect | $9.99 |
| stock-breakout-picker | $10 |
| temporal-reasoning-sleuth | $15 |
| Cinematic Landing Page Builder | $19 |
| **GEO-SEO Suite ("Skill of the Month")** | **$29.99** |

Two observations that matter more than the median:

- **The cheapest listing is beaten by free.** There is always a $0 item, and your free
  `agent-context-audit` will be one of them. "Cheaper than anyone" has no floor, so the position
  is unwinnable and it is not a moat.
- **The featured product is the second most expensive.** Placement on this marketplace comes from
  organic search and editorial picks, not from price.

---

## 2. The arithmetic

You keep 70%.

| List price | You keep / sale | Sales to clear $3.50 | Sales to make $350 |
|---|---|---|---|
| $2.99 | $2.09 | 2 | 167 |
| $4 | $2.80 | 2 | 125 |
| **$5** | **$3.50** | **1** | **100** |
| $9 | $6.30 | 1 | 56 |
| $19 | $13.30 | 1 | 26 |
| $29 | $20.30 | 1 | 17 |

At $5 you need **4× the volume** of $19 for the same money. That is the trade you are making.

---

## 3. Why $5 is still defensible as a launch price

Your buyer is not price-sensitive, they are **risk-sensitive**. Someone wiring a memory protocol
into their team's repo is asking: will this break my repository, does it need shell or secrets,
will it work with the three agents we actually use, is there anyone behind it. A low price does
not answer any of those — but it does buy you something a $19 listing never gets: **volume,
which becomes reviews and search rank**.

That is the honest case for $5: it is not a margin strategy, it is a **ranking strategy**. Treat
it that way and it is a reasonable bet.

---

## 4. What $5 costs you — accept these or change the price

| SKU | Price | You keep |
|---|---|---|
| `agent-context-audit` | **Free** | — (funnel) |
| `agent-memory-os` | **$5** | **$3.50** |
| `production-readiness-audit` | **$5** | **$3.50** |
| Bundle | **skip it** | Saves cents, adds a listing to maintain |

1. **Volume is the only lever.** 100 sales is $350, not $2,030.
2. **Every refund costs a whole sale.** A refund claws back $3.50 — a second sale just to get back
   to where you were, inside a 30-day window.
3. **You cannot discount from $5.** A 40% launch deal nets $2.10, which is below the $3.50
   minimum, so two sales are needed before anything pays out. The discount lever is spent before
   you use it.
4. **It reads as mispriced for the audit skill.** Fifteen files and 2,500 lines of reference for
   $5 tells buyers it is a prompt dump — the exact signal you spent a week avoiding.

**Do this instead of discounting:** hold $5 and win on the listing. The differentiators cost
nothing — permission minimalism ("no shell, no network, no secrets"), demo output with real
`file:line` evidence, an FAQ that answers the licence question, and a free skill that proves the
framework on the buyer's own repo.

**Plan to raise the price.** $5 is a fine *launch* price to buy reviews and rank. After 10–15
sales and a few reviews, raise `production-readiness-audit` to $19 — that one is genuinely worth
more — and keep `agent-memory-os` at $5 or $9. Grandfather early buyers in the listing copy
("early supporters keep the launch price"); nobody objects to a seller raising a price after
launch when the value is visible.

---

## 5. If $5 underperforms after four weeks

| SKU | Price | You keep | Sales for $1,330 |
|---|---|---|---|
| agent-memory-os | $19 | $13.30 | 100 |
| production-readiness-audit | $29 | $20.30 | 66 |

The argument for this ladder stands: risk-sensitive buyers respond to evidence, not discounts.
But it is untested either way — $5 buys ranking data, and data is worth something a quiet $19
listing never produces.

---

## 6. What "least to get paid" means in practice

- **Threshold: $3.50.** One $5 sale, 72 hours later, clears it.
- **You must set a payout method first** — Zoneless, verified on their own page — or the paid
  skills cannot be published at all.
- **Network fees are not your problem on the way in.** Solana base fee is ~5,000 lamports
  (fractions of a cent) and the first transfer to a fresh wallet costs the sender ~$0.25 of rent
  to create the token account. Receiving USDC does not require you to hold SOL.
- **Your real cost is the off-ramp.** Converting USDC to BDT means an exchange, a spread, and a
  local withdrawal. Batch withdrawals rather than moving $3.50 at a time — that is where small
  balances actually evaporate.

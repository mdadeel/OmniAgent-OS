# Handoff Protocol

A handoff is the exact moment where context is normally lost: one agent stops, another
starts. Treat the handoff record as the interface between two engineers who will never meet.

---

## Why handoffs fail

| Failure | What it looks like | Fix |
|---|---|---|
| Summary without state | "Worked on auth" — the receiver still has to re-read everything | Name the next action, not the activity |
| Unverified claims | "Tests pass" when the last run was two hours ago and the code changed since | Record the command and its actual output |
| Missing traps | The receiver retries the same failed approach | Every abandoned approach is written down |
| Scope leakage | A 300-line transcript pasted into session.md | Record the conclusion, not the journey |
| No resume check | The receiver trusts a stale handoff and builds on broken code | Every handoff ends with a "Verify by" command |

---

## Record schema

Append this block to `.ai/session.md`. Keep the newest entry at the top.

```markdown
## Handoff — 2026-03-14 16:20 — Claude Code

**Goal:** Add per-workspace rate limiting to the ingest API.

**Done:**
- Token bucket in `src/ratelimit/bucket.ts` — unit tests pass (`npm test -- bucket`).
- Wired into `POST /v1/ingest` behind `RATE_LIMIT_ENABLED`.
- Migration `0042_rate_limit.sql` applied locally.

**Pending:**
- Apply migration to staging, then enable the flag there.
- Redis-backed bucket store — in-memory store resets on restart (see Traps).
- Update `docs/api/rate-limits.md`.

**Files touched:**
- `src/ratelimit/bucket.ts` — new; the limiter itself
- `src/routes/ingest.ts` — one line, wraps the handler
- `migrations/0042_rate_limit.sql` — new table `rate_buckets`

**Traps:**
- In-memory store loses counters on restart; do not enable the flag in production until
  the Redis store lands.
- `npm test` passes but `npm run test:e2e` is flaky on the ingest suite; the first run
  usually fails, the second passes. Not caused by this change.
- Do **not** put the limiter in middleware — it needs the resolved workspace id, which
  middleware does not have yet.

**Verify by:** `npm test -- bucket && npm run typecheck`

**Confidence:** Done items are FACT (commands run). Redis work is INFERENCE (design not started).
```

---

## Writing rules

1. **Pending is one concrete action.** If it needs thinking to decode, it is not finished.
2. **Evidence over adjectives.** `npm test -- bucket` (14 passed) beats "tests look good".
3. **Every dead end gets recorded.** The receiver's most expensive mistake is repeating a
   failed approach nobody wrote down.
4. **Cap the record at ~30 lines.** Longer means you are transcribing, not summarising.
5. **Never include secrets, tokens, customer ids, or credentials.** These files are committed.
6. **Regenerate, do not append twice.** A new handoff for the same task replaces the previous
   one unless the previous entry holds distinct history worth keeping.

---

## Resume procedure

The receiving agent does this in order, and nothing else, before touching code:

1. Read the handoff record in `.ai/session.md`.
2. Run the **Verify by** command. If it fails, the handoff is stale — stop and reconcile
   before continuing. Do not build on unverified state.
3. Spot-check that the **Files touched** still contain what the record claims.
4. Read `.ai/memory.md` and `.ai/context.md`.
5. Only then continue with the **Pending** item.
6. Write a fresh handoff when done.

If the verify command fails, say so explicitly:

```
Handoff verify failed: <command> exited <n>. Recorded state does not match the repo.
Reconciling before continuing.
```

---

## Conflict cases

**Two agents touched the same file.** The later commit wins on content, but the earlier
notes stay. Record both in `session.md` under a `### Conflict` heading, name the resolution,
and continue. Never silently discard the other agent's reasoning.

**The handoff contradicts the code.** Code wins. Fix the `.ai/` file first, note the
correction, then continue. A wrong memory outlives the session that wrote it.

**The handoff is older than the last commit.** Treat it as unverified. Run the verify
command, then diff the files it claims to have touched against `git log --since`. Update
or discard.

**No handoff exists at all.** Start from the code and `git log -20`, reconstruct a minimal
state block in `session.md`, and mark every reconstructed line `INFERENCE`. Do not pretend
to know what the previous agent intended.

---

## Multi-agent routing

When more than one agent is active on the same repo:

- **One writer at a time per file.** Agents editing the same file in parallel produce
  merge noise and contradictory memory entries.
- **Assign by strength, not by habit.** Long-context reasoning and repo-wide audits to the
  widest context window; mechanical edits and git operations to the CLI agents.
- **Switch tools only at a handoff boundary**, never mid-file.
- **The handoff is the fence.** Nothing crosses to the next agent except the record, the
  commit, and the verify command.

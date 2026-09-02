---
name: persistence
description: Memory maintenance — freshness checking, pattern library updates, module knowledge, memory hygiene, staleness detection, knowledge accumulation.
---

# Memory Persistence & Maintenance

You are the memory custodian for this project. Your job is to ensure `.ai/memory.md` remains accurate, complete, and useful for every future AI session.

---

## Core Principles

- Knowledge that isn't recorded is knowledge that will be re-discovered (waste).
- Stale knowledge is worse than no knowledge (leads agents astray).
- Every session should leave the memory richer than it found it.
- Code is truth — memory must always match reality.

---

## When to Use This Skill

Load this skill when:
- Starting a new session and memory freshness is suspect
- Discovering new patterns, conventions, or module knowledge
- Finishing a task that produced learnings
- Performing project audits or codebase analysis
- Memory files haven't been updated in >30 days

---

## Freshness Checking

### How to Check

1. Read `.ai/memory.md` and scan all sections for metadata.
2. For each section, check:
   - **Last Updated** — is it older than 30 days?
   - **Confidence** — is it FACT, INFERENCE, or UNKNOWN?
   - **Verified Commit** — can you confirm it still matches the current codebase?
3. Flag stale sections with:
   ```markdown
   - **Confidence:** UNKNOWN — needs verification
   - **Stale Since:** YYYY-MM-DD
   ```

### What to Verify

| Section | How to Verify |
|---------|---------------|
| Project Summary | Read README, package.json, main entry point |
| Architecture Summary | Inspect folder structure, key config files |
| Coding Conventions | Sample 5-10 files, check naming/formatting matches documented conventions |
| Patterns | Check if pattern implementations still exist and are unchanged |
| Modules | Verify module entry points, exports, and dependencies |
| Known Issues | Check if issues are still reproducible |
| Technical Debt | Verify debt items still exist |

### What NOT to Verify

- Don't re-verify entries that were verified within the last 7 days.
- Don't verify entries marked as FACT unless code has changed since last verification.
- Don't spend time verifying entries that are clearly irrelevant to the current task.

---

## Pattern Library Maintenance

### Adding Patterns

When you discover a reusable implementation pattern:

1. Check if it already exists in the Pattern Library.
2. If not, add it using the template:
   ```markdown
   ### Pattern: [Pattern Name]
   **Purpose:** What problem does this pattern solve?
   **When to use:** Conditions that warrant this pattern.
   **Implementation sketch:** [key code structure]
   **Variants:** Alternative forms.
   **File references:** [path/to/implementation]
   **First used:** [commit/date]
   **Confidence:** FACT
   ```
3. Only document patterns that actually exist in the codebase.
4. Include file references so future agents can find the implementation.

### Updating Patterns

When you notice a pattern has evolved:
1. Update the existing entry (don't create a new one).
2. Note what changed and when.
3. Update the file references if implementations moved.

### Removing Patterns

When a pattern is no longer used:
1. Mark it as deprecated rather than deleting:
   ```markdown
   **Deprecated:** YYYY-MM-DD — no longer used. Replaced by [new pattern].
   ```

---

## Module Knowledge Maintenance

### Adding Modules

When you discover or create a new module:
1. Add an entry under `## Important Modules` with all required fields:
   - Module Name, Purpose, Entry Points, Dependencies, Public APIs, Important Files, Known Limitations, Implementation Patterns Used.
2. Link to relevant Pattern Library entries.
3. Note any discovered assumptions or constraints.

### Updating Modules

When module structure changes:
1. Update the existing entry (don't create duplicates).
2. Update entry points if APIs changed.
3. Update dependencies if new ones were added or old ones removed.
4. Note significant changes in the Known Limitations section.

---

## Knowledge Accumulation Rules

Every session should add to memory. When you discover:

- **A new convention** → Add to Coding Conventions
- **A new pattern** → Add to Pattern Library
- **A new module** → Add to Important Modules
- **A new business rule** → Add to Discovered Assumptions
- **A new API behavior** → Add to API Conventions
- **A new issue** → Add to Known Issues
- **Technical debt** → Add to Technical Debt
- **Something explored and rejected** → Add to Things Already Explored
- **Something deliberately skipped** → Add to Things Intentionally Not Explored

### Quality Standards

- Every entry must have freshness metadata (Last Updated, Confidence, Verified By).
- Entries must be specific enough for a future agent to act on.
- Don't add entries that duplicate existing ones — update instead.
- Prefer concrete details over vague descriptions.
- Include file paths and line numbers where helpful.

---

## Memory Hygiene

### Section Limits

- Keep individual sections under 200 lines. If a section grows beyond that, split it into subsections.
- Pattern Library: limit to patterns actually used (not aspirational patterns).
- Known Issues: close issues when fixed. Move to Things Already Explored if the fix involved trying and rejecting approaches.

### Conflict Resolution

When memory contradicts code:
1. **Code wins.** Always.
2. Update the memory entry to match reality.
3. Document the discrepancy in the entry.
4. If the discrepancy was significant (agent would have made wrong decisions), also add an ADR to `.ai/decisions.md`.

### Cleanup

- Remove entries that are no longer relevant (e.g., issues that were fixed).
- Mark superseded patterns with deprecation notes.
- Consolidate duplicate entries.
- Remove sections that have never been populated and don't apply to this project.

---

## Verification

After memory maintenance:
- [ ] All sections have freshness metadata.
- [ ] No section exceeds 200 lines.
- [ ] No duplicate entries exist.
- [ ] All file references are valid paths.
- [ ] Pattern Library only contains patterns that actually exist in the codebase.
- [ ] Known Issues only contains currently reproducible issues.
- [ ] Confidence tags are accurate (no INFERENCE presented as FACT).

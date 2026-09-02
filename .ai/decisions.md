# Architectural Decisions Log (ADR)

Append-only. Never delete entries — mark superseded instead.

---

## ADR Template

### YYYY-MM-DD: [Short Decision Title]

**Decision:** [What was decided]

**Why:** [Reasoning — constraints, trade-offs, evidence]

**Alternatives Considered:**
1. [Alternative 1] — [Why rejected]
2. [Alternative 2] — [Why rejected]

**Status:** ACTIVE | SUPERSEDED by [later ADR date/title]

**Consequences:** [Follow-on impacts, migration needs, risks]

---

## 2026-07-10: Two-Layer AI Workspace (Layer 1: CLAUDE.md, Layer 2: .ai/)

**Decision:** Implement a two-layer system: `CLAUDE.md` at workspace root for behavior rules (shared across all tools), and `.ai/` directory at workspace root for shared knowledge (context, architecture, decisions, session, tasks).

**Why:**
- Multiple AI tools (Claude Code, Cursor, Windsurf, Gemini CLI, Codex) need shared behavior and knowledge
- Behavior (how agents work) separates from knowledge (what's true about projects)
- Workspace-root location enables sharing across all projects without duplication
- Mechanical file-loading triggers prevent silent skip of context

**Alternatives Considered:**
1. Single CLAUDE.md with everything — rejected: mixes behavior/knowledge, exceeds 250 lines, project-specific facts leak into shared rules
2. Per-project CLAUDE.md only — rejected: no cross-project knowledge sharing, each tool relearns workspace conventions
3. JSON/YAML for .ai/ files — rejected: markdown is human-editable without parsers, token cost difference negligible

**Status:** ACTIVE

**Consequences:**
- All tools must read CLAUDE.md + .ai/ files per mechanical triggers
- .ai/ files have explicit ownership/update triggers (see CLAUDE.md)
- Project-specific knowledge goes in `projects/<name>/.ai/`, not workspace root

---

*Append new entries above this line. Never delete — mark SUPERSEDED instead.*
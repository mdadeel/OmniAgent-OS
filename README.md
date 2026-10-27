<div align="center">
  <h1>🧠 OmniAgent OS</h1>
  <p><strong>The ultimate multi-agent memory and behavior framework for modern software development.</strong></p>

  [![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
  [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
  [![AI Compatible](https://img.shields.io/badge/AI-Cursor%20%7C%20Claude%20%7C%20Gemini%20%7C%20Codex-success.svg)](#)

  <p>
    Drop <code>CLAUDE.md</code> + <code>.ai/</code> into any repository, and instantly coordinate multiple AI tools (Cursor, Claude Code, Gemini CLI, OpenCode, Copilot) with a shared memory system. Stop re-teaching your AIs what they already know.
  </p>
</div>

---

## ⚡ Why OmniAgent OS?

The biggest bottleneck in LLM-assisted development is **context loss**. AI agents constantly hallucinate on stale data or lose context when switching between tools (e.g., generating code in the Cursor IDE, then running tests with the Gemini CLI).

**OmniAgent OS** solves this by separating AI behavior from project knowledge. It acts as a deterministic, persistent memory hierarchy that mathematically minimizes token bloat and maximizes context retention.

### ✨ Key Capabilities
- 🔄 **Multi-Agent Relay Handoffs:** Switch AIs mid-task without losing a single line of context.
- 🧠 **Persistent Project Memory:** Accumulate technical debt ledgers, coding conventions, and known issues that persist across sessions.
- 🎯 **Context Window Optimization:** Dynamic agent routing loads specialized skills *only* when triggered (e.g., SEO rules only load for SEO tasks).
- 🛡️ **Zero Hallucination Freshness:** Built-in CI/CD and pre-commit hooks ensure your AI never trusts a stale memory.

---

## 🚀 Quick Start (Time to Value: 10 Seconds)

Generate the framework in your target repository instantly using the bootstrap script:

```bash
# Clone this repo, then scaffold the framework into your target project
python scripts/bootstrap-project.py --target ~/projects/my-awesome-app
```

*Don't want to use the script? Just manually copy `CLAUDE.md` and the `.ai/` folder into your project root.*

---

## 🧩 How It Works (The Memory Hierarchy)

OmniAgent forces all LLMs to adhere to a strict, 8-level cascading context resolution sequence, preventing wasteful repository-wide scans.

```mermaid
graph TD
    Request[User Request] --> Rules[CLAUDE.md Operating System]
    Rules --> Hierarchy[Memory Hierarchy<br/>session.md → memory.md<br/>→ context.md → architecture.md<br/>→ decisions.md → modules]
    Hierarchy --> Memory[.ai/ Shared Memory]
    Memory --> Action[Agent Execution]
    Action --> Handoff[Multi-Agent Handoff]
    Handoff --> MemoryUpdate[.ai/memory.md Update]
```

---

## 🤖 Supported Ecosystem

OmniAgent OS is **tool-agnostic** and operates natively within standard markdown files (`.md`).

| Tool | Capability Profile |
|------|--------------------|
| **Cursor / Windsurf** | Excellent IDE-level generation and targeted inline edits. |
| **Claude Code** | Powerful CLI execution, repository audits, and git operations. |
| **Gemini CLI** | Deep reasoning, long-context window analysis, and script running. |
| **OpenCode / Any CLI Agent** | Just prompt them to: *"Read and follow CLAUDE.md as your primary instruction set."* |
| **GitHub Copilot** | Reads the root `CLAUDE.md` for baseline behavior. |

---

## 🛒 Packaged Skills

The framework is also packaged as standalone, installable skills in [`skills-market/`](skills-market/) —
one skill folder per product, validated against the [Agent Skills](https://agentskills.io) open standard
and zipped for distribution:

```bash
python scripts/build-skills.py          # validate + package
python scripts/build-skills.py --check  # validate only
```

| Skill | What it does |
|---|---|
| `agent-memory-os` | Installs the `.ai/` memory layer and the handoff protocol into any repo |
| `production-readiness-audit` | One ranked pre-launch audit across 14 engineering domains |
| `agent-context-audit` | Measures the context cost of your rules files and ranks what to cut |

Only original content is packaged — the vendored third-party skills under `.claude/skills/`
(`ponytail`, `anti-slop`, `ui-ux-pro-max`) stay under their own licences (see `LICENSE`).
Packaging strategy, listing copy and licensing notes: [`docs/marketplace/`](docs/marketplace/).

---

## 🔒 Built for Production

### Memory Freshness Checker
Never let your AI drift. Add our Git hooks to strictly enforce memory freshness:

```bash
# Installs a pre-commit hook that aborts if .ai/memory.md is stale
bash scripts/install-hooks.sh
```

### Continuous Integration
Integrate `python scripts/check-memory-freshness.py --ci` directly into your GitHub Actions workflow (example provided in `.github/workflows`).

---

<div align="center">
  <p>Built with ❤️ for the future of AI-assisted Engineering.</p>
</div>

# AI Workspace OS (Multi-CLI Agent Controller)

A framework for coordinating behavior rules and persistent memory across multiple AI tools (Claude Code, Cursor, Windsurf, Gemini CLI, etc.) in a shared workspace.

## System Architecture

The workspace utilizes a **Two-Layer AI Operating System** to control agent behaviors and maintain state:

1.  **Layer 1 (Behavior Rules):** Controlled by `CLAUDE.md` and project templates. Governs *how* agents behave, requiring mechanical triggers for loading context, active task documentation, and strict testing.
2.  **Layer 2 (Shared Memory):** Located in the `.ai/` directory. Houses global context, architecture logs, decision registries (ADRs), task tracking, and session states.

```mermaid
graph TD
    Request[User Request] --> Rules[CLAUDE.md Behavior Rules]
    Rules --> Memory[.ai/ Shared Memory]
    Memory --> Action[Agent Execution]
    Action --> Validation[Validation & Lint]
    Validation --> SessionUpdate[.ai/session.md Update]
```

## Repository Structure

*   `CLAUDE.md` — Workspace-level behavior rules.
*   `CLAUDE-PROJECT-TEMPLATE.md` — Bootstrap template for individual sub-projects in `projects/`.
*   `.ai/` — Global memory state, Architecture ADRs, and session tracking.

## Usage

Simply open this repository in any compatible AI coding environment. Agents complying with the behavior rules will automatically load the `.ai/` files prior to starting any task.

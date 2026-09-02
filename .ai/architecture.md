# Project Architecture

## System Overview

<!-- High-level description of what this project does, its architecture style, and major components. -->

## Tech Stack

| Layer | Technology | Purpose |
|-------|------------|---------|
| Frontend | <!-- Framework --> | <!-- Role --> |
| Backend | <!-- Framework --> | <!-- Role --> |
| Database | <!-- Technology --> | <!-- Role --> |
| Infra | <!-- Platform --> | <!-- Role --> |

## Key Boundaries

| Layer | Location | Purpose |
|-------|----------|---------|
| <!-- API | Presentation | Handles HTTP requests --> | <!-- Controllers/, routes/ --> | <!-- Entry point --> |
| <!-- Service | Business Logic | Domain rules, orchestration --> | <!-- Services/ --> | <!-- Core logic --> |
| <!-- Data | Persistence | Database access, repositories --> | <!-- Repositories/, models/ --> | <!-- Data access --> |

## Data Flow

<!-- Describe the request/response flow through the system. Include a diagram if helpful. -->

```
[Client] → [API Gateway] → [Controller] → [Service] → [Repository] → [Database]
```

## Module Structure

<!-- List major modules and their responsibilities. This should grow as the codebase grows. -->

| Module | Responsibility | Key Files |
|--------|---------------|-----------|
| <!-- Auth --> | <!-- Authn/z, sessions --> | <!-- auth/ --> |
| <!-- Users --> | <!-- User management --> | <!-- users/ --> |
| <!-- Core domain --> | <!-- Business logic --> | <!-- core/ --> |

---

*Update this file when the architecture changes — new subsystems, layer changes, or data flow modifications. Hard requirement of finishing any task that modifies architecture.*

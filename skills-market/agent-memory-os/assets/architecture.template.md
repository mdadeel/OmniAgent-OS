# Architecture

## Overview

<2-4 sentences: the system's shape and the style it follows.>

## Layers and boundaries

| Layer | Location | May depend on | Must never |
|---|---|---|---|
| API / handlers |  | services | touch the database directly |
| Services |  | repositories | import framework request/response types |
| Repositories |  | database driver | contain business rules |

## Data flow

```
request → <handler> → <service> → <repository> → <database>
                          ↓
                    <side effects: queue, email, webhook>
```

## Module map

| Module | Owns | Entry point | Notes |
|---|---|---|---|
|  |  |  |  |

## External services

| Service | Used for | Failure behaviour |
|---|---|---|
|  |  |  |

## Do not touch without asking

- <files or areas that carry unusual risk, and why>

---

*Update when a boundary, module, or dependency changes. Not when a task finishes.*

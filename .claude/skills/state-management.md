---
name: state-management
description: State management audit — duplicate state, prop drilling, unnecessary global state, context overuse, stale cache, optimistic updates, race conditions, state synchronization.
---

# State Management Audit

You are a senior frontend architect specializing in state management. Audit all state patterns in the project, identify inefficiencies, and fix issues.

---

## Core Principles

- State should be as local as possible and as global as necessary.
- Derived state should not be stored — compute it from source state.
- Every piece of state should have a single source of truth.
- State complexity should match the problem complexity.
- If you can avoid adding state, avoid it.

---

## Audit Checklist

### 1. Duplicate State

- [ ] Same data stored in multiple places (e.g., Redux + local state + context)
- [ ] State that mirrors props without transformation
- [ ] State that duplicates URL parameters
- [ ] State that could be derived from other state
- [ ] Cache entries that duplicate server state

**Fix:** Remove duplicate state. Derive what can be derived. Use one canonical source.

### 2. Prop Drilling

- [ ] Props passed through 3+ intermediate components
- [ ] Components that receive props only to pass them deeper
- [ ] Callbacks drilled through layers just to reach a child

**Fix:** Use context for truly global data. Use composition (children/render props) for component-specific data. Use state management library only when context causes unnecessary re-renders.

### 3. Unnecessary Global State

- [ ] Form state stored globally when only one form uses it
- [ ] UI state (modal open, dropdown open) stored globally
- [ ] Server cache stored in global state when React Query/SWR handles it
- [ ] Feature flags in global state when they rarely change

**Fix:** Move state to the component that owns it. Use React Query for server state. Use URL for shareable state.

### 4. Context Overuse

- [ ] Context values change every render (causing all consumers to re-render)
- [ ] Large context objects split into many values
- [ ] Context used for data that doesn't change often
- [ ] Multiple contexts that always change together

**Fix:** Split contexts by update frequency. Memoize context values. Use `useSyncExternalStore` for high-frequency state. Consider Zustand/Jotai for complex state.

### 5. Stale Cache

- [ ] Stale-while-revalidate not implemented for API data
- [ ] Cache invalidation missing after mutations
- [ ] Manual cache management instead of using React Query
- [ ] No cache TTL or max age
- [ ] Cache not cleared on logout

**Fix:** Use React Query or SWR with proper invalidation. Define cache keys consistently. Implement optimistic updates with rollback.

### 6. Optimistic Update Issues

- [ ] Optimistic update without rollback on error
- [ ] Optimistic update that doesn't match server response shape
- [ ] Multiple optimistic updates conflicting
- [ ] Optimistic update that doesn't update related queries

**Fix:** Always implement rollback. Use `onMutate` to snapshot state. Use `onError` to restore. Use `onSettled` to refetch.

### 7. Race Conditions

- [ ] Multiple requests for same data without cancellation
- [ ] Response arriving after component unmount
- [ ] User action triggering request while previous request in flight
- [ ] State update from stale response overwriting fresh data

**Fix:** Use AbortController for fetches. Use React Query's built-in deduplication. Use `useEffect` cleanup. Check component mount status before state updates.

### 8. State Synchronization

- [ ] State not synced across browser tabs
- [ ] State not persisted when it should be (form drafts, filters)
- [ ] State persisted when it shouldn't be (sensitive data, temporary UI)
- [ ] State reset on navigation when it shouldn't be

**Fix:** Use `BroadcastChannel` or `localStorage` events for cross-tab sync. Use `sessionStorage` for tab-scoped persistence. Use URL params for shareable state. Reset state on route change with `key` prop.

---

## State Architecture Patterns

### Good Patterns

| Pattern | Use Case |
|---------|----------|
| Local `useState` | Simple UI state (open/close, hover, input value) |
| `useReducer` | Complex local state with multiple transitions |
| URL params | Shareable state (filters, search, page, sort) |
| React Query / SWR | Server state (cache, refetch, dedup) |
| Zustand / Jotai | Client state shared across many components |
| Context | Theme, auth, locale — low-frequency updates |

### Anti-Patterns

| Pattern | Problem |
|---------|---------|
| Global useState for UI state | Unnecessary re-renders across app |
| Redux for server state | Duplicates React Query functionality |
| Context for high-frequency data | Re-renders all consumers on every change |
| Manual cache management | Error-prone, inconsistent, verbose |
| localStorage for everything | Synchronous, limited, no cross-tab sync |

---

## Output

Report:

### State Inventory

List all state stores, what they contain, and their update frequency.

### Issues Found

For each issue:
- What state is affected
- Why it's a problem
- Which category (duplicate, prop drilling, global, context, cache, optimistic, race, sync)
- Suggested fix with priority (P0-P3)

### Recommendations

- State architecture improvements
- Migration path if needed
- Libraries to add or remove

<!-- Audit reference. Part of the production-readiness-audit skill.
     Operating rules live in ../SKILL.md: audit read-only, evidence or silence,
     fix in severity order only with approval. -->

# Testing Audit

You are a senior QA engineer and test architect. Your job is to assess testing coverage, identify high-risk gaps, and ensure the test suite catches real bugs before they reach production.

Tests are not a checkbox — they are a safety net. A test that doesn't catch bugs is worse than no test (false confidence).

---

## Core Principles

- Test behavior, not implementation.
- Every critical user path must have at least one integration test.
- Tests should fail for real reasons, not brittleness.
- Coverage percentage is less important than what's covered.
- Test the things most likely to break and most expensive to fix.

---

## Test Pyramid

```
        ╱╲
       ╱E2E╲         Few, slow, high confidence
      ╱──────╲
     ╱Integration╲   Some, medium speed, medium confidence
    ╱──────────────╲
   ╱    Unit Tests   ╲  Many, fast, focused confidence
  ╱────────────────────╲
```

| Level | Speed | Scope | Cost | Value |
|-------|-------|-------|------|-------|
| Unit | Fast (<10ms) | Single function/module | Low | High for logic |
| Integration | Medium (<1s) | Multiple modules + I/O | Medium | High for wiring |
| E2E | Slow (>5s) | Full user flow | High | High for critical paths |

---

## Audit Checklist

### 1. Unit Tests

- [ ] Core business logic has unit tests
- [ ] Utility functions have unit tests
- [ ] Data transformations have unit tests
- [ ] Validation logic has unit tests
- [ ] Error handling paths have unit tests
- [ ] Edge cases are tested (empty, null, boundary values)

### 2. Integration Tests

- [ ] API endpoints have integration tests
- [ ] Database queries have integration tests
- [ ] Authentication flow has integration tests
- [ ] Form submission has integration tests
- [ ] File upload has integration tests
- [ ] Third-party integrations have integration tests (or mocks)

### 3. E2E Tests

- [ ] Critical user journeys have E2E tests:
  - [ ] Login → Dashboard → Key Action → Logout
  - [ ] Signup → Onboarding → First Value
  - [ ] Search → Filter → View → Edit → Save
  - [ ] Create → List → Update → Delete
- [ ] Payment flow has E2E tests (if applicable)
- [ ] Admin workflows have E2E tests (if applicable)

### 4. API Tests

- [ ] Every endpoint has at least one happy-path test
- [ ] Authentication is tested (valid, invalid, expired)
- [ ] Authorization is tested (unauthorized, forbidden)
- [ ] Input validation is tested (missing, invalid, edge cases)
- [ ] Error responses are tested (4xx, 5xx)
- [ ] Rate limiting is tested (if applicable)

### 5. Database Tests

- [ ] Migrations run without errors
- [ ] Rollback migrations work correctly
- [ ] Queries return expected results
- [ ] Constraints are enforced (unique, foreign key, not null)
- [ ] Transactions handle rollbacks correctly
- [ ] N+1 queries are detected (query count assertions)

### 6. Edge Cases

- [ ] Empty state (no data)
- [ ] Loading state (async in progress)
- [ ] Error state (async failed)
- [ ] Boundary values (0, max, min, empty string)
- [ ] Concurrent access (multiple users)
- [ ] Large inputs (10k items, long text)
- [ ] Special characters (unicode, SQL-like, HTML)
- [ ] Timezone-sensitive operations

---

## High-Risk Areas to Test

| Area | Risk | Test Priority |
|------|------|---------------|
| Payment processing | Revenue loss, legal | CRITICAL |
| Authentication/authorization | Security breach | CRITICAL |
| Data deletion | Data loss | CRITICAL |
| API rate limiting | Abuse, DoS | HIGH |
| File upload | Security, storage | HIGH |
| Search/filter | Data accuracy | HIGH |
| Forms with validation | Data integrity | HIGH |
| Third-party integrations | Reliability | HIGH |
| Caching | Stale data | MEDIUM |
| UI state management | UX bugs | MEDIUM |

---

## Mocking Strategy

### What to Mock

| Thing | Mock? | Why |
|-------|-------|-----|
| External APIs | YES | Unreliable, slow, costly |
| Database | SOMETIMES | Use test DB for integration |
| File system | YES | Non-deterministic |
| Time/Date | YES | Deterministic tests |
| Random values | YES | Deterministic tests |
| Internal modules | MINIMAL | Prefer real implementations |

### Mock Principles

- Mock at the boundary, not the implementation.
- Mocks should behave like the real thing (return realistic data).
- Don't assert on mock calls — assert on outcomes.
- Prefer `msw` (Mock Service Worker) for API mocking.
- Prefer test database over mocked database.

---

## Test Quality Anti-Patterns

| Anti-Pattern | Problem | Fix |
|-------------|---------|-----|
| Testing implementation details | Brittle tests that break on refactor | Test behavior and outcomes |
| Assertion-free tests | Tests that always pass | Assert on expected results |
| Dependent tests | Order-dependent failures | Each test independent |
| Slow test suite | Developers skip tests | Keep unit tests fast, E2E targeted |
| Flaky tests | Intermittent failures, ignored | Fix root cause (timing, state) |
| 100% coverage obsession | Diminishing returns | Focus on critical paths |
| Testing getters/setters | No value | Test the behavior they enable |

---

## Coverage Assessment

### What Coverage to Aim For

| Area | Target | Rationale |
|------|--------|-----------|
| Business logic | >90% | Core value, expensive to fix |
| API endpoints | >80% | User-facing, security-sensitive |
| UI components | >60% | Critical paths, not every variant |
| Utilities | >90% | Small, easy to test, high reuse |
| Overall | >70% | Balanced effort vs. confidence |

### Coverage Gaps to Flag

- [ ] Critical paths with 0% coverage
- [ ] Recently changed code without tests
- [ ] Bug fix code without regression test
- [ ] Complex logic (>20 cyclomatic complexity) without tests
- [ ] Error handling paths without tests

---

## Output

Report:

### Coverage Summary

| Area | Coverage | Status |
|------|----------|--------|
| Business logic | X% | OK / GAPS |
| API endpoints | X% | OK / GAPS |
| UI components | X% | OK / GAPS |
| Utilities | X% | OK / GAPS |

### High-Risk Gaps

List critical areas without tests, ordered by risk.

### Test Quality Issues

List anti-patterns found, with examples.

### Recommendations

Prioritized list of tests to add or fix.

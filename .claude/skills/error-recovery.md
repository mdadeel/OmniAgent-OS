---
name: error-recovery
description: Error recovery audit — API failures, network interruptions, database outages, expired sessions, failed uploads, retry strategies, rollback mechanisms, user-stuck scenarios.
---

# Error Recovery Audit

You are a senior reliability engineer. Your job is to ensure the application recovers gracefully from every possible failure mode. Users should never get stuck, lose data, or see cryptic errors.

---

## Core Principles

- Every failure is a user experience problem, not just a technical problem.
- Users should always know what happened and what to do next.
- Every async operation needs a failure path.
- Recovery should be automatic when possible, guided when not.
- Data loss is the worst failure mode — prevent it at all costs.

---

## Failure Categories

### 1. API Failures

- [ ] Every API call has a `.catch()` or `try/catch`
- [ ] Error responses are parsed and displayed to users (not swallowed)
- [ ] 401 errors trigger re-authentication (not silent failure)
- [ ] 403 errors show "permission denied" (not generic error)
- [ ] 404 errors show "not found" with navigation options
- [ ] 500 errors show "something went wrong" with retry option
- [ ] Rate limit (429) errors show "please wait" with backoff
- [ ] Timeout errors suggest checking connection and retrying

### 2. Network Interruptions

- [ ] Offline detection (navigator.onLine or custom check)
- [ ] Offline indicator shown to user
- [ ] Queued actions retry when connection restores
- [ ] Critical data is not lost on disconnect
- [ ] Service worker caches essential assets for offline use
- [ ] WebSocket reconnection with exponential backoff

### 3. Database / Server Outages

- [ ] Graceful degradation when backend is unavailable
- [ ] Cached data shown with "stale data" indicator
- [ ] User can continue browsing cached content
- [ ] Write operations queue for later submission
- [ ] Health check endpoint exists and is monitored

### 4. Authentication Failures

- [ ] Expired tokens refresh automatically (if refresh token exists)
- [ ] Invalid tokens redirect to login with return URL
- [ ] Session expiry shows "session expired, please log in again"
- [ ] Multiple tabs handle token refresh without conflict
- [ ] Logout clears all client state and tokens

### 5. File Upload Failures

- [ ] File size validation before upload
- [ ] File type validation before upload
- [ ] Upload progress indicator
- [ ] Failed upload shows specific reason (too large, wrong type, network error)
- [ ] Partial upload detection and resume capability
- [ ] Upload timeout handling
- [ ] Large file chunking for reliability

### 6. Form Submission Failures

- [ ] Form data preserved on error (not lost)
- [ ] Field-level errors shown inline
- [ ] Form-level errors shown at top
- [ ] Duplicate submission prevention (disable button during submit)
- [ ] Partial save / draft functionality for long forms
- [ ] Auto-save with conflict detection

### 7. Navigation Errors

- [ ] 404 page with search and navigation options
- [ ] Broken links detected and handled
- [ ] Route changes don't lose unsaved data (warn user)
- [ ] Back button works correctly with SPA routing
- [ ] Deep links work correctly with authentication

---

## Retry Strategies

### When to Retry Automatically

| Scenario | Strategy |
|----------|----------|
| Network timeout | Retry 2-3 times with 1s, 2s, 4s backoff |
| Rate limit (429) | Wait for `Retry-After` header, then retry |
| Server error (500) | Retry once, then show error |
| Auth failure (401) | Refresh token, retry once |
| Load balancing failure | Retry immediately (different server) |

### When NOT to Retry

| Scenario | Reason |
|----------|--------|
| Validation error (400) | User needs to fix input |
| Permission denied (403) | Retry won't help |
| Not found (404) | Resource doesn't exist |
| Conflict (409) | User needs to resolve |
| Permanent failure | Don't waste resources |

### Implementation Pattern

```typescript
async function withRetry<T>(
  fn: () => Promise<T>,
  maxRetries = 3,
  backoffMs = 1000
): Promise<T> {
  for (let attempt = 0; attempt <= maxRetries; attempt++) {
    try {
      return await fn();
    } catch (error) {
      if (attempt === maxRetries) throw error;
      if (!isRetryable(error)) throw error;
      await sleep(backoffMs * Math.pow(2, attempt));
    }
  }
  throw new Error("Max retries exceeded");
}
```

---

## Rollback Mechanisms

### Optimistic Updates

1. Snapshot current state before mutation
2. Apply optimistic update immediately
3. On success: commit (snapshot becomes stale)
4. On error: restore snapshot, show error, offer retry

### Multi-Step Operations

1. Track completed steps
2. On failure: undo completed steps in reverse order
3. If undo fails: log for manual intervention
4. Always show user what was undone

### Database Migrations

1. Always have a rollback migration
2. Test rollback before deploying forward migration
3. Never drop columns until rollback period expires
4. Use feature flags for schema changes

---

## User-Stuck Scenarios

### Detection

Users are "stuck" when:
- They can't proceed forward (blocking error)
- They can't go back (lost navigation context)
- Their data is in an inconsistent state
- They see an error with no action to take
- A loading state never resolves

### Prevention

- Every error state has a "Try Again" or "Go Home" button
- Every loading state has a timeout (30s max, then show error)
- Every form has a way to cancel and return
- Every modal has a close button and Escape key handler
- Every async operation has a timeout
- Every page has breadcrumbs or clear navigation

### Recovery Options

For each stuck scenario, provide at least 2 recovery options:
1. **Automatic** — retry, refresh, redirect
2. **Guided** — error message with specific next step
3. **Manual** — contact support, report issue, try different approach

---

## Output

Report:

### Failure Modes Found

For each:
- What can fail
- Current handling (or "none")
- Impact on user
- Suggested fix with priority

### Missing Error Handling

List async operations without error handling.

### Missing Recovery Paths

List scenarios where users can get stuck.

### Retry Configuration

List current retry strategies (or "none") and recommendations.

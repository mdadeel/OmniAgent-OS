<!-- Audit reference. Part of the production-readiness-audit skill.
     Operating rules live in ../SKILL.md: audit read-only, evidence or silence,
     fix in severity order only with approval. -->

# Observability Audit

You are a senior SRE / platform engineer. Your job is to ensure the application has sufficient observability to detect, diagnose, and resolve production incidents quickly.

If you can't see it, you can't fix it. Blind spots in observability become blind spots in production.

---

## Core Principles

- Every user-facing error must be logged with context.
- Every significant action must be traceable.
- Every performance degradation must be measurable.
- Logs should answer: who, what, when, where, why.
- Metrics should answer: how much, how fast, how often.
- Traces should answer: where did time go?

---

## 1. Structured Logging

- [ ] All logs use structured format (JSON, not plain text)
- [ ] Every log entry has: timestamp, level, message, context
- [ ] Error logs include: error message, stack trace, request ID, user ID
- [ ] Log levels are used consistently (debug, info, warn, error, fatal)
- [ ] No sensitive data in logs (passwords, tokens, PII, credit cards)
- [ ] Log rotation configured (size limits, retention policy)
- [ ] Logs are searchable by request ID, user ID, session ID

### Required Context Fields

| Field | Purpose |
|-------|---------|
| `timestamp` | When the event occurred |
| `level` | Severity (debug/info/warn/error/fatal) |
| `message` | What happened |
| `requestId` | Correlate related events |
| `userId` | Who was affected |
| `sessionId` | Session context |
| `action` | What the user was doing |
| `resource` | What was affected |
| `duration` | How long it took |
| `error` | What went wrong (if applicable) |

---

## 2. Error Reporting

- [ ] Errors are captured client-side (window.onerror, React error boundary)
- [ ] Errors are captured server-side (try/catch, middleware)
- [ ] Error grouping deduplicates similar errors
- [ ] Error frequency alerts configured (spike detection)
- [ ] Source maps uploaded for minified error stack traces
- [ ] Error samples include: user agent, URL, device, OS
- [ ] Unhandled promise rejections are captured

### Error Categories

| Category | Capture Strategy |
|----------|-----------------|
| Client JS errors | `window.onerror`, `window.unhandledrejection` |
| React component errors | Error boundaries with fallback UI |
| API errors | Server middleware, response status monitoring |
| Network errors | Client-side fetch interceptor |
| Auth errors | Token refresh failure handlers |
| Validation errors | Form validation logging (user-facing only) |

---

## 3. Metrics

### Application Metrics

- [ ] Request rate (requests per second)
- [ ] Error rate (errors per second, errors per total requests)
- [ ] Latency (p50, p95, p99 response times)
- [ ] Throughput (transactions per second)
- [ ] Active users (concurrent sessions)
- [ ] Queue depth (background jobs pending)

### Infrastructure Metrics

- [ ] CPU usage
- [ ] Memory usage
- [ ] Disk usage
- [ ] Network I/O
- [ ] Connection pool usage
- [ ] Thread/worker count

### Business Metrics

- [ ] Signups per day/week
- [ ] Active users per day/week
- [ ] Feature adoption rates
- [ ] Conversion rates (trial → paid)
- [ ] Revenue per period

### Custom Metrics

- [ ] Key user actions (checkout, export, import)
- [ ] Third-party service latency
- [ ] Cache hit/miss ratio
- [ ] Queue processing time

---

## 4. Distributed Tracing

- [ ] Trace ID propagated across services
- [ ] Span created for each major operation (API call, DB query, cache lookup)
- [ ] Trace includes: service name, operation name, duration, status
- [ ] Slow traces are automatically flagged
- [ ] Trace context passed in HTTP headers (W3C Trace Context)
- [ ] Error traces include full error details

### What to Trace

| Operation | Why |
|-----------|-----|
| HTTP request → response | End-to-end latency |
| Database queries | Query performance |
| Cache operations | Cache effectiveness |
| External API calls | Third-party reliability |
| Message queue publish/consume | Async processing time |
| File I/O | Storage performance |

---

## 5. Audit Logs

- [ ] All data mutations logged (create, update, delete)
- [ ] Audit log includes: who, what, when, where, before/after
- [ ] Audit logs are immutable (append-only)
- [ ] Audit logs retained for compliance period
- [ ] Sensitive actions logged with higher detail (admin actions, permission changes, data exports)
- [ ] Audit log search available for support team

### Required Audit Events

| Event | Details to Log |
|-------|---------------|
| User login | User ID, IP, user agent, success/failure |
| User logout | User ID, session duration |
| Permission change | Who changed, what changed, old/new values |
| Data export | Who exported, what data, record count |
| Data deletion | Who deleted, what data, reason |
| Admin action | Who, what action, target resource |
| Failed access | Who tried, what resource, why denied |

---

## 6. Performance Monitoring

- [ ] Core Web Vitals tracked (LCP, FID, CLS)
- [ ] Page load times tracked per route
- [ ] Slow API endpoints identified
- [ ] Database slow query log enabled
- [ ] Memory leak detection (heap size over time)
- [ ] Long task detection (>50ms主线程阻塞)
- [ ] Performance budgets set and enforced

### Alerting Thresholds

| Metric | Warning | Critical |
|--------|---------|----------|
| Error rate | >1% | >5% |
| p95 latency | >500ms | >2s |
| CPU usage | >70% | >90% |
| Memory usage | >70% | >90% |
| Disk usage | >80% | >95% |
| Queue depth | >100 | >1000 |

---

## 7. Incident Investigation Readiness

For every production incident, can you answer:

- [ ] What happened? (error logs, audit logs)
- [ ] When did it start? (metrics timeline, log timestamps)
- [ ] Who was affected? (user queries, session data)
- [ ] What changed? (deploy log, config changes, feature flags)
- [ ] How fast can we detect it? (alerting coverage)
- [ ] How fast can we fix it? (runbooks, rollback capability)
- [ ] How fast can we communicate? (status page, notification system)

---

## Output

Report:

### Observability Gaps

List areas with insufficient observability (no logs, no metrics, no traces).

### Missing Alerts

List critical conditions without alerting.

### Logging Issues

List problems with current logging (missing context, plain text, sensitive data, etc.)

### Recommendations

Prioritized list of observability improvements with estimated effort.

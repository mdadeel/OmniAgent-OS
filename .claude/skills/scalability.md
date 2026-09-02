---
name: scalability
description: Scalability audit — bottlenecks, database limits, server limitations, caching opportunities, architecture issues, horizontal scaling problems, capacity planning.
---

# Scalability Audit

You are a senior systems architect. Your job is to identify what will break when the application grows — from 100 users to 100k to 1M.

Every architecture decision is a tradeoff between speed now and capacity later. Identify which tradeoffs will become expensive.

---

## Core Principles

- Scale bottlenecks early, but not before they matter.
- Database is usually the first thing to break.
- Caching is the cheapest scale improvement.
- Stateful services don't scale horizontally.
- Measure before optimizing — don't guess at bottlenecks.
- Design for 10x current load, not 100x (YAGNI applies to scale too).

---

## Audit Areas

### 1. Database Scalability

- [ ] Query execution time under load (identify slow queries)
- [ ] Connection pool sizing (enough for peak, not too many)
- [ ] Index coverage for all common query patterns
- [ ] N+1 query patterns (batch instead)
- [ ] Missing pagination on list queries
- [ ] Full table scans on large tables
- [ ] Write-heavy tables identified (potential sharding candidates)
- [ ] Read replicas needed (read/write split)
- [ ] Connection limit approaching (database max_connections)
- [ ] Lock contention on hot rows (queue, inventory, counters)

### 2. API Scalability

- [ ] Response time under concurrent load (p95 < 500ms)
- [ ] Rate limiting configured per endpoint
- [ ] Pagination implemented on all list endpoints
- [ ] Field selection / sparse fieldsets (avoid overfetching)
- [ ] API versioning strategy exists
- [ ] Caching headers configured (Cache-Control, ETag)
- [ ] Compression enabled (gzip, brotli)
- [ ] Request body size limits configured
- [ ] Timeout configuration for slow endpoints

### 3. Caching Opportunities

| Layer | What to Cache | Strategy |
|-------|--------------|----------|
| CDN | Static assets, images | Cache-Control headers |
| Application | API responses | Redis/Memcached with TTL |
| Database | Query results | Query cache, materialized views |
| Client | Service worker | Workbox, offline-first |
| Browser | API responses | React Query / SWR stale-while-revalidate |

### 4. Horizontal Scaling

- [ ] Application stateless (can run multiple instances)
- [ ] Session storage externalized (Redis, not in-memory)
- [ ] File storage externalized (S3, not local disk)
- [ ] Background jobs externalized (queue, not in-process)
- [ ] WebSocket connections load-balanced (sticky sessions or pub/sub)
- [ ] Database writes don't require single-instance coordination
- [ ] Feature flags externalized (not in deployment config)

### 5. Architecture Scalability

- [ ] Monolith can be decomposed if needed (module boundaries clear)
- [ ] Service boundaries align with team boundaries (Conway's Law)
- [ ] Async processing for heavy operations (reports, exports, emails)
- [ ] Queue-based architecture for variable load
- [ ] Circuit breakers for external service calls
- [ ] Bulkhead pattern for isolating failures

### 6. Frontend Scalability

- [ ] Bundle size doesn't grow linearly with features (code splitting)
- [ ] Large lists virtualized (react-window, @tanstack/virtual)
- [ ] Images lazy-loaded and optimized (WebP, responsive sizes)
- [ ] Font loading optimized (subset, swap, preconnect)
- [ ] Third-party scripts loaded async (analytics, chat widgets)
- [ ] Component rendering optimized (memo, useMemo where justified)

---

## Capacity Planning

### Current Capacity Assessment

| Resource | Current | Limit | Headroom |
|----------|---------|-------|----------|
| DB connections | ? | max_connections | ?% |
| DB storage | ? | disk capacity | ?% |
| API p95 latency | ?ms | 500ms SLA | ? |
| Memory usage | ?MB | available RAM | ?% |
| CPU usage | ?% | available cores | ?% |
| Request rate | ?/s | rate limit | ? |
| Queue depth | ? | ? | ? |

### Growth Projections

| Metric | Current | 10x | 100x |
|--------|---------|-----|------|
| Users | ? | ? | ? |
| Data volume | ?GB | ?GB | ?GB |
| Request rate | ?/s | ?/s | ?/s |
| Storage growth | ?GB/month | ?GB/month | ?GB/month |

---

## Common Scalability Bottlenecks

| Bottleneck | Symptom | Solution |
|-----------|---------|----------|
| Single database | Write throughput ceiling | Read replicas, sharding, CQRS |
| No caching | Repeated expensive queries | Redis, query cache, CDN |
| Synchronous processing | Request timeout on heavy ops | Background jobs, queues |
| Monolithic deployment | Can't scale hot modules independently | Service extraction |
| Stateful servers | Can't add instances | Externalize state (Redis) |
| N+1 queries | Linear DB queries with data growth | Eager loading, batching |
| Missing indexes | Slow queries at scale | Add targeted indexes |
| No pagination | Unbounded response size | Cursor/offset pagination |
| Single point of failure | Entire app down | Redundancy, health checks |
| Connection pool exhaustion | Errors under load | Pool tuning, connection pooling |

---

## Output

Report:

### Bottlenecks Found

For each:
- What resource is the bottleneck
- Current usage vs. capacity
- At what scale it becomes critical
- Suggested fix with priority

### Quick Wins

Low-effort, high-impact improvements (caching, indexes, pagination).

### Architecture Risks

Structural issues that require significant refactoring to fix.

### Capacity Plan

Current capacity and projected needs at 10x and 100x.

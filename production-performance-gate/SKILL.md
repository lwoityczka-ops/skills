---
name: production-performance-gate
description: Prepare a web application, API or service for launch by reviewing caching, background jobs, database indexes, load testing and horizontal scaling with cost-conscious evidence and rollback.
---

# Production performance gate

Run before an actual launch or major scale change, not as a reason to add infrastructure to a prototype. Identify traffic assumptions, SLOs (latency, error rate, throughput), budget, service limits and sensitive data. Baseline representative requests with synthetic data in authorized staging. Never send unbounded traffic to a live or third-party system.

| Gate | Evaluate | Evidence |
|---|---|---|
| Cache | Cache only where justified; correct user/tenant keys, TTL and invalidation; never leak private or authorization-dependent data; safe cache-miss behavior | Hit ratio, latency and stale/unauthorized access tests |
| Background jobs | Offload long operations only as needed; bounded concurrency, timeouts, retries with backoff, idempotency, dead-letter recovery, job observability | Duplicate/retry/failure tests and queue lag |
| Database indexes | Inspect query plans for frequent paths, joins, filters and sort patterns; index selectively; check writes, migration locks, rollback and storage overhead | EXPLAIN or equivalent, representative p95 and migration plan |
| Load testing | Validate expected peak, gradual ramp, limited stress and soak with a stop threshold; isolate payments, emails and external APIs using sandboxes/mocks | Workload assumptions, p50/p95/p99, errors, resources and bottlenecks |
| Horizontal scaling | Verify stateless application instances or shared state, sticky-session assumptions, connection pools, coordinated jobs, graceful termination, rate limits and cost | Two-instance or equivalent test; capacity and rollback plan |

Prefer inexpensive measured changes before new services; defer horizontal scaling until evidence warrants it. Include monitoring, resource quotas and alert thresholds. For each gate report PASS, FAIL, NOT TESTED, or N/A with rationale, evidence, owner, next step and estimated cost implication. Never label an untested critical path ready. Do not provision, deploy or alter production without authorization.

---
name: background-job-reliability
description: Design reliable asynchronous processing.
---

# background-job-reliability

Reuse production-performance-gate. Prefer existing database-backed jobs before new infrastructure. Use durable state, idempotency keys, bounded concurrency, retry backoff, deadlines, cancellation and dead-letter handling. Authorize job status and artifacts by owner. Test crash recovery and duplicate delivery; never send real emails or publish during tests.

Report PASS, FAIL, NOT TESTED or N/A with evidence, owner and next action. Do not claim runtime installation or launch readiness without verification.

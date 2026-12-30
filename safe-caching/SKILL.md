---
name: safe-caching
description: Improve performance without leaking private data.
---

# safe-caching

Reuse production-performance-gate. Measure baseline and select cache only when justified. Include tenant, authorization context, model/version and input hash in applicable keys; avoid caching sensitive learner records by default. Set TTL, invalidation and size limits; test stale data, cross-tenant denial and outage fallback. Consider Valkey only after measurement.

Report PASS, FAIL, NOT TESTED or N/A with evidence, owner and next action. Do not claim runtime installation or launch readiness without verification.

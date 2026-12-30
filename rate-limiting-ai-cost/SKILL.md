---
name: rate-limiting-ai-cost
description: Control request abuse and AI spending.
---

# rate-limiting-ai-cost

Set per-user, tenant and global quotas, token/output limits, concurrency and request deadlines. Reserve estimated cost atomically before calling providers; reconcile actual usage; fail closed when budget enforcement is unavailable. Return 429 with retry guidance. Test concurrent requests, retries, quota reset and provider failures with mocks; no paid calls without approval.

Report PASS, FAIL, NOT TESTED or N/A with evidence, owner and next action. Do not claim runtime installation or launch readiness without verification.

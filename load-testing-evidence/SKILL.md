---
name: load-testing-evidence
description: Measure capacity safely in authorized staging.
---

# load-testing-evidence

Reuse production-performance-gate. Define peak workload and latency/error/cost thresholds before tests. Use synthetic data and mocked paid services. Ramp gradually, stop on thresholds, record p95/p99, throughput, saturation and queue lag. Consider k6; never load test production or third parties without explicit authorization.

Report PASS, FAIL, NOT TESTED or N/A with evidence, owner and next action. Do not claim runtime installation or launch readiness without verification.

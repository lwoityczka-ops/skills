# Production quality gates

Use launch-security-gate and production-performance-gate before a real launch and the maintenance skills below where relevant. In Spec Kit, identify applicable controls during specification, define tests and success thresholds in plan, map to tasks, and attach results before release.

| Control | Evidence to obtain |
|---|---|
| Functionality and error recovery | Acceptance tests, invalid input and rollback |
| Authentication/database authorization | Anonymous, expired, revoked, cross-user and cross-role denial |
| Secrets and dependencies | Redacted scan results, reviewed pinned dependencies, no secrets in artifacts |
| Data/privacy | Inventory, retention/deletion, access scope, approved processing |
| AI cost and rate limits | Concurrent quota reservation, refusal at limits, mocked provider failure |
| Background jobs | Restart, retries, duplicate delivery, authorization and cancellation |
| Caching | Stale data, tenant isolation and invalidation tests |
| Load and observability | Agreed thresholds, bounded staging tests, resource usage |
| Visual/audio/accessibility | Representative views, keyboard and mobile where relevant; audio/caption sync and muted/audible playback where relevant |
| Licensing and recovery | License/asset ledger, restore test and documented rollback |

Each record: control, criticality, applicability, result (PASS/FAIL/NOT TESTED/N/A), evidence link or command, environment, accountable owner and next action. N/A requires rationale. Unresolved critical FAIL or NOT TESTED blocks release. No test result certifies legal compliance, psychometric validation or independent release approval. No production or destructive testing without authorization.

## Local structural evidence check

Copy `governance/evidence-example.json` into an authorized private project location; fill with actual test records. Run `python3 scripts/check-production-evidence.py path/to/report.json`. The checker requires all ten control categories, assigned evidence and owners, valid statuses, rationales for N/A, and blocks critical FAIL/NOT TESTED. It cannot validate the truth of a reference, assess whether criticality/applicability was incorrectly downgraded, or authorize production. An accountable reviewer must check that independently. The example deliberately fails. Run `python3 tests/test_production_evidence.py` for six synthetic tests of the structure and blocking logic.

## Mandatory relevant visual assessment (V2.1)
For visual software features and offline production, attach [advanced-rendering visual evidence](../advanced-rendering/references/visual-evidence.md) to the existing Visual/audio/accessibility category. Spec: purpose/device and original identity; plan: all 16 applicable technique decisions, quality target, benchmark/fallback and storyboard review where video; tasks: representative tests including reduced motion or complete decoded media; implementation: compare exact evidence, not cosmetic claims. Critical applicable gaps remain blockers; N/A requires rationale. No additional scanner or paid runtime is introduced.

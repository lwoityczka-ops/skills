---
name: secrets-protection
description: Prevent and respond to credential exposure.
---

# secrets-protection

Reuse launch-security-gate and existing Gitleaks fork. Inventory secret names and scopes, never values. Keep private keys server-side, use least privilege and secret storage. Scan staged changes and history with redaction; rotate exposed credentials, investigate use and retest. Pin scanner versions and verify provenance before execution.

Report PASS, FAIL, NOT TESTED or N/A with evidence, owner and next action. Do not claim runtime installation or launch readiness without verification.

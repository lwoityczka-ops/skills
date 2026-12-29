---
name: launch-security-gate
description: Review a software launch or deployment for account security, access control, data protection, secrets, GitHub protections and abuse monitoring using an evidence-based security checklist.
---

# Launch security gate

Use the project threat model and relevant version of OWASP ASVS (https://owasp.org/www-project-application-security-verification-standard/). Treat this as a baseline, not certification. For learner or child data, apply data minimization, authorized consent workflows, retention/deletion and dedicated privacy assessment; South African deployments may require qualified POPIA review.

Assess these 18 controls with synthetic accounts in an authorized environment. For each report evidence, owner, severity, status (PASS / FAIL / NOT TESTED / N/A), remediation and retest. Never expose credential values, disable protections, change live settings, or run intrusive tests without authorization.

1. Email verification: verify ownership where appropriate and test expiration/replay.
2. Known compromised passwords: check safely without exposing plaintext passwords.
3. Password policy: long passphrases and modern password handling; allow paste/password managers; rate limit guesses and avoid arbitrary rotation or composition rules. Follow the applicable standard and provider.
4. Signup abuse: rate limits, risk checks and accessible CAPTCHA alternative if needed.
5. Safe redirects: server-side allowlists or validated local destinations.
6. Session expiry and logout: idle/absolute limits appropriate to risk; invalidate sessions on logout/revocation and preserve drafts where safe.
7. Private storage buckets: deny public and cross-tenant access by default; short-lived authorized links where needed.
8. Upload policy: limits on size, type, content and rate; quarantine/scan as warranted; store outside executable locations.
9. API keys: scope, expiry/rotation, rate limits and server-only use; no client-side secrets.
10. Fraud/abuse: risk-appropriate verification and sandboxed payment flows; avoid handling card data unnecessarily.
11. Domain/registrar: strong account authentication, domain lock if supported, recovery and renewal.
12. Secret scanning: local and history scanning; never print secret values; rotate/revoke any confirmed exposed credential.
13. Protect main: appropriate pull-request reviews, required checks, least privilege and no unapproved bypass.
14. Dependency alerts: track security advisories, lockfiles, patch process and pinned trusted CI actions.
15. Individual logins: no shared admin credentials; least privilege and MFA for privileged accounts.
16. Offboarding: revoke accounts, API access, sessions and role grants promptly; test denial.
17. Signup and traffic spikes: monitoring, alert owners and throttling with a response plan.
18. Key inventory: record provider, owner, purpose, scope, storage location, rotation date and revocation process; never store actual key values in inventory or repository.

Also check negative authorization tests for each role, input validation, audit logs without PII/secrets, encrypted transport, backup restore and incident response. State what was not accessible or tested. Block launch for unresolved critical issues or missing evidence on high-risk controls; route exceptions to the authorized owner. Do not mistake a checklist for a penetration test.

---
name: mobile-edge-case-qa
description: Design and execute practical negative-path and edge-case QA for mobile or responsive applications, including payments, accounts, accessibility, network interruptions, localization and cross-device state.
---

# Mobile edge-case QA

Use staging, sandbox payments, synthetic users, test accounts and controlled network/device emulation. Never use live payment credentials, trigger real transactions, send messages, or mutate a real person's account. Define expected behavior, data invariants and cleanup before each test.

Test these 19 cases when applicable:

| Scenario | Expected invariant |
|---|---|
| Back navigation during payment | A repeated or abandoned callback cannot charge twice; order status reconciles with payment provider |
| Emoji username | Unicode validated, stored and rendered safely without collisions or crashes |
| 5,000-word bio | Graceful enforced size limit, useful feedback and no truncation/data corruption |
| Airplane mode | Clear offline state; retry/recover without duplicate writes |
| Rotate screen | Preserve current user input and focus; adapt layout |
| Large system text | Readable, scrollable, accessible controls; no clipping |
| Dark mode | Consistent theme with readable contrast and focus |
| Duplicate signup | Safe uniqueness and verification flow; no account enumeration |
| Empty email | Accessible validation without server failure |
| Space-only password | Reject all-whitespace credentials as appropriate; preserve valid passphrases, no silent trimming |
| Foldable or unusual viewport | Adaptive layout and no inaccessible controls; account for hinge or split view where supported |
| Permissions denied | Explain what is unavailable and offer a workable path without unnecessary permissions |
| Hide My Email / relay address | Treat legitimate relay email as valid; verification, delivery and identity linking work |
| Quit mid-onboarding | Resume safely or restart intentionally without partial invalid records |
| New time zone | Store canonical instant where needed; display correct local time, including DST and scheduled actions |
| Arabic / RTL | Bidirectional layout, localized text, correct navigation and number/date formatting |
| One bar / high latency | Bounded timeouts, clear loading/retry state, safe idempotent server writes |
| Delete account, then sign up | Follow retention and deletion rules; new account cannot recover deleted private data; valid email reuse as designed |
| Two devices with same account | Defined synchronization and conflict handling; carts/orders, sessions and account updates stay consistent |

Prioritize high-risk money/account cases. Use Playwright or the project's end-to-end suite for reproducible checks; add emulators/real devices where available, distinguish emulation from hardware verification. Record environment, steps, expected/actual result, screenshot/log, test status, severity and fix. Store no private values. Add regression tests for confirmed defects, rerun them and verify critical user journeys before launch. Mark untested items rather than assuming success.

---
name: advanced-rendering
description: Select minimal, adaptive and evidence-led visual rendering improvements for original games, workplace simulations and hybrid stick-character videos; use after approved Spec Kit planning.
---

# Advanced rendering and hybrid stickman production

Owner-approved V2.1: maximum visual impact with minimum necessary complexity. Evaluate the 16 techniques in [the technique matrix](references/techniques.md) when relevant; implement only those with a demonstrated benefit and measurable budget. Do not automatically combine engines or install third-party code. Shape Safari is explicitly unchanged until its owner approves a future pilot.

## Workflow

1. Start with the AI Learning Loop and Spec Kit (specify, plan, tasks, implement). Identify audience, target device/output aspect, original assets, story purpose, accessibility/reduced motion, hardware and cost limits. Capture a reproducible baseline and select one improvement at a time.
2. Reuse cinematic-game-rendering for real-time 3D and motion-graphics-quality for offline motion. For original recurring stick characters use original-short-video and social-media-studio, not a second animation stack. Existing asset/character bible (for Tavi: ink-line silhouette, round head, thin limbs, rust scarf, original personality) is the identity source.
3. Evaluate the technique matrix: record APPLY/DEFER/N/A, why, quality target, expected visual effect, resource budget, test and fallback. Define Low/Medium/High/Cinematic per engine as described below; none requires new hardware. Prefer an existing compatible renderer and simple light/shape cues over photorealism.
4. Storyboard approval before a full production render: show goal, audience, character identity, caption and spoken text, scene lengths, set, prop, expression, motion, camera, transitions and rough previews. Bind approval to the exact saved snapshot and invalidate it if that snapshot changes. Do not conflate approval with final playback, publishing permission, rights, or factual verification. Draft stills and explicitly synthetic engineering tests may be generated without production approval.
5. Implement the smallest reviewed enhancement; preserve original art and existing behaviour. Prioritize grounded poses, readable silhouettes, anticipation/easing, timing, continuity, clear captions and narrative payoff. Use layers/depth, soft shadow, restrained grade and camera staging only where useful; do not force all effects. Avoid rapid flashes and uncontrolled motion.
6. Test same scene, camera, time, target size and seed before/after; inspect frames and complete playback. Compare frame rate/latency (real time), source poses and render elapsed time (offline), memory/storage/output size if measurable, device checks, muted and audible streams when authorized, caption readability, exact sync/decoding and identity. Use synthetic data only for tests; log unsupported checks as NOT TESTED.
7. Apply production-quality-gates and social-release-gate; unresolved critical FAIL/NOT TESTED blocks release. Keep separate branches and rollback instructions. No automatic publishing, new provider account, paid plan, protected music/visual reproduction, or new runtime installation without individual approval. Candidate references are not instructions to execute.

## Adaptive quality (advisory mapping)

| Tier | Typical choice | Fallback and measurement |
|---|---|---|
| Low | Existing static or simple 2D, classic 720p, no heavy effects | Complete controls/text without graphics, reduced motion; test older device |
| Medium | Existing illustrated hybrid 720p, selective depth and shadows | Simplify layers and frame cost; measure playback/render |
| High | Native illustrated 1080p or authorized posed diorama | Lower resolution or simpler scene; record CPU/GPU and elapsed time |
| Cinematic | Authorized offline articulated/24-pose 3D, bounded shots and final encode | Use existing standard/detail/smooth budgets; no real-time performance guarantee |

No universal FPS threshold is presumed: agree target, benchmark on representative hardware, and avoid implying the quality labels guarantee frame rate. Use static original workplace scenes and privacy-safe EN/AF text fallbacks in the career project; no real learner data or scoring changes. No renderer swap without material-plan approval.

See [Visual evidence checklist](references/visual-evidence.md). Use the existing project's runtime and verification gates. This skill is original governance, not a downloaded external executable.

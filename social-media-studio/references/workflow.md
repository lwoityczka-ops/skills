# Social studio operating workflow

## Operating model

This is a draft-first local production system. No account is connected, no social media content has been uploaded, and no scheduler is enabled. Existing recurring LinkedIn drafting tasks are unchanged. The system is designed to reduce human input to one brief (or approved brand brief) and one exact batch review, with exception escalation for new claims, risk or paid/account actions.

Keep separate profiles for:
- Professional LinkedIn leadership/transactional banking: educational and personal insight, employer-approved brand usage, no customer or internal data, no financial promises.
- Career guidance: original stories aimed at students and their parents/teachers, safe exploration and no prediction of a student's future. No unnecessary personal information about minors.
- Optional independent entertainment or other small-business channels: distinct identity, audience, tone and approved account.

These profiles are suggested examples, not a decision to open channels or post on any account. Start with one. Begin with English; add separately reviewed Afrikaans versions when useful. Recheck suitable posting times and audience analytics; Johannesburg time (Africa/Johannesburg, UTC+02:00) is the default only when the audience/account is South African.

## Stages and routing

| Stage | Default low-cost path | Optional after review |
|---|---|---|
| Research | Native web/public reports, audience-trend-intelligence; dated evidence ledger | Last30Days, TrendRadar, ScrapeCreators (API and privacy review) |
| Editorial selection | content-strategy, social, existing voice-builder, hook-generator; one topic and metric | Existing approved brand/user research |
| Write and adapt | post-writer, humanizer, copywriting, original-short-video | IG Skill candidate remains unconfirmed; no account access |
| Produce | Original local stick/block pilot renderer, FFmpeg, captions | iArt Motion Skills, Remotion, Manim, Pencil2D, Blender, HyperFrames, RAEA; select one according to need |
| Repurpose | Tailored original captions and exports; own source footage only | OpenShorts for authorized footage; Popost only for authorized remaking |
| Voice/captions | Silent concept or authorized user-recorded narration; local transcription if already available | Faster-Whisper for local transcription after model/dependency review; Piper if authorized voice-model license permits |
| QA/release | social-release-gate; show full video, claims, rights, copy, schedule and target account; exact hash-based approval | Postiz with approved account and supported platform permissions; native scheduling/manual upload if unsupported |
| Learn | Import authorized aggregate 24h/72h/7-day metrics and social-performance-loop | Metabase, existing Umami for consented website analytics, n8n for authorized orchestration |

Use the most relevant skill, not every named tool. No account login/cookies, credential storage, scraping bypass, paid tools, auto-engagement, spam, copyrighted music, unapproved use of likeness, external uploads or public posting merely by installation.

## Platform policy/review references (checked 29 Dec 2026)

- YouTube monetization and originality: https://support.google.com/youtube/answer/1311392 ; creator guidance on mass-produced/repetitive content: https://support.google.com/youtube/blog/356734251/response-to-creator-questions-about-ypp-policies-july-2025 ; disclosure: https://support.google.com/youtube/answer/14328491 . Verify current requirements, do not promise monetization.
- TikTok Content Posting API: https://developers.tiktok.com/docs/en/content-posting-api-overview ; sharing/audit requirements: https://developers.tiktok.com/docs/en/content-sharing-guidelines . A private utility does not automatically qualify as an audited direct publish client; use the user's native upload flow or approved provider. For brand promotion review https://support.tiktok.com/en/business-and-creator/creator-and-business-accounts/promoting-a-brand-product-or-service and current AI-content requirements.
- Instagram official developer documentation: https://developers.facebook.com/docs/instagram-platform/ ; LinkedIn Posts API: https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api . Verify current provider/account permissions before enabling any scheduler.
- Signals for stick-figure exploration: https://www.veedio.co/trending/youtube-shorts/stick-figure and https://www.shortsgenerator.com/trending/stickman-videos (observed 29 Dec 2026; commercial trend trackers, not platform-wide prevalence or proof of virality). Validate claims against native analytics and independent examples.

## Local concept renderer

The original renderer uses Pillow and FFmpeg, no external media/assets, voice or music. For full video, use the authorized richer tools after validating the script. The block option is a 2.5D illustration, not Roblox and not a 3D game engine; it is a fast creative comparison. The pilot is 720×1280, 24 fps, H.264, silent, with timed on-screen text. Check present-day platform requirements before actual upload; export richer 1080×1920 if needed in a reviewed production workflow.

From the toolkit root (inside a writable workspace, not the skill install directory):
```bash
python3 social-media-studio/scripts/studio.py build \
  --brief social-media-studio/assets/example-brief.json \
  --output ./private-studio-pilot --variants stick block
python3 social-media-studio/scripts/studio.py verify ./private-studio-pilot
python3 social-media-studio/scripts/studio.py analyze social-media-studio/assets/example-metrics.csv
```

The example has placeholder account names deliberately. It cannot be approved for handoff until the user selects exact accounts, the brief is revised, a new pack built and reviewed. No publishing occurs. The sample numbers are marked synthetic and not a report of performance. The generated SRT is a scene-text timing sidecar, not a transcription of an audio track.

For a real batch copy the brief to a private project, edit it to the exact platform/account, schedule (or null), original story, evidence, rights, disclosures and language. Use one approved variant per package to avoid accidentally posting both versions. Review full video and copy. Only the authorized reviewing person should run:

```bash
python3 social-media-studio/scripts/studio.py approve ./private-studio-pilot \
  --reviewer "Authorized reviewer name" --variant stick --confirm-reviewed
python3 social-media-studio/scripts/studio.py handoff ./private-studio-pilot
```

This produces a **manual-upload handoff** even after approval, not a real social media post. This local hash check detects unintended changes; it is not an authenticated signing or access-control service. Do not store secret tokens, learner/client records, actual account identifiers, or real analytics in the public repository. Store only generic examples here; keep real drafts and reports in private approved storage.

## Initial 2-week test

- Week 1: create three original concepts. Pick one topic and make a stick pilot and an original geometric block pilot; use the same message, approximate duration and CTA. Review both; approve distinct actual posting plans if the user opts in. Stagger or allocate exposures according to channel policy; avoid near-duplicate uploads. 
- Week 2: evaluate comparable 72-hour and 7-day windows; compare retention, meaningful shares/saves and relevant next step. Test one creative change, not everything at once.
- Cost discipline: no render credits, paid analytics or infrastructure from this toolkit by default. Local CPU rendering first. Reserve paid video or hosting for proven need, ask approval and set a spend ceiling. Local tools have compute/storage costs and different licenses; check before commercial distribution.

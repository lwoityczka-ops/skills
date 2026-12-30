# Project toolbox

Start every new project with spec-kit before using any other resource.

`specify init` → `/specify` → `/plan` → `/tasks` → `/implement`

## First-check resources

1. [**spec-kit** ⭐ Project kickoff](https://github.com/github/spec-kit)
2. [ECC (Everything Claude Code)](https://github.com/affaan-m/ECC)
3. [GStack](https://github.com/garrytan/gstack)
4. [PStack](https://github.com/cursor/plugins/tree/main/pstack)
5. [Matt Pocock’s skills](https://github.com/mattpocock/skills)
6. [DannyMac180/skills](https://github.com/DannyMac180/skills) · [My fork](https://github.com/lwoityczka-ops/skills)
7. [Karpathy’s LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
8. [LinkedIn skills](https://github.com/sergebulaev/linkedin-skills)
9. [freellmapi](https://github.com/tashfeenahmed/freellmapi)
10. [Our World in Data skills](https://github.com/owid/skills)
11. [Addy Osmani’s agent skills](https://github.com/addyosmani/agent-skills)
12. [Vercel skills (`npx skills`)](https://github.com/vercel-labs/skills)
13. [SuperPlane software factory](https://github.com/superplanehq/superplane)
14. [CLI-Anything](https://github.com/HKUDS/CLI-Anything)
15. [Ruflo](https://github.com/ruvnet/ruflo)
16. [Heretic](https://github.com/p-e-w/heretic)
17. [MotionSites Cinematic Web Builder](https://github.com/Motionsites-AI/claude-skill) — original frontend design, animation and visual QA; [Codex setup](#motionsites-in-codex)
18. [Sellbird](https://github.com/ethanplusai/sellbird) — self-hosted sales prospecting and outreach platform; [Codex setup](#sellbird-in-codex)
19. [Anti-Algorithm](https://github.com/mankidev/antialgorithm) — original creative ideation and design; [Codex setup](#creative-skill-suite-in-codex)
20. [Scrolltide AI Studio](https://github.com/scrolltide/ai-studio-skill) — animated scroll-driven sites; [Codex setup](#creative-skill-suite-in-codex)
21. [Visualize](https://github.com/Aaryan1524/Visualize) — interactive technical and educational visualizations; [Codex setup](#creative-skill-suite-in-codex)
22. [Shorts Studio Skills (formerly Claude Shorts)](https://github.com/fahniazz/shorts-studio-skills) — short-form video, animation and captions; [Codex setup](#creative-skill-suite-in-codex)
23. [Sprite Stacking (ply2d)](https://github.com/danielwh2/ply2d) — rotatable 2.5D pixel-art and sprite stacks; [Codex setup](#creative-skill-suite-in-codex)
24. [humanizer](https://github.com/blader/humanizer) — Selected skill installer. [Setup and safeguards](#reviewed-development-toolbox)
25. [notebooklm-skill](https://github.com/PleasePrompto/notebooklm-skill) — Archived; disabled. [Setup and safeguards](#reviewed-development-toolbox)
26. [ai-second-brain](https://github.com/charlie947/ai-second-brain) — Separate runtime/security review. [Setup and safeguards](#reviewed-development-toolbox)
27. [claude-seo](https://github.com/AgriciDaniel/claude-seo) — Separate runtime/security review. [Setup and safeguards](#reviewed-development-toolbox)
28. [hyperframes](https://github.com/heygen-com/hyperframes) — Separate runtime/security review. [Setup and safeguards](#reviewed-development-toolbox)
29. [social-media-skills](https://github.com/charlie947/social-media-skills) — Selected subset installer. [Setup and safeguards](#reviewed-development-toolbox)
30. [antfu-skills](https://github.com/antfu/skills) — Separate runtime/security review. [Setup and safeguards](#reviewed-development-toolbox)
31. [claude-mem](https://github.com/thedotmack/claude-mem) — Claude-specific review; not activated. [Setup and safeguards](#reviewed-development-toolbox)
32. [context7](https://github.com/upstash/context7) — Native plugin connection required. [Setup and safeguards](#reviewed-development-toolbox)
33. [firecrawl](https://github.com/firecrawl/firecrawl-mcp-server) — Native plugin connection required. [Setup and safeguards](#reviewed-development-toolbox)
34. [playwright-mcp](https://github.com/microsoft/playwright-mcp) — Separate runtime/security review. [Setup and safeguards](#reviewed-development-toolbox)
35. [repomix](https://github.com/yamadashy/repomix) — Separate runtime/security review. [Setup and safeguards](#reviewed-development-toolbox)
36. [karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) — Selected skill installer. [Setup and safeguards](#reviewed-development-toolbox)
37. [ccusage](https://github.com/ccusage/ccusage) — Separate runtime/security review. [Setup and safeguards](#reviewed-development-toolbox)
38. [frontend-design](https://github.com/anthropics/claude-plugins-official) — Selected skill installer. [Setup and safeguards](#reviewed-development-toolbox)
39. [superpowers](https://github.com/obra/superpowers) — Native plugin connection required. [Setup and safeguards](#reviewed-development-toolbox)
40. [codex-plugin-cc](https://github.com/openai/codex-plugin-cc) — Claude-specific review; not activated. [Setup and safeguards](#reviewed-development-toolbox)
41. [marketingskills](https://github.com/coreyhaines31/marketingskills) — Selected subset installer; five additional pinned skills for the Social Media Studio. [Setup and safeguards](#reviewed-development-toolbox)
42. [claude-skills](https://github.com/alirezarezvani/claude-skills) — Separate runtime/security review. [Setup and safeguards](#reviewed-development-toolbox)
43. [claude-for-legal](https://github.com/anthropics/claude-for-legal) — Claude-specific review; not activated. [Setup and safeguards](#reviewed-development-toolbox)
44. [financial-services](https://github.com/anthropics/financial-services) — Claude-specific review; not activated. [Setup and safeguards](#reviewed-development-toolbox)
45. [Anthropic Agent Skills](https://github.com/anthropics/skills) — 8 new official document/design/development skill folders; skill-creator already native; frontend-design remains #38.
46. [iArt Motion Skills](https://github.com/iart-ai/motion-skills) — 10 pinned motion and video skill folders; runtime dependencies and optional cloud transcription are separate.
47. [RAEA](https://github.com/shinyobjectz/raea) — GPU-powered React/TypeScript rendering engine for original videos, motion, 3D and games. Desktop/GPU install requires a compatible device and license review.
48. [RSCode](https://github.com/rokartur/rscode) — Rust-based code editor; optional desktop editor, do not replace existing editor or import secrets automatically.
49. [Last30Days](https://github.com/mvanhorn/last30days-skill) — Recent-topic research; runtime handles browser cookies and optional authenticated sources. Keep disabled until separate privacy/runtime review.
50. [Postiz](https://github.com/gitroomhq/postiz-app) — Social scheduling platform; evaluate local hosting/cost and account permissions separately; draft-only until approval.
51. [IG Skill (identity pending)](https://github.com/Jakeschincariol/instagram-agent-skill) — Likely match from screenshot; another matching name is https://github.com/psabbagh/ig-skills. Confirm exact source before activation; draft-only, no automated engagement.
52. [TrendRadar](https://github.com/sansan0/TrendRadar) — RSS/news topic monitoring; self-hosting, APIs and notification integrations require separate review.
53. [Popost](https://github.com/PopostAI/popost) — Social content planning/remaking tool; restrict use to original, licensed or user-owned material. No reproduction of protected assets or music.
54. [OpenShorts](https://github.com/mutonby/openshorts) — Self-hosted video clip generator; assess GPU/CPU, provider costs and permissions; no automatic posting.
55. [ScrapeCreators Social Media Research Skills](https://github.com/ScrapeCreators/social-media-research-skills) — Likely match to Research/SC screenshot logo; requires separate API key, provider terms, cost and public-data review.
56. [Intentional UI review](./intentional-ui-review/) — 21 context-dependent design-quality signals, authentic content and accessibility.
57. [Cinematic game rendering](./cinematic-game-rendering/) — Six visual-fidelity passes with GPU performance verification.
58. [Production performance gate](./production-performance-gate/) — Five pre-launch performance checks, staging baselines and cost controls.
59. [Launch security gate](./launch-security-gate/) — 18 baseline controls plus evidence-based access, privacy and incident readiness checks.
60. [Mobile edge-case QA](./mobile-edge-case-qa/) — 19 practical negative-path and cross-device scenarios.
61. [HyperWrite](https://www.hyperwriteai.com/) — Hosted writing assistant; public/non-sensitive inputs only.
62. [ResearchRabbit](https://www.researchrabbit.ai/) — Literature discovery and citation-network research; validate cited papers.
63. [Liner](https://getliner.com/) — Hosted search and research assistant; verify claims against source documents.
64. [AskYourPDF](https://askyourpdf.com/) — Document question answering; no private files uploaded without authorization.
65. [Dreamina](https://dreamina.capcut.com/) — Image/video creation service; use original or authorized material.
66. [OpusClip](https://www.opus.pro/) — Video clipping; use owned/licensed footage; no automatic posting.
67. [NaturalReader](https://www.naturalreaders.com/) — Text-to-speech; verify applicable commercial or educational license.
68. [Prezi](https://prezi.com/) — Presentation platform; review account and export requirements.
69. [Turbo AI](https://www.turbo.ai/) — Study notes, quizzes and flashcards; no learner, client or employee data uploads without authorization.
70. [Venice AI](https://venice.ai/) — Hosted AI assistant; provider processing and tier choices require privacy review; no confidential data or unrestricted model policy overrides.
71. [Social Media Studio](./social-media-studio/) — Maintained end-to-end draft-first workflow and tested local production, review and analytics CLI.
72. [Audience Trend Intelligence](./audience-trend-intelligence/) — Dated public evidence, topic signals, source validation and original hypotheses.
73. [Original Short Video](./original-short-video/) — Original stick-figure and distinct geometric block-world visual storytelling; local renderer.
74. [Social Release Gate](./social-release-gate/) — Batch quality, rights, truthfulness, target account, disclosure and authorized handoff.
75. [Social Performance Loop](./social-performance-loop/) — Comparable observations, retention/share/save metrics and next experiments.
76. [FFmpeg](https://github.com/FFmpeg/FFmpeg) — Local video encoding/probing; tested by the studio via installed FFmpeg. Check build licenses.
77. [Remotion](https://github.com/remotion-dev/remotion) — React-based programmatic video; already addressed by iArt skills #46. This is the official runtime source, not a second skill install; verify license and dependency cost.
78. [Manim Community](https://github.com/ManimCommunity/manim) — Code-driven educational animations and diagrams; optional rendering dependencies.
79. [Blender](https://github.com/blender/blender) — Original 3D rigs, animation, cameras and lighting. Available in current executor but not installed/configured by this update.
80. [Pencil2D](https://github.com/Pencil2D/pencil) — Hand-drawn 2D animation; optional desktop installation.
81. [Faster-Whisper](https://github.com/SYSTRAN/faster-whisper) — Local transcription for authorized audio/footage; model/disk/compute and privacy review.
82. [Piper](https://github.com/OHF-Voice/piper1-gpl) — Local text-to-speech option; runtime and each voice's license/authorization must be verified; do not clone a person without consent.
83. [n8n](https://github.com/n8n-io/n8n) — Optional approved workflow orchestration when the local-first process needs scheduling/integrations; license, hosting, credential and platform approval review.
84. [Metabase](https://github.com/metabase/metabase) — Optional aggregate analytics dashboard, evaluate only after reporting volume justifies a separate service.

85. [AI Learning Loop](./ai-learning-loop/) — Owner-approved governance, clarification and plan gates.
86. [Authentication and database security](./authentication-database-security/) — Role and tenant isolation evidence.
87. [Secrets protection](./secrets-protection/) — Credential protection and redacted scans.
88. [Rate limiting and AI cost](./rate-limiting-ai-cost/) — Atomic quotas and cost controls.
89. [Background job reliability](./background-job-reliability/) — Bounded processing and retry evidence.
90. [Safe caching](./safe-caching/) — Tenant-scoped cache controls.
91. [Load testing evidence](./load-testing-evidence/) — Bounded synthetic staging tests.
92. [Motion graphics quality](./motion-graphics-quality/) — Original rendering and audio checks.
93. [Lawful research](./lawful-research/) — Authorized sources and provenance.
94. [Advanced rendering](./advanced-rendering/) — Adaptive visual decisions and original hybrid stickman production.

Use #11’s `/spec` workflow for additional specification review and #13 for execution when needed.

## MotionSites in Codex

After spec-kit planning, consult MotionSites for user-facing marketing pages, portfolios, cinematic scrolling or virtual walkthroughs where motion serves the visitor's goal. Preserve the project's own design system, accessibility, performance and functional requirements. Use original or authorized assets and a visually distinct design.

Install the official three-skill suite at the pinned upstream revision `ecf23a2d2e9725500fcbbb9d36f7c9f95104dd56`:

```bash
bash scripts/install-motionsites-codex.sh
```

Start a fresh Codex session and invoke `$motionsites-web-builder`, `$cinematic-scroll-websites` or `$walk-in`. The installer uses `~/.agents/skills`, preserves different existing installs, and does not run upstream scripts or install Playwright. Install Playwright and Chromium separately if screenshot QA is needed and approved. See the [upstream license](https://github.com/Motionsites-AI/claude-skill/blob/ecf23a2d2e9725500fcbbb9d36f7c9f95104dd56/LICENSE); do not redistribute the restricted examples or media collection.

## Sellbird in Codex

Sellbird is a standalone AGPL-3.0 application with an MCP integration, not a Codex skill. Use it after spec-kit when evaluating sales and marketing workflows, lead research, campaign drafting and reporting. Keep outreach in manual approval mode; do not connect organizational mailboxes or use client data without authorization. No prospecting, paid services, sending, or background automation should be started just by installing it.

Install the official v0.5.0 release (commit `8c743f1c475f61f7b2c04e50501cf6938a126ed6`) into a separate Python virtual environment:

```bash
bash scripts/install-sellbird-codex.sh
```

To connect on an authorized machine, preview the changes and confirm only the Sellbird entry:

```bash
~/.local/share/sellbird/.venv/bin/sellbird mcp install codex
```

Start a fresh Codex session after connecting. Its MCP integration requires the Sellbird dashboard to be running, and its separate model runtime requires **Codex CLI 0.159.3 exactly**, Python 3.11+, and macOS or Linux. Do not replace the main Codex CLI automatically. See the [official Codex compatibility guide](https://github.com/ethanplusai/sellbird/blob/v0.5.0/docs/codex.md) and [configuration guide](https://github.com/ethanplusai/sellbird/blob/v0.5.0/docs/configuration.md). Review the upstream license for distribution and integration obligations. 

## Creative skill suite in Codex

Install the eight skill folders from the five official repositories (#19–23) with:

```bash
bash scripts/install-creative-skills-codex.sh
# Optional: install Visualize's Node dependencies (Node.js 24+):
bash scripts/install-creative-skills-codex.sh --with-visualize-deps
```

| Repository | Pinned source commit | Skill invocation |
| --- | --- | --- |
| [Anti-Algorithm](https://github.com/mankidev/antialgorithm) | [`71e13cd50228`](https://github.com/mankidev/antialgorithm/commit/71e13cd50228f9191d941e969ed5cb4b3f952224) | $antialgorithm |
| [Scrolltide AI Studio](https://github.com/scrolltide/ai-studio-skill) | [`c8c10b236cb6`](https://github.com/scrolltide/ai-studio-skill/commit/c8c10b236cb6be5ad3bb30e31b51bfe521ad23a8) | $scrolltide-ai-studio |
| [Visualize](https://github.com/Aaryan1524/Visualize) | [`3acbc7f0e66c`](https://github.com/Aaryan1524/Visualize/commit/3acbc7f0e66c2236a3e483356a5b334aa228b6f0) | $visualize |
| [Shorts Studio Skills (formerly Claude Shorts)](https://github.com/fahniazz/shorts-studio-skills) | [`63b9d9f9f1d3`](https://github.com/fahniazz/shorts-studio-skills/commit/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee) | $cartoon-3d-short, $captions, $minecraft-shorts, $minecraft-story |
| [Sprite Stacking (ply2d)](https://github.com/danielwh2/ply2d) | [`d375859b6950`](https://github.com/danielwh2/ply2d/commit/d375859b6950fd9b33c91dbf69a991bbf1e4a784) | $sprite-stacking |

After spec-kit, select only the relevant skill. Anti-Algorithm helps challenge generic designs; MotionSites and Scrolltide are alternatives for carefully chosen original motion design. Visualize supports explanatory simulations; the Shorts and Sprite Stacking tools support original video/game assets. Use original or authorized assets; do not reproduce proprietary products or identities, games or copyrighted music. Redistribute no restricted Scrolltide template collections.

The installer copies source to `~/.agents/skills` and the Shorts voxel engine source to `~/.local/share/shorts-studio-skills/engines/minecraft`. It does not overwrite differing installs, configure Claude-only hooks, download Minecraft assets, install browsers, register optional MCPs, or run renderers. Check the upstream READMEs for project-specific browser, Python, Remotion, ffmpeg, and rendering dependencies. Visualize requires Node 24+; Shorts and ply2d require Node 20+ for their tooling. Restart Codex after installation.

## Reviewed development toolbox

Resources #24–44 are individually pinned in [toolbox-dev-tools.json](toolbox-dev-tools.json), including their modes, restrictions, and verified file hashes for the seven selected text skills. Catalog inclusion is not installation or endorsement of every capability.

On a Codex machine with Python 3 and Git, use:

```bash
python3 scripts/install-reviewed-dev-skills.py
python3 scripts/install-reviewed-dev-skills.py --install
python3 scripts/install-reviewed-dev-skills.py --verify-installed
````

Restart Codex to use `$humanizer`, `$karpathy-guidelines`, `$frontend-design`, `$copywriting`, `$hook-generator`, `$post-writer`, and `$voice-builder`. These are selected skills from five sources, not the complete marketing or social media packs. The installer copies only pinned, hash-checked skill text and associated source documentation; it does not execute upstream scripts, install packages, start workers, or activate MCP servers. It refuses differing existing installations. Keep TLS verification enabled; do not bypass network or certificate failures.

Superpowers, Context7 and Firecrawl should be connected separately via a compatible native plugin or explicitly reviewed configuration. NotebookLM's listed skill is archived and remains disabled. Other tools require independent compatibility, license, privacy and runtime review before activation. Do not grant access to confidential records, credentials, browser profiles, organizational accounts or exports just to install a tool. No automatic outreach, paid services, data uploads or memory hooks. Use legal and financial tools only within authorized, professionally reviewed workflows. Keep spec-kit first.

## December 2026 toolkit extension (#45–70)

### Pinned upstream skill installation

The two new skill packs contain 18 distinct full upstream skill folders, including license texts and supporting assets/scripts. Their source revisions and each Git blob SHA are recorded in [toolbox-new-skills.json](toolbox-new-skills.json). These files are downloaded into the user skill directory, not republished in this repository. The installer performs no package installs, hook changes, cloud uploads, rendering, API connections or execution of upstream scripts; verify dependencies and review relevant scripts before first use. License and runtime restrictions still apply.

```bash
python3 scripts/install-new-toolkit-skills.py
python3 scripts/install-new-toolkit-skills.py --install --dest "$HOME/.agents/skills"
python3 scripts/install-new-toolkit-skills.py --verify-installed --dest "$HOME/.agents/skills"
```

Start a fresh Codex session after installation. If you use a different writable user skill directory, supply it with `--dest`. A connector-retrieved verified Git-blob cache may be supplied with `--blob-cache`; every file is checked against its pin. The installer refuses differing existing skill folders and verifies complete staging before activation.

- Anthropic: `$pptx`, `$pdf`, `$docx`, `$webapp-testing`, `$xlsx`, `$mcp-builder`, `$canvas-design`, `$web-artifacts-builder`. Existing `$frontend-design` (#38) is unchanged; Codex's native `$skill-creator` is not duplicated. The full upstream pack may reference Claude-specific paths and commands, so adapt to the current environment rather than assuming they exist.
- iArt: `$animated-infographic`, `$animation-principles`, `$chart-animation`, `$explainer-video`, `$javascript-animation`, `$lower-thirds`, `$motion-art-direction`, `$remotion-video`, `$repo-launch-video`, `$talking-head-b-roll`. Prefer the selected existing media workflow and original/authorized assets. No external transcription or rendering service unless explicitly approved.
- Existing Humanizer (#24) and HyperFrames (#28) are not duplicated. Reuse #24's pinned installer for Humanizer and #38 for Frontend Design if missing on a machine; HyperFrames continues to require runtime review.

### Original reusable standards

The five skill folders (#56–60) are maintained here. Install them using the toolkit's existing sync workflow:

```bash
./scripts/install-skills.sh intentional-ui-review cinematic-game-rendering production-performance-gate launch-security-gate mobile-edge-case-qa
```

On a system where only a writable Codex skill directory is available, copy these five directories into that directory only if they are absent or already identical. Use the design and rendering skills when relevant, and the performance, security and mobile-edge-case skills before an actual launch. Record evidence and mark untested controls as untested; don't treat these lists as certification or permission to change production.

### Applications and hosted services

[toolbox-additions-2026-12.json](toolbox-additions-2026-12.json) records source pins, modes and limitations for all 26 new catalog entries. RAEA and RSCode are desktop applications; the cloud executor is not the user's desktop. Last30Days includes optional session/cookie handling; keep this disabled pending separate review. Postiz, TrendRadar, Popost, OpenShorts and ScrapeCreators have separate runtime/API/account requirements. IG Skill's source identity is ambiguous, so its candidate repositories are recorded but not activated. Hosted tools #61–70 are references, not installed accounts; free tiers, quotas and pricing can change. No accounts, payment details, browser cookies, secrets, client records or learner data are connected or uploaded by this update. Use low-cost local/native approaches first and seek approval before services, credentials, spending or publishing.

## Social Media Studio (#71–84)

The [studio skill](social-media-studio/SKILL.md) routes the existing social-media tools #8, #22, #24, #28–29, #41, #46 and #49–55 into one draft-first workflow. See the [operating guide](social-media-studio/references/workflow.md) for research, storyboards, original vertical video, platform-specific copy, release approval and learning. Use local and native tools first; do not equate a GitHub listing with a free hosted service or activation.

Five maintained skills: `$social-media-studio`, `$audience-trend-intelligence`, `$original-short-video`, `$social-release-gate`, `$social-performance-loop`. In addition #41 is expanded, without duplicating its repository entry, with five official Marketing Skills folders pinned in [toolbox-social-skills.json](toolbox-social-skills.json): `$content-strategy`, `$social`, `$video`, `$analytics`, `$ab-testing`. Source hash checks verify provenance, not runtime safety; review relevant third-party guidance before execution.

```bash
python3 scripts/install-social-studio.py
python3 scripts/install-social-studio.py --install
python3 scripts/install-social-studio.py --verify-installed
```

For a local test (requires Python, Pillow, FFmpeg and ffprobe; no accounts or API keys):
```bash
python3 social-media-studio/scripts/studio.py build --brief social-media-studio/assets/example-brief.json --output ./private-studio-pilot
python3 social-media-studio/scripts/studio.py verify ./private-studio-pilot
```

The prototype renders two silent illustrated 9:16 variants, creates platform-specific draft copy, scene timing and a hash-based review pack. A changed content file invalidates approval; the handoff command is local/manual only and does not publish. The sample contains placeholder accounts and cannot be approved. Use the example CSV solely to exercise analytics code (synthetic data). The geometric block mode is original 2.5D illustration, not a copy of Roblox or another proprietary game. For rich 3D, use Blender or another authorized engine and original assets.

[toolbox-social-resources.json](toolbox-social-resources.json) records tool source pins and activation modes. FFmpeg was verified in the available executor; the other runtime entries are references, not new installed services. No social account, paid service, automation runner, API or scheduler has been connected. Reuse the existing Monday LinkedIn drafting task without changing or starting it as part of installation. Actual publishing requires appropriate platform capabilities and explicit account/content authorization.

## Learning Loop and production specialists (#85–93)

Read [AI Learning Loop V1.0](ai-learning-loop/CONSTITUTION.md) before new work; Spec Kit remains the first technical development workflow after approval checkpoints. The eight existing specialist skills are registered here, not duplicated or declared installed. See [tool verification](governance/tool-verification.md), [quality gates](governance/production-quality-gates.md), [privacy](governance/privacy-and-telemetry.md) and [cost](governance/cost-control.md). Install the maintained Learning Loop text safely with `python3 scripts/install-learning-loop.py --install --dest "$HOME/.codex/skills"`; verify with `--verify-installed`. No third-party runtime installation or external connection is performed.

### Upstream review queue (not installed)

See [candidate register — 30 December 2026](governance/upstream-candidate-register-2026-12-30.md) for 29 pinned first-pass upstream checks. The reviewed candidates are deliberately not counted among the 93 registered resources. Source identity and license observations do not establish runtime safety or grant installation approval.

## Advanced rendering V2.1 (#94)
Use the orchestration skill with #92 motion graphics, original-short-video, cinematic-game-rendering and social-media-studio, rather than installing overlapping packs. See [rendering candidate register](governance/rendering-candidate-register-2026-12-30.md) for the six pinned upstream reviews and unresolved guide. No candidate is accepted for execution or installation.

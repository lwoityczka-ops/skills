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
41. [marketingskills](https://github.com/coreyhaines31/marketingskills) — Selected subset installer. [Setup and safeguards](#reviewed-development-toolbox)
42. [claude-skills](https://github.com/alirezarezvani/claude-skills) — Separate runtime/security review. [Setup and safeguards](#reviewed-development-toolbox)
43. [claude-for-legal](https://github.com/anthropics/claude-for-legal) — Claude-specific review; not activated. [Setup and safeguards](#reviewed-development-toolbox)
44. [financial-services](https://github.com/anthropics/financial-services) — Claude-specific review; not activated. [Setup and safeguards](#reviewed-development-toolbox)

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

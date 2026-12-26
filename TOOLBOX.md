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

Use #11’s `/spec` workflow for additional specification review and #13 for execution when needed.

## MotionSites in Codex

After spec-kit planning, consult MotionSites for user-facing marketing pages, portfolios, cinematic scrolling or virtual walkthroughs where motion serves the visitor's goal. Preserve the project's own design system, accessibility, performance and functional requirements. Use original or authorized assets and a visually distinct design.

Install the official three-skill suite at the pinned upstream revision `ecf23a2d2e9725500fcbbb9d36f7c9f95104dd56`:

```bash
bash scripts/install-motionsites-codex.sh
```

Start a fresh Codex session and invoke `$motionsites-web-builder`, `$cinematic-scroll-websites` or `$walk-in`. The installer uses `~/.agents/skills`, preserves different existing installs, and does not run upstream scripts or install Playwright. Install Playwright and Chromium separately if screenshot QA is needed and approved. See the [upstream license](https://github.com/Motionsites-AI/claude-skill/blob/ecf23a2d2e9725500fcbbb9d36f7c9f95104dd56/LICENSE); do not redistribute the restricted examples or media collection.

#!/usr/bin/env bash
set -euo pipefail

# Pinned official skill sources; no third-party code is executed by default.
readonly TARGET="$HOME/.agents/skills"
readonly ENGINE_TARGET="$HOME/.local/share/shorts-studio-skills/engines/minecraft"
work="$(mktemp -d)"
trap 'rm -rf -- "$work"' EXIT
with_deps=0
if [[ "${1:-}" == "--with-visualize-deps" ]]; then with_deps=1; shift; fi
[[ "$#" == 0 ]] || { echo "Usage: $0 [--with-visualize-deps]" >&2; exit 2; }
fetch() {
  local name="$1" revision="$2" d="$3"
  mkdir -p "$d/repo" "$d/source"
  git init -q "$d/repo"
  git -C "$d/repo" fetch --quiet --depth=1 "https://github.com/$name.git" "$revision"
  [[ "$(git -C "$d/repo" rev-parse FETCH_HEAD)" == "$revision" ]]
  git -C "$d/repo" archive FETCH_HEAD | tar -xf - -C "$d/source"
}
fetch 'mankidev/antialgorithm' '71e13cd50228f9191d941e969ed5cb4b3f952224' "$work/0"
fetch 'scrolltide/ai-studio-skill' 'c8c10b236cb6be5ad3bb30e31b51bfe521ad23a8' "$work/1"
fetch 'Aaryan1524/Visualize' '3acbc7f0e66c2236a3e483356a5b334aa228b6f0' "$work/2"
fetch 'fahniazz/shorts-studio-skills' '63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee' "$work/3"
fetch 'danielwh2/ply2d' 'd375859b6950fd9b33c91dbf69a991bbf1e4a784' "$work/4"
mkdir -p "$work/staged" "$TARGET"
stage_skill() {
  local name="$1" src="$2" license="$3"
  [[ -f "$src/SKILL.md" ]]
  cp -R -- "$src" "$work/staged/$name"
  cp -- "$license" "$work/staged/$name/LICENSE.upstream"
}
stage_skill antialgorithm "$work/0/source" "$work/0/source/LICENSE"
stage_skill scrolltide-ai-studio "$work/1/source/skills/scrolltide-ai-studio" "$work/1/source/LICENSE"
stage_skill visualize "$work/2/source" "$work/2/source/LICENSE"
for name in captions cartoon-3d-short minecraft-shorts minecraft-story; do
  stage_skill "$name" "$work/3/source/skills/$name" "$work/3/source/LICENSE"
done
stage_skill sprite-stacking "$work/4/source/skills/sprite-stacking" "$work/4/source/LICENSE"
skills=(antialgorithm scrolltide-ai-studio visualize captions cartoon-3d-short minecraft-shorts minecraft-story sprite-stacking)
check_target() {
  local source="$1" dest="$2"
  [[ ! -L "$dest" ]] || { echo "Refusing symlink: $dest" >&2; exit 1; }
  if [[ -e "$dest" ]] && ! diff -qr -x node_modules -x package-lock.json "$source" "$dest" >/dev/null; then
    echo "Existing installation differs: $dest. Back it up before retrying." >&2; exit 1
  fi
}
for name in "${skills[@]}"; do check_target "$work/staged/$name" "$TARGET/$name"; done
check_target "$work/3/source/engines/minecraft" "$ENGINE_TARGET"
for name in "${skills[@]}"; do
  [[ -e "$TARGET/$name" ]] || cp -R -- "$work/staged/$name" "$TARGET/$name"
  printf "Installed %s\n" "$TARGET/$name"
done
mkdir -p "$(dirname "$ENGINE_TARGET")"
[[ -e "$ENGINE_TARGET" ]] || cp -R -- "$work/3/source/engines/minecraft" "$ENGINE_TARGET"
printf "Shorts renderer source: %s\n" "$ENGINE_TARGET"
if [[ "$with_deps" == 1 ]]; then
  node -e 'if (+process.versions.node.split(".")[0] < 24) process.exit(1)'
  (cd "$TARGET/visualize" && npm install --ignore-scripts --no-audit --no-fund)
fi
echo "Restart Codex to discover the skills. Rendering/browser/asset dependencies are separate."

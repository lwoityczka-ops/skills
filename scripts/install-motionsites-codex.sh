#!/usr/bin/env bash
set -euo pipefail

# Install the official MotionSites skills into Codex's user scope.
# Keep upstream examples and media out of this public fork.
readonly UPSTREAM='https://github.com/Motionsites-AI/claude-skill.git'
readonly REVISION='ecf23a2d2e9725500fcbbb9d36f7c9f95104dd56'
readonly TARGET="${HOME}/.agents/skills"
readonly REL="plugins/motionsites-web-builder/skills"
SKILLS=(motionsites-web-builder cinematic-scroll-websites walk-in)
work="$(mktemp -d)"
trap 'rm -rf -- "$work"' EXIT
git init -q "$work/upstream"
git -C "$work/upstream" fetch --quiet --depth=1 "$UPSTREAM" "$REVISION"
git -C "$work/upstream" checkout --quiet --detach FETCH_HEAD
[[ "$(git -C "$work/upstream" rev-parse HEAD)" == "$REVISION" ]]
mkdir -p "$work/staged" "$TARGET"
for skill in "${SKILLS[@]}"; do
  src="$work/upstream/$REL/$skill"
  [[ -f "$src/SKILL.md" ]]
  cp -R -- "$src" "$work/staged/$skill"
  cp -- "$work/upstream/LICENSE" "$work/staged/$skill/LICENSE.upstream"
  if [[ -L "$TARGET/$skill" ]]; then
    printf "Refusing to replace symlink: %s\n" "$TARGET/$skill" >&2; exit 1
  fi
  if [[ -e "$TARGET/$skill" ]] && ! diff -qr "$work/staged/$skill" "$TARGET/$skill" >/dev/null; then
    printf "Existing install differs: %s. Back it up or rename it, then retry.\n" "$TARGET/$skill" >&2; exit 1
  fi
done
for skill in "${SKILLS[@]}"; do
  if [[ ! -e "$TARGET/$skill" ]]; then
    cp -R -- "$work/staged/$skill" "$TARGET/$skill"
  fi
  printf "Installed %s -> %s\n" "$skill" "$TARGET/$skill"
done
printf "MotionSites revision %s installed. Restart Codex if necessary.\n" "$REVISION"

#!/usr/bin/env bash
set -euo pipefail

# Install pinned official Sellbird source in an isolated virtual environment.
# Does not change Codex, connect mailboxes, start services or enable sending.
readonly UPSTREAM='https://github.com/ethanplusai/sellbird.git'
readonly TAG='v0.5.0'
readonly REVISION='8c743f1c475f61f7b2c04e50501cf6938a126ed6'
readonly TARGET="${SELLBIRD_INSTALL_DIR:-$HOME/.local/share/sellbird}"
case "$(uname -s)" in Linux|Darwin) ;; *) echo "Use macOS or Linux (or a supported Linux environment)." >&2; exit 1;; esac
python3 -c 'import sys; assert sys.version_info >= (3, 11), "Python 3.11+ required"'
command -v git >/dev/null
if [[ -L "$TARGET" ]]; then echo "Refusing symlink installation path: $TARGET" >&2; exit 1; fi
if [[ -e "$TARGET" ]]; then
  [[ -d "$TARGET/.git" ]] && [[ "$(git -C "$TARGET" rev-parse HEAD)" == "$REVISION" ]] || { echo "Existing target is not the pinned Sellbird checkout: $TARGET" >&2; exit 1; }
  git -C "$TARGET" diff --quiet HEAD -- || { echo "Existing Sellbird checkout has modified tracked files; refusing to install." >&2; exit 1; }
else
  mkdir -p "$(dirname "$TARGET")"
  stage="$(mktemp -d "$(dirname "$TARGET")/.sellbird-stage.XXXXXX")"
  trap 'rm -rf -- "$stage"' EXIT
  git clone --quiet --depth 1 --branch "$TAG" "$UPSTREAM" "$stage/source"
  [[ "$(git -C "$stage/source" rev-parse HEAD)" == "$REVISION" ]] || { echo "Upstream tag/commit mismatch" >&2; exit 1; }
  mv -- "$stage/source" "$TARGET"
fi
if [[ ! -x "$TARGET/.venv/bin/python" ]]; then python3 -m venv "$TARGET/.venv"; fi
"$TARGET/.venv/bin/python" -m pip install -e "$TARGET"
"$TARGET/.venv/bin/python" -c 'from importlib.metadata import version; assert version("sellbird") == "0.5.0"; print("Sellbird", version("sellbird"), "installed")'
codex_version="$(codex --version 2>/dev/null || true)"
if [[ "$codex_version" != "codex-cli 0.159.3" ]]; then
  printf "WARNING: Sellbird v0.5.0 requires Codex CLI 0.159.3 for its model runtime. Detected: %s. Your Codex was not modified.\n" "${codex_version:-not installed}" >&2
fi
printf "Installed at %s\n" "$TARGET"
printf "For the optional Codex MCP connection, run: %q mcp install codex (review and confirm the preview).\n" "$TARGET/.venv/bin/sellbird"
printf "Setup is separate. No outreach, dashboard, mailbox, or automation has been started.\n"

#!/usr/bin/env python3
"""Install only the maintained Learning Loop skill; do not overwrite custom files."""
import argparse
import hashlib
from pathlib import Path
import shutil
import tempfile

SOURCE = Path(__file__).resolve().parents[1] / "ai-learning-loop"

def snapshot(root):
    if root.is_symlink() or not root.is_dir():
        raise ValueError(f"Not a regular skill directory: {root}")
    result = {}
    for entry in sorted(root.rglob("*")):
        if entry.is_symlink():
            raise ValueError(f"Unexpected symlink: {entry}")
        if entry.is_file():
            result[entry.relative_to(root).as_posix()] = hashlib.sha256(entry.read_bytes()).hexdigest()
        elif not entry.is_dir():
            raise ValueError(f"Unexpected entry: {entry}")
    return result

def install(dest, verify_only=False):
    target = dest / SOURCE.name
    expected = snapshot(SOURCE)
    if not expected or "SKILL.md" not in expected:
        raise ValueError("Missing source skill")
    if target.exists() or target.is_symlink():
        if snapshot(target) != expected:
            raise ValueError("Existing skill differs; preserve it and review manually")
        print("VERIFIED", target)
        return
    if verify_only:
        raise ValueError("Skill is not installed")
    dest.mkdir(parents=True, exist_ok=True)
    # An exclusive directory creation refuses even an empty or raced target.
    with tempfile.TemporaryDirectory(prefix=".learning-loop-stage-", dir=dest) as temp:
        stage = Path(temp) / SOURCE.name
        shutil.copytree(SOURCE, stage)
        if snapshot(stage) != expected:
            raise ValueError("Staged skill hash mismatch")
        target.mkdir(mode=0o700)
        try:
            shutil.copytree(stage, target, dirs_exist_ok=True)
            if snapshot(target) != expected:
                raise ValueError("Installed skill hash mismatch")
        except Exception:
            # Leave any partially copied files for manual review, never delete a target.
            raise
    print("INSTALLED AND VERIFIED", target)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", required=True, type=Path)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--install", action="store_true")
    group.add_argument("--verify-installed", action="store_true")
    args = parser.parse_args()
    try:
        install(args.dest, args.verify_installed)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Stopped: {exc}\n")

if __name__ == "__main__":
    main()

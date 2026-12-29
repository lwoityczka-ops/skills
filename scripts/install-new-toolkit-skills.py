#!/usr/bin/env python3
"""Install pinned skill folders only; do not run upstream programs or install dependencies."""
import argparse
import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = ROOT / "toolbox-new-skills.json"
HEX = re.compile(r"[0-9a-f]{40}")
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")

def blob_hash(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()

def safe_path(value):
    p = PurePosixPath(value)
    if p.is_absolute() or not p.parts or "\\" in value or any(x in (".", "..") for x in value.split("/")) or any(x in ("", ".git") for x in p.parts):
        raise ValueError(f"Unsafe path: {value!r}")
    return p

def load_manifest(path):
    value = json.loads(path.read_text())
    if value.get("schema") != 1:
        raise ValueError("Unsupported manifest schema")
    seen = set()
    for skill in value["skills"]:
        n, r, revision = skill["name"], skill["repo"], skill["revision"]
        if not NAME.fullmatch(n) or n in seen or not REPO.fullmatch(r) or not HEX.fullmatch(revision):
            raise ValueError(f"Invalid or duplicate skill entry: {n}")
        seen.add(n)
        targets = set()
        for f in skill["files"]:
            safe_path(f["path"])
            target = str(safe_path(f["target"]))
            if target in targets or not HEX.fullmatch(f["sha"]) or f["mode"] not in ("100644", "100755"):
                raise ValueError(f"Invalid manifest file: {n}/{target}")
            targets.add(target)
        if "SKILL.md" not in targets:
            raise ValueError(f"Missing SKILL.md: {n}")
    return value["skills"]

def verify(dest, skill):
    if not dest.is_dir() or dest.is_symlink():
        return False
    expected = {f["target"]: f for f in skill["files"]}
    actual = {}
    for p in dest.rglob("*"):
        if p.is_symlink():
            return False
        if p.is_file():
            actual[p.relative_to(dest).as_posix()] = p
    return (set(actual) == set(expected)
            and all(blob_hash(actual[k].read_bytes()) == f["sha"] for k,f in expected.items()))

def git_readers(tmp):
    repos = {}
    def read(skill, f):
        key = (skill["repo"], skill["revision"])
        if key not in repos:
            repo = tmp / f"source-{len(repos)}"
            subprocess.run(["git", "init", "--bare", "-q", str(repo)], check=True)
            subprocess.run(["git", "-C", str(repo), "-c", "http.sslVerify=true", "-c", "protocol.file.allow=never", "fetch", "--depth=1", "--no-tags", f"https://github.com/{key[0]}.git", key[1]], check=True)
            head = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "FETCH_HEAD"]).decode().strip()
            if head != key[1]:
                raise ValueError("Fetched revision differs from pin")
            repos[key] = repo
        return subprocess.check_output(["git", "-C", str(repos[key]), "show", f"{key[1]}:{f['path']}"])
    return read

def install(skills, dest, cache=None):
    dest.mkdir(parents=True, exist_ok=True)
    # All conflicting installs are rejected before modifying any skill.
    for s in skills:
        final = dest / s["name"]
        if (final.exists() or final.is_symlink()) and not verify(final, s):
            raise ValueError(f"Existing skill differs; refusing overwrite: {final}")
    with tempfile.TemporaryDirectory(prefix=".toolkit-stage-", dir=dest) as location:
        temp = Path(location)
        read_git = git_readers(temp)
        staged = []
        for s in skills:
            final = dest / s["name"]
            if verify(final, s):
                print(f"SKIP verified {s['name']}")
                continue
            stage = temp / s["name"]
            stage.mkdir()
            for f in s["files"]:
                data = (cache / f["sha"]).read_bytes() if cache else read_git(s, f)
                if blob_hash(data) != f["sha"]:
                    raise ValueError(f"Source hash mismatch: {s['name']}/{f['target']}")
                target = stage / safe_path(f["target"])
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                target.chmod(0o755 if f["mode"] == "100755" else 0o644)
            if not verify(stage, s):
                raise ValueError(f"Staging verification failed: {s['name']}")
            staged.append((stage, final))
        for stage, final in staged:
            if final.exists() or final.is_symlink():
                raise ValueError(f"Destination appeared during installation: {final}")
            stage.rename(final)
            print(f"INSTALLED {final.name}")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    p.add_argument("--dest", type=Path, default=Path.home()/".agents"/"skills")
    p.add_argument("--blob-cache", type=Path, help="Optional locally retrieved Git blobs, named by SHA; all verified")
    action = p.add_mutually_exclusive_group()
    action.add_argument("--install", action="store_true")
    action.add_argument("--verify-installed", action="store_true")
    args = p.parse_args()
    try:
        skills = load_manifest(args.manifest)
        if args.install:
            install(skills, args.dest, args.blob_cache)
        elif args.verify_installed:
            results = [verify(args.dest/s["name"], s) for s in skills]
            for s, ok in zip(skills, results):
                print(f"{'VERIFIED' if ok else 'MISSING OR DIFFERENT'} {s['name']}")
            return 0 if all(results) else 1
        else:
            for s in skills:
                print(f"{s['name']}: {s['repo']}@{s['revision'][:12]} ({len(s['files'])} files)")
            print("Dry run; no installation performed. Use --install to copy pinned files.")
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as e:
        p.exit(1, f"Installation/verification failed: {e}\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

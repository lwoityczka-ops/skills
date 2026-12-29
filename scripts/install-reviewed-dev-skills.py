#!/usr/bin/env python3
"""Install only reviewed, pinned text skill files; no scripts, plugins, or MCPs run."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

MANIFEST = Path(__file__).resolve().parents[1] / "toolbox-dev-tools.json"

def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def clean_relative(value):
    p = Path(value)
    if p.is_absolute() or not p.parts or any(x in ("", ".", "..") for x in p.parts):
        raise ValueError("Unsafe relative path")
    return p

def git(repo, *args):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    return subprocess.run(["git", "-C", str(repo), "-c", "core.hooksPath=/dev/null", *args],
                          env=env, check=True, stdout=subprocess.PIPE, timeout=180).stdout

def source_repo(work, item, cache):
    key = (item["repo"], item["revision"])
    if key in cache:
        return cache[key]
    repo, rev = key
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo) or not re.fullmatch(r"[0-9a-f]{40}", rev):
        raise ValueError("Unpinned source")
    directory = work / ("repo-" + str(len(cache)))
    directory.mkdir()
    git(directory, "-c", "init.templateDir=", "init", "-q")
    git(directory, "fetch", "--quiet", "--no-tags", "--depth=1", "https://github.com/" + repo + ".git", rev)
    if git(directory, "rev-parse", "FETCH_HEAD").decode().strip() != rev:
        raise ValueError("Source revision mismatch")
    cache[key] = directory
    return directory

def check_skill(path, item):
    if path.is_symlink() or not path.is_dir():
        raise ValueError("Missing or symlinked skill: " + item["name"])
    if any(p.is_symlink() for p in path.rglob("*")):
        raise ValueError("Unexpected symlink in " + item["name"])
    expected = {f["target"] for f in item["files"]} | {"SOURCE.json"}
    actual = {str(p.relative_to(path)) for p in path.rglob("*") if p.is_file()}
    if expected != actual:
        raise ValueError("Existing skill differs: " + item["name"])
    for f in item["files"]:
        file = path / clean_relative(f["target"])
        if blob(file.read_bytes()) != f["sha"]:
            raise ValueError("Blob mismatch: " + item["name"] + "/" + f["target"])
    if not re.search(r"(?m)^name: " + re.escape(item["name"]) + r"\s*$", (path / "SKILL.md").read_text()):
        raise ValueError("Skill declaration does not match folder")

def install(items, root):
    for p in (root.parent, root):
        if p.is_symlink():
            raise ValueError("Refusing symlinked skill root")
    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".toolbox-review-", dir=root) as tmp:
        work = Path(tmp)
        staged = work / "staged"
        staged.mkdir()
        cache = {}
        # Verify all prior installations before fetching or replacing anything.
        for item in items:
            dest = root / item["name"]
            if dest.exists() or dest.is_symlink():
                check_skill(dest, item)
        for item in items:
            name = item["name"]
            if not re.fullmatch(r"[a-z0-9-]+", name):
                raise ValueError("Invalid skill name")
            if (root / name).exists():
                continue
            repo = source_repo(work, item, cache)
            dest = staged / name
            dest.mkdir()
            for f in item["files"]:
                path = clean_relative(f["path"])
                target = dest / clean_relative(f["target"])
                b = git(repo, "show", item["revision"] + ":" + str(path))
                if len(b) > 1024 * 1024 or blob(b) != f["sha"]:
                    raise ValueError("Source file verification failed: " + name)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(b)
            provenance = {k: item[k] for k in ("source", "repo", "revision", "files")}
            (dest / "SOURCE.json").write_text(json.dumps(provenance, indent=2) + "\n")
            check_skill(dest, item)
        for item in items:
            dest = root / item["name"]
            if not dest.exists():
                if dest.is_symlink():
                    raise ValueError("Refusing symlinked destination")
                (staged / item["name"]).rename(dest)
            check_skill(dest, item)
            print("Verified installed:", item["name"])
    print("Restart Codex to discover the installed skills. Other tools require separate setup.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--install", action="store_true")
    modes.add_argument("--verify-installed", action="store_true")
    args = parser.parse_args()
    manifest = json.loads(MANIFEST.read_text())
    if manifest["schema"] != 1:
        raise ValueError("Unknown manifest version")
    items = manifest["selected_skills"]
    root = Path.home() / ".agents" / "skills"
    if args.install:
        install(items, root)
    elif args.verify_installed:
        for item in items:
            check_skill(root / item["name"], item)
            print("Verified installed:", item["name"])
    else:
        for tool in manifest["tools"]:
            print(f'{tool["number"]:2d} {tool["name"]:20s} {tool["mode"]}')
        print("Use --install to install only the seven reviewed text skills.")

if __name__ == "__main__":
    main()

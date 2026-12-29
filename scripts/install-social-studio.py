#!/usr/bin/env python3
"""Install or verify the five maintained studio skills and five pinned marketing skills."""
import argparse
import hashlib
import importlib.util
import shutil
import tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAMES=("social-media-studio","audience-trend-intelligence","original-short-video","social-release-gate","social-performance-loop")
spec=importlib.util.spec_from_file_location("pinned_installer",ROOT/"scripts/install-new-toolkit-skills.py")
pinned=importlib.util.module_from_spec(spec);spec.loader.exec_module(pinned)
def snapshot(root):
    if not root.is_dir() or root.is_symlink():return None
    result={}
    for p in root.rglob("*"):
        rel=p.relative_to(root)
        if "__pycache__" in rel.parts:continue
        if p.is_symlink():raise ValueError(f"Unexpected symlink: {p}")
        if p.is_file():result[rel.as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
    return result
def install_local(dest):
    dest.mkdir(parents=True,exist_ok=True)
    for name in NAMES:
        target=dest/name
        if (target.exists() or target.is_symlink()) and snapshot(target)!=snapshot(ROOT/name):
            raise ValueError(f"Existing custom skill differs: {target}")
    with tempfile.TemporaryDirectory(prefix=".social-stage-",dir=dest) as temp:
        for name in NAMES:
            target=dest/name
            if target.exists():print("SKIP verified",name);continue
            stage=Path(temp)/name
            shutil.copytree(ROOT/name,stage,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
            if snapshot(stage)!=snapshot(ROOT/name):raise ValueError("Local copy verification failed")
            if target.exists() or target.is_symlink():raise ValueError("Target appeared during installation")
            stage.rename(target);print("INSTALLED",name)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--dest",type=Path,default=Path.home()/".agents"/"skills");p.add_argument("--blob-cache",type=Path)
    a=p.add_mutually_exclusive_group();a.add_argument("--install",action="store_true");a.add_argument("--verify-installed",action="store_true")
    args=p.parse_args()
    try:
        upstream=pinned.load_manifest(ROOT/"toolbox-social-skills.json")
        if args.install:
            # Check local conflicts before downloading or changing upstream skills.
            for name in NAMES:
                target=args.dest/name
                if (target.exists() or target.is_symlink()) and snapshot(target)!=snapshot(ROOT/name):raise ValueError(f"Existing custom skill differs: {target}")
            pinned.install(upstream,args.dest,args.blob_cache)
            install_local(args.dest)
        elif args.verify_installed:
            checks={s["name"]:pinned.verify(args.dest/s["name"],s) for s in upstream}
            checks.update({name:snapshot(args.dest/name)==snapshot(ROOT/name) for name in NAMES})
            for name,ok in checks.items():print("VERIFIED" if ok else "MISSING OR DIFFERENT",name)
            return 0 if all(checks.values()) else 1
        else:
            for s in upstream:print(s["name"],s["repo"]+"@"+s["revision"][:12])
            for name in NAMES:print(name,"maintained locally")
            print("Dry run. Add --install to copy only; no uploads, package installs or account integrations.")
    except (OSError,ValueError,KeyError) as e:
        p.exit(1,f"Installation stopped: {e}\n")
    return 0
if __name__=="__main__":raise SystemExit(main())

#!/usr/bin/env python3
"""Offline social content studio: build, verify, approve, handoff and analyze. Never posts."""
import argparse
import csv
import hashlib
import json
import math
import re
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

PLATFORMS={"instagram","tiktok","youtube-shorts","linkedin","facebook"}
ACTIONS={"dilemma","try","reflect","resolve"}
VARIANTS={"stick","block"}
CONTENT_FILES={"brief.json","review.md","platform-copy.json","scene-timing.srt"}
NOT_SELECTED="TO BE SELECTED"
def write_json(path,value):
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def require_text(value,label,maximum):
    if not isinstance(value,str) or not value.strip() or len(value)>maximum:
        raise ValueError(f"{label}: must contain 1–{maximum} characters")
def validate_brief(b):
    if not isinstance(b,dict) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",str(b.get("id",""))):
        raise ValueError("id must be a lowercase hyphenated slug")
    for k in ("brand","audience","objective","language","topic","hook","ai_disclosure"):
        require_text(b.get(k),k,400)
    require_text(b.get("series_label","Original short"),"series_label",28)
    if b.get("data_classification") not in ("public-safe-fictional","public-approved"):
        raise ValueError("Only public-safe fiction or approved-public material can enter this workflow")
    if not isinstance(b.get("fictional"),bool) or not isinstance(b.get("commercial"),bool):
        raise ValueError("fictional and commercial must be boolean")
    rights=b.get("rights",{})
    if not isinstance(rights,dict): raise ValueError("rights object required")
    require_text(rights.get("visuals"),"rights.visuals",400)
    if rights.get("audio")!="Silent; no music or narration" or rights.get("external_assets")!=[]:
        raise ValueError("This local renderer accepts only original illustrations and silent audio; external asset workflows are separate")
    claims=b.get("claims")
    if not isinstance(claims,list): raise ValueError("claims list required (empty for a factual-claim-free fictional story)")
    for claim in claims:
        require_text(claim.get("text"),"claim text",500)
        url=claim.get("source_url","")
        if urlparse(url).scheme not in ("https","http") or not urlparse(url).netloc: raise ValueError("Verified source URL required for each factual claim")
        datetime.fromisoformat(claim["observed_date"])
    scenes=b.get("scenes")
    if not isinstance(scenes,list) or not 3<=len(scenes)<=6: raise ValueError("Provide 3–6 scenes")
    for s in scenes:
        require_text(s.get("text"),"scene text",110)
        if s.get("action") not in ACTIONS or type(s.get("seconds")) is not int or not 3<=s["seconds"]<=8:
            raise ValueError("Each scene requires an allowed action and 3–8 integer seconds")
        if len(s["text"])/s["seconds"]>20: raise ValueError("Scene text too dense for its reading time")
    if scenes[0]["text"].strip()!=b["hook"].strip(): raise ValueError("First scene must carry the stated hook")
    if sum(s["seconds"] for s in scenes)>48: raise ValueError("Keep pilots at or under 48 seconds")
    p=b.get("platforms")
    if not isinstance(p,dict) or not p or not set(p)<=PLATFORMS: raise ValueError("Select supported platform names")
    for k,value in p.items():
        require_text(value.get("account"),f"{k} account",150)
        require_text(value.get("caption"),f"{k} caption",2000)
        if any(key not in ("account","caption") for key in value): raise ValueError("Unexpected publishing config")
    if b.get("scheduled_at") is not None:
        dt=datetime.fromisoformat(b["scheduled_at"])
        if dt.tzinfo is None: raise ValueError("Schedule must include timezone offset")
    return b
def srt_time(seconds):
    return f"{seconds//3600:02d}:{seconds//60%60:02d}:{seconds%60:02d},000"
def write_srt(path,scenes):
    at=0; blocks=[]
    for i,s in enumerate(scenes,1):
        end=at+s["seconds"]
        blocks.append(f"{i}\n{srt_time(at)} --> {srt_time(end)}\n{s['text']}\n")
        at=end
    path.write_text("\n".join(blocks),encoding="utf-8")
def probe(p):
    raw=subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(p)])
    info=json.loads(raw)
    videos=[s for s in info["streams"] if s["codec_type"]=="video"]
    if len(videos)!=1 or any(s["codec_type"]=="audio" for s in info["streams"]): raise ValueError("Expected exactly one silent video stream")
    v=videos[0]
    if (v["width"],v["height"])!=(720,1280) or v["codec_name"]!="h264" or v["pix_fmt"]!="yuv420p":
        raise ValueError("Unexpected video export properties")
    return {"width":v["width"],"height":v["height"],"codec":v["codec_name"],"duration":round(float(info["format"]["duration"]),3),"audio":False}
def file_records(pack,variants):
    expected=CONTENT_FILES|{f"{v}.mp4" for v in variants}
    files={}
    for name in sorted(expected):
        p=pack/name
        if p.is_symlink() or not p.is_file(): raise ValueError(f"Missing/unsafe content file: {name}")
        files[name]={"sha256":sha(p),"bytes":p.stat().st_size}
    return files
def validate_package(pack):
    pack=Path(pack)
    m=read_json(pack/"manifest.json")
    variants=m.get("variants")
    if not isinstance(variants,list) or not variants or len(variants)!=len(set(variants)) or not set(variants)<=VARIANTS:
        raise ValueError("Invalid manifest variants")
    if file_records(pack,variants)!=m["files"]: raise ValueError("Content changed; rebuild and review changes")
    b=validate_brief(read_json(pack/"brief.json"))
    if m["id"]!=b["id"]: raise ValueError("Manifest id mismatch")
    for style in variants:
        actual=probe(pack/f"{style}.mp4")
        if actual!=m["media"][style] or abs(actual["duration"]-sum(s["seconds"] for s in b["scenes"]))>0.1:
            raise ValueError("Media metadata or duration changed")
    if read_json(pack/"platform-copy.json")!=b["platforms"]: raise ValueError("Copy mismatch")
    return m,b
def build(brief_path,pack,variants):
    from render_short import render
    b=validate_brief(read_json(brief_path))
    variants=list(dict.fromkeys(variants))
    if not variants or not set(variants)<=VARIANTS: raise ValueError("Choose stick and/or block")
    pack=Path(pack)
    if pack.exists() or pack.is_symlink(): raise FileExistsError(f"Refusing to overwrite {pack}")
    pack.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".social-stage-",dir=pack.parent) as tmp:
        stage=Path(tmp)/"pack";stage.mkdir()
        write_json(stage/"brief.json",b)
        write_json(stage/"platform-copy.json",b["platforms"])
        write_srt(stage/"scene-timing.srt",b["scenes"])
        review=[
            f"# Review: {b['topic']}",f"Brand: {b['brand']}",f"Audience: {b['audience']}",f"Objective: {b['objective']}",
            f"Formats: {', '.join(variants)}",f"AI disclosure: {b['ai_disclosure']}",f"Commercial: {b['commercial']}",
            f"Schedule: {b['scheduled_at'] or 'Unscheduled'}","",
            "## Required review","- [ ] Watch each selected render in full and inspect mobile readability.",
            "- [ ] Confirm claim evidence, rights/consent, age-appropriate content and brand separation.",
            "- [ ] Confirm final platform/accounts, copy, disclosures, schedule and official platform rules.",
            "- [ ] Confirm this is a local handoff, not automatic publication.",
            "", "## Platform copy"
        ]
        for platform,p in b["platforms"].items(): review += [f"### {platform} — {p['account']}",p["caption"],""]
        (stage/"review.md").write_text("\n".join(review),encoding="utf-8")
        media={}
        for style in variants:
            render(b["scenes"],style,stage/f"{style}.mp4",b.get("series_label","Original short"))
            media[style]=probe(stage/f"{style}.mp4")
        write_json(stage/"manifest.json",{"schema":1,"id":b["id"],"variants":variants,"status":"draft-review-required","media":media,"files":file_records(stage,variants)})
        validate_package(stage)
        if pack.exists() or pack.is_symlink(): raise FileExistsError(pack)
        stage.rename(pack)
    return pack
def approve(pack,reviewer,style,confirmed):
    if not confirmed: raise ValueError("Explicit review confirmation required")
    require_text(reviewer,"reviewer",120)
    m,b=validate_package(pack)
    if style not in m["variants"]: raise ValueError("Select one reviewed visual variant")
    if any(p["account"].strip().upper()==NOT_SELECTED for p in b["platforms"].values()): raise ValueError("Choose actual target accounts in brief, rebuild and review before approval")
    p=Path(pack)/"approval.json"
    if p.exists(): raise FileExistsError("Approval already exists; build a new pack for changes")
    write_json(p,{"manifest_sha256":sha(Path(pack)/"manifest.json"),"approved_by":reviewer,"approved_at":datetime.now(timezone.utc).isoformat(),"selected_variant":style,"scope":"local handoff only"})
    return p
def handoff(pack):
    pack=Path(pack); m,b=validate_package(pack); a=read_json(pack/"approval.json")
    if a.get("manifest_sha256")!=sha(pack/"manifest.json") or a.get("scope")!="local handoff only" or a.get("selected_variant") not in m["variants"]:
        raise ValueError("Approval missing, changed or invalid")
    # One media variant for this batch. Never duplicate both variants on the same account by accident.
    value={"status":"approved-for-manual-upload","id":b["id"],"media_filename":a["selected_variant"]+".mp4","media_sha256":m["files"][a["selected_variant"]+".mp4"]["sha256"],"manifest_sha256":a["manifest_sha256"],"targets":b["platforms"],"scheduled_at":b["scheduled_at"],"ai_disclosure":b["ai_disclosure"],"commercial":b["commercial"],"published":False}
    p=pack/"handoff.json"
    if p.exists():
        if read_json(p)!=value: raise ValueError("Existing handoff differs")
    else: write_json(p,value)
    return p
def number(row,name,integer=False,required=False):
    raw=row.get(name,"").strip()
    if not raw:
        if required: raise ValueError(f"Missing {name}")
        return None
    v=int(raw) if integer else float(raw)
    if not math.isfinite(v) or v<0: raise ValueError(f"Invalid nonnegative {name}")
    return v
def analyze(path):
    groups={};seen=set()
    with Path(path).open(newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            platform,style=row["platform"],row["format"]
            if platform not in PLATFORMS or not style: raise ValueError("Unknown platform or blank format")
            window=number(row,"window_hours",True,True)
            views=number(row,"views",True,True)
            duration=number(row,"duration_seconds",required=True)
            if not window or not duration: raise ValueError("Window and duration must be positive")
            if row.get("synthetic","").strip().lower() not in ("true","false"): raise ValueError("Mark synthetic true or false")
            key=(platform,style,window,row["synthetic"].lower())
            post=(row["post_id"],platform,window,row["synthetic"].lower())
            if not row["post_id"] or post in seen: raise ValueError("Duplicate or missing measurement post id for window")
            seen.add(post)
            g=groups.setdefault(key,{"posts":0,"views":0,"watch_num":0.,"watch_den":0,"metrics":{k:[0,0,0] for k in ("shares","saves","comments","clicks")}})
            g["posts"]+=1;g["views"]+=views
            watch=number(row,"avg_watch_seconds")
            if watch is not None:
                # Loops can exceed 100%; do not cap or call this a completion rate.
                g["watch_num"]+=views*watch/duration;g["watch_den"]+=views
            for k,stats in g["metrics"].items():
                val=number(row,k,True)
                if val is not None: stats[0]+=val;stats[1]+=views;stats[2]+=1
    out=[]
    for (platform,style,window,synthetic),g in sorted(groups.items()):
        out.append({"platform":platform,"format":style,"window_hours":window,"synthetic":synthetic=="true","posts":g["posts"],"views":g["views"],"view_weighted_watch_fraction":round(g["watch_num"]/g["watch_den"],4) if g["watch_den"] else None,"watch_measured_views":g["watch_den"],"per_view_rates":{k:{"rate":round(a/b,4) if b else None,"measured_views":b,"measured_posts":c} for k,(a,b,c) in g["metrics"].items()},"interpretation":"Directional only; compare matching platform, observation window and source metric definitions. Not a completion rate or causal proof."})
    return out
def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    b=sub.add_parser("build");b.add_argument("--brief",type=Path,required=True);b.add_argument("--output",type=Path,required=True);b.add_argument("--variants",nargs="+",choices=sorted(VARIANTS),default=["stick","block"])
    v=sub.add_parser("verify");v.add_argument("pack",type=Path)
    a=sub.add_parser("approve");a.add_argument("pack",type=Path);a.add_argument("--reviewer",required=True);a.add_argument("--variant",required=True,choices=sorted(VARIANTS));a.add_argument("--confirm-reviewed",action="store_true")
    h=sub.add_parser("handoff");h.add_argument("pack",type=Path)
    n=sub.add_parser("analyze");n.add_argument("csv",type=Path)
    args=p.parse_args()
    try:
        if args.cmd=="build": print(build(args.brief,args.output,args.variants))
        elif args.cmd=="verify": print(json.dumps(validate_package(args.pack)[0],indent=2))
        elif args.cmd=="approve": print(approve(args.pack,args.reviewer,args.variant,args.confirm_reviewed))
        elif args.cmd=="handoff": print(handoff(args.pack))
        elif args.cmd=="analyze": print(json.dumps(analyze(args.csv),indent=2))
    except (OSError,ValueError,KeyError,TypeError,RuntimeError,subprocess.CalledProcessError) as e:
        p.exit(1,f"Studio stopped: {e}\n")
if __name__=="__main__": main()

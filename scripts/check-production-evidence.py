#!/usr/bin/env python3
"""Check completeness and critical blockers in a production evidence record.

This is a documentation gate only: it cannot authenticate evidence or authorize release.
"""
import argparse
import json
from pathlib import Path

REQUIRED = {
    "functionality", "auth-db", "secrets-dependencies", "privacy",
    "rate-cost", "background-jobs", "cache", "load-observability",
    "visual-accessibility", "licensing-recovery",
}
STATUSES = {"PASS", "FAIL", "NOT TESTED", "N/A"}

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def check(report):
    if not isinstance(report, dict):
        return ["Report must be an object"]
    problems = []
    for field in ("project", "revision", "environment", "reviewer"):
        if not nonempty(report.get(field)):
            problems.append(f"Missing {field}")
    rows = report.get("controls")
    if not isinstance(rows, list):
        return problems + ["Missing controls array"]
    seen = set()
    for row in rows:
        if not isinstance(row, dict):
            problems.append("Malformed control")
            continue
        name = row.get("id")
        if not isinstance(name, str) or name not in REQUIRED or name in seen:
            problems.append("Unknown or duplicate control ID")
            continue
        seen.add(name)
        status = row.get("status")
        critical = row.get("critical")
        if not isinstance(status, str) or status not in STATUSES or type(critical) is not bool:
            problems.append(f"{name}: invalid status or criticality")
            continue
        if any(not nonempty(row.get(key)) for key in ("owner", "evidence", "next_action")):
            problems.append(f"{name}: incomplete evidence, owner or next action")
        if status == "N/A" and not nonempty(row.get("rationale")):
            problems.append(f"{name}: N/A requires rationale")
        if status == "N/A" and critical:
            problems.append(f"{name}: critical control cannot be N/A; review applicability first")
        if critical and status in {"FAIL", "NOT TESTED"}:
            problems.append(f"{name}: critical control {status}")
    problems.extend(f"Missing control: {name}" for name in sorted(REQUIRED - seen))
    return problems

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("report", type=Path)
    args = p.parse_args()
    try:
        report = json.loads(args.report.read_text(encoding="utf-8"))
        problems = check(report)
    except (OSError, ValueError) as exc:
        p.exit(2, f"Invalid report: {exc}\n")
    if problems:
        for issue in problems:
            print("BLOCK:", issue)
        return 1
    open_controls = [row["id"] for row in report["controls"] if row["status"] in {"FAIL", "NOT TESTED"}]
    print("Evidence structure complete; no recorded critical blockers.")
    if open_controls:
        print("Noncritical open controls:", ", ".join(open_controls))
    print("NOT release authorization. Independent review of actual evidence remains required.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

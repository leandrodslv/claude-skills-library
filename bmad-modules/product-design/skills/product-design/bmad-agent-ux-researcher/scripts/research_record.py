#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6.0.2,<7"]
# ///
"""research-record — read the research record's knowledge items and report what needs attention.

Subcommand:

  scan --record FOLDER [--today YYYY-MM-DD] [--stale-months 12]
    Reads every `knowledge/K-<n>-*.md` under FOLDER. Frontmatter fields: id, title, domain,
    confidence (low|medium|high|established), origin (field|secondary|expert), status
    (draft|validated|to-recheck), studies (int), last_confirmed (YYYY-MM-DD), sources (list).
    Output JSON:
      items: [{id, file, title, domain, confidence, origin, status, last_confirmed}]
      next_id: "K-<highest + 1>" (ids are never reused)
      drafts: ids awaiting the user's validation
      stale: validated ids whose last_confirmed is older than --stale-months before --today
      to_recheck: ids with status to-recheck
      problems: [{file, problem}] missing fields, bad values, duplicate ids, an id that does not
        match its file name, or confidence above the ceiling of its origin (secondary: medium,
        expert: low).
    Exit 0 even when problems are found; exit 1 only when the folder cannot be read.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import frontmatter  # noqa: E402

CONFIDENCE = ["low", "medium", "high", "established"]
CEILING = {"field": "established", "secondary": "medium", "expert": "low"}
STATUS = {"draft", "validated", "to-recheck"}
REQUIRED = ("id", "title", "domain", "confidence", "origin", "status", "last_confirmed")
FILE_ID = re.compile(r"^(K-\d+)\b")


def months_before(day: dt.date, months: int) -> dt.date:
    year, month = divmod(day.year * 12 + day.month - 1 - months, 12)
    month += 1
    last = [31, 29 if year % 4 == 0 and (year % 100 or year % 400 == 0) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][month - 1]
    return dt.date(year, month, min(day.day, last))


def as_date(value) -> dt.date | None:
    if isinstance(value, dt.datetime):
        return value.date()
    if isinstance(value, dt.date):
        return value
    try:
        return dt.date.fromisoformat(str(value))
    except ValueError:
        return None


def scan(record: Path, today: dt.date, stale_months: int) -> dict:
    folder = record / "knowledge"
    items, problems, seen = [], [], {}
    highest = 0
    files = sorted(folder.glob("K-*.md")) if folder.is_dir() else []
    cutoff = months_before(today, stale_months)
    for path in files:
        rel = str(path.relative_to(record))
        try:
            meta = frontmatter.load(frontmatter.split(path.read_text(encoding="utf-8"))[0])
        except (OSError, ValueError) as e:
            problems.append({"file": rel, "problem": f"unreadable frontmatter: {e}"})
            continue
        missing = [k for k in REQUIRED if meta.get(k) in (None, "")]
        if missing:
            problems.append({"file": rel, "problem": f"missing {', '.join(missing)}"})
        kid = str(meta.get("id", ""))
        m = FILE_ID.match(path.name)
        if m and kid and m.group(1) != kid:
            problems.append({"file": rel, "problem": f"id {kid} does not match file name {m.group(1)}"})
        if m:
            highest = max(highest, int(m.group(1)[2:]))
        if re.fullmatch(r"K-\d+", kid):
            highest = max(highest, int(kid[2:]))
            if kid in seen:
                problems.append({"file": rel, "problem": f"duplicate id {kid} (also {seen[kid]})"})
            seen[kid] = rel
        elif kid:
            problems.append({"file": rel, "problem": f"id {kid!r} is not K-<number>"})
        confidence, origin, status = meta.get("confidence"), meta.get("origin"), meta.get("status")
        if confidence and confidence not in CONFIDENCE:
            problems.append({"file": rel, "problem": f"confidence {confidence!r} not in {CONFIDENCE}"})
        if origin and origin not in CEILING:
            problems.append({"file": rel, "problem": f"origin {origin!r} not in {sorted(CEILING)}"})
        if status and status not in STATUS:
            problems.append({"file": rel, "problem": f"status {status!r} not in {sorted(STATUS)}"})
        if confidence in CONFIDENCE and origin in CEILING and CONFIDENCE.index(confidence) > CONFIDENCE.index(CEILING[origin]):
            problems.append({"file": rel, "problem": f"confidence {confidence} is above the {CEILING[origin]} ceiling for origin {origin}"})
        last = as_date(meta.get("last_confirmed"))
        if meta.get("last_confirmed") not in (None, "") and last is None:
            problems.append({"file": rel, "problem": "last_confirmed is not YYYY-MM-DD"})
        items.append({
            "id": kid, "file": rel, "title": meta.get("title"), "domain": meta.get("domain"),
            "confidence": confidence, "origin": origin, "status": status,
            "last_confirmed": last.isoformat() if last else None,
            "_stale": bool(last and last < cutoff and status == "validated"),
        })
    return {
        "record": str(record),
        "today": today.isoformat(),
        "stale_before": cutoff.isoformat(),
        "items": [{k: v for k, v in i.items() if k != "_stale"} for i in items],
        "next_id": f"K-{highest + 1}",
        "drafts": [i["id"] for i in items if i["status"] == "draft"],
        "stale": [i["id"] for i in items if i["_stale"]],
        "to_recheck": [i["id"] for i in items if i["status"] == "to-recheck"],
        "problems": problems,
    }


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description="Report on the research record's knowledge items; prints JSON.", formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan", help="list knowledge items, the next id, drafts, stale items and problems")
    s.add_argument("--record", required=True)
    s.add_argument("--today", help="YYYY-MM-DD, default today")
    s.add_argument("--stale-months", type=int, default=12)
    args = p.parse_args(argv)
    record = Path(args.record).expanduser()
    if not record.is_dir():
        print(f"error: record folder {record} does not exist", file=sys.stderr)
        return 1
    try:
        today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    except ValueError:
        print("error: --today must be YYYY-MM-DD", file=sys.stderr)
        return 1
    if args.stale_months < 1:
        print("error: --stale-months must be at least 1", file=sys.stderr)
        return 1
    print(json.dumps(scan(record, today, args.stale_months), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

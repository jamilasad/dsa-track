#!/usr/bin/env python3
"""Count each student's accepted Codeforces problems, week by week.

Usage:  python3 _shared/cf_sync.py --course CP1 [--root DIR] [--offline FILE]

Reads  <COURSE>/handles.csv      columns: student_id,name,handle
Writes <COURSE>/cf_progress.csv  one row per student
Only Codeforces problems are counted. LeetCode, CSES and own tasks are not.

--offline FILE uses a saved API response, not the network. The file is either one
user.status response, or an object {"handle": response, ...}.
"""
import argparse
import csv
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from build_outputs import COURSES, WEEKS, load_course

API = "https://codeforces.com/api/user.status?handle="


def fetch(handle):
    url = API + urllib.parse.quote(handle)
    try:
        with urllib.request.urlopen(url, timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError as err:      # Codeforces explains a bad handle in the body
        try:
            return json.load(err)
        except ValueError:
            raise err


def offline_response(saved, handle):
    if "result" in saved or "status" in saved:
        rows = []
        for s in saved.get("result") or []:
            members = (s.get("author") or {}).get("members") or []
            if any(str(m.get("handle", "")).lower() == handle.lower() for m in members):
                rows.append(s)
        if saved.get("status") == "OK" and not rows:
            return {"status": "FAILED", "comment": "handle is not in the offline file"}
        return {**saved, "result": rows}
    for key, value in saved.items():
        if key.lower() == handle.lower():
            return value
    return {"status": "FAILED", "comment": "handle is not in the offline file"}


def plain(name):
    return re.sub(r"[^a-z0-9]", "", str(name).lower())


def accepted(response):
    """Return (set of (contest, index), {name: set of contests})."""
    if response.get("status") != "OK":
        raise ValueError(response.get("comment") or "the API did not answer OK")
    ids, names = set(), {}
    for s in response.get("result") or []:
        p = s.get("problem") or {}
        if s.get("verdict") == "OK" and p.get("contestId"):
            contest = int(p["contestId"])
            ids.add((contest, str(p.get("index", "")).upper()))
            names.setdefault(plain(p.get("name", "")), set()).add(contest)
    return ids, names


def is_solved(problem, ids, names):
    contest, index, name = problem
    # A Div. 1 + Div. 2 round lists one problem under two nearby contest numbers.
    return (contest, index) in ids or (
        bool(name) and any(abs(c - contest) <= 2 for c in names.get(name, ())))


def main():
    ap = argparse.ArgumentParser(description="Count accepted Codeforces problems for each student.")
    ap.add_argument("--course", required=True, choices=COURSES)
    ap.add_argument("--root", default=Path(__file__).resolve().parent.parent, type=Path)
    ap.add_argument("--offline", type=Path, help="a saved API response; no network is used")
    args = ap.parse_args()
    folder = args.root / args.course

    course = load_course(args.root, args.course)
    lists = {(n, t): {} for n in range(1, WEEKS + 1) for t in ("core", "extra")}
    for n, w in course["weeks"].items():
        for p in w["problems"]:
            m = re.fullmatch(r"(\d+)\W*([A-Z]\d?)", p["id"].upper())
            if p["judge"] == "Codeforces" and m:
                lists.setdefault((n, p["tier"]), {})[(int(m[1]), m[2])] = plain(p["title"])
    keys = sorted(lists)
    if not any(lists.values()):
        sys.exit(f"No Codeforces problems found for {args.course}.")

    try:
        with open(folder / "handles.csv", newline="", encoding="utf-8-sig") as f:
            students = [{str(k).strip().lower(): (v or "").strip() for k, v in r.items() if isinstance(v, (str, type(None)))}
                        for r in csv.DictReader(f)]
    except FileNotFoundError:
        sys.exit(f"Not found: {folder / 'handles.csv'} (columns: student_id,name,handle)")
    saved = json.loads(args.offline.read_text(encoding="utf-8")) if args.offline else None

    head = ["student_id", "name", "handle"] + [f"W{n:02d} {t}" for n, t in keys]
    head += ["Core total", "Extra total", "Total", "Status"]
    rows = [["", "Problems in the list", ""] + [len(lists[k]) for k in keys]]
    core = sum(len(lists[k]) for k in keys if k[1] == "core")
    extra = sum(len(lists[k]) for k in keys if k[1] == "extra")
    rows[0] += [core, extra, core + extra, ""]
    calls = good = 0
    for s in students:
        handle = s.get("handle", "")
        who = [s.get("student_id", ""), s.get("name", ""), handle]
        try:
            if not handle:
                raise ValueError("no handle")
            if saved is not None:
                response = offline_response(saved, handle)
            else:
                if calls:
                    time.sleep(2)
                calls += 1
                response = fetch(handle)
            ids, names = accepted(response)
        except Exception as err:               # leave blanks: "not read" is not "zero solved"
            rows.append(who + [""] * (len(keys) + 3) + [f"not read: {err}"])
            continue
        got = [sum(is_solved((c, i, name), ids, names) for (c, i), name in lists[k].items()) for k in keys]
        core = sum(g for g, k in zip(got, keys) if k[1] == "core")
        rows.append(who + got + [core, sum(got) - core, sum(got), "ok"])
        good += 1
    out = folder / "cf_progress.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([head] + rows)
    print(f"{args.course}: {good} of {len(students)} students read. Wrote {out}")


if __name__ == "__main__":
    main()

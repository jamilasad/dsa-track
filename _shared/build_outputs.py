#!/usr/bin/env python3
"""Build the lists, trackers and checks from the weekly JSON files.

Usage (from the build root):  python3 _shared/build_outputs.py [--root DIR]
Every output file is overwritten on every run.
"""
import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

COURSES = ["CP1", "DS-Lab", "Algo-Lab", "CP2"]
WEEKS = 15
SMALL_WEEKS = {7, 8, 15}
STUDENT_ROWS = 45
KIND_ORDER = ["contest", "ladder", "leetcode", "topic", "own"]
RATING_WORDS = {"easy": 1, "medium": 2, "hard": 3, "own": 4}


# ---------- reading ----------

def text(value):
    """Any JSON value as one clean line of text."""
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    if isinstance(value, (list, tuple)):
        value = ", ".join(text(v) for v in value)
    value = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(value))
    return " ".join(value.split())


def lower_keys(d):
    return {str(k).strip().lower(): v for k, v in d.items()}


def find_problems(data):
    """Return a list of (problem dict, tier hint)."""
    if isinstance(data, list):
        return [(p, "") for p in data]
    found = []
    for key in ("problems", "problem", "tasks", "home", "items", "list", "questions"):
        value = data.get(key)
        if isinstance(value, dict):          # {"core": [...], "extra": [...]}
            for tier, rows in value.items():
                if isinstance(rows, list):
                    found += [(p, str(tier)) for p in rows]
        elif isinstance(value, list):
            found += [(p, "") for p in value]
        if found:
            return found
    for tier in ("core", "extra"):
        if isinstance(data.get(tier), list):
            found += [(p, tier) for p in data[tier]]
    if found:
        return found
    for value in data.values():              # last resort: any list of objects
        if isinstance(value, list) and value and all(isinstance(x, dict) for x in value):
            return [(p, "") for p in value]
    return []


def tidy_judge(judge, pid, url):
    low = (judge + " " + url).lower()
    for word, name in (("codeforces", "Codeforces"), ("leetcode", "LeetCode"), ("cses", "CSES")):
        if word in low:
            return name
    if judge:
        return "own" if judge.lower() == "own" else judge
    if re.fullmatch(r"\d+[A-Za-z]\d?", pid):
        return "Codeforces"
    if re.match(r"LC\s*\d+", pid, re.I):
        return "LeetCode"
    return "own"


def id_key(judge, pid):
    """The same problem gets the same key, however the id was typed."""
    key = re.sub(r"[^A-Z0-9]", "", pid.upper())
    if judge == "LeetCode":
        digits = re.search(r"\d+", key)
        key = str(int(digits.group())) if digits else key
    return judge.lower(), key


def read_file(path, course, week, is_contest, notes, broken):
    """Return (meta, problems). Never raises."""
    where = f"{course}/{path.parent.name}/{path.name}"
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as err:
        broken.append(f"`{where}`: {text(err)}")
        return {}, []
    if isinstance(data, dict):
        data = lower_keys(data)
    elif not isinstance(data, list):
        broken.append(f"`{where}`: the file is not an object or a list")
        return {}, []
    meta = data if isinstance(data, dict) else {}
    inside = re.search(r"\d+", text(meta.get("week")))
    if inside and int(inside.group()) != week:
        notes.append(f"`{where}`: the file says week {inside.group()}; week {week} from the file name was used")
    problems = []
    for n, (raw, hint) in enumerate(find_problems(data), 1):
        if not isinstance(raw, dict):
            notes.append(f"`{where}` item {n}: not an object, skipped")
            continue
        raw = lower_keys(raw)
        pid, title = text(raw.get("id")), text(raw.get("title") or raw.get("name"))
        url = text(raw.get("url") or raw.get("link"))
        if not pid and not title:
            notes.append(f"`{where}` item {n}: no id and no title, skipped")
            continue
        judge = tidy_judge(text(raw.get("judge")), pid, url)
        if is_contest:
            tier, kind, judge = "core", "contest", "Codeforces"
        else:
            t = (text(raw.get("tier")) or hint).lower()
            tier = "core" if t.startswith("c") else "extra"
            if not t.startswith(("c", "e")):
                notes.append(f"`{where}` item {n} ({pid}): no usable tier, counted as extra")
            kind = text(raw.get("kind")).lower()
            if not kind:
                kind = {"LeetCode": "leetcode", "Codeforces": "ladder", "own": "own"}.get(judge, "topic")
                notes.append(f"`{where}` item {n} ({pid}): no kind, guessed {kind}")
        cf = re.fullmatch(r"(\d+)\s*/?\s*([A-Za-z]\d?)", pid)
        if judge == "Codeforces" and cf and not url:
            url = f"https://codeforces.com/problemset/problem/{cf[1]}/{cf[2].upper()}"
        if not url.lower().startswith(("http://", "https://")):
            if url or judge != "own":
                notes.append(f"`{where}` item {n} ({pid}): no usable link")
            url = ""
        missing = [k for k, v in (("id", pid), ("title", title), ("rating", text(raw.get("rating")))) if not v]
        if missing:
            notes.append(f"`{where}` item {n} ({pid or title}): missing {', '.join(missing)}")
        problems.append({
            "course": course, "week": week, "slot": text(raw.get("slot")) or str(n),
            "tier": tier, "kind": kind, "judge": judge, "id": pid or "?", "title": title or pid,
            "url": url, "rating": text(raw.get("rating")) or "?", "trains": text(raw.get("trains")),
            "where": where,
        })
    if not problems:
        notes.append(f"`{where}`: no problems found in the file")
    return meta, problems


def load_course(root, course):
    """Read every weekly and contest file of one course."""
    out = {"name": course, "weeks": {}, "home": set(), "contest": set(), "notes": [], "broken": []}
    for folder, letter in (("contests", "C"), ("weeks", "W")):
        base = Path(root) / course / folder
        if not base.is_dir():
            out["notes"].append(f"`{course}/{folder}/`: folder not found")
            continue
        seen = set()
        for path in sorted(base.iterdir()):
            if path.suffix.lower() != ".json" or path.name.startswith("."):
                continue
            m = re.fullmatch(rf"{letter}(\d+)", path.stem, re.I)
            if not m:
                out["notes"].append(f"`{course}/{folder}/{path.name}`: the name is not {letter}nn.json, skipped")
                continue
            week = int(m[1])
            if week in seen:
                out["notes"].append(f"`{course}/{folder}/{path.name}`: a second file for week {week}, skipped")
                continue
            seen.add(week)
            meta, problems = read_file(path, course, week, letter == "C", out["notes"], out["broken"])
            w = out["weeks"].setdefault(week, {"topic": "", "band": "", "problems": []})
            w["problems"] += problems
            if problems:
                out["contest" if letter == "C" else "home"].add(week)
            if letter == "W":
                w["topic"] = text(meta.get("topic"))
                w["band"] = text(meta.get("band"))
    for w in out["weeks"].values():        # contest, then core, then extra (stable order)
        w["problems"].sort(key=lambda p: (p["kind"] != "contest", p["tier"] != "core"))
    return out


# ---------- counting and Markdown ----------

def rating_sort(r):
    return (0, int(r)) if r.isdigit() else (1, RATING_WORDS.get(r.lower(), 9))


def counts(problems, field):
    c = Counter(p[field] for p in problems)
    if field == "rating":
        keys = sorted(c, key=lambda r: (rating_sort(r), r))
    else:
        keys = sorted(c, key=lambda k: (KIND_ORDER.index(k) if k in KIND_ORDER else 9, k))
    return ", ".join(f"{k}: {c[k]}" for k in keys) or "-"


def md(s):
    return re.sub(r"([\\|\[\]*_`<>])", r"\\\1", s)


def link(p, label):
    url = p["url"].replace("(", "%28").replace(")", "%29").replace(" ", "%20").replace("|", "%7C")
    return f"[{md(label)}]({url})" if url else md(label)


def split(problems):
    contest = [p for p in problems if p["kind"] == "contest"]
    core = [p for p in problems if p["kind"] != "contest" and p["tier"] == "core"]
    extra = [p for p in problems if p["tier"] == "extra"]
    return contest, core, extra


def heading(n, w):
    return f"## Week {n:02d} · {md(w['topic']) or 'topic not written yet'}"


def write_distribution(folder, c):
    L = [f"# {c['name']} · Weekly distribution", "",
         "This file is built from the weekly JSON files. Do not edit it by hand.", "",
         "Core = contest + home core.", "",
         "| Week | Topic | Band | Contest | Home core | Home extra | Total | By kind | By rating |",
         "|---:|---|---|---:|---:|---:|---:|---|---|"]
    everything = []
    for n, w in sorted(c["weeks"].items()):
        ps = w["problems"]
        everything += ps
        a, b, e = split(ps)
        L.append(f"| {n} | {md(w['topic']) or '-'} | {md(w['band']) or '-'} | {len(a)} | {len(b)} | {len(e)} "
                 f"| {len(ps)} | {md(counts(ps, 'kind'))} | {md(counts(ps, 'rating'))} |")
    a, b, e = split(everything)
    L.append(f"| **All** | | | {len(a)} | {len(b)} | {len(e)} | {len(everything)} "
             f"| {md(counts(everything, 'kind'))} | {md(counts(everything, 'rating'))} |")
    for n, w in sorted(c["weeks"].items()):
        L += ["", heading(n, w), ""]
        if not w["problems"]:
            L.append("No problems yet.")
            continue
        L += ["| # | Tier | Kind | Judge | Problem | Rating | Trains |", "|---:|---|---|---|---|---|---|"]
        for i, p in enumerate(w["problems"], 1):
            L.append(f"| {i} | {p['tier']} | {md(p['kind'])} | {md(p['judge'])} | "
                     f"{link(p, p['id'] + ' · ' + p['title'])} | {md(p['rating'])} | {md(p['trains']) or '-'} |")
    (folder / "Weekly_Distribution.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def write_tasks(folder, c):
    L = [f"# {c['name']} · Task list", "",
         "Tick a box when your solution is accepted. **C** means Core. **E** means Extra. "
         "Core every week is the floor: finish it every week. "
         "All 16 problems of a week are the full list. "
         "Problems marked `contest` are solved in the Thursday contest. "
         "If you miss one there, solve it at home.", ""]
    for n, w in sorted(c["weeks"].items()):
        L += [heading(n, w), ""]
        for p in w["problems"]:
            L.append(f"- [ ] **{'C' if p['tier'] == 'core' else 'E'}** {link(p, p['id'] + ' · ' + p['title'])}"
                     f" · {md(p['rating'])} · {md(p['kind'])}")
        if not w["problems"]:
            L.append("No problems yet.")
        L.append("")
    (folder / "Task_List.md").write_text("\n".join(L), encoding="utf-8")


# ---------- Excel ----------

def write_tracker(folder, c):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter as col
    from openpyxl.worksheet.datavalidation import DataValidation

    bold, white = Font(bold=True), Font(bold=True, color="FFFFFF")
    dark, soft = PatternFill("solid", fgColor="1F4E5F"), PatternFill("solid", fgColor="E8F0F2")

    def header(ws, names, widths):
        for i, (name, width) in enumerate(zip(names, widths), 1):
            cell = ws.cell(1, i, name)
            cell.font, cell.fill = white, dark
            cell.alignment = Alignment(wrap_text=True, vertical="center")
            ws.column_dimensions[col(i)].width = width

    def put(ws, row, column, value):
        """Write text that Excel must not read as a formula."""
        cell = ws.cell(row, column, value)
        if isinstance(value, str) and value.startswith("="):
            cell.data_type = "s"
        return cell

    wb = Workbook()
    ws = wb.active
    ws.title = "How to use"
    ws.column_dimensions["A"].width = 100
    ws["A1"] = f"{c['name']} · Progress tracker"
    ws["A1"].font = Font(bold=True, size=14)
    for i, line in enumerate([
        "1. Save your own copy of this file first.",
        "2. Open the Tasks sheet. Click a title to open the problem.",
        "3. When your solution is accepted, type Y in the Done column.",
        "4. Write the date and the minutes you used. Add a note if you got stuck.",
        "5. The Weekly summary sheet counts for you. Finish the Core every week: that is the floor.",
        "6. The Class tracker sheet is for the teacher. Type how many Core problems each student solved.",
    ], 3):
        ws.cell(i, 1, line)

    ws = wb.create_sheet("Tasks")
    header(ws, ["Week", "Tier", "Kind", "Judge", "ID", "Title", "Rating", "Done (Y)", "Date", "Minutes", "Note"],
           [7, 8, 10, 12, 14, 46, 9, 10, 12, 10, 40])
    row = 1
    for n, w in sorted(c["weeks"].items()):
        for p in w["problems"]:
            row += 1
            rating = int(p["rating"]) if p["rating"].isdigit() else p["rating"]
            for i, v in enumerate([n, p["tier"].capitalize(), p["kind"], p["judge"], p["id"], p["title"], rating], 1):
                put(ws, row, i, v)
            if p["url"]:
                ws.cell(row, 6).hyperlink = p["url"]
                ws.cell(row, 6).font = Font(color="0563C1", underline="single")
            ws.cell(row, 9).number_format = "yyyy-mm-dd"
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:K{max(row, 2)}"
    dv = DataValidation(type="list", formula1='"Y"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"H2:H{max(row, 2)}")
    last = max(row, 2)

    ws = wb.create_sheet("Weekly summary")
    header(ws, ["Week", "Topic", "Core done", "Core total", "Extra done", "Extra total", "Floor met"],
           [8, 46, 11, 11, 11, 11, 11])
    weeks = sorted(set(range(1, WEEKS + 1)) | set(c["weeks"]))
    for r, n in enumerate(weeks, 2):
        ws.cell(r, 1, n)
        put(ws, r, 2, c["weeks"].get(n, {}).get("topic", ""))
        for tier, done, total in (("Core", 3, 4), ("Extra", 5, 6)):
            base = f'Tasks!$A$2:$A${last},$A{r},Tasks!$B$2:$B${last},"{tier}"'
            ws.cell(r, done, f'=COUNTIFS({base},Tasks!$H$2:$H${last},"Y")')
            ws.cell(r, total, f"=COUNTIFS({base})")
        ws.cell(r, 7, f'=IF(D{r}=0,"-",IF(C{r}>=D{r},"Yes","No"))')
    end = len(weeks) + 1
    ws.cell(end + 1, 1, "Total")
    for i in range(3, 7):
        ws.cell(end + 1, i, f"=SUM({col(i)}2:{col(i)}{end})")
    ws.cell(end + 1, 7, f'=COUNTIF(G2:G{end},"Yes")')
    for i in range(1, 8):
        ws.cell(end + 1, i).font, ws.cell(end + 1, i).fill = bold, soft
    ws.freeze_panes = "A2"

    ws = wb.create_sheet("Class tracker")
    k = len(weeks)
    header(ws, ["ID", "Name", "Codeforces handle"] + [f"W{n:02d}" for n in weeks] + ["Total", "Weeks at floor"],
           [14, 28, 20] + [6] * k + [9, 10])
    a, z = col(4), col(3 + k)
    ws["A2"] = "Core problems in the list"
    for i in range(k):
        ws.cell(2, 4 + i, f"='Weekly summary'!D{2 + i}")
    ws.cell(2, 4 + k, f"=SUM({a}2:{z}2)")
    ws.cell(2, 5 + k, f'=COUNTIF({a}2:{z}2,">0")')
    for i in range(1, 6 + k):
        ws.cell(2, i).font, ws.cell(2, i).fill = bold, soft
    for r in range(3, 3 + STUDENT_ROWS):
        ws.cell(r, 4 + k, f"=SUM({a}{r}:{z}{r})")
        ws.cell(r, 5 + k, f"=SUMPRODUCT(({a}$2:{z}$2>0)*ISNUMBER({a}{r}:{z}{r})*({a}{r}:{z}{r}>={a}$2:{z}$2))")
    ws.freeze_panes = "D3"
    wb.save(folder / "Progress_Tracker.xlsx")


# ---------- overview and checks ----------

def write_overview(root, courses):
    L = ["# Pathway overview", "", "This file is built from the weekly JSON files. Do not edit it by hand.", "",
         "| Course | Problems | Core | Extra | Home weeks present | Contests present | By kind | By rating |",
         "|---|---:|---:|---:|---:|---:|---|---|"]
    grand, home, contest = [], 0, 0
    for c in courses:
        ps = [p for w in c["weeks"].values() for p in w["problems"]]
        grand += ps
        home, contest = home + len(c["home"]), contest + len(c["contest"])
        core = sum(p["tier"] == "core" for p in ps)
        L.append(f"| {c['name']} | {len(ps)} | {core} | {len(ps) - core} | {len(c['home'])} of {WEEKS} "
                 f"| {len(c['contest'])} of {WEEKS} | {md(counts(ps, 'kind'))} | {md(counts(ps, 'rating'))} |")
    core = sum(p["tier"] == "core" for p in grand)
    L.append(f"| **All four** | {len(grand)} | {core} | {len(grand) - core} | {home} of {WEEKS * len(courses)} "
             f"| {contest} of {WEEKS * len(courses)} | {md(counts(grand, 'kind'))} | {md(counts(grand, 'rating'))} |")
    (root / "Pathway_Overview.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def write_checks(root, courses):
    broken = [b for c in courses for b in c["broken"]]
    notes = [x for c in courses for x in c["notes"]]
    L = ["# Checks", "", "This file is built by `build_outputs.py`. Do not edit it by hand.", "",
         "## 1 · Files that did not load", ""]
    L += [f"- {b}" for b in broken] or ["None."]
    L += ["", "## 2 · Weeks missing", "", "A week counts as missing if its file is absent, broken or empty.", "",
          "| Course | Home weeks missing | Contests missing |", "|---|---|---|"]
    for c in courses:
        gaps = [", ".join(str(n) for n in range(1, WEEKS + 1) if n not in c[k]) or "none" for k in ("home", "contest")]
        L.append(f"| {c['name']} | {gaps[0]} | {gaps[1]} |")
    L += ["", "## 3 · Weeks that are not 16 problems with 10 Core", "",
          "Only weeks with at least one problem are listed. Weeks 7, 8 and 15 may be smaller on purpose.", "",
          "| Course | Week | Contest | Core (with contest) | Extra | Total | Note |", "|---|---:|---:|---:|---:|---:|---|"]
    odd = 0
    for c in courses:
        for n, w in sorted(c["weeks"].items()):
            a, b, e = split(w["problems"])
            core, total = len(a) + len(b), len(w["problems"])
            if total and (total != 16 or core != 10):
                odd += 1
                note = [s for s, yes in (("contest file missing", not a), ("home file missing", not b and not e),
                                         ("may be smaller", n in SMALL_WEEKS)) if yes]
                L.append(f"| {c['name']} | {n} | {len(a)} | {core} | {len(e)} | {total} | {'; '.join(note)} |")
    if not odd:
        L.append("| - | - | - | - | - | - | none |")
    seen = defaultdict(list)
    for c in courses:
        for n, w in sorted(c["weeks"].items()):
            for p in w["problems"]:
                if p["id"] != "?":
                    seen[id_key(p["judge"], p["id"])].append(p)
    dups = [v for _, v in sorted(seen.items()) if len(v) > 1]
    L += ["", "## 4 · Problems used more than once", ""]
    for v in dups:
        L.append(f"- **{md(v[0]['judge'])} {md(v[0]['id'])}** · {md(v[0]['title'])}: "
                 + "; ".join(f"`{p['where']}` slot {md(p['slot'])} ({p['tier']})" for p in v))
    if not dups:
        L.append("None.")
    L += ["", "## 5 · Smaller problems in the data", ""]
    L += [f"- {x}" for x in notes] or ["None."]
    (root / "_shared").mkdir(exist_ok=True)
    (root / "_shared" / "CHECKS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    return len(broken), odd, len(dups), len(notes)


def main():
    ap = argparse.ArgumentParser(description="Build lists, trackers and checks from the weekly JSON files.")
    ap.add_argument("--root", default=Path(__file__).resolve().parent.parent, type=Path, help="the build root")
    root = ap.parse_args().root.resolve()
    if not root.is_dir():
        ap.error(f"no such folder: {root}")
    courses, failed = [], []
    for name in COURSES:
        c = load_course(root, name)
        courses.append(c)
        if not (root / name).is_dir():
            continue
        for job in (write_distribution, write_tasks, write_tracker):
            try:
                job(root / name, c)
            except Exception as err:
                failed.append(f"{name} {job.__name__}: {err}")
                c["notes"].append(f"`{name}`: {job.__name__} failed: {text(err)}")
    write_overview(root, courses)
    broken, odd, dups, notes = write_checks(root, courses)
    total = sum(len(w["problems"]) for c in courses for w in c["weeks"].values())
    print(f"Problems: {total} (" + ", ".join(
        f"{c['name']} {sum(len(w['problems']) for w in c['weeks'].values())}" for c in courses) + ")")
    print("Weeks present, home + contest, of 15: " + ", ".join(
        f"{c['name']} {len(c['home'])}+{len(c['contest'])}" for c in courses))
    print(f"Files that did not load: {broken}; smaller data notes: {notes}")
    print(f"Weeks not 16/10: {odd}; problems used more than once: {dups}")
    print("Output failures: " + ("; ".join(failed) if failed else "none") + ". Details: _shared/CHECKS.md")


if __name__ == "__main__":
    main()

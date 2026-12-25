# Pathway build — the brief every session follows

Read this whole file, then your course frame (`<COURSE>/FRAME.md`), then do only your own chunk.

## 1 · What we are building

Jamil As-ad teaches programming at IIUC (Bangladesh). Four courses form one ladder. The aim is that a student can solve a Codeforces 1400-rated problem and pass a technical interview.

| Folder | Course | Semester | Codeforces band it owns |
|---|---|---|---|
| `CP1` | CSE-1230 Competitive Programming 1 (1 credit, 2 h a week) | 2 | 800 → 1000 |
| `DS-Lab` | CSE-2322 Data Structures Lab (1 credit, 2 h) | 3 | 1100, plus a few 1200–1300 that need a structure |
| `Algo-Lab` | CSE-2422 Computer Algorithms Lab (1 credit, 2 h) | 4 | 1200 → 1300 |
| `CP2` | CSE-2430 Competitive Programming 2 (1 credit, 2 h), moved to semester 5 | 5 | 1400 → 1600 |

The full reasoning is in `../00 Syllabus/02 Teaching Plans/Programming_Pathway_Plan.md`. You do not need to read it.

## 2 · The weekly shape (same in all four courses)

- 15 weeks. One 2-hour class a week. **Every Thursday a teaching assistant runs a 2-hour practice contest** and helps students who are stuck. A student should solve at least 3 in it.
- Jamil expects about **8 hours of practice a week**, the contest included.
- Each week has **16 problems: Core 10 and Extra 6.** The contest problems are inside the Core.
- **Floor** (a passing student) = the Core every week = 150 in the semester. **Full** (an A+ student) = all 16 = 240.
- The Codeforces ladder is a rating track that runs beside the course. It does not have to match the week's topic. The topic practice comes from LeetCode, topic sets and the course's own tasks.

## 3 · Where your problems come from — pools

`_shared/pools/<COURSE>/` holds your problems. **Pick Codeforces problems only from your own week's pool files.** No problem is in two pools, so this rule is what prevents two sessions choosing the same problem.

- `Wnn_home.csv` — for the home task list of week nn.
- `Wnn_contest.csv` — for the Thursday contest of week nn. Only the `contests` session uses these.
- `leetcode_pool.csv` (DS-Lab, Algo-Lab, CP2) — the `week` column says which week a problem belongs to. Use only your weeks' rows. Week 0 = spare, do not use.
- DS-Lab weeks 10–15 also have `Wnn_ds_flavoured_1200_1300.csv`.

Pool columns: `id, name, rating, url, solved, tags, verified_technique, teach_as, source, iiuccps`.
- `source = code-read bank` or `code-read band`: Jamil's team read accepted solutions. `verified_technique` and `teach_as` are trustworthy. **Prefer these rows.**
- `source = codeforces tags only`: only the Codeforces tags are known, and tags are wrong on about one problem in six.
- `solved` = how many people solved it. Higher is usually a cleaner, better-known problem.
- `iiuccps` = it is already on the club's own ladder. Good sign.

Other sources in `_shared/sources/`: `CONCEPT_ROADMAP.md` (what technique arrives at each rating — read section 3 and 6), `bands/band_1100.md … band_1600.md` (22 code-read problems a band, with the core idea), `CP1_AU26_PLAN.md`, `CP2_AU26_PLAN_v1.md`.

## 4 · Honesty rules (these matter more than polish)

1. **Never describe what a Codeforces problem asks unless you have its `teach_as` text or a band file entry.** For a tags-only problem give the id, name, rating, link and tags, and write `trains` as "tags: greedy, sortings (not checked)". Do not invent a statement, a hint or a solution for it.
2. LeetCode problems on the NeetCode lists are well known. You may describe them and give hints from your own knowledge. If you are not sure of a problem, say less.
3. Do not fetch anything from the internet. The network here times out. Work from the local files.
4. Do not invent student data, marks or results.
5. If something in this brief cannot be done, write what you did instead in your hand-back. Do not paper over it.

## 5 · Writing rules

- Simple English. Short sentences. One idea per sentence. Common words. Many students read English as a second language.
- No build-up, no flourish, no jokes. Say "exam", never "paper".
- Language of all code: C++17, small and plain. `#include <bits/stdc++.h>` is fine. No macros, no templates of your own, no `#define int long long`.
- Markdown only. No HTML pages, nothing published online, no git commands.
- Never write an email address or a student's name into any file.

## 6 · What each kind of session writes

All paths are inside `07 Pathway Build/<COURSE>/`. Write only your own files. Do not edit `BRIEF.md`, a `FRAME.md`, anything in `_shared/`, or another session's files.

### `weeks` sessions — two files per week

**`weeks/Wnn.md`** — the weekly sheet, with exactly these headings:

```
# <Course code> · Week nn — <topic>
## 1 · Goal of the week            (2–4 lines: what a student can do by Sunday)
## 2 · In class (2 hours)          (what the teacher shows, in order, with minutes; 2–3 worked ideas; small C++ code where it helps)
## 3 · Class task                  (one task done in the lab, marked on the spot; say what "done" looks like)
## 4 · Thursday contest            (one line: "See contests/Cnn.md". Do not choose contest problems.)
## 5 · Home task list              (table: # | Tier | Kind | Problem | Rating | Trains — Core rows first)
## 6 · Checkpoint                  (3–5 "I can …" lines a student ticks)
## 7 · Notes for the teacher and TA (common mistakes, what to watch, what to skip if time is short)
```

**`weeks/Wnn.json`** — the same home list as data. The tracker is built from this, so the shape must be exact:

```json
{"course": "CP1", "week": 3, "topic": "Brute force enumeration", "band": "800-900",
 "problems": [
  {"slot": 1, "tier": "core", "kind": "ladder", "judge": "Codeforces", "id": "1352A",
   "title": "Sum of Round Numbers", "url": "https://codeforces.com/problemset/problem/1352/A",
   "rating": "800", "trains": "Split a number by its digits", "source": "code-read bank"}
 ]}
```

- `tier`: `core` or `extra`. `kind`: `ladder`, `leetcode`, `topic` or `own`. `judge`: `Codeforces`, `LeetCode`, `CSES` or `own`.
- `id`: Codeforces id like `1352A`; LeetCode number like `LC 206`; for an `own` task a short code like `DS-W05-T1` and an empty `url`.
- `rating`: the Codeforces rating as text, or `Easy` / `Medium` / `Hard`, or `own`.
- The number of home slots per week, and how many are Core, is in your course frame. Contest slots are not in this file.
- Check your JSON loads: `python3 -c "import json;json.load(open('weeks/W03.json'))"`.

### `contests` session

For each week nn: `contests/Cnn.md` and `contests/Cnn.json`. The JSON is `{"course": "...", "week": nn, "problems": [{"slot": "A", "id": ..., "title": ..., "url": ..., "rating": ..., "trains": ..., "source": ...}]}`. Order problems easiest first. Then one `contests/TA_Guide.md`: how to set the contest up on VJudge, the two-hour rhythm, when to give a hint and how much, and for each contest a short table. Give a real hint only where `teach_as` exists; elsewhere write "read the editorial before Thursday".

### `lead` session

`00_Course_Plan.md` (the course on a few pages: what it receives and hands on, the weekly grid, the marks, the rules, how Thursday works) and `Lab_Manual.md` (course front matter in the department's order: rationale, objectives, proposed CLOs with their Bloom level, content by week, assessment table, books and judges). The frame gives you the grid and the marks; write them out properly and flag anything that needs the department's approval.

## 7 · Finishing

- Work fast. You have about 30 minutes. A complete plain sheet is worth more than a polished half.
- You may use subagents for independent pieces.
- End with a short hand-back: files written, anything you could not do, anything Jamil must decide. No file is to be published or committed.

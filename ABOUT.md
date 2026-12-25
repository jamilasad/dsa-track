# About this build — CP1, DS Lab, Algorithms Lab, CP2

Built on 25 December 2026 by 40 parallel sessions (10 per course) from one brief. It is a first full draft for Jamil's review. Nothing here is published, committed or copied into the official course files.

The reasoning behind it is in Pathway_Plan.md (teacher's copy only). The dashboard is [README.md](README.md), and the open points are in [REVIEW_NOTES.md](REVIEW_NOTES.md).

## What is in each course folder

| File | What it is |
|---|---|
| `00_Course_Plan.md` | The course on a few pages: where it sits, the weekly grid, how Thursday works, marks, rules, and what needs a decision |
| `Lab_Manual.md` | Front matter in the department's order, with proposed CLOs |
| `weeks/W01.md … W15.md` | The weekly sheet: goal, the 2-hour class, class task, home task list, checkpoint, notes for the teacher and TA |
| `weeks/W01.json … W15.json` | The same home list as data |
| `contests/C01 … C15` (`.md`, `.json`) | The Thursday contest for each week |
| `contests/TA_Guide.md` | How the TA sets up and runs the contest, and when to give a hint |
| `Exam_Bank.md` | Spare sets for the mid, the final and the lab tests |
| `Weekly_Distribution.md` | **Built by script.** Every week's problems by tier, kind and rating |
| `Task_List.md` | **Built by script.** The student checklist, Core first |
| `Progress_Tracker.xlsx` | **Built by script.** Sheets: How to use, Tasks, Weekly summary, Class tracker |

Extra files: `CP1/C_Taster_20.md` (20 very easy problems for the C course), `DS-Lab/Workbook_Cut.md` (which rows of the 189-problem workbook stay), `Algo-Lab/Mock_Interview_Guide.md`, `CP2/Mock_Interview_Guide.md`, `CP2/Spring_2027_Bridge.md` (how to run CP2 in semester 4 in Spring 2027).

## The numbers (after assembly, 25 December 2026)

| Course | Problems | Core | Extra | Codeforces ladder and contests | LeetCode | Topic sets | Own tasks |
|---|---|---|---|---|---|---|---|
| CP1 | 232 | 146 | 86 | 228 | 0 | 4 (number theory) | 0 |
| DS Lab | 235 | 147 | 88 | 119 | 56 | 0 | 60 |
| Algorithms Lab | 240 | 150 | 90 | 120 | 46 | 29 | 45 |
| CP2 | 236 | 148 | 88 | 149 | 58 | 29 | 0 |
| **Total** | **943** | **591** | **352** | **616** | **160** | **62** | **105** |

Codeforces by rating: 800: 45 · 900: 82 · 1000: 131 · 1100: 99 · 1200: 66 · 1300: 99 · 1400: 45 · 1500: 35 · 1600: 18.
LeetCode by difficulty: 64 Easy, 78 Medium, 18 Hard.

## What to know before trusting it

1. **Only CP1's problems are code-read.** 145 of CP1's 232 Codeforces rows carry a technique read from accepted solutions. In DS Lab, Algorithms Lab and CP2 almost every Codeforces row was chosen by rating, by how many people solved it, and by the Codeforces tags. The sheets say "not checked" on those rows. They need a human pass.
2. **1200 and 1400–1600 are thinner than "slightly less than 100".** The pools hold about 1,230 more dealt problems that were not used (`_shared/pools/`), so the lists can be lengthened without any repeat.
3. **The club's ladder site could not be reached** during the build. The two IIUCCPS ladder PDFs were used instead (97 problems at 800, 199 at 900–1000).
4. **The tracker is rebuilt on every run**, so anything typed into `Progress_Tracker.xlsx` is lost. Work in a copy.
5. **`_shared/cf_sync.py` has never called Codeforces.** It was tested only on a saved response.
6. **Marks are proposals** inside the department's CIE/SEE pattern. Each `00_Course_Plan.md` lists what needs approval.
7. Four problems were set twice by different sessions and were replaced at assembly (Algorithms Lab weeks 3, 4, 6 and 14). `_shared/CHECKS.md` now reports no repeats.

## Rebuilding

```
cd "07 Pathway Build"
python3 _shared/build_outputs.py     # distribution, task list, tracker, CHECKS.md
python3 _shared/build_dashboard.py   # README.md, the dashboard
python3 _shared/make_pools.py        # only if the pools must be dealt again (it changes every pool)
```

`BRIEF.md` and each `FRAME.md` are the instructions the sessions followed. `_shared/sources/` holds the copied source lists.

One source file, `_shared/sources/CP1_AU26_PLAN.md`, is kept out of the repository because it names students. It stays on the teacher's computer only.

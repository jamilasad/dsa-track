# DS-Lab frame — CSE-2322 Data Structures Lab

Semester 3. 1 credit, 2 hours a week. It runs beside the theory course CSE-2321 (3 lectures a week). Students arrive from CP1 able to solve 800–900 problems; about a third can solve a 1000.

**Band:** the general Codeforces **1100** ladder, solved during this semester. Weeks 1–4 use 1000 as a bridge. From week 10 a few problems at 1200–1300 that need a data structure.
**LeetCode:** this lab owns the Easy end. About 55 counted, almost all Easy.
**The lab builds every structure by hand** (array, linked list, stack, queue, tree, heap, hash table) in C++ with a small class. STL is used only after the structure has been built once.
**What it hands on:** structures built by hand, recursion, binary search and its bounds.

Existing material to read first (do not edit it):
- `../../00 Syllabus/02 Teaching Plans/CSE-2322_Teaching_Plan.md` — the older lab plan. It has class tasks for most weeks.
- `../../03 Problem Sets/CSE-2322_Problem_Set_14Week.xlsx` — the 189-problem workbook (sheet `Weekly Plan`, read with `openpyxl`). Its T0 rows (Assiut sheets, Jamil's HackerRank contest, Beecrowd) and T1 rows (hand-marked tasks) are where your `own` and warm-up tasks come from. The workbook is being cut down: this build keeps about 4 of its non-LeetCode rows a week.
- The theory lessons are live HTML pages in `../../course-site/` (read-only; do not touch that folder).

## Weekly grid

| Wk | Topic | Ladder rating | Notes |
|---|---|---|---|
| 1 | Complexity, timing, and what a loop costs | 1000 | Handle check and judge rules happen here |
| 2 | How numbers are stored: ints, floats, and why `==` lies | 1000 | |
| 3 | One-dimensional arrays: traverse, insert, delete, search, bubble sort | 1000 | |
| 4 | Two-dimensional arrays, row-major order, strings | 1000 | Lab Test 1 |
| 5 | Linked list 1: pointers, nodes, traversal, search | 1100 | |
| 6 | Linked list 2: insert, delete, reverse, merge, the two-way list | 1100 | Viva round 1 |
| 7 | Mid lab exam. No new topic | 1100 | Home list is 8, all revision |
| 8 | Stack: the ADT, bracket matching, postfix | 1100 | |
| 9 | Recursion and the call stack | 1100 | |
| 10 | Queue, circular queue, deque, priority queue | 1100 + 1200–1300 | Lab Test 2 |
| 11 | Sorting: insertion, selection, counting, radix | 1100 + 1200–1300 | |
| 12 | Searching: binary search, lower and upper bound, search on the answer | 1100 + 1200–1300 | |
| 13 | Trees and binary search trees | 1100 + 1200–1300 | Viva round 2 |
| 14 | Heaps, heapsort and the priority queue | 1100 + 1200–1300 | |
| 15 | Hashing and collision handling; the trie if time allows; final practical | 1100 + 1200–1300 | |

## Slots each week

16 = **3 contest + 13 home**. Home: **5 ladder** (`Wnn_home.csv`) + **4 leetcode** (`leetcode_pool.csv`, your week's rows; if your week has fewer than 4, take a well-known NeetCode Easy on the week's topic and say so in your hand-back) + **4 own** (workbook T0/T1 tasks or a hand-written task on the week's structure).
In weeks 10–15 three of the five ladder slots come from `Wnn_ds_flavoured_1200_1300.csv`; mark them `extra`.
**Core = 3 contest + 2 ladder + 2 leetcode + 3 own. Extra = the other 6.**
Week 7: home list is 8 (4 core, 4 extra), revision only.

## Marks (the syllabus table: attendance 10, assignment and lab test 40, mid lab 15, project 20, final 15)

| Component | Marks | When |
|---|---|---|
| Attendance | 10 | all term |
| Thursday contests | 12 | 12 contests, best 10, about 1.2 each |
| Weekly Core list | 12 | 1 a week for 12 working weeks, read on Sunday night |
| Lab Test 1 — arrays and strings | 4 | week 4 |
| Lab Test 2 — stack, queue, recursion | 4 | week 10 |
| Viva on your own code | 8 | weeks 6 and 13, 4 each |
| Mid lab exam | 15 | week 7 |
| Project | 20 | demonstrated in week 14 |
| Final practical | 15 | week 15 |
| **Total** | **100** | |

Flag for Jamil: the syllabus table's column heading gives "Assignment/Lab test" as 10 while its totals row gives 40. This plan uses 40. The older workbook used project 15 and final 20; the syllabus says project 20 and final 15.

## Who does what

| Session | Chunk |
|---|---|
| `lead` | `00_Course_Plan.md`, `Lab_Manual.md`, and `Workbook_Cut.md` (which of the 189 workbook rows stay as `own` tasks, by week, and why the rest go) |
| `w01-02` … `w13-14` | Two weeks each: `weeks/Wnn.md` + `weeks/Wnn.json` |
| `w15` | Week 15, plus `Exam_Bank.md`: two sets each for Lab Test 1, Lab Test 2, the mid lab and the final practical (hand-written tasks on the structures, no judge needed) |
| `contests` | `contests/C01 … C15` (`.md` + `.json`), 3 problems each from `Wnn_contest.csv`, and `contests/TA_Guide.md` |

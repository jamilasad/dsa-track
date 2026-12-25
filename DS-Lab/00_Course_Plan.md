# CSE-2322 Data Structures Lab — Course Plan

Semester 3. 1 credit. One 2-hour lab a week for 15 weeks. It runs beside the theory course CSE-2321.

Status: draft for Jamil's review. Items marked **[Decide]** or **[Dept]** are not settled. They are listed again in section 9.

## 1 · Where this course sits

| Course | Semester | Codeforces band |
|---|---|---|
| CSE-1230 Competitive Programming 1 | 2 | 800 → 1000 |
| **CSE-2322 Data Structures Lab** | **3** | **1100, plus a few 1200–1300 that need a structure** |
| CSE-2422 Computer Algorithms Lab | 4 | 1200 → 1300 |
| CSE-2430 Competitive Programming 2 | 5 | 1400 → 1600 |

The aim of the four courses together: a student can solve a Codeforces 1400 problem and pass a technical interview.

## 2 · What the course receives and what it hands on

**It receives** students from CP1. They can solve 800–900 problems. About a third can solve a 1000. They know loops, arrays, strings and simple functions in C++.

**It hands on** to the Algorithms Lab:

1. Every basic structure built by hand once: array, linked list, stack, queue, tree, heap, hash table.
2. Recursion, and how the call stack runs it.
3. Binary search with correct bounds: lower bound, upper bound, search on the answer.
4. The 1100 ladder solved, and a first contact with 1200–1300 problems that need a structure.
5. About 55 LeetCode problems, almost all Easy.

## 3 · Three rules of the lab

1. **Build it by hand first.** Each structure is written in C++ as a small class. STL (`stack`, `queue`, `priority_queue`, `set`, `map`) is allowed only after the student has built that structure once.
2. **Plain C++17.** `#include <bits/stdc++.h>` is fine. No macros. No `#define int long long`.
3. **Your own code.** A student must be able to explain any code they submit. The viva checks this.

## 4 · The week

| Day | What happens | Hours |
|---|---|---|
| Lab day | 2-hour class. The teacher shows 2–3 ideas. One class task is marked on the spot. | 2 |
| Thursday | 2-hour practice contest run by the teaching assistant. 3 problems. | 2 |
| Rest of the week | Home task list. | about 4 |
| **Total** | | **about 8** |

Each week has **16 problems: Core 10 and Extra 6.**

| Part | Count | Core | Extra | Comes from |
|---|---|---|---|---|
| Thursday contest | 3 | 3 | 0 | Codeforces, the week's contest pool |
| Ladder | 5 | 2 | 3 | Codeforces 1000 (weeks 1–4), 1100 (weeks 5–15) |
| LeetCode | 4 | 2 | 2 | Easy problems on the week's topic |
| Own tasks | 4 | 3 | 1 | Hand-marked tasks on the week's structure, and kept workbook tasks |
| **Total** | **16** | **10** | **6** | |

- In weeks 10–15, three of the five ladder problems are 1200–1300 problems that need a data structure. These three are Extra.
- Week 7 is the mid lab exam. Its home list is 8 problems (4 Core, 4 Extra), all revision.
- The ladder is a rating track. It does not have to match the week's topic. The topic practice comes from LeetCode and the own tasks.

**Floor** (a passing student) = the Core every week. **Full** (an A+ student) = every problem.

| | 14 normal weeks | Week 7 | Semester |
|---|---|---|---|
| Floor | 14 × 10 = 140 | 3 contest + 4 home = 7 | **147** |
| Full | 14 × 16 = 224 | 3 contest + 8 home = 11 | **235** |

The shared brief says 150 and 240. Those numbers assume 15 equal weeks. The numbers above take week 7's shorter list into account, and they count a contest in week 7. **[Decide]** whether week 7 has a Thursday contest.

## 5 · Weekly grid

| Wk | Topic | Ladder rating | Event |
|---|---|---|---|
| 1 | Complexity, timing, and what a loop costs | 1000 | Handle check and judge rules |
| 2 | How numbers are stored: ints, floats, and why `==` lies | 1000 | |
| 3 | One-dimensional arrays: traverse, insert, delete, search, bubble sort | 1000 | |
| 4 | Two-dimensional arrays, row-major order, strings | 1000 | Lab Test 1 |
| 5 | Linked list 1: pointers, nodes, traversal, search | 1100 | |
| 6 | Linked list 2: insert, delete, reverse, merge, the two-way list | 1100 | Viva round 1 |
| 7 | Mid lab exam. No new topic | 1100 | Mid lab exam |
| 8 | Stack: the ADT, bracket matching, postfix | 1100 | |
| 9 | Recursion and the call stack | 1100 | |
| 10 | Queue, circular queue, deque, priority queue | 1100 + 1200–1300 | Lab Test 2 |
| 11 | Sorting: insertion, selection, counting, radix | 1100 + 1200–1300 | |
| 12 | Searching: binary search, lower and upper bound, search on the answer | 1100 + 1200–1300 | |
| 13 | Trees and binary search trees | 1100 + 1200–1300 | Viva round 2 |
| 14 | Heaps, heapsort and the priority queue | 1100 + 1200–1300 | Project demonstration |
| 15 | Hashing and collision handling; the trie if time allows | 1100 + 1200–1300 | Final practical |

The weekly sheets are in `weeks/W01.md` … `weeks/W15.md`. The contests are in `contests/C01.md` … `contests/C15.md`.

## 6 · Marks

The syllabus gives five heads: attendance 10, assignment and lab test 40, mid lab 15, project 20, final 15. This plan splits the 40 into five parts.

| Syllabus head | Component | Marks | When |
|---|---|---|---|
| Attendance (10) | Attendance | 10 | all term |
| Assignment and lab test (40) | Thursday contests | 12 | 12 contests, best 10, about 1.2 each |
| | Weekly Core list | 12 | 1 a week for 12 working weeks, read on Sunday night |
| | Lab Test 1 — arrays and strings | 4 | week 4 |
| | Lab Test 2 — stack, queue, recursion | 4 | week 10 |
| | Viva on your own code | 8 | weeks 6 and 13, 4 each |
| Mid lab (15) | Mid lab exam | 15 | week 7 |
| Project (20) | Project | 20 | demonstrated in week 14 |
| Final (15) | Final practical | 15 | week 15 |
| | **Total** | **100** | |

How each part is marked:

- **Thursday contests (12).** A contest counts if the student solves at least 1 problem in the two hours. Full mark for the contest at 3 solved. Proposed scale for one contest: 1 solved = 0.4, 2 solved = 0.8, 3 solved = 1.2. The best 10 of 12 count. **[Decide]** the scale.
- **Weekly Core list (12).** On Sunday night the TA reads the tracker. The week's mark is 1 if all 7 home Core problems are done, 0.5 if at least 4 are done, 0 otherwise. **[Decide]** the scale.
- **Which 12 weeks count.** Proposed: weeks 2–6 and 8–14. Week 1 is setup, week 7 is the mid, week 15 is the final. **[Decide]**
- **Lab tests (4 + 4).** 40 minutes, on the lab machine, closed book, one hand-written task on the structure. Sets are in `Exam_Bank.md`.
- **Viva (4 + 4).** The teacher opens one of the student's accepted submissions from the last weeks and asks the student to explain it and change one thing. Two to three minutes a student.
- **Mid lab (15) and final practical (15).** On the lab machine, closed book. Sets are in `Exam_Bank.md`. The mid covers weeks 1–6. The final covers weeks 8–15.
- **Project (20).** A small application that uses several structures, at least one of them non-linear. Groups are formed by week 8. Demonstration, short report and questions in week 14.

## 7 · How Thursday works

1. The TA sets the contest on VJudge before Thursday. Three problems, easiest first.
2. It runs for 2 hours in the lab. Students work alone.
3. The target is 3 solved. A student with 1 solved after an hour gets help from the TA.
4. The TA gives a hint, not code. The TA guide says when to hint and how much.
5. Problems not solved in the contest stay in the week's Core. The student finishes them at home before Sunday night.

Details: `contests/TA_Guide.md`.

## 8 · Rules for students

1. One Codeforces handle, one LeetCode account, one VJudge account. They are registered in week 1 and do not change.
2. Only submissions from the registered accounts count.
3. The week closes on Sunday night. Late problems count for the Floor total. They do not count for that week's Core mark.
4. Copied code gets zero for the item, for both students. The viva is the check.
5. Reading an editorial is allowed after 30 minutes of real effort. Then close it and write the code yourself.
6. Use of an AI tool to write the solution is treated as copied code. **[Decide]** the exact wording.
7. A missed contest is not repeated. The best-10-of-12 rule covers two absences.

## 9 · Open items

**For Jamil to decide**

1. Assignment and lab test: the syllabus table's column heading says 10, its totals row says 40. This plan uses 40.
2. Project 20 and final 15 (the syllabus) against project 15 and final 20 (the older workbook). This plan follows the syllabus.
3. Mid lab exam in week 7. The older teaching plan had it in week 9. If the university fixes the mid week, the grid moves.
4. Whether week 7 has a Thursday contest, and which 12 contests and 12 Core weeks are counted (section 6).
5. The scales for the contest mark and the Core mark (section 6).
6. The standing String Bank (15 problems due by week 6 in the older workbook) is dropped in this plan. See `Workbook_Cut.md`.
7. The rule on AI tools (section 8).

**Needs the department's approval [Dept]**

1. The split of the 40 marks into contests, Core list, lab tests and viva.
2. A TA and a lab room every Thursday for 2 hours. This is outside the 2 credit hours.
3. Heaps moved into their own week (week 14) and hashing into week 15, beside the final practical.
4. Any change to the CLO wording. See `Lab_Manual.md`.
5. Counting work on outside judges (Codeforces, LeetCode, VJudge) towards marks.

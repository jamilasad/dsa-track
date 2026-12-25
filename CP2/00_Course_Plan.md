# CSE-2430 · Competitive Programming 2 — Course Plan

**Version:** the new version, placed in semester 5, after Data Structures and Algorithms.
**Credit and time:** 1 credit. One 2-hour class a week. One 2-hour Thursday contest a week, run by a teaching assistant (TA).
**Length:** 15 weeks.
**Status:** a draft for Jamil to review. Three points need the department's approval. They are listed in section 9.

---

## 1 · What this course is for

A student who finishes this course can do two things.

1. Solve a Codeforces problem rated 1400 inside a contest.
2. Pass a technical interview: solve one problem aloud and explain a solution clearly.

The course does not teach new algorithms from zero. Linked lists, recursion, stacks, sorting, DP and graph algorithms are already taught in Data Structures and Algorithms. This course practises them under a clock.

## 2 · What the course receives and what it hands on

| | |
|---|---|
| **Receives from CP1 (semester 2)** | A student who solves Codeforces 800 to 1000. The student can read a statement, write clean C++ and use loops, arrays, strings and simple math. |
| **Receives from Data Structures Lab (semester 3)** | Codeforces 1100. Stack, queue, linked list, tree, heap, map and set, used in real problems. |
| **Receives from Algorithms Lab (semester 4)** | Codeforces 1200 to 1300. Sorting, binary search, greedy, DP, BFS, DFS and shortest paths, each written at least once. |
| **This course owns** | Codeforces **1400 to 1600**. About 50 LeetCode problems, mostly Medium, 11 Hard. |
| **Hands on** | A student who solves a 1400 and can pass a technical interview. |

## 3 · Two tracks, kept apart on purpose

| Track | Judge | What it trains | How it is used |
|---|---|---|---|
| **Rating track** | Codeforces | Thinking on a new problem under a clock | The ladder at home and every Thursday contest. It does not have to match the week's topic. |
| **Topic track** | LeetCode, CSES, Codeforces EDU | Knowing a pattern and using it quickly. This is the interview skill. | Follows the week's topic. |

**Core and Extra.**

- Codeforces 1300 and 1400 are **Core**. Every student does them.
- Codeforces 1500 and 1600 are **Extra**. They are the A+ part.
- LeetCode Hard problems are always Extra.
- A weaker cohort can run the whole course on the Core alone.

What arrives at each rating (from the reading of accepted solutions):

| Rating | New skill |
|---|---|
| 1400 | Difference array. Offline precomputation. The first real DFS. |
| 1500 | Binary search on the answer. A canonical form used as a map key. |
| 1600 | Union-find read backwards. BFS on a graph that is never stored. |

## 4 · The weekly grid

| Wk | Topic | Note | LeetCode Hard (Extra) |
|---|---|---|---|
| 1 | Contest discipline: reading limits, a complexity budget, fast input, a re-entry test | Arrays and hashing warm-up on LeetCode | — |
| 2 | Prefix sums and difference arrays | The 1400 skill | — |
| 3 | Two pointers and the sliding window | | LC 76 Minimum Window Substring · LC 239 Sliding Window Maximum |
| 4 | Monotonic stack and deque; stack and queue design | | LC 84 Largest Rectangle in Histogram · LC 42 Trapping Rain Water |
| 5 | Binary search on the answer | The 1500 skill | LC 4 Median of Two Sorted Arrays |
| 6 | Greedy with a proof; sorting by a derived key; intervals | | — |
| 7 | Number theory for contests: modular inverse, nCr, using a sieve | | — |
| 8 | **Mid contest** | Problems: 1300, 1300, 1400. Home list is 8 | — |
| 9 | DFS and BFS on grids and on graphs that are never stored | | LC 127 Word Ladder |
| 10 | Union-find; offline queries read backwards | The 1600 skill | LC 778 Swim in Rising Water |
| 11 | Shortest paths: multi-source BFS, 0-1 BFS, Dijkstra | | — |
| 12 | DP 1: one-dimensional patterns, knapsack, LIS | | LC 312 Burst Balloons |
| 13 | DP 2: grids and strings; a first bitmask DP | | LC 329 Longest Increasing Path in a Matrix · LC 115 Distinct Subsequences |
| 14 | Heaps and top-K, tries, bit tricks; interview craft | Mock interviews start | LC 295 Find Median from Data Stream · LC 212 Word Search II |
| 15 | Backtracking and enumeration; mock interviews; **final contest** | Final contest: 1300, 1400, 1400, 1500 | — |

The weekly sheet for each week is `weeks/Wnn.md`. The contest for each week is `contests/Cnn.md`.

## 5 · The work in one week

A student is expected to practise about **8 hours a week**. The Thursday contest is inside those 8 hours.

| Part | Time | What happens |
|---|---|---|
| Class | 2 hours | The teacher shows 2 or 3 worked ideas. Students do one class task. It is marked on the spot. |
| Thursday contest | 2 hours | 4 problems. The TA runs it. A student should solve at least 3. |
| Home | about 4 hours | The home task list. |

**The 16 problems of a week**

| Slot | Count | Core | Extra | Source |
|---|---:|---:|---:|---|
| Thursday contest | 4 | 4 | 0 | Codeforces: two at 1300, then 1400, then 1400 or 1500 |
| Ladder (home) | 6 | 3 | 3 | Codeforces: 3 at 1300–1400 (Core), 3 at 1500–1600 (Extra) |
| LeetCode (home) | 4 | 2 | 2 | The week's topic. Hard problems are Extra |
| Topic (home) | 2 | 1 | 1 | CSES problem set or Codeforces EDU |
| **Total** | **16** | **10** | **6** | |

Week 8 is the mid contest week. Its home list is 8 problems: 4 Core and 4 Extra.

**Floor and Full**

| | What it means | In a week | In the semester |
|---|---|---:|---:|
| **Floor** | A passing student. The Core every week. | 10 | about 150 |
| **Full** | An A+ student. All problems. | 16 | about 240 |

The exact totals are a little lower, because week 8 has a shorter home list. The tracker counts the exact numbers from the weekly JSON files.

## 6 · How Thursday works

1. The TA opens the contest at the fixed time. It runs for 2 hours. It has 4 problems, easiest first.
2. Students work alone. They may use their own old code and the C++ reference. They may not use another person's code or an AI tool.
3. In the first 10 minutes students read all four problems and the TA gives no hints. Later the TA may give a small hint to a student who is stuck for 20 minutes. The TA never gives code. The rules for hints are in `contests/TA_Guide.md`.
4. A student should solve at least 3 of the 4.
5. After the contest the student **upsolves**: solves at home every contest problem that was not solved in time. The contest problems are Core, so an upsolved problem still counts for the weekly Core list.
6. There are 15 Thursdays. Week 8 is the mid contest and week 15 is the final contest. The other 13 are ordinary contests.

## 7 · Marks

The syllabus header gives: attendance 10, class test and assignment 40, mid-term 20, final 30. This plan fills the 40 with three parts.

| Component | Marks | When | How it is marked |
|---|---:|---|---|
| Attendance | 10 | all term | The university rule |
| Thursday contests | 15 | 13 contests | The best 10 count. 1.5 marks each. |
| Weekly Core list | 15 | every week | 1 mark a week. Read on Sunday night. |
| Mock interview | 10 | weeks 14–15 | One problem solved aloud, one problem explained. See `Mock_Interview_Guide.md`. |
| Mid contest | 20 | week 8 | 3 problems: 1300, 1300, 1400 |
| Final contest | 30 | week 15 or the finals period | 4 problems: 1300, 1400, 1400, 1500 |
| **Total** | **100** | | |

**How the 40 maps to the header:** Thursday contests 15 + weekly Core list 15 + mock interview 10 = 40 (class test and assignment).

**Notes on each part**

- **Thursday contests.** The three worst contests are dropped. So a student may miss up to three Thursdays with no loss. The plan does not yet say how many problems earn the full 1.5. This is a decision for Jamil (section 9).
- **Weekly Core list.** The check is on Sunday night. Codeforces problems are read from the student's handle. LeetCode problems are read from the student's profile. Each week a few students get a short viva on one problem they submitted. A student who cannot explain their own code loses that week's mark.
- **Mock interview.** 10 marks. 5 for the problem solved aloud and 5 for the problem explained.
- **Mid and final contests.** They are closed contests in the lab. No hints. The problem sets are in `Exam_Bank.md`.

## 8 · Rules

1. **One handle.** Each student gives one Codeforces handle and one LeetCode profile in week 1. Only these are counted.
2. **Your own work.** Do not copy code. Do not submit code written by another person or by an AI tool. Reading an editorial after a real attempt is allowed. Then write the code yourself.
3. **Viva.** Any submitted problem may be asked in a viva. If you cannot explain it, it does not count.
4. **Language.** C++17. Plain code. `#include <bits/stdc++.h>` is fine. No long macro templates.
5. **Deadline.** The weekly Core list closes on Sunday night. Late work does not earn that week's mark, but it still counts in the tracker.
6. **Upsolve.** Solve the contest problems you missed. This is the most useful practice in the course.
7. **Extra is optional.** Extra problems earn no marks. They are for students who aim at A+ and at 1500–1600.
8. **Ask early.** A student who is stuck on a Core problem should ask the TA on Thursday.

## 9 · Points that need a decision or approval

**Need the department's approval**

1. **The target rating.** The official CLO2 says "Codeforces 1200-rated". This version aims at 1400. The CLO text must be changed.
2. **The marks table.** The syllabus's lab-pattern table prints 10 / 60 / 30. Its own header prints 10 / 40 / 20 / 30. This plan follows the header. The department must say which one is right.
3. **The move to semester 5.** It is not approved yet. Until it is, the cohort takes the course in semester 4. `Spring_2027_Bridge.md` shows how to run it for that cohort.

**Need a decision from Jamil**

4. **Contest marks.** How many solved problems earn the full 1.5 of a Thursday contest? A proposal: 3 or more solved = 1.5, 2 solved = 1.0, 1 solved = 0.5. Does an upsolved problem count here, or only for the Core list?
5. **Weekly Core mark.** How many of the 10 Core problems earn the 1 mark? A proposal: 8 of 10 = 1 mark, 5 to 7 = 0.5.
6. **15 marks from 15 weeks.** There are 15 weeks and 15 marks, but week 8 and week 15 are exam weeks. A proposal: count the best 13 weeks and scale to 15, or give the mark for the short week-8 list as well.
7. **Final contest date.** Week 15 or the finals period. Week 15 also holds mock interviews, so the finals period is safer.
8. **Mock interview time.** The interviews do not fit in two 2-hour classes for a full section. See the options in `Mock_Interview_Guide.md`.

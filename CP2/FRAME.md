# CP2 frame — CSE-2430 Competitive Programming 2

**This build is the new version, placed in semester 5, after Data Structures and Algorithms.** 1 credit, 2 hours a week. Because the algorithms are already taught, CP2 does not re-teach linked lists, recursion, stacks, sorting, DP or graph algorithms. It practises them under a clock and prepares students for technical interviews.

**Band:** Codeforces **1400 → 1600**. 1300 and 1400 are the Core. 1500 and 1600 are Extra (the A+ part). A weaker cohort can run the course on the Core alone.
**LeetCode:** about 50 counted, mostly Medium, 11 Hard. The Hard ones are always Extra.
**Two tracks, kept apart on purpose:** Codeforces is the rating gate (ad-hoc thinking under a clock). LeetCode is the topic spine (pattern recall, the interview skill).
**What it hands on:** a student who solves a 1400 and can pass a technical interview.

What arrives at each rating, from Jamil's code reading (`_shared/sources/CONCEPT_ROADMAP.md` §3): 1400 difference array, offline precomputation, the first real DFS · 1500 binary search on the answer, canonical form as a map key · 1600 union-find read backwards, BFS on a graph that is never stored. `_shared/sources/bands/band_1300.md … band_1600.md` have 22 code-read problems each with the core idea; use them for worked examples in class.

Older material for reference only: `_shared/sources/CP2_AU26_PLAN_v1.md` (the Autumn 2026 plan, written for a weaker semester-4 cohort).

## Weekly grid

| Wk | Topic | Notes |
|---|---|---|
| 1 | Contest discipline: reading limits, a complexity budget, fast input, a re-entry test | Arrays and hashing warm-up on LeetCode |
| 2 | Prefix sums and difference arrays | The 1400 skill |
| 3 | Two pointers and the sliding window | Hard: LC 76, LC 239 |
| 4 | Monotonic stack and deque; stack and queue design | Hard: LC 84, LC 42 |
| 5 | Binary search on the answer | The 1500 skill. Hard: LC 4 |
| 6 | Greedy with a proof; sorting by a derived key; intervals | |
| 7 | Number theory for contests: modular inverse, nCr, using a sieve | |
| 8 | Mid contest | 1300, 1300, 1400. Home list is 8 |
| 9 | DFS and BFS on grids and on graphs that are never stored | Hard: LC 127 |
| 10 | Union-find; offline queries read backwards | The 1600 skill. Hard: LC 778 |
| 11 | Shortest paths: multi-source BFS, 0-1 BFS, Dijkstra | |
| 12 | DP 1: one-dimensional patterns, knapsack, LIS | Hard: LC 312 |
| 13 | DP 2: grids and strings; a first bitmask DP | Hard: LC 329, LC 115 |
| 14 | Heaps and top-K, tries, bit tricks; interview craft | Hard: LC 295, LC 212. Mock interviews start |
| 15 | Backtracking and enumeration; mock interviews; final contest | Final contest: 1300, 1400, 1400, 1500 |

Hard titles: 76 Minimum Window Substring · 239 Sliding Window Maximum · 84 Largest Rectangle in Histogram · 42 Trapping Rain Water · 4 Median of Two Sorted Arrays · 127 Word Ladder · 778 Swim in Rising Water · 312 Burst Balloons · 329 Longest Increasing Path in a Matrix · 115 Distinct Subsequences · 295 Find Median from Data Stream · 212 Word Search II.

## Slots each week

16 = **4 contest + 12 home**. Home: **6 ladder** (`Wnn_home.csv`: 3 at 1300–1400 as Core, 3 at 1500–1600 as Extra; where tags match the week's topic, prefer those rows) + **4 leetcode** (`leetcode_pool.csv`, your week's rows, plus the Hard ones named above for your week; if your week has fewer than 4, add a well-known NeetCode Medium on the week's topic and list it in your hand-back) + **2 topic** (CSES problem set or Codeforces EDU, by name and section; give a link only if you are sure of it).
**Core = 4 contest + 3 ladder + 2 leetcode + 1 topic. Extra = the other 6.**
Week 8: home list is 8 (4 core, 4 extra).

## Marks (the syllabus header: attendance 10, class test and assignment 40, mid-term 20, final 30)

| Component | Marks | When |
|---|---|---|
| Attendance | 10 | all term |
| Thursday contests | 15 | 13 contests, best 10, 1.5 each |
| Weekly Core list | 15 | 1 a week, read on Sunday night: Codeforces from the handle, LeetCode by profile check and a viva spot-check |
| Mock interview | 10 | weeks 14–15: one problem solved aloud, one explained |
| Mid contest | 20 | week 8: 1300, 1300, 1400 |
| Final contest | 30 | week 15 or finals: 1300, 1400, 1400, 1500 |
| **Total** | **100** | |

Flags for Jamil: the official CLO2 says "Codeforces 1200-rated"; this version aims at 1400 and needs approval. The syllabus's lab-pattern table disagrees with its own header (it prints 10 / 60 / 30). The move to semester 5 is not approved yet.

## Who does what

| Session | Chunk |
|---|---|
| `lead` | `00_Course_Plan.md`, `Lab_Manual.md`, `Mock_Interview_Guide.md`, and `Spring_2027_Bridge.md` (one page: how to run this course for the cohort that takes it in semester 4 in Spring 2027 without the ladder behind them — Core only, which weeks need a reteach first) |
| `w01-02` … `w13-14` | Two weeks each: `weeks/Wnn.md` + `weeks/Wnn.json` |
| `w15` | Week 15, plus `Exam_Bank.md`: two mid sets and two final sets from unused rows of `W08_home.csv` and `W15_home.csv` |
| `contests` | `contests/C01 … C15` (`.md` + `.json`), 4 problems each from `Wnn_contest.csv` (two at 1300, then 1400, then 1400 or 1500), and `contests/TA_Guide.md` |

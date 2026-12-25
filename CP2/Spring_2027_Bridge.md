# CSE-2430 · Spring 2027 bridge — running CP2 in semester 4

**Who this page is for:** the teacher and TA of the cohort that takes CP2 in **semester 4 in Spring 2027**.
**The problem:** the new course is built for semester 5. It expects the ladder behind it: CP1 at 800–1000, Data Structures Lab at 1100, Algorithms Lab at 1200–1300. This cohort does not have that ladder. It also takes Algorithms in the same semester, so some topics are not taught yet when CP2 reaches them.
**The answer in one line:** run the **Core only**, reteach before five of the weeks, and keep the Thursday contest.

This page is a proposal. No student data was used to write it. The starting level of the cohort must be measured in week 1.

---

## 1 · What changes and what stays

| Part | Semester-5 version | Spring 2027 (semester 4) |
|---|---|---|
| Weekly grid | 15 topics | The same 15 topics, the same order |
| Problems a week | 16 (Core 10 + Extra 6) | **Core 10 only.** Extra is optional and earns nothing |
| Codeforces | 1300–1400 Core, 1500–1600 Extra | 1300–1400 only. See section 4 for a weaker start |
| LeetCode | 4 a week, Hard in Extra | The 2 Core problems a week. **No Hard problems** |
| Thursday contest | 4 problems, solve 3 | 4 problems, **solve 2** is the target until week 8 |
| Class | 2–3 worked ideas + class task | A short reteach first in five weeks (section 2) |
| Marks | As in the course plan | The same table. Nothing changes |
| Mock interview | Weeks 14–15 | Keep it. Use LeetCode Easy and Medium only |

## 2 · Which weeks need a reteach first

The semester-5 version assumes Algorithms is finished. In semester 4 it runs beside CP2. The table uses the order of the Autumn 2026 Algorithms course (greedy about weeks 3–4, DP about weeks 5–8, graphs about weeks 9–10, union-find about week 11, Dijkstra about week 12). **Check this against the Spring 2027 Algorithms teacher's plan before week 1.**

| Wk | Topic | Reteach? | What to reteach, and for how long |
|---|---|---|---|
| 1 | Contest discipline | No | — |
| 2 | Prefix sums, difference arrays | No | New for everyone. Teach as written |
| 3 | Two pointers, sliding window | No | Teach as written |
| 4 | Monotonic stack and deque | Short | 15 min: stack and queue from Data Structures, `stack`, `queue`, `deque` in C++ |
| 5 | Binary search on the answer | **Yes** | 30 min: plain binary search on a sorted array, `lower_bound`, the loop invariant. Then the week's topic |
| 6 | Greedy with a proof | Short | 15 min: sorting with a custom comparator. Greedy is taught in Algorithms about now |
| 7 | Number theory | Short | 15 min: `%` rules, overflow, fast power. Skip the modular inverse proof; give the formula |
| 8 | Mid contest | No | — |
| 9 | DFS and BFS | **Yes** | 40 min: adjacency list, BFS with a queue, DFS with recursion, a visited array. Algorithms may reach graphs only this week |
| 10 | Union-find, offline queries | **Yes** | 40 min: union-find from zero (parent array, find with path compression, union). Algorithms teaches it later |
| 11 | Shortest paths | **Yes** | 40 min: Dijkstra with a priority queue from zero. Drop 0-1 BFS if time is short |
| 12 | DP 1 | Short | 20 min: state, transition, base case on one example. DP should be done in Algorithms by now |
| 13 | DP 2 | **Yes** | 30 min: grid DP and LCS again. **Drop the bitmask DP** |
| 14 | Heaps, tries, bit tricks | Short | 15 min: `priority_queue`. Teach the trie from zero or drop it |
| 15 | Backtracking, final contest | Short | 15 min: the recursion pattern "choose, go deeper, undo" |

**Five weeks need a real reteach: 5, 9, 10, 11 and 13.** In these weeks the reteach takes the place of one worked idea. The class task stays.

## 3 · What to cut when time is short

Cut in this order. Stop when the week fits.

1. The Extra problems (already cut).
2. The LeetCode Hard problems (already cut).
3. The second topic of a two-topic week: stack and queue design (week 4), intervals (week 6), 0-1 BFS (week 11), bitmask DP (week 13), tries and bit tricks (week 14).
4. One of the 3 Core ladder problems in a reteach week. Never cut the contest.

## 4 · If the cohort starts below 1300

The pools for this course hold problems at 1300 and above only. This page cannot name easier problems, because none were dealt to CP2.

1. **Week 1: measure.** Run contest C01 as written. Count how many students solve 2 or more.
2. **If most students solve 2 or more:** run the Core as written.
3. **If most students solve 0 or 1:** the cohort is below the Core band. Then the Codeforces ladder for weeks 1–7 should come from a lower band (1000–1200). These problems must come from the Data Structures Lab and Algorithms Lab pools. That is a decision for Jamil, because those pools belong to other courses.
4. Keep the LeetCode Core and the topic problem as written in every case. They follow the topic, not the rating.

## 5 · Mid and final for this cohort

The frame sets the mid at 1300, 1300, 1400 and the final at 1300, 1400, 1400, 1500. For this cohort:

- Keep the same sets if the week-1 measure is good.
- If it is not, a lower set is needed (for example mid 1100, 1200, 1300). **This needs Jamil's decision and problems from outside the CP2 pools.**
- The official CLO2 says "Codeforces 1200-rated". For this cohort that official target is a fair pass line.

## 6 · What Jamil must decide for Spring 2027

1. Is the Spring 2027 Algorithms order the same as Autumn 2026? The reteach table depends on it.
2. May CP2 borrow 1000–1200 problems from the other courses' pools if week 1 shows a weak start?
3. Is the pass line for this cohort 1200 (the official CLO) or 1400 (the new target)?
4. Are the mid and final sets lowered for this cohort?

# CSE-2422 · Computer Algorithms Lab — Course Plan

**Department of CSE · International Islamic University Chittagong**
**Semester 4 · 1 credit · 2 hours a week · Prerequisite: CSE-2322 · Runs beside: CSE-2421 Computer Algorithms**

Items marked **[Approval]** need the department's approval. Items marked **[Decide]** need a decision from the course teacher.

---

## 1 · The course in five lines

1. Each week the student writes one algorithm from a blank file. Then the student uses it to solve problems.
2. The Codeforces ladder runs beside the topics. It goes from 1100 to 1300.
3. Every Thursday a teaching assistant runs a 2-hour practice contest.
4. A student solves 16 problems a week: Core 10 and Extra 6.
5. The course ends with a mock interview in week 14 and a two-part final exam.

---

## 2 · Where the course sits

| Semester | Course | Codeforces band |
|---|---|---|
| 2 | CSE-1230 Competitive Programming 1 | 800 → 1000 |
| 3 | CSE-2322 Data Structures Lab | 1100, and a few 1200–1300 that need a structure |
| **4** | **CSE-2422 Computer Algorithms Lab** | **1200 → 1300** |
| 5 | CSE-2430 Competitive Programming 2 | 1400 → 1600 |

After the pathway change there is no competitive-programming course in semester 4. So this lab carries three things that CP2 used to carry in this semester: the ladder, the weekly contests and one mock interview.

### What the lab receives

From CP1 and the Data Structures Lab a student should already have:

- A Codeforces handle and a habit of weekly contests.
- C++17 with the STL: `vector`, `sort`, `map`, `set`, `stack`, `queue`, `priority_queue`.
- Arrays, strings, linked lists, stacks, queues, binary search, trees and heaps as structures.
- The skill to read a limit such as `n ≤ 2·10^5` and say which complexity will pass.
- Comfort with 1100-rated problems.

Week 1 checks the handle. If the Data Structures Lab did not collect handles, week 1 collects them.

### What the lab hands on to CP2

- Greedy, with a short proof that the greedy choice is safe.
- Dynamic programming: memoisation, tabulation, and DP on two sequences.
- Graph algorithms: BFS, DFS, topological sort, Kruskal, Prim, Dijkstra, Bellman-Ford, Floyd-Warshall.
- Union-find with path compression.
- Comfort with 1300-rated problems.

### What the lab does not teach

Segment trees, binary lifting, bitmask DP, and string algorithms beyond Rabin-Karp. These belong to CP2.

---

## 3 · The rule of the lab

**The `own` task implements the algorithm from a blank file. The LeetCode problem applies it.**

LeetCode has no problem that asks a student to write merge sort, build a heap, or write Huffman coding. It lets the student use the library. So the syllabus items live in the `own` tasks, and these are marked by hand.

Two more rules are said in week 1 and repeated all term:

- **A correct program that is too slow scores zero.** The limit is part of the problem.
- **In the `own` tasks, the library version of the algorithm is not allowed.** For example, no `std::sort` in the merge sort task and no `priority_queue` in the heap task.

---

## 4 · The weekly grid

| Wk | Topic | Class task, marked in the lab | Ladder rating | Thursday |
|---:|---|---|---|---|
| 1 | Insertion sort, and the cost of a comparison | Insertion sort with comparison and shift counters. Find the n where it no longer finishes in one second. Handle check. | 1100 | Contest 1 |
| 2 | Merge sort and quicksort | Merge sort and randomised quicksort, both timed on 10^5 elements | 1100 | Contest 2 |
| 3 | Heaps and heapsort | Binary max-heap from a blank file: insert, extractMax, O(n) buildHeap. Then heapsort. | 1100 | Contest 3 |
| 4 | Priority queues, counting sort, radix sort | Stable counting sort, then radix sort built on it | 1200 | Contest 4 |
| 5 | Greedy, and proving you may be greedy | Activity selection and fractional knapsack, plus a counterexample for 0/1 knapsack | 1200 | Contest 5 |
| 6 | Huffman coding | Huffman tree, prefix codes, decode, compression ratio | 1200 | Contest 6 |
| 7 | Dynamic programming: memoisation first | Climbing stairs and coin change, each both memoised and tabulated | 1200 | Contest 7 |
| 8 | DP on two sequences: LCS and matrix chain | LCS with reconstruction. Matrix chain with the bracket order. | 1200 | **Graded contest 1** (1100, 1200, 1200) |
| 9 | Graphs 1: representation, BFS, DFS | Adjacency list. BFS order and distances, DFS order, connected components. | 1200 | Contest 9 |
| 10 | Graphs 2: topological sort, union-find, Kruskal | Union-find with path compression, then Kruskal on top of it | 1300 | Contest 10 |
| 11 | Graphs 3: Prim, Dijkstra, Bellman-Ford | All three. Bellman-Ford must report a negative cycle. | 1300 | Contest 11 |
| 12 | Floyd-Warshall, and the orientation test | Floyd-Warshall with path reconstruction. Segment intersection. | 1300 | Contest 12 |
| 13 | Graham scan **[Decide]** | Convex hull in counter-clockwise order, with the degenerate cases handled | 1300 | Contest 13 |
| 14 | String matching: naive and Rabin-Karp | Naive matching with a comparison count, then Rabin-Karp. **Mock interview this week.** | 1300 | Contest 14 |
| 15 | Number theory and backtracking; final | Extended Euclid, modular power, sieve, N-Queens (n = 6) | 1300 | **Graded contest 2** (1200, 1300, 1300) |

Notes on the grid:

- The week order is the order of `CSE-2422_Teaching_Plan.md`. Greedy (weeks 5–6) comes before DP (weeks 7–8). The syllabus lists DP first. The teaching plan explains the swap.
- Weeks 1–3 use 1100 as a bridge from the Data Structures Lab.
- Week 13 (geometry) is an open question. The week is kept because the syllabus names Graham scan. See section 10.
- There are 13 practice contests and 2 graded contests. The graded contests take the Thursday slot of weeks 8 and 15.

---

## 5 · The week, hour by hour

A student is expected to practise about 8 hours a week. The contest is inside the 8 hours.

| Part | Time | Who | Marked? |
|---|---|---|---|
| Class: the teacher shows the algorithm and codes it live | about 30 min | teacher | no |
| Class: the class task | about 60 min | students, staff walking round | yes, on the spot |
| Class: check and close | about 30 min | teacher and TA | — |
| Thursday contest | 2 hours | TA | yes |
| Home task list | about 4 hours | student | Core is read on Sunday night |

The live coding always includes one wrong attempt, fixed in front of the class.

### The 16 problems

Each week has 16 problems: **3 in the contest and 13 at home.**

| Kind | Count | Core | Extra | Where it comes from |
|---|---:|---:|---:|---|
| Contest | 3 | 3 | 0 | `contests/Cnn.md` |
| Ladder (Codeforces, by rating) | 5 | 2 | 3 | the week's pool |
| LeetCode (applies the week's algorithm) | 3 | 2 | 1 | NeetCode lists |
| Topic (CSES or Codeforces EDU) | 2 | 1 | 1 | by name and section |
| Own (implement from a blank file) | 3 | 2 | 1 | the teaching plan's drills |
| **Total** | **16** | **10** | **6** | |

- The ladder is a rating track. A ladder problem does not have to match the week's topic.
- LeetCode over the term: about 45 problems, mostly Medium, 4 Hard.
- The 4 Hard problems are all Extra: LC 23 Merge k Sorted Lists (week 4), LC 1235 Maximum Profit in Job Scheduling (week 8), LC 10 Regular Expression Matching (week 8), LC 51 N-Queens (week 15).

### Floor and Full

| | Each week | In the semester |
|---|---:|---:|
| **Floor** — a passing student | Core 10 | 150 |
| **Full** — an A+ student | all 16 | 240 |

---

## 6 · How Thursday works

- Every Thursday a teaching assistant runs a 2-hour contest. It has 3 problems, ordered easiest first.
- The contest problems are part of the week's Core.
- A student should solve all 3. One mark component counts them (section 7).
- The TA helps a student who is stuck. The TA gives a small hint, not the solution. `contests/TA_Guide.md` says when and how much.
- After the contest, a student finishes any unsolved problem at home before Sunday night. This is called the upsolve.
- Weeks 8 and 15 are graded contests. No hints are given. The TA only answers questions about the statement.

---

## 7 · Marks (proposed) **[Approval]**

The syllabus table for this lab is: attendance 10, continuous assessment 40, final exam or project 50. There is no mid-term.

| Component | Marks | When | Syllabus head |
|---|---:|---|---|
| Attendance | 10 | all term | Attendance (10) |
| Class task, marked in the lab | 10 | weekly, best 10, 1 mark each | Continuous (40) |
| Thursday contests | 12 | 13 contests, best 10, 1.2 marks each | Continuous (40) |
| Weekly Core list | 10 | read on Sunday night, best 10 weeks, 1 mark each | Continuous (40) |
| Graded contests 1 and 2 | 8 | weeks 8 and 15, 4 marks each | Continuous (40) |
| Final exam, part 1: implement | 20 | finals | Final (50) |
| Final exam, part 2: solve | 20 | finals | Final (50) |
| Mock interview and viva | 10 | week 14 | Final (50) |
| **Total** | **100** | | |

How each component is marked:

- **Class task (1 mark):** the program runs and gives the right answer on the teacher's test, and the student can explain one line the teacher points at. Marked that day. No late marking.
- **Thursday contest (1.2 marks):** 0.4 for each problem solved inside the 2 hours.
- **Weekly Core list (1 mark):** the teacher reads the tracker on Sunday night. The 7 home Core problems are counted. 7 solved = 1 mark, 5 or 6 = 0.5, fewer = 0. **[Decide]** — the frame fixes "best 10 weeks, 10 marks"; the steps inside one week are a proposal.
- **Graded contests (4 marks each):** three problems. Contest 1: 1100, 1200, 1200. Contest 2: 1200, 1300, 1300. These two contests assess CLO2. A proposed split is 1 + 1.5 + 1.5. **[Decide]**
- **Final exam, part 1 (20 marks):** one algorithm from the syllabus, written from a blank file. The library version is not allowed. `Exam_Bank.md` has four such tasks with marking points.
- **Final exam, part 2 (20 marks):** three problems rated 1100, 1200 and 1300, on a judge.
- **Mock interview and viva (10 marks):** see `Mock_Interview_Guide.md`.

Two flags for the department:

1. **The syllabus has no mid-term for this lab.** This plan adds none.
2. **The syllabus says "final exam or project" for the 50 marks.** This plan uses the exam. It also puts the 10-mark mock interview and viva inside the 50, although the interview happens in week 14, before finals. This needs approval.

One flag for the course teacher: the older teaching plan split the 40 continuous marks as class tasks 20, home assignments 12, contests 4 + 4. This plan splits them as 10, 10, 12 and 4 + 4, because the Thursday contests are new.

---

## 8 · Rules, printed in week 1

1. A correct program that is too slow scores zero.
2. In an `own` task, write the algorithm yourself. The library version is not allowed there.
3. Language: C++17. Small and plain code. No macros.
4. The class task is marked in the lab on the day. There is no late marking.
5. The Core list closes on Sunday night.
6. You may discuss an idea with a friend. You may not copy code. Copied code scores zero for both students.
7. In a graded contest and in the final exam: no phone, no internet except the judge, no help.
8. One Codeforces handle per student for the whole term. Do not share it.
9. If you are stuck for 30 minutes on a home problem, read the editorial, close it, and then write the code yourself.

---

## 9 · Files of the course

| File | What it is | Written by |
|---|---|---|
| `00_Course_Plan.md` | this file | lead |
| `Lab_Manual.md` | the front matter in the department's order | lead |
| `Mock_Interview_Guide.md` | the week 14 interview: format, 10 question pairs, marking | lead |
| `weeks/W01.md … W15.md` | the weekly sheets | week sessions |
| `weeks/W01.json … W15.json` | the home lists as data | week sessions |
| `contests/C01 … C15` | the Thursday contests | contests session |
| `contests/TA_Guide.md` | how the TA runs Thursday | contests session |
| `Exam_Bank.md` | graded contest sets and final implement tasks | week 15 session |
| `Weekly_Distribution.md`, `Task_List.md`, `Progress_Tracker.xlsx` | built from the JSON files | coordinator |

---

## 10 · What needs a decision or the department's approval

| # | Item | Who |
|---:|---|---|
| 1 | The marks table in section 7, as a whole | department |
| 2 | The mock interview (10 marks, week 14) counted inside the 50 final marks | department |
| 3 | Final exam, not project, for the 50 marks | department |
| 4 | Week 13, Graham scan. The syllabus names it, so the week is kept. Geometry is rare at Codeforces 1300 and in interviews. Options: keep it; or cut it to half a class and give the other half to graph revision. | course teacher, then department if content changes |
| 5 | The order of greedy and DP differs from the syllabus order (kept from the teaching plan) | course teacher |
| 6 | The steps for the weekly Core mark and the split inside a graded contest | course teacher |
| 7 | Who interviews in week 14. One class cannot be interviewed by one teacher in 2 hours. See `Mock_Interview_Guide.md`, section 2. | course teacher |
| 8 | The older teaching plan says the lab "runs in parallel with CSE-2430". After the pathway change that is no longer true. That file was not edited. | course teacher |
| 9 | A teaching assistant for every Thursday, for 15 weeks | department |

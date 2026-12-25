# DSA Track — one pathway through four courses

**Website:** https://jamilasad.github.io/dsa-track/

**CP1 → Data Structures Lab → Algorithms Lab → CP2.** The aim is a student who can solve a Codeforces 1400-rated problem and pass a technical interview.

> **Status:** first full draft, built on 25 December 2026. It is for the teacher's review. It is not approved and it is not ready for students. Start with [what to check first](REVIEW_NOTES.md).

## 1 · At a glance

| Course | Sem | Codeforces band | Problems | Core | Extra | Codeforces | LeetCode | Topic sets | Own tasks | Open |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| **CSE-1230** Competitive Programming 1 | 2 | 800 → 1000 | 232 | 146 | 86 | 232 | 0 | 4 | 0 | [Course plan](CP1/00_Course_Plan.md) · [weeks](#cp1) |
| **CSE-2322** Data Structures Lab | 3 | 1100, plus a few 1200 | 235 | 147 | 88 | 119 | 56 | 0 | 60 | [Course plan](DS-Lab/00_Course_Plan.md) · [weeks](#ds-lab) |
| **CSE-2422** Computer Algorithms Lab | 4 | 1200 → 1300 | 240 | 150 | 90 | 120 | 46 | 29 | 45 | [Course plan](Algo-Lab/00_Course_Plan.md) · [weeks](#algo-lab) |
| **CSE-2430** Competitive Programming 2 | 5 | 1400 → 1600 | 236 | 148 | 88 | 150 | 58 | 29 | 0 | [Course plan](CP2/00_Course_Plan.md) · [weeks](#cp2) |
| **All four** | | | **943** | **591** | **352** | **621** | **160** | **62** | **105** |  |

Every week has 16 problems: **Core 10** (the floor, with the Thursday contest inside it) and **Extra 6** (the A+ part). Mid weeks are smaller.

## 2 · Codeforces problems by rating

| Course | 800 | 900 | 1000 | 1100 | 1200 | 1300 | 1400 | 1500 | 1600 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CP1 | 45 | 82 | 99 | 6 |  |  |  |  |  | 232 |
| DS-Lab |  |  | 32 | 69 | 18 |  |  |  |  | 119 |
| Algo-Lab |  |  |  | 24 | 48 | 48 |  |  |  | 120 |
| CP2 |  |  |  |  |  | 51 | 45 | 35 | 18 | 149 |
| **All** | **45** | **82** | **131** | **99** | **66** | **99** | **45** | **35** | **18** | **620** |

LeetCode: 64 Easy, 78 Medium, 18 Hard.

## 3 · The courses, week by week

<a id="cp1"></a>

### CSE-1230 · Competitive Programming 1 (semester 2, band 800 → 1000)

[Course plan](CP1/00_Course_Plan.md) · [Lab manual](CP1/Lab_Manual.md) · [Task list](CP1/Task_List.md) · [Weekly distribution](CP1/Weekly_Distribution.md) · [Tracker (Excel)](CP1/Progress_Tracker.xlsx) · [C taster, 20 problems](CP1/C_Taster_20.md)

The exam bank and the TA guide for this course are kept in the teacher's private copy.

| Wk | Topic | Sheet | Contest | Core | Extra | Codeforces | LeetCode | Topic sets | Own |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Reading a problem, input and output, overflow, the six habits | [W01](CP1/weeks/W01.md) | [C01](CP1/contests/C01.md) | 10 | 6 | 16 |  |  |  |
| 2 | Casework and early exit | [W02](CP1/weeks/W02.md) | [C02](CP1/contests/C02.md) | 10 | 6 | 16 |  |  |  |
| 3 | Brute force enumeration: fix one variable, loop the other | [W03](CP1/weeks/W03.md) | [C03](CP1/contests/C03.md) | 10 | 6 | 16 |  |  |  |
| 4 | Frequency counting: array as a counter, map, set | [W04](CP1/weeks/W04.md) | [C04](CP1/contests/C04.md) | 10 | 6 | 16 |  |  |  |
| 5 | Sorting then one scan; custom comparators; pair | [W05](CP1/weeks/W05.md) | [C05](CP1/contests/C05.md) | 10 | 6 | 16 |  |  |  |
| 6 | Greedy by exchange | [W06](CP1/weeks/W06.md) | [C06](CP1/contests/C06.md) | 10 | 6 | 16 |  |  |  |
| 7 | Number theory 1: divisibility, gcd and lcm, primes and divisors to √n | [W07](CP1/weeks/W07.md) | [C07](CP1/contests/C07.md) | 10 | 6 | 16 |  | 2 |  |
| 8 | Mid contest. Debugging and stress testing | [W08](CP1/weeks/W08.md) | [C08](CP1/contests/C08.md) | 8 | 4 | 12 |  |  |  |
| 9 | Simulation, run-length encoding, string scanning | [W09](CP1/weeks/W09.md) | [C09](CP1/contests/C09.md) | 10 | 6 | 16 |  |  |  |
| 10 | Constructive patterns | [W10](CP1/weeks/W10.md) | [C10](CP1/contests/C10.md) | 10 | 6 | 16 |  |  |  |
| 11 | Parity and invariants. Number theory 2: modular arithmetic | [W11](CP1/weeks/W11.md) | [C11](CP1/contests/C11.md) | 10 | 6 | 16 |  | 2 |  |
| 12 | Prefix sums and precomputation | [W12](CP1/weeks/W12.md) | [C12](CP1/contests/C12.md) | 10 | 6 | 16 |  |  |  |
| 13 | Two pointers and the sliding window | [W13](CP1/weeks/W13.md) | [C13](CP1/contests/C13.md) | 10 | 6 | 16 |  |  |  |
| 14 | Bits and subsets; working backwards | [W14](CP1/weeks/W14.md) | [C14](CP1/contests/C14.md) | 10 | 6 | 16 |  |  |  |
| 15 | Revision, contest strategy, final contest | [W15](CP1/weeks/W15.md) | [C15](CP1/contests/C15.md) | 8 | 4 | 12 |  |  |  |
| | **Total** | | | **146** | **86** | **232** | **0** | **4** | **0** |

<a id="ds-lab"></a>

### CSE-2322 · Data Structures Lab (semester 3, band 1100, plus a few 1200)

[Course plan](DS-Lab/00_Course_Plan.md) · [Lab manual](DS-Lab/Lab_Manual.md) · [Task list](DS-Lab/Task_List.md) · [Weekly distribution](DS-Lab/Weekly_Distribution.md) · [Tracker (Excel)](DS-Lab/Progress_Tracker.xlsx) · [Workbook cut](DS-Lab/Workbook_Cut.md)

The exam bank and the TA guide for this course are kept in the teacher's private copy.

| Wk | Topic | Sheet | Contest | Core | Extra | Codeforces | LeetCode | Topic sets | Own |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Complexity, timing, and what a loop costs | [W01](DS-Lab/weeks/W01.md) | [C01](DS-Lab/contests/C01.md) | 10 | 6 | 8 | 4 |  | 4 |
| 2 | How numbers are stored: ints, floats, and why == lies | [W02](DS-Lab/weeks/W02.md) | [C02](DS-Lab/contests/C02.md) | 10 | 6 | 8 | 4 |  | 4 |
| 3 | One-dimensional arrays: traverse, insert, delete, search, bubble sort | [W03](DS-Lab/weeks/W03.md) | [C03](DS-Lab/contests/C03.md) | 10 | 6 | 8 | 4 |  | 4 |
| 4 | Two-dimensional arrays, row-major order, strings | [W04](DS-Lab/weeks/W04.md) | [C04](DS-Lab/contests/C04.md) | 10 | 6 | 8 | 4 |  | 4 |
| 5 | Linked list 1: pointers, nodes, traversal, search | [W05](DS-Lab/weeks/W05.md) | [C05](DS-Lab/contests/C05.md) | 10 | 6 | 8 | 4 |  | 4 |
| 6 | Linked list 2: insert, delete, reverse, merge, the two-way list | [W06](DS-Lab/weeks/W06.md) | [C06](DS-Lab/contests/C06.md) | 10 | 6 | 8 | 4 |  | 4 |
| 7 | Mid lab exam and revision | [W07](DS-Lab/weeks/W07.md) | [C07](DS-Lab/contests/C07.md) | 7 | 4 | 7 |  |  | 4 |
| 8 | Stack: the ADT, bracket matching, postfix | [W08](DS-Lab/weeks/W08.md) | [C08](DS-Lab/contests/C08.md) | 10 | 6 | 8 | 4 |  | 4 |
| 9 | Recursion and the call stack | [W09](DS-Lab/weeks/W09.md) | [C09](DS-Lab/contests/C09.md) | 10 | 6 | 8 | 4 |  | 4 |
| 10 | Queue, circular queue, deque, priority queue | [W10](DS-Lab/weeks/W10.md) | [C10](DS-Lab/contests/C10.md) | 10 | 6 | 8 | 4 |  | 4 |
| 11 | Sorting: insertion, selection, counting and radix | [W11](DS-Lab/weeks/W11.md) | [C11](DS-Lab/contests/C11.md) | 10 | 6 | 8 | 4 |  | 4 |
| 12 | Searching: binary search, lower and upper bound, search on the answer | [W12](DS-Lab/weeks/W12.md) | [C12](DS-Lab/contests/C12.md) | 10 | 6 | 8 | 4 |  | 4 |
| 13 | Trees and binary search trees | [W13](DS-Lab/weeks/W13.md) | [C13](DS-Lab/contests/C13.md) | 10 | 6 | 8 | 4 |  | 4 |
| 14 | Heaps, heapsort and the priority queue | [W14](DS-Lab/weeks/W14.md) | [C14](DS-Lab/contests/C14.md) | 10 | 6 | 8 | 4 |  | 4 |
| 15 | Hashing and collision handling; final practical | [W15](DS-Lab/weeks/W15.md) | [C15](DS-Lab/contests/C15.md) | 10 | 6 | 8 | 4 |  | 4 |
| | **Total** | | | **147** | **88** | **119** | **56** | **0** | **60** |

<a id="algo-lab"></a>

### CSE-2422 · Computer Algorithms Lab (semester 4, band 1200 → 1300)

[Course plan](Algo-Lab/00_Course_Plan.md) · [Lab manual](Algo-Lab/Lab_Manual.md) · [Task list](Algo-Lab/Task_List.md) · [Weekly distribution](Algo-Lab/Weekly_Distribution.md) · [Tracker (Excel)](Algo-Lab/Progress_Tracker.xlsx) · [Mock interview guide](Algo-Lab/Mock_Interview_Guide.md)

The exam bank and the TA guide for this course are kept in the teacher's private copy.

| Wk | Topic | Sheet | Contest | Core | Extra | Codeforces | LeetCode | Topic sets | Own |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Insertion sort, and the cost of a comparison | [W01](Algo-Lab/weeks/W01.md) | [C01](Algo-Lab/contests/C01.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 2 | Merge sort and quicksort | [W02](Algo-Lab/weeks/W02.md) | [C02](Algo-Lab/contests/C02.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 3 | Heaps and heapsort | [W03](Algo-Lab/weeks/W03.md) | [C03](Algo-Lab/contests/C03.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 4 | Priority queues, counting sort and radix sort | [W04](Algo-Lab/weeks/W04.md) | [C04](Algo-Lab/contests/C04.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 5 | Greedy, and proving you may be greedy | [W05](Algo-Lab/weeks/W05.md) | [C05](Algo-Lab/contests/C05.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 6 | Huffman coding | [W06](Algo-Lab/weeks/W06.md) | [C06](Algo-Lab/contests/C06.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 7 | Dynamic programming: memoisation first | [W07](Algo-Lab/weeks/W07.md) | [C07](Algo-Lab/contests/C07.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 8 | DP on two sequences: LCS and matrix chain | [W08](Algo-Lab/weeks/W08.md) | [C08](Algo-Lab/contests/C08.md) | 10 | 6 | 8 | 4 | 1 | 3 |
| 9 | Graphs 1: representation, BFS, DFS | [W09](Algo-Lab/weeks/W09.md) | [C09](Algo-Lab/contests/C09.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 10 | Graphs 2: topological sort, union-find, Kruskal | [W10](Algo-Lab/weeks/W10.md) | [C10](Algo-Lab/contests/C10.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 11 | Graphs 3: Prim, Dijkstra, Bellman-Ford | [W11](Algo-Lab/weeks/W11.md) | [C11](Algo-Lab/contests/C11.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 12 | Floyd-Warshall, and the orientation test | [W12](Algo-Lab/weeks/W12.md) | [C12](Algo-Lab/contests/C12.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 13 | Graham scan | [W13](Algo-Lab/weeks/W13.md) | [C13](Algo-Lab/contests/C13.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 14 | String matching: naive and Rabin-Karp | [W14](Algo-Lab/weeks/W14.md) | [C14](Algo-Lab/contests/C14.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| 15 | Number theory and backtracking; final | [W15](Algo-Lab/weeks/W15.md) | [C15](Algo-Lab/contests/C15.md) | 10 | 6 | 8 | 3 | 2 | 3 |
| | **Total** | | | **150** | **90** | **120** | **46** | **29** | **45** |

<a id="cp2"></a>

### CSE-2430 · Competitive Programming 2 (semester 5, band 1400 → 1600)

[Course plan](CP2/00_Course_Plan.md) · [Lab manual](CP2/Lab_Manual.md) · [Task list](CP2/Task_List.md) · [Weekly distribution](CP2/Weekly_Distribution.md) · [Tracker (Excel)](CP2/Progress_Tracker.xlsx) · [Mock interview guide](CP2/Mock_Interview_Guide.md) · [Spring 2027 bridge](CP2/Spring_2027_Bridge.md)

The exam bank and the TA guide for this course are kept in the teacher's private copy.

| Wk | Topic | Sheet | Contest | Core | Extra | Codeforces | LeetCode | Topic sets | Own |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Contest discipline: limits, complexity budget, fast input | [W01](CP2/weeks/W01.md) | [C01](CP2/contests/C01.md) | 10 | 6 | 10 | 4 | 2 |  |
| 2 | Prefix sums and difference arrays | [W02](CP2/weeks/W02.md) | [C02](CP2/contests/C02.md) | 10 | 6 | 10 | 4 | 2 |  |
| 3 | Two pointers and the sliding window | [W03](CP2/weeks/W03.md) | [C03](CP2/contests/C03.md) | 10 | 6 | 10 | 4 | 2 |  |
| 4 | Monotonic stack and deque; stack and queue design | [W04](CP2/weeks/W04.md) | [C04](CP2/contests/C04.md) | 10 | 6 | 10 | 4 | 2 |  |
| 5 | Binary search on the answer | [W05](CP2/weeks/W05.md) | [C05](CP2/contests/C05.md) | 10 | 6 | 10 | 4 | 2 |  |
| 6 | Greedy with a proof; sorting by a derived key; intervals | [W06](CP2/weeks/W06.md) | [C06](CP2/contests/C06.md) | 10 | 6 | 10 | 4 | 2 |  |
| 7 | Number theory for contests: modular inverse, nCr, using a sieve | [W07](CP2/weeks/W07.md) | [C07](CP2/contests/C07.md) | 10 | 6 | 10 | 4 | 2 |  |
| 8 | Mid contest and revision of weeks 1-7 | [W08](CP2/weeks/W08.md) | [C08](CP2/contests/C08.md) | 8 | 4 | 9 | 2 | 1 |  |
| 9 | DFS and BFS on grids and on graphs that are never stored | [W09](CP2/weeks/W09.md) | [C09](CP2/contests/C09.md) | 10 | 6 | 10 | 4 | 2 |  |
| 10 | Union-find; offline queries read backwards | [W10](CP2/weeks/W10.md) | [C10](CP2/contests/C10.md) | 10 | 6 | 11 | 4 | 2 |  |
| 11 | Shortest paths: multi-source BFS, 0-1 BFS, Dijkstra | [W11](CP2/weeks/W11.md) | [C11](CP2/contests/C11.md) | 10 | 6 | 10 | 4 | 2 |  |
| 12 | DP 1: one-dimensional patterns, knapsack, LIS | [W12](CP2/weeks/W12.md) | [C12](CP2/contests/C12.md) | 10 | 6 | 10 | 4 | 2 |  |
| 13 | DP 2: grids and strings; a first bitmask DP | [W13](CP2/weeks/W13.md) | [C13](CP2/contests/C13.md) | 10 | 6 | 10 | 4 | 2 |  |
| 14 | Heaps and top-K, tries, bit tricks; interview craft | [W14](CP2/weeks/W14.md) | [C14](CP2/contests/C14.md) | 10 | 6 | 10 | 4 | 2 |  |
| 15 | Backtracking and enumeration; mock interviews; final contest | [W15](CP2/weeks/W15.md) | [C15](CP2/contests/C15.md) | 10 | 6 | 10 | 4 | 2 |  |
| | **Total** | | | **148** | **88** | **150** | **58** | **29** | **0** |

## 4 · Checks

- Weekly sheets present: **60 of 60**. Contests present: **60 of 60**.
- Problems used more than once: **none**. Full report: [_shared/CHECKS.md](_shared/CHECKS.md).
- Only CP1's Codeforces problems carry a technique read from accepted code. In the other three courses they were chosen by rating, solve count and tags, and the sheets say "not checked".

## 5 · How this is built

- [ABOUT.md](ABOUT.md): what each file is and what to know before trusting it.
- [BRIEF.md](BRIEF.md) and each course's `FRAME.md`: the instructions the 40 build sessions followed.
- `python3 _shared/build_outputs.py` rebuilds every task list, weekly distribution and tracker. `python3 _shared/build_dashboard.py` rebuilds this page.

# Algo-Lab frame — CSE-2422 Computer Algorithms Lab

Semester 4. 1 credit, 2 hours a week. It runs beside the theory course CSE-2421. After the pathway change there is **no competitive-programming course in this semester**, so this lab carries the ladder, the contests and one mock interview.

**Band:** Codeforces **1200 → 1300**. Weeks 1–3 use 1100 as a bridge.
**LeetCode:** about 45 counted, mostly Medium, 4 Hard.
**Rule of the lab:** the `own` task implements the algorithm from a blank file; the LeetCode problem applies it.
**What it hands on:** greedy with a proof, DP, graph algorithms, union-find.

Existing material to read first (do not edit it):
- `../../00 Syllabus/02 Teaching Plans/CSE-2422_Teaching_Plan.md` — the 15-week lab plan. **It already has a class task and a problem list for every week. Build on it; keep its week order.**
- The algorithm lesson pages being built in `../../06 Lecture Material/Algorithms build/` (read-only).

## Weekly grid

| Wk | Topic | Ladder rating | Notes |
|---|---|---|---|
| 1 | Insertion sort, and the cost of a comparison | 1100 | Handle check if DS-Lab did not do it |
| 2 | Merge sort and quicksort | 1100 | |
| 3 | Heaps and heapsort | 1100 | |
| 4 | Priority queues, counting sort, radix sort | 1200 | |
| 5 | Greedy, and proving you may be greedy | 1200 | |
| 6 | Huffman coding | 1200 | |
| 7 | Dynamic programming: memoisation first | 1200 | |
| 8 | DP on two sequences: LCS and matrix chain | 1200 | Graded contest 1: 1100, 1200, 1200 |
| 9 | Graphs 1: representation, BFS, DFS | 1200 | |
| 10 | Graphs 2: topological sort, union-find, Kruskal | 1300 | |
| 11 | Graphs 3: Prim, Dijkstra, Bellman-Ford | 1300 | |
| 12 | Floyd-Warshall, and the orientation test | 1300 | |
| 13 | Graham scan | 1300 | Geometry is an open question; keep the week but mark it |
| 14 | String matching: naive and Rabin-Karp | 1300 | Mock interview this week |
| 15 | Number theory and backtracking; final | 1300 | Graded contest 2: 1200, 1300, 1300 |

## Slots each week

16 = **3 contest + 13 home**. Home: **5 ladder** (`Wnn_home.csv`; where a row's tags match the week's topic, prefer it) + **3 leetcode** (`leetcode_pool.csv`, your week's rows; if your week has fewer than 3, add a well-known NeetCode problem on the week's topic and list it in your hand-back so duplicates can be checked) + **2 topic** (CSES problem set or Codeforces EDU, by name and section; give the link only if you are sure of it) + **3 own** (implementation drills from the teaching plan).
**Core = 3 contest + 2 ladder + 2 leetcode + 1 topic + 2 own. Extra = the other 6.**
The 4 Hard LeetCode problems are Extra: LC 23 Merge k Sorted Lists (week 4), LC 1235 Maximum Profit in Job Scheduling (week 8), LC 10 Regular Expression Matching (week 8), LC 51 N-Queens (week 15).

## Marks (the syllabus table: attendance 10, continuous 40, final exam or project 50, no mid-term)

| Component | Marks | When |
|---|---|---|
| Attendance | 10 | all term |
| Class task, marked in the lab | 10 | weekly, best 10, 1 each |
| Thursday contests | 12 | 13 contests, best 10, 1.2 each |
| Weekly Core list | 10 | read on Sunday night, best 10 weeks |
| Graded contests 1 and 2 | 8 | weeks 8 and 15, 4 each. These assess CLO2 |
| Final exam, part 1: implement | 20 | finals. One algorithm from the syllabus, from a blank file |
| Final exam, part 2: solve | 20 | finals. Three problems: 1100, 1200, 1300 |
| Mock interview and viva | 10 | week 14 |
| **Total** | **100** | |

Flag for Jamil: the syllabus has no mid-term for this lab. The SEE is "final exam or project"; this plan uses the exam and puts the interview inside it.

## Who does what

| Session | Chunk |
|---|---|
| `lead` | `00_Course_Plan.md`, `Lab_Manual.md`, and `Mock_Interview_Guide.md` (format, 10 question pairs: one implement, one explain) |
| `w01-02` … `w13-14` | Two weeks each: `weeks/Wnn.md` + `weeks/Wnn.json` |
| `w15` | Week 15, plus `Exam_Bank.md`: two sets for each graded contest (from unused rows of `W08_home.csv` and `W15_home.csv`) and four implement-from-blank final tasks with marking points |
| `contests` | `contests/C01 … C15` (`.md` + `.json`), 3 problems each from `Wnn_contest.csv`, and `contests/TA_Guide.md` |

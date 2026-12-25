# CP1 frame — CSE-1230 Competitive Programming 1

Semester 2. 1 credit, 2 hours a week. Students have passed C programming (CSE-1121/1122). They take object-oriented programming in C++ in the same semester. Many still struggle with nested loops and arrays.

**Band:** Codeforces 800 → 1000. An 1100 problem is a bonus, not a requirement.
**Language:** C++17. STL is taught as a tool only: `vector`, `string`, `sort`, `map`, `set`, `pair`.
**CP1 does not teach:** recursion, binary search, stack and queue as structures, the sieve, geometry, DP, graphs. Data Structures and Algorithms own those.
**What it hands on:** the six habits, casework, counting, sort-then-scan, greedy by exchange, prefix sums, gcd and divisors, a checked Codeforces handle.

## The six habits (teach before any algorithm)

Early exit on the decisive condition · accumulate while reading, store nothing · running max/min in one pass · `min`/`max` instead of if-chains · `long long` for sums · 1-indexing and sentinel values. These come from Jamil's reading of 384 problems at 800–1000 (`_shared/sources/CONCEPT_ROADMAP.md` §4).

## Weekly grid

| Wk | Topic | Ladder rating | Notes |
|---|---|---|---|
| 1 | Reading a problem, input and output, overflow, the six habits | 800 | Handle check. How to read a verdict |
| 2 | Casework and early exit | 800 | Casework is one problem in three at this level |
| 3 | Brute force enumeration: fix one variable, loop the other | 800, 900 | Read the limits first |
| 4 | Frequency counting: array as a counter, `map`, `set` | 900 | |
| 5 | Sorting then one scan; custom comparators; `pair` | 900 | |
| 6 | Greedy by exchange | 900 | Say why the greedy choice is safe |
| 7 | Number theory 1: divisibility, gcd and lcm, primes and divisors to √n | 900 | Two of the home problems are number theory |
| 8 | Mid contest. Debugging and stress testing | 900, 1000 | Mid contest: 900, 900, 1000. Lighter home list |
| 9 | Simulation, run-length encoding, string scanning | 1000 | |
| 10 | Constructive patterns | 1000 | |
| 11 | Parity and invariants. Number theory 2: modular arithmetic | 1000 | Two of the home problems are number theory |
| 12 | Prefix sums and precomputation | 1000 | |
| 13 | Two pointers and the sliding window | 1000 | |
| 14 | Bits and subsets; working backwards | 1000, a few 1100 | |
| 15 | Revision, contest strategy, final contest | 900, 1000, 1100 | Final contest: 900, 1000, 1000, 1100 |

## Slots each week

16 = **4 contest + 12 home**. Home: all 12 are `ladder` from `Wnn_home.csv` (in weeks 7 and 11 mark two of them `topic`). **Core = the 4 contest + 6 home. Extra = 6 home.** Put the lower-rated and code-read problems in Core.
Week 8: home list is 8 (4 core, 4 extra), all revision. Week 15: home list is 8.

`W00_C_taster.csv` is for the lead only: pick 20 very easy 800s that the C course gives in its last four weeks.

## Marks (proposed; department pattern is CIE 70 = attendance 10 + continuous 60, final 30)

| Component | Marks | When | Basis |
|---|---|---|---|
| Attendance | 10 | all term | Department rule |
| Thursday contests | 20 | 13 contests, best 10 count, 2 each | 1 for solving one, 2 for solving three. Supervised |
| Weekly Core list | 15 | 1 a week | Read from the Codeforces handle on Sunday night. All-or-nothing for the week |
| Viva on your own code | 10 | weeks 6 and 12 | Explain two of your own solves. A solve you cannot explain is struck, with that week's mark |
| Mid contest | 15 | week 8 | 900, 900, 1000 |
| Final contest | 30 | week 15 | 900, 1000, 1000, 1100 |
| **Total** | **100** | | |

Rules to print in week 1: an exam not sat scores zero, with one make-up sitting in week 15 on a certificate. One Codeforces handle, never changed. The running total is published every Monday and can be disputed that week only. Extra problems earn no marks; they are what an A+ student does, and they show on the tracker.

## Who does what

| Session | Chunk |
|---|---|
| `lead` | `00_Course_Plan.md`, `Lab_Manual.md`, and `C_Taster_20.md` from `W00_C_taster.csv` |
| `w01-02` … `w13-14` | Two weeks each: `weeks/Wnn.md` + `weeks/Wnn.json` |
| `w15` | Week 15, plus `Exam_Bank.md`: two spare mid sets and two spare final sets, taken only from `W08_home.csv` and `W15_home.csv` rows you did not use, plus a one-page revision sheet of the term's techniques |
| `contests` | `contests/C01 … C15` (`.md` + `.json`), 4 problems each from `Wnn_contest.csv`, and `contests/TA_Guide.md` |

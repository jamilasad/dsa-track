# CSE-2422 · Computer Algorithms Lab — Lab Manual (front matter)

Status: a proposal. The two CLOs and the eight content modules are copied from `CSE-2422_Teaching_Plan.md`, which was written against the university syllabus of 2025-03-09. The syllabus itself was not opened while writing this file. The marks split, the Thursday contests and the mock interview are **proposed**. Points that need the department's approval are marked **[Approval]**.

---

## 1 · Course information

| Item | Value |
|---|---|
| Course code | CSE-2422 |
| Course title | Computer Algorithms Lab |
| Credit | 1 |
| Contact hours | 2 hours a week, 15 weeks |
| Semester | 4 |
| Prerequisite | CSE-2322 Data Structures Lab |
| Taken in the same semester | CSE-2421 Computer Algorithms (theory) |
| Language | C++17 |
| Supervised practice | A 2-hour contest every Thursday, run by a teaching assistant **[Approval]** |
| Expected practice | About 8 hours a week, the contest included |

## 2 · Rationale

The theory course CSE-2421 teaches how an algorithm works and how much time it costs. This lab makes the student write each algorithm and use it.

Writing an algorithm from a blank file shows whether a student understands it. Using it on an unseen problem with a time limit shows whether the student can choose it. The lab trains both. Each week has tasks of both kinds.

The lab is the third of four courses in one pathway: Competitive Programming 1, Data Structures Lab, Computer Algorithms Lab and Competitive Programming 2. The aim of the four together is that a student can solve a Codeforces 1400 problem and pass a technical interview. This lab owns the Codeforces band 1200 to 1300.

After the pathway change there is no competitive-programming course in semester 4. So this lab also carries the rating ladder, a weekly practice contest and one mock interview.

## 3 · Objectives

The course aims to:

1. Make the student implement each algorithm of the syllabus from a blank file, without the library version.
2. Make the student measure an algorithm: count its steps and time it on large input.
3. Train the student to read the limits of a problem and choose an algorithm that is fast enough.
4. Teach greedy with a short proof, dynamic programming, graph algorithms and union-find well enough to use them in the next course.
5. Give weekly practice under a time limit on a competitive-programming platform.
6. Prepare the student to explain code and its cost aloud, as in a technical interview.

## 4 · Course learning outcomes

The two CLOs below are the official ones, as recorded in the teaching plan. They are not changed.

| CLO | Outcome | Weight | Bloom level | Mapped to | Checked by |
|---|---|---:|---|---|---|
| CLO1 | **Implement and debug** algorithms; use algorithmic libraries and industry-standard tools for faster problem solving and performance evaluation | 70% | C3 Apply | PLO5 | Class tasks, `own` tasks in the weekly Core list, final exam part 1, mock interview |
| CLO2 | **Solve** algorithmic problems under real-world constraints using competitive-programming platforms, optimising for efficiency and correctness while analysing performance trade-offs | 30% | C6 Create | PLO3, EP1–EP3 | Graded contests 1 and 2, Thursday contests, final exam part 2 |

Notes:

- CLO2 names a competitive-programming platform. A student meets it only by submitting under a time limit. This is why timed contests are a required part of the course.
- The frame of this plan says the two graded contests assess CLO2. The other components listed under CLO2 above are a proposal. **[Approval]**
- No new CLO is proposed. If the department wants a separate outcome for the interview (explain an algorithm and its cost aloud), it would be at C2 Understand or A2 Respond. **[Approval]**
- The department may ask for psychomotor levels for a lab course. None is given here.

## 5 · Content by week

### The official modules and where they are taught

| # | Official module | Weeks in syllabus | Taught in |
|---:|---|---:|---|
| 1 | Insertion sort, merge sort, quicksort with randomisation | 2 | Weeks 1–2 |
| 2 | Heap, heapsort, priority queue, counting sort, radix sort | 2 | Weeks 3–4 |
| 3 | DP: matrix chain, LCS, memoisation, a CP problem | 2 | Weeks 7–8 |
| 4 | Greedy and Huffman: activity selection, Huffman tree and prefix generation | 2 | Weeks 5–6 |
| 5 | Graphs: BFS, DFS, Kruskal, Prim, Dijkstra, Bellman-Ford | 3 | Weeks 9–11 |
| 6 | Floyd-Warshall, computational geometry, Graham scan | 2 | Weeks 12–13 |
| 7 | Naive and Rabin-Karp string matching | 1 | Week 14 |
| 8 | Extended Euclid, primes, N-Queen, backtracking, modular power, fractional knapsack | 1 | Week 15 |

Modules 3 and 4 are taught in the other order: greedy first, then DP. Every other module is in the syllabus order. Fractional knapsack (module 8) is first met in week 5 with greedy.

### Week by week

| Wk | Topic | Class task, marked in the lab | Ladder | CLO |
|---:|---|---|---|---|
| 1 | Insertion sort, and the cost of a comparison | Insertion sort with comparison and shift counters. Find the n where it no longer finishes in one second. | 1100 | 1 |
| 2 | Merge sort and quicksort | Merge sort and randomised quicksort, both timed on 10^5 elements | 1100 | 1, 2 |
| 3 | Heaps and heapsort | Binary max-heap: insert, extractMax, O(n) buildHeap. Then heapsort. | 1100 | 1 |
| 4 | Priority queues, counting sort, radix sort | Stable counting sort, then radix sort built on it | 1200 | 1, 2 |
| 5 | Greedy, and proving you may be greedy | Activity selection and fractional knapsack, plus a 0/1 counterexample | 1200 | 1, 2 |
| 6 | Huffman coding | Huffman tree, prefix codes, decode, compression ratio | 1200 | 1 |
| 7 | Dynamic programming: memoisation first | Climbing stairs and coin change, each both memoised and tabulated | 1200 | 1 |
| 8 | DP on two sequences: LCS and matrix chain | LCS with reconstruction. Matrix chain with the bracket order. **Graded contest 1.** | 1200 | 1, 2 |
| 9 | Graphs 1: representation, BFS, DFS | Adjacency list. BFS order and distances, DFS order, connected components. | 1200 | 1 |
| 10 | Graphs 2: topological sort, union-find, Kruskal | Union-find with path compression, then Kruskal on top of it | 1300 | 1, 2 |
| 11 | Graphs 3: Prim, Dijkstra, Bellman-Ford | All three. Bellman-Ford must report a negative cycle. | 1300 | 1, 2 |
| 12 | Floyd-Warshall, and the orientation test | Floyd-Warshall with path reconstruction. Segment intersection. | 1300 | 1 |
| 13 | Graham scan | Convex hull in counter-clockwise order, degenerate cases handled | 1300 | 1, 2 |
| 14 | String matching: naive and Rabin-Karp | Naive matching with a comparison count, then Rabin-Karp. **Mock interview.** | 1300 | 1, 2 |
| 15 | Number theory and backtracking | Extended Euclid, modular power, sieve, N-Queens (n = 6). **Graded contest 2.** | 1300 | 1, 2 |

Week 13 is an open question for the course teacher. The week is kept because the syllabus names Graham scan.

### The shape of each week

- **Class (2 hours):** the teacher codes the algorithm live, with one wrong attempt fixed in front of the class. Then the students do the class task. It is marked on the spot.
- **Thursday (2 hours):** a contest of 3 problems, run by a teaching assistant.
- **Home (about 4 hours):** 13 problems. 5 from the Codeforces ladder, 3 from LeetCode, 2 topic problems from CSES or Codeforces EDU, and 3 `own` tasks.
- **Core and Extra:** 10 of the 16 problems are Core (3 contest, 2 ladder, 2 LeetCode, 1 topic, 2 own). The other 6 are Extra. A passing student does the Core every week: 150 in the semester. A top student does all 240.
- **The rule:** the `own` task implements the algorithm from a blank file. The LeetCode problem applies it.

## 6 · Assessment (proposed) **[Approval]**

The syllabus table: attendance 10, continuous assessment 40, final exam or project 50. There is no mid-term.

| Syllabus head | Component | Marks | When | CLO |
|---|---|---:|---|---|
| Attendance (10) | Attendance | 10 | all term | — |
| Continuous (40) | Class task, marked in the lab | 10 | weekly, best 10, 1 each | 1 |
| | Thursday contests | 12 | 13 contests, best 10, 1.2 each | 2 |
| | Weekly Core list | 10 | read on Sunday night, best 10 weeks | 1, 2 |
| | Graded contests 1 and 2 | 8 | weeks 8 and 15, 4 each | 2 |
| Final (50) | Final exam, part 1: implement one algorithm of the syllabus from a blank file | 20 | finals | 1 |
| | Final exam, part 2: solve three problems rated 1100, 1200, 1300 | 20 | finals | 2 |
| | Mock interview and viva | 10 | week 14 | 1 |
| | **Total** | **100** | | |

Points for approval:

1. The syllabus has no mid-term for this lab. None is added.
2. The syllabus allows a final exam or a project. This plan uses the exam.
3. The mock interview and viva (10 marks) is counted inside the 50 final marks, but it is held in week 14.
4. The CLO column is a proposal, except for the graded contests.
5. By this table CLO2 is checked by 40 marks and CLO1 by 40 to 50. The official weights are CLO1 70% and CLO2 30%. The department may ask for the table to match the weights more closely.

### Rules

- A correct program that is too slow scores zero.
- The class task is marked on the day. There is no late marking.
- The Core list closes on Sunday night.
- In an `own` task and in final exam part 1, the library version of the algorithm is not allowed.
- Copied code scores zero for both students.
- A graded contest and the final exam are done alone, with no hints.

## 7 · Lab rules and tools

- Language: C++17. Compiler: g++. Any editor.
- Code is small and plain. `#include <bits/stdc++.h>` is fine. No macros.
- Each student keeps one Codeforces handle for the term.
- Each student keeps one folder of `own` tasks, one file per task. The teacher may ask to see any file in the viva.
- To time a program, use `chrono`:

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    auto start = chrono::steady_clock::now();

    // the code to measure goes here

    auto stop = chrono::steady_clock::now();
    long long ms = chrono::duration_cast<chrono::milliseconds>(stop - start).count();
    cerr << ms << " ms\n";
    return 0;
}
```

## 8 · Books and judges

### Books

| Book | Use |
|---|---|
| Cormen, Leiserson, Rivest and Stein, *Introduction to Algorithms* | Main text. The syllabus topics follow its chapters: sorting, heaps, DP, greedy, graphs, geometry, string matching, number theory |
| Antti Laaksonen, *Competitive Programmer's Handbook* | Reference for the contest side: DP, graphs, union-find |
| Steven Halim and Felix Halim, *Competitive Programming* | Reference. Problem types and contest practice |

The book list of the approved syllabus was not checked while writing this file. If the syllabus fixes a list, use that list. Editions and chapter numbers were not checked. **[Approval]**

### Judges and tools

| Site | Use in this course |
|---|---|
| Codeforces (codeforces.com) | The ladder, 1100 to 1300. The student's handle is the record |
| VJudge (vjudge.net) | The Thursday contests and the two graded contests |
| LeetCode (leetcode.com) | The problems that apply each week's algorithm. Taken from the NeetCode lists |
| CSES Problem Set (cses.fi) and Codeforces EDU | The topic problems |
| The club ladder page (IIUCCPS) | A student can see solved and unsolved problems by rating |

## 9 · What needs the department's approval

1. The assessment table in section 6, and the five points under it.
2. The Thursday contest as a fixed, supervised 2 hours with a teaching assistant.
3. The mock interview in week 14 as an assessed component.
4. The CLO-to-component mapping in sections 4 and 6.
5. The book list in section 8.
6. Any change to week 13 (Graham scan), if the course teacher proposes one.

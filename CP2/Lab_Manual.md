# CSE-2430 · Competitive Programming 2 — Lab Manual (front matter)

**Draft for review.** The CLOs here are proposed. They are not the approved CLOs. Points that need the department's approval are marked **[needs approval]** and listed again in section 9.

| | |
|---|---|
| Course code | CSE-2430 |
| Course title | Competitive Programming 2 |
| Credit | 1 |
| Contact hours | 2 hours a week (one lab class), plus a 2-hour Thursday practice contest run by a teaching assistant |
| Semester | 5 **[needs approval]** — at present the course sits in semester 4 |
| Prerequisites | CSE-1230 Competitive Programming 1, CSE-2321/2322 Data Structures and its lab, CSE-2421/2422 Computer Algorithms and its lab **[the Algorithms prerequisite needs approval with the move]** |
| Language | C++17 |
| Length | 15 weeks |

---

## 1 · Rationale

Students learn data structures and algorithms in earlier courses. Knowing an algorithm is not the same as using it on a new problem in limited time. Programming contests and technical interviews both ask for that second skill. This course gives the practice. Each week a student solves rated problems on Codeforces, topic problems on LeetCode, and sits a 2-hour contest. At the end the student explains solutions aloud in a mock interview. The course teaches few new algorithms. It teaches how to choose the right one, write it without bugs, and explain it.

## 2 · Objectives

The course aims to:

1. Bring the student to the level of a Codeforces 1400-rated problem solved inside a contest.
2. Build quick recall of the common problem patterns: prefix sums, two pointers, monotonic stack, binary search on the answer, greedy, graph search, union-find, shortest paths and dynamic programming.
3. Build the habit of reading the limits first and choosing a solution that fits the time limit.
4. Build the habit of steady weekly practice and of upsolving after a contest.
5. Prepare the student for a technical interview: to think aloud, to state the complexity, and to test their own code.

## 3 · Proposed course learning outcomes (CLOs)

**[needs approval]** The official CLO2 says "Codeforces 1200-rated". The proposed CLO2 below says 1400.

| CLO | After the course the student can … | Bloom level | Measured by |
|---|---|---|---|
| CLO1 | **Analyse** a problem's limits and choose an algorithm whose complexity fits the time limit. | C4 Analyse | Thursday contests, mid contest, final contest |
| CLO2 | **Solve** Codeforces problems rated up to 1400 in a timed contest, in correct C++17. | C3 Apply | Mid contest, final contest, weekly Core list |
| CLO3 | **Apply** the standard patterns (prefix sums, two pointers, monotonic stack, binary search on the answer, greedy, DFS and BFS, union-find, shortest paths, DP) to problems not seen before. | C3 Apply | Weekly Core list, Thursday contests |
| CLO4 | **Explain** a solution aloud: the idea, why it is correct, its time and space complexity, and how it was tested. | C5 Evaluate | Mock interview, viva spot-checks |
| CLO5 | **Keep** a steady weekly practice and an honest record of it. | A3 Valuing (affective) | Weekly Core list, attendance |

**CLO and assessment map**

| Component | Marks | CLO1 | CLO2 | CLO3 | CLO4 | CLO5 |
|---|---:|:-:|:-:|:-:|:-:|:-:|
| Attendance | 10 | | | | | ✓ |
| Thursday contests | 15 | ✓ | ✓ | ✓ | | |
| Weekly Core list | 15 | | ✓ | ✓ | | ✓ |
| Mock interview | 10 | | | | ✓ | |
| Mid contest | 20 | ✓ | ✓ | | | |
| Final contest | 30 | ✓ | ✓ | ✓ | | |

The mapping of these CLOs to the programme outcomes (PLOs) is not done here. It needs the department's PLO list.

## 4 · Content by week

| Wk | Topic | What the student practises | CLO |
|---|---|---|---|
| 1 | Contest discipline | Reading limits. A complexity budget. Fast input. A re-entry test. Arrays and hashing warm-up | 1, 5 |
| 2 | Prefix sums and difference arrays | Range sums in O(1). Range updates with a difference array. The 1400 skill | 2, 3 |
| 3 | Two pointers and the sliding window | A window that grows and shrinks. Counting inside a window | 3 |
| 4 | Monotonic stack and deque; stack and queue design | Next greater element. Window maximum. Designing a stack or queue with an extra operation | 3 |
| 5 | Binary search on the answer | A yes/no check function and a search over the answer. The 1500 skill | 1, 3 |
| 6 | Greedy with a proof; sorting by a derived key; intervals | The exchange argument. Sorting by a key built from the data. Interval problems | 1, 3 |
| 7 | Number theory for contests | Modular inverse. nCr with precomputed factorials. Using a sieve | 3 |
| 8 | **Mid contest** | Three problems: 1300, 1300, 1400 | 1, 2 |
| 9 | DFS and BFS on grids and on graphs that are never stored | Grid search. A graph whose edges are computed, not stored | 3 |
| 10 | Union-find; offline queries read backwards | Union-find. Answering queries in reverse order. The 1600 skill | 3 |
| 11 | Shortest paths | Multi-source BFS. 0-1 BFS. Dijkstra | 3 |
| 12 | DP 1 | One-dimensional patterns. Knapsack. LIS | 3 |
| 13 | DP 2 | Grid DP. String DP. A first bitmask DP | 3 |
| 14 | Heaps and top-K, tries, bit tricks; interview craft | Priority queue patterns. A trie. Bit operations. Mock interviews start | 3, 4 |
| 15 | Backtracking and enumeration; mock interviews; **final contest** | Choose, go deeper, undo. Final contest: 1300, 1400, 1400, 1500 | 1, 2, 4 |

Each week has a sheet (`weeks/Wnn.md`) with the class plan, the class task, the home task list and a checkpoint. Each week has a contest (`contests/Cnn.md`).

## 5 · How the lab runs

- **Class (2 hours).** The teacher shows 2 or 3 worked ideas with small C++ code. Students do one class task. It is marked on the spot.
- **Thursday contest (2 hours).** A TA runs a 4-problem contest and helps students who are stuck. A student should solve at least 3.
- **Home.** The weekly task list. With the class and the contest, a student practises about 8 hours a week.
- **Problems.** 16 a week: Core 10 and Extra 6. Core is for every student. Extra is for students who aim at A+.
- **Two tracks.** Codeforces is the rating track (1300–1400 Core, 1500–1600 Extra). LeetCode is the topic track (about 50 problems, mostly Medium, 11 Hard, the Hard ones always Extra).

## 6 · Assessment

The syllabus header gives: attendance 10, class test and assignment 40, mid-term 20, final 30. **[needs approval]** The syllabus's lab-pattern table prints 10 / 60 / 30 instead. This manual follows the header.

| Header item | Component | Marks | When | Detail |
|---|---|---:|---|---|
| Attendance | Attendance | 10 | all term | University rule |
| Class test and assignment (40) | Thursday contests | 15 | 13 contests | Best 10 count, 1.5 each |
| | Weekly Core list | 15 | every week | 1 a week. Read on Sunday night: Codeforces from the handle, LeetCode by profile check and a viva spot-check |
| | Mock interview | 10 | weeks 14–15 | One problem solved aloud, one explained |
| Mid-term | Mid contest | 20 | week 8 | 1300, 1300, 1400 |
| Final | Final contest | 30 | week 15 or the finals period | 1300, 1400, 1400, 1500 |
| | **Total** | **100** | | |

## 7 · Lab rules

1. Each student registers one Codeforces handle and one LeetCode profile in week 1.
2. All submitted code is the student's own. Copied code, or code written by another person or an AI tool, earns zero for that item.
3. Any submitted problem may be asked in a viva.
4. Code is C++17, small and plain.
5. The mid and final contests are closed: no internet search, no hints, no shared code.

## 8 · Books and judges

**Books** (please check editions against the library before printing)

1. Antti Laaksonen, *Competitive Programmer's Handbook*. Free online. The main text.
2. Antti Laaksonen, *Guide to Competitive Programming*, Springer.
3. Steven Halim, Felix Halim, Suhendry Effendy, *Competitive Programming 4*.
4. Gayle Laakmann McDowell, *Cracking the Coding Interview*. For the mock interview.
5. Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*. Reference only.

**Online judges and problem sets**

| Judge | Used for |
|---|---|
| Codeforces | The rating ladder and all contest problems |
| VJudge | Hosting the Thursday contest |
| LeetCode | The topic track and the interview problems |
| CSES Problem Set | Topic problems |
| Codeforces EDU | Topic lessons and problems |

## 9 · Points that need the department's approval

1. **CLO2 target.** Official text: "Codeforces 1200-rated". Proposed: 1400.
2. **The full CLO list in section 3.** It is proposed here. The official CLO list was not available when this manual was written, so the other CLOs could not be compared.
3. **Marks pattern.** Header (10 / 40 / 20 / 30) or lab-pattern table (10 / 60 / 30).
4. **Semester.** The move from semester 4 to semester 5, and the new prerequisite on Computer Algorithms.
5. **The Thursday contest.** It is 2 extra hours a week beyond the 2 contact hours of a 1-credit lab. It needs a TA and a lab room every Thursday.
6. **CLO to PLO mapping.** Not done here.

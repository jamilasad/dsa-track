# CSE-1230 · Competitive Programming 1 — Lab Manual (front matter)

Status: a proposal. The CLOs, the marks and the content by week are **proposed** and need the department's approval. The approved syllabus of CSE-1230 was not checked while writing this file. Points that need approval are marked **[Approval]**.

---

## 1 · Course information

| Item | Value |
|---|---|
| Course code | CSE-1230 |
| Course title | Competitive Programming 1 |
| Credit | 1 |
| Contact hours | 2 hours a week, 15 weeks |
| Semester | 2 |
| Prerequisite | C programming (CSE-1121 and CSE-1122) |
| Taken in the same semester | Object-oriented programming in C++ |
| Language | C++17 |
| Supervised practice | A 2-hour contest every Thursday, run by a teaching assistant **[Approval]** |
| Expected practice | About 8 hours a week, the contest included |

## 2 · Rationale

A student who has passed C can write a loop and an array. Many cannot yet read a problem statement, choose a method and write a correct program alone. This course trains that skill.

The course uses problems from Codeforces rated 800 to 1000. At this level a problem needs careful reading and one clear idea. It does not need a named algorithm. So the course teaches habits and patterns first: read the limits, split into cases, count, sort and scan, choose greedily and say why.

The course is the first of four. Data Structures Lab, Computer Algorithms Lab and Competitive Programming 2 build on it. The aim of the four together is that a student can solve a Codeforces 1400 problem and pass a technical interview.

## 3 · Objectives

The course aims to:

1. Train the student to read a problem statement, its limits and its samples before writing code.
2. Build six coding habits that make short, correct programs.
3. Teach the common patterns of problems rated 800 to 1000.
4. Teach the small part of the C++ standard library that these problems need: `vector`, `string`, `sort`, `map`, `set` and `pair`.
5. Teach the student to test and debug a program alone.
6. Build a habit of weekly practice on an online judge, with a public record.

## 4 · Course learning outcomes (proposed) **[Approval]**

After the course a student can:

| CLO | Outcome | Bloom level | Checked by |
|---|---|---|---|
| CLO1 | **Read** a problem statement and state the input, the output and the limits. Choose data types that do not overflow. | C2 Understand | Thursday contests, viva |
| CLO2 | **Apply** the six habits, casework and brute force to solve a problem rated 800–900. | C3 Apply | Thursday contests, weekly Core list |
| CLO3 | **Apply** counting, sorting with one scan, prefix sums, two pointers and simple number theory, using the C++ standard library. | C3 Apply | Weekly Core list, mid contest |
| CLO4 | **Analyse** a problem rated 1000 to choose a greedy, constructive or parity argument, and explain why it is correct. | C4 Analyse | Final contest, viva |
| CLO5 | **Test** a program with hand-made cases and a stress test, find the error and correct it. | C4 Analyse (P3 Precision for the lab skill) | Class tasks, mid contest |
| CLO6 | **Solve** unseen problems alone in a fixed time, in a supervised contest. | C3 Apply | Mid contest, final contest |

Notes:

- The Bloom levels are the writer's proposal. The department may ask for psychomotor levels for a lab course. CLO5 gives one.
- The mapping of CLOs to programme outcomes (PLOs) is not done here. It needs the department's PLO list. **[Approval]**

## 5 · Content by week

| Wk | Topic | What the student does | Ladder rating | CLO |
|---|---|---|---|---|
| 1 | Reading a problem. Input and output. Overflow. The six habits | Registers and checks a Codeforces handle. Learns to read a verdict | 800 | 1, 2 |
| 2 | Casework and early exit | Splits a problem into cases. Exits at the deciding condition | 800 | 2 |
| 3 | Brute force enumeration | Reads the limits first. Fixes one variable and loops the other | 800, 900 | 2 |
| 4 | Frequency counting | Uses an array as a counter. Uses `map` and `set` | 900 | 3 |
| 5 | Sorting then one scan | Uses `sort`, a custom comparator and `pair` | 900 | 3 |
| 6 | Greedy by exchange | Makes a greedy choice and says why it is safe. Viva 1 | 900 | 4 |
| 7 | Number theory 1 | Divisibility, gcd and lcm, primes and divisors up to √n | 900 | 3 |
| 8 | Debugging and stress testing | Writes a slow correct program and compares. **Mid contest** | 900, 1000 | 5, 6 |
| 9 | Simulation and string scanning | Simulates a process. Uses run-length encoding | 1000 | 3 |
| 10 | Constructive patterns | Builds an answer that meets the conditions | 1000 | 4 |
| 11 | Parity and invariants. Number theory 2 | Finds what does not change. Uses modular arithmetic | 1000 | 4 |
| 12 | Prefix sums and precomputation | Answers many range questions fast. Viva 2 | 1000 | 3 |
| 13 | Two pointers and the sliding window | Moves two indexes over an array in one pass | 1000 | 3 |
| 14 | Bits and subsets. Working backwards | Uses bit operations. Lists subsets of a small set. Solves from the end | 1000, a few 1100 | 4 |
| 15 | Revision and contest strategy | **Final contest** | 900, 1000, 1100 | 6 |

Not in this course: recursion, binary search, stack and queue as structures, the sieve, geometry, dynamic programming and graphs. Data Structures and Algorithms teach them. **[Approval]** if the approved syllabus lists any of these.

### The six habits

Taught in week 1 and repeated every week:

1. Early exit on the deciding condition.
2. Accumulate while reading. Store nothing you do not need.
3. Running max and min in one pass.
4. `min` and `max` in place of a chain of `if`.
5. `long long` for sums.
6. 1-indexing and sentinel values.

### The shape of each week

- One 2-hour class: the topic, 2–3 worked ideas and one class task marked on the spot.
- One 2-hour Thursday contest of 4 problems.
- One home list of 12 problems (8 in weeks 8 and 15).
- 16 problems a week: **Core 10** (4 contest + 6 home) and **Extra 6**.

## 6 · Assessment (proposed) **[Approval]**

Department pattern: CIE 70 (attendance 10 + continuous 60) and final 30.

| Component | Marks | When | Basis | CLO |
|---|---|---|---|---|
| Attendance | 10 | all term | Department rule | — |
| Thursday contests | 20 | 13 contests, best 10 count, 2 each | 1 for solving one problem, 2 for solving three. Supervised | 1, 2, 3 |
| Weekly Core list | 15 | 1 a week | Read from the Codeforces handle on Sunday night. All or nothing for the week | 2, 3 |
| Viva on your own code | 10 | weeks 6 and 12 | Explain two of your own solves. A solve you cannot explain is struck, with that week's mark | 1, 4 |
| Mid contest | 15 | week 8 | Three problems: 900, 900, 1000 | 3, 5, 6 |
| Final contest | 30 | week 15 | Four problems: 900, 1000, 1000, 1100 | 4, 6 |
| **Total** | **100** | | | |

| Department head | Marks | Made of |
|---|---|---|
| Attendance | 10 | Attendance |
| Continuous assessment | 60 | Thursday contests 20 + Weekly Core list 15 + Viva 10 + Mid contest 15 |
| Final | 30 | Final contest |

### Rules

1. An exam that is not sat scores zero.
2. There is one make-up sitting, in week 15, on a certificate.
3. One Codeforces handle for each student. It is never changed.
4. The running total is published every Monday. It can be disputed in that week only.
5. Extra problems earn no marks. They show on the tracker.

How the mid and the final are marked for a part-solved problem is not fixed yet. See the course plan, section 10.

## 7 · Lab rules and tools

- Each student needs a Codeforces account and a VJudge account. The Thursday contest is set up on VJudge.
- Any C++17 compiler is accepted. The lab machines need `g++` and a plain editor.
- A program is finished only when the judge says "Accepted".
- In a contest, a student works alone. No phone, no chat, no code from another person or a tool.
- At home, a student may read an editorial after an honest try. The student must then write the code alone and be able to explain it in the viva.

A plain starting program:

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        long long sum = 0;
        for (int i = 1; i <= n; i++) {
            int x;
            cin >> x;
            sum += x;
        }
        cout << sum << "\n";
    }
    return 0;
}
```

## 8 · Books and judges

### Books

| Book | Use |
|---|---|
| Antti Laaksonen, *Competitive Programmer's Handbook* | Main text. Chapters on time limits, sorting, bit operations and number theory |
| Steven Halim and Felix Halim, *Competitive Programming* | Reference. Problem types and contest practice |
| Bjarne Stroustrup, *Programming: Principles and Practice Using C++* | Reference for the C++ language and the standard library |

The edition and chapter numbers were not checked against the books while writing this file. Check them before printing. **[Approval]** if the department keeps a fixed book list for the course.

### Judges and tools

| Site | Use in this course |
|---|---|
| Codeforces (codeforces.com) | The ladder. All home problems. The student's handle is the record |
| VJudge (vjudge.net) | The Thursday contests, the mid contest and the final contest |
| The club ladder page (IIUCCPS) | A student can see solved and unsolved problems by rating |

## 9 · What needs the department's approval

1. The six CLOs and their Bloom levels (section 4), and the CLO–PLO mapping, which is not written yet.
2. The division of the 60 continuous marks (section 6).
3. The final as a supervised contest on a judge, not a written exam.
4. The Thursday contest: a teaching assistant and a lab for 2 extra hours a week.
5. Marks read from a public website (the weekly Core list).
6. The content by week, where it differs from the approved syllabus. Recursion, binary search and the sieve move to later courses.
7. The book list.

# CSE-1230 · Competitive Programming 1 — Course Plan

Semester 2 · 1 credit · one 2-hour class a week · 15 weeks · language C++17

Status: a proposal. Nothing here is approved by the department yet. Points that need approval are marked **[Approval]** and listed again in section 10.

---

## 1 · The course in five lines

- The student starts with C. The student ends able to solve a Codeforces problem rated 1000 alone.
- The band of this course is **Codeforces 800 → 1000**. An 1100 problem is a bonus. It is not required.
- Every week has one topic, one class, one Thursday contest and one home list.
- Every week has **16 problems: Core 10 and Extra 6**.
- A passing student does the Core every week. An A+ student does all 16.

## 2 · Where the course sits

CP1 is the first step of a four-course ladder.

| Course | Semester | Codeforces band |
|---|---|---|
| **CSE-1230 Competitive Programming 1** | 2 | 800 → 1000 |
| CSE-2322 Data Structures Lab | 3 | 1100, and a few 1200–1300 that need a structure |
| CSE-2422 Computer Algorithms Lab | 4 | 1200 → 1300 |
| CSE-2430 Competitive Programming 2 | 5 | 1400 → 1600 |

### What CP1 receives

- Students have passed C programming (CSE-1121 and CSE-1122).
- They take object-oriented programming in C++ in the same semester.
- Many still struggle with nested loops and arrays. The first three weeks are planned for this.
- The C course gives 20 very easy Codeforces problems in its last four weeks. The list is in `C_Taster_20.md`. A student who did them arrives with a handle and has seen a verdict.

### What CP1 hands on

A student who passes CP1 brings these to Data Structures Lab:

1. The six habits (section 3).
2. Casework.
3. Counting with an array, a `map` or a `set`.
4. Sort, then one scan.
5. Greedy by exchange, with a reason why the choice is safe.
6. Prefix sums.
7. gcd, lcm and divisors up to √n.
8. A checked Codeforces handle with a solve history.

### What CP1 does not teach

Recursion, binary search, stack and queue as structures, the sieve, geometry, dynamic programming and graphs. Data Structures and Algorithms own these topics. CP1 does not use them, even when a problem's tag names them.

### STL in CP1

STL is a tool here, not a topic. The course uses only `vector`, `string`, `sort`, `map`, `set` and `pair`.

## 3 · The six habits

These are taught in week 1, before any algorithm. They are repeated every week.

| # | Habit | What it means |
|---|---|---|
| 1 | Early exit | Stop and print the answer as soon as the deciding condition is seen. |
| 2 | Accumulate while reading | Add, count or compare as each value is read. Store nothing you do not need. |
| 3 | Running max and min | Keep the best value so far in one pass. |
| 4 | `min` and `max` | Use `min` and `max` in place of a chain of `if`. |
| 5 | `long long` for sums | A sum or a product can pass 2 × 10⁹. Use `long long`. |
| 6 | 1-indexing and sentinels | Index from 1 when the problem does. Put a safe value at the edge so the loop needs no special case. |

The habits come from a reading of 384 accepted solutions at 800–1000.

## 4 · The weekly grid

| Wk | Topic | Ladder rating | Thursday | Notes |
|---|---|---|---|---|
| 1 | Reading a problem, input and output, overflow, the six habits | 800 | Contest 1 | Handle check. How to read a verdict |
| 2 | Casework and early exit | 800 | Contest 2 | Casework is one problem in three at this level |
| 3 | Brute force enumeration: fix one variable, loop the other | 800, 900 | Contest 3 | Read the limits first |
| 4 | Frequency counting: array as a counter, `map`, `set` | 900 | Contest 4 | |
| 5 | Sorting then one scan; custom comparators; `pair` | 900 | Contest 5 | |
| 6 | Greedy by exchange | 900 | Contest 6 | Say why the greedy choice is safe. **Viva 1** |
| 7 | Number theory 1: divisibility, gcd and lcm, primes and divisors to √n | 900 | Contest 7 | Two of the home problems are number theory |
| 8 | Debugging and stress testing | 900, 1000 | **Mid contest** | 900, 900, 1000. Lighter home list |
| 9 | Simulation, run-length encoding, string scanning | 1000 | Contest 8 | |
| 10 | Constructive patterns | 1000 | Contest 9 | |
| 11 | Parity and invariants. Number theory 2: modular arithmetic | 1000 | Contest 10 | Two of the home problems are number theory |
| 12 | Prefix sums and precomputation | 1000 | Contest 11 | **Viva 2** |
| 13 | Two pointers and the sliding window | 1000 | Contest 12 | |
| 14 | Bits and subsets; working backwards | 1000, a few 1100 | Contest 13 | |
| 15 | Revision and contest strategy | 900, 1000, 1100 | **Final contest** | 900, 1000, 1000, 1100 |

The weekly sheets are in `weeks/W01.md` … `weeks/W15.md`. The contest sheets are in `contests/C01.md` … `contests/C15.md`.

## 5 · The week, hour by hour

Jamil expects about **8 hours of practice a week**. The contest is inside the 8 hours.

| When | What | Hours |
|---|---|---|
| Class day | The 2-hour class. The teacher shows the topic and 2–3 worked ideas. One class task is marked on the spot. | 2 |
| Thursday | The 2-hour practice contest, run by the teaching assistant. | 2 |
| Other days | The home list. About 12 problems. | 4 |
| Sunday night | The Core list for the week closes. | |
| Monday | The running total of marks is published. | |

### The 16 problems

| | Contest | Home | Total |
|---|---|---|---|
| **Core** | 4 | 6 | 10 |
| **Extra** | 0 | 6 | 6 |
| Total | 4 | 12 | 16 |

- All 12 home problems are from the Codeforces ladder, at the week's rating.
- In weeks 7 and 11, two of the home problems are number theory problems.
- The lower-rated problems are in the Core.
- **Week 8:** the home list is 8 problems (4 Core, 4 Extra). All are revision. The Thursday slot is the mid contest.
- **Week 15:** the home list is 8 problems. The Thursday slot is the final contest.

### Floor and Full

- **Floor** = the Core every week. This is what a passing student does.
- **Full** = all 16 every week. This is what an A+ student does.
- The pathway brief states Floor = 150 and Full = 240. With the lighter weeks 8 and 15 the true count for CP1 is a little lower. See section 10, point 6.

## 6 · How Thursday works

- The teaching assistant runs a 2-hour contest every Thursday. It is supervised.
- The contest has 4 problems, easiest first. All 4 are Core problems.
- A student should solve **at least 3**.
- The teaching assistant helps a student who is stuck. The rules for hints are in `contests/TA_Guide.md`.
- A contest problem that is not solved on Thursday can still be solved at home before Sunday night. It then counts for the weekly Core list. It does not change the Thursday mark.
- There are 13 practice contests: weeks 1–7 and weeks 9–14. Week 8 is the mid contest. Week 15 is the final contest.

## 7 · Marks (proposed) **[Approval]**

The department pattern is CIE 70 (attendance 10 + continuous 60) and final 30.

| Component | Marks | When | Basis |
|---|---|---|---|
| Attendance | 10 | all term | Department rule |
| Thursday contests | 20 | 13 contests, best 10 count, 2 each | 1 mark for solving one problem. 2 marks for solving three. Supervised |
| Weekly Core list | 15 | 1 a week | Read from the Codeforces handle on Sunday night. All or nothing for the week |
| Viva on your own code | 10 | weeks 6 and 12 | Explain two of your own solves. A solve you cannot explain is struck, with that week's mark |
| Mid contest | 15 | week 8 | Three problems: 900, 900, 1000 |
| Final contest | 30 | week 15 | Four problems: 900, 1000, 1000, 1100 |
| **Total** | **100** | | |

How the 100 maps to the department pattern:

| Department head | Marks | Made of |
|---|---|---|
| Attendance | 10 | Attendance |
| Continuous assessment | 60 | Thursday contests 20 + Weekly Core list 15 + Viva 10 + Mid contest 15 |
| Final | 30 | Final contest |

Notes on each component:

- **Thursday contests.** Solving two problems earns 1 mark, the same as solving one. The best 10 of 13 count, so a student can miss three contests without loss.
- **Weekly Core list.** The mark is 1 if every Core problem of the week shows "Accepted" on the student's handle by Sunday night. It is 0 otherwise. There is no part mark.
- **Viva.** The teacher picks two problems the student has solved. The student explains the idea and the code. Each viva carries 5 marks (proposed; the frame gives only the total of 10).
- **Extra problems earn no marks.** They are what an A+ student does. They show on the tracker.

## 8 · Rules, printed in week 1

1. An exam that is not sat scores zero.
2. There is one make-up sitting, in week 15. It needs a certificate.
3. One Codeforces handle for each student. The handle is checked in week 1. It is never changed.
4. The running total is published every Monday.
5. A mark can be disputed only in the week it is published.
6. A solve that the student cannot explain in the viva is struck. The Core mark of that week is struck with it.
7. Extra problems earn no marks.
8. Code is written in C++17. Copying code from another person or from a tool is treated as a solve the student cannot explain.

## 9 · Files of the course

| File | What it is | Written by |
|---|---|---|
| `00_Course_Plan.md` | This file | lead |
| `Lab_Manual.md` | Course front matter in the department's order | lead |
| `C_Taster_20.md` | 20 very easy problems for the last four weeks of the C course | lead |
| `weeks/Wnn.md`, `weeks/Wnn.json` | The weekly sheet and its home list as data | week sessions |
| `contests/Cnn.md`, `contests/Cnn.json` | The Thursday contest of week nn | contests session |
| `contests/TA_Guide.md` | How the teaching assistant runs Thursday | contests session |
| `Exam_Bank.md` | Spare mid and final sets, and a one-page revision sheet | week 15 session |

## 10 · What needs a decision or the department's approval

1. **[Approval] The marks split.** The 60 continuous marks are divided into four parts in section 7. The department must accept this division.
2. **[Approval] The final as a contest.** The 30-mark final is a supervised 4-problem contest on a judge, not a written exam. The department must accept this form.
3. **[Approval] A teaching assistant every Thursday.** The plan needs a teaching assistant and a lab for 2 hours every Thursday, outside the 2 class hours of a 1-credit course.
4. **[Approval] Marks read from Codeforces.** 15 marks depend on a public website. If the site is down on Sunday night, the reading is taken on Monday morning (proposed).
5. **[Approval] The topics.** The grid drops recursion, binary search and the sieve from CP1 and gives them to later courses. If the approved syllabus of CSE-1230 lists them, the syllabus needs a change. The approved syllabus was not checked while writing this file.
6. **[Jamil] The true Floor and Full.** With 13 normal weeks (16 each), week 8 (8 home + 3 mid) and week 15 (8 home + 4 final), Full is 208 + 11 + 12 = **231**, not 240. Floor is 130 + (4 + 3) + (week 15 Core) and is about **145**, not 150. Either accept the lower numbers or add problems to weeks 8 and 15.
7. **[Jamil] The Core mark in weeks 8 and 15.** The frame gives 1 Core mark a week for 15 weeks. In week 8 the Core is 4 home problems. In week 15 the frame gives 8 home problems but no Core and Extra split, and the Sunday reading falls after the final contest. Proposed: week 8 Core = the 4 Core home problems; week 15 Core = 4 of the 8, read on the night before the final contest.
8. **[Jamil] Viva split.** 5 + 5 is proposed. Also decide what "struck with that week's mark" means when the solve is from an earlier week: the proposal is that the Core mark of the week the problem belongs to is removed.
9. **[Jamil] The mid has 3 problems.** The contests session is told to write 4 problems for every contest file. `contests/C08` and the frame's "900, 900, 1000" may disagree. Check C08 and C15 against the frame.
11. **[Jamil] Marks inside the mid and the final.** The frame gives the totals (15 and 30) and the ratings. It does not say how many marks each problem carries, or whether a part-solved problem earns anything. Proposed: mid 5 + 5 + 5; final 6 + 8 + 8 + 8; a problem scores only when the judge says "Accepted".
10. **[Jamil] The make-up sitting.** It is in week 15, the same week as the final contest. Decide the day, and whether it can replace the final itself.

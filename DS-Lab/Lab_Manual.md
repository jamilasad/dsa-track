# CSE-2322 Data Structures Lab — Lab Manual (front matter)

Status: draft. Items marked **[Dept]** need the department's approval. Items marked **[Check]** were written without the official syllabus text open and must be checked against it.

## 1 · Course identity

| | |
|---|---|
| Course code | CSE-2322 |
| Course title | Data Structures Lab |
| Credit | 1 |
| Contact hours | 2 hours a week, 15 weeks |
| Semester | 3 |
| Theory course it follows | CSE-2321 Data Structures |
| Course before it | CSE-1230 Competitive Programming 1 |
| Course after it | CSE-2422 Computer Algorithms Lab |
| Language | C++17 |
| Extra session | A 2-hour practice contest every Thursday, run by a teaching assistant **[Dept]** |

## 2 · Rationale

A program is only as good as the way it stores its data. The theory course explains each data structure. This lab makes the student build each one by hand and then use it to solve problems.

The lab has two tracks that run side by side.

- **The structure track.** Each week the student writes one structure in C++ as a small class: array, linked list, stack, queue, binary search tree, heap, hash table. The library version is used only after the student's own version works.
- **The problem track.** Each week the student solves problems on outside judges. The Codeforces ladder moves the student from the 1000 level to the 1100 level. LeetCode Easy problems give practice on the week's structure.

The lab is the second step of a four-course ladder. The aim of the ladder is that a student can solve a Codeforces 1400 problem and pass a technical interview.

## 3 · Objectives

By the end of the lab the course aims to:

1. Make the student able to build the linear structures by hand: array, linked list, stack and queue.
2. Make the student able to build the non-linear structures by hand: binary search tree, heap and hash table.
3. Teach the student to write a recursive function and trace it on the call stack.
4. Teach the student to sort and to search, and to write a binary search with correct bounds.
5. Teach the student to choose a structure for a problem and to give its cost in big-O.
6. Build a weekly habit of problem solving, to the Codeforces 1100 level.
7. Give the student one experience of building a small application with several structures.

## 4 · Course learning outcomes

### 4.1 · The CLOs in the current syllabus

These three are copied from the older teaching plan, which took them from the syllabus. **[Check]** the wording against the syllabus.

| CLO | Statement | Bloom level | Weight |
|---|---|---|---|
| CLO1 | Apply the basic concepts of linear data structures for solving different problems | C3 Apply | 50% |
| CLO2 | Apply the basic concepts of non-linear data structures for manipulating hierarchical and connected data | C3 Apply | 30% |
| CLO3 | Develop an application addressing several data structures (PLO5) | C3 Apply | 20% |

### 4.2 · Proposed CLOs **[Dept]**

The three CLOs above stay. The proposal makes each one easier to measure, and adds a fourth for the problem track. A change of CLO wording or weight needs the department's approval. Until then the lab reports against 4.1.

| CLO | Proposed statement | Bloom level | Weeks | Measured by |
|---|---|---|---|---|
| CLO1 | Implement the linear data structures (array, linked list, stack, queue) in C++ and apply them to solve problems | C3 Apply | 1–6, 8, 10 | Lab Test 1, Lab Test 2, mid lab exam, viva round 1 |
| CLO2 | Implement the non-linear data structures (binary search tree, heap, hash table) and apply them to hierarchical and keyed data | C3 Apply | 13–15 | Final practical, viva round 2, project |
| CLO3 | Develop a small application that combines several data structures, at least one of them non-linear, and present it | C6 Create | 8–14 | Project: demonstration, report, questions |
| CLO4 | Analyse a problem, choose a suitable structure or technique (recursion, sorting, binary search), and state its time cost | C4 Analyse | 1, 9, 11, 12, all contests | Thursday contests, weekly Core list |

Notes on the proposal:

- CLO3 is "Develop an application". On Bloom's scale that is Create (C6). The older plan records it as C3. **[Dept]** to choose.
- CLO2 is the weak point. Only three weeks carry it, and they are the last three. The project rule "at least one non-linear structure" is there to give CLO2 a second measurement.
- CLO4 is new. Without it, 24 of the 100 marks (contests and Core list) have no CLO of their own. If the department does not accept a fourth CLO, map those marks to CLO1.

### 4.3 · Marks by CLO (proposed)

| Component | Marks | CLO |
|---|---|---|
| Attendance | 10 | — |
| Thursday contests | 12 | CLO4 |
| Weekly Core list | 12 | CLO4 |
| Lab Test 1 — arrays and strings | 4 | CLO1 |
| Lab Test 2 — stack, queue, recursion | 4 | CLO1 |
| Viva round 1 (week 6) | 4 | CLO1 |
| Viva round 2 (week 13) | 4 | CLO2 |
| Mid lab exam | 15 | CLO1 |
| Project | 20 | CLO3, with CLO2 |
| Final practical | 15 | CLO2, with CLO1 |
| **Total** | **100** | |

## 5 · Content by week

| Wk | Topic | The student builds or does | Ladder | Assessment |
|---|---|---|---|---|
| 1 | Complexity, timing, and what a loop costs | Counts loop runs. Times a program at three sizes. Registers judge handles | 1000 | Handle check |
| 2 | How numbers are stored: ints, floats, and why `==` lies | Prints bit patterns. Writes a float comparison with an epsilon | 1000 | |
| 3 | One-dimensional arrays | Traverse, insert, delete, linear search, bubble sort | 1000 | |
| 4 | Two-dimensional arrays, row-major order, strings | Matrix traversal, transpose, address by row-major order, basic string work | 1000 | Lab Test 1 |
| 5 | Linked list 1 | Node and pointer. Create, display, search | 1100 | |
| 6 | Linked list 2 | Insert, delete, reverse, merge. The two-way list | 1100 | Viva round 1 |
| 7 | Mid lab exam. No new topic | Revision list of 8 | 1100 | Mid lab exam |
| 8 | Stack | Stack on an array and on a linked list. Bracket matching. Postfix evaluation | 1100 | |
| 9 | Recursion and the call stack | Traces calls as stack frames. Factorial, Fibonacci, Tower of Hanoi | 1100 | |
| 10 | Queue, circular queue, deque, priority queue | Circular queue correct when empty and full. Deque. Priority queue on an array | 1100 + 1200–1300 | Lab Test 2 |
| 11 | Sorting | Insertion, selection, counting and radix sort, each with a counter | 1100 + 1200–1300 | |
| 12 | Searching | Binary search. Lower and upper bound by hand. Search on the answer | 1100 + 1200–1300 | |
| 13 | Trees and binary search trees | BST insert, search, delete. Three traversals | 1100 + 1200–1300 | Viva round 2 |
| 14 | Heaps, heapsort and the priority queue | Max-heap in an array. Delete the maximum. Heapsort | 1100 + 1200–1300 | Project demonstration |
| 15 | Hashing and collision handling; the trie if time allows | Hash table with linear probing and with chaining | 1100 + 1200–1300 | Final practical |

Each week also has a Thursday contest of 3 problems and a home list. A normal week has 16 problems: Core 10 and Extra 6. Full detail is in `weeks/Wnn.md` and `contests/Cnn.md`.

Graphs are not in this lab. **[Check]** If the syllabus lists graph traversal for the lab, it must be added or formally moved to CSE-2422.

## 6 · Assessment

### 6.1 · Table

| Syllabus head | Component | Marks | When |
|---|---|---|---|
| Attendance | Attendance | 10 | all term |
| Assignment and lab test (40) | Thursday contests | 12 | 12 contests, best 10, about 1.2 each |
| | Weekly Core list | 12 | 1 a week for 12 working weeks, read on Sunday night |
| | Lab Test 1 — arrays and strings | 4 | week 4 |
| | Lab Test 2 — stack, queue, recursion | 4 | week 10 |
| | Viva on your own code | 8 | weeks 6 and 13, 4 each |
| Mid lab | Mid lab exam | 15 | week 7 |
| Project | Project | 20 | demonstrated in week 14 |
| Final | Final practical | 15 | week 15 |
| | **Total** | **100** | |

### 6.2 · Notes

- The syllabus table's column heading gives "Assignment/Lab test" as 10. Its totals row gives 40. This manual uses 40. **[Dept]** to confirm.
- The older workbook used project 15 and final 20. The syllabus says project 20 and final 15. This manual follows the syllabus.
- The split of the 40 marks into five parts is this plan's proposal. **[Dept]**
- Lab tests, the mid lab exam and the final practical are done on the lab machine, closed book, with hand-written tasks. No judge is needed. The sets are in `Exam_Bank.md`.
- Proposed lengths: lab test 40 minutes, mid lab exam 60 minutes, final practical 90 minutes. The 60 and 90 come from the older teaching plan.
- The viva: the teacher opens one of the student's own accepted solutions, asks the student to explain it, and asks for one small change.

### 6.3 · Project

- Groups of 2 or 3, formed by week 8. **[Decide]** the group size.
- A small application that uses several data structures. At least one must be non-linear (tree, heap or hash table).
- The structures are the student's own code, not STL.
- Week 14: demonstration, a short report, and questions to each member.
- Proposed split of the 20 marks: working program 8, correct use of structures 6, report 3, answers to questions 3. **[Decide]**

## 7 · Lab rules

1. Bring the lab notebook and your judge handles every week.
2. Write the structure yourself before using the STL version.
3. C++17 only. No macros.
4. The class task is marked in the lab, on the spot. It is not accepted later.
5. You must be able to explain every line you submit.
6. Copied code gets zero for both students.
7. The week closes on Sunday night.

## 8 · Books and judges

### 8.1 · Books **[Check]**

I did not have the syllabus book list open. These are the standard books for this course. Replace this list with the syllabus list.

| Use | Book |
|---|---|
| Text | Seymour Lipschutz, *Data Structures* (Schaum's Outlines), McGraw-Hill |
| Reference | Mark Allen Weiss, *Data Structures and Algorithm Analysis in C++*, Pearson |
| Reference | Cormen, Leiserson, Rivest and Stein, *Introduction to Algorithms*, MIT Press |
| Reference | Reema Thareja, *Data Structures Using C*, Oxford University Press |

### 8.2 · Course material

- The CSE-2321 theory lessons on the course site (arrays, linked lists, stacks, queues, recursion, sorting, searching, trees, heaps).
- The weekly sheets `weeks/W01.md` … `weeks/W15.md`.
- The contest sheets `contests/C01.md` … `contests/C15.md` and `contests/TA_Guide.md`.
- `Exam_Bank.md`.

### 8.3 · Judges

| Judge | Used for |
|---|---|
| Codeforces | The rating ladder (1000, 1100, and 1200–1300 problems that need a structure) |
| VJudge | Hosting the Thursday contest |
| LeetCode | Topic practice, almost all Easy, about 55 in the semester |
| Codeforces group (Assiut sheets), HackerRank, Codeforces EDU | A few kept tasks from the older workbook. See `Workbook_Cut.md` |
| None (hand-marked) | The class task, the lab tests, the mid lab exam, the final practical |

## 9 · Needs the department's approval

1. Assignment and lab test = 40 marks, and its split into contests 12, Core list 12, lab tests 8, viva 8.
2. A Thursday contest outside the 2 credit hours, with a TA and a lab room.
3. Marks for work done on outside judges.
4. The proposed CLO wording, the fourth CLO, and the Bloom level of CLO3.
5. Heaps in their own week (14) and hashing in week 15.
6. Mid lab exam in week 7.
7. The book list.

# CSE-2422 · Computer Algorithms Lab — Mock Interview Guide

**Week 14 · 10 marks (mock interview and viva) · covers weeks 1 to 13**

This guide is for the teacher and the interviewers. Section 7 is the page for students. The format and the mark split are a proposal. Points for the course teacher are marked **[Decide]**.

---

## 1 · What the interview is for

A technical interview asks two things. Can you write a known algorithm on the spot? Can you explain why it works and what it costs? The interview tests both. Each student gets one **pair** of questions:

- **Implement:** write one small algorithm from a blank file. No library version of it.
- **Explain:** answer one question aloud about a different algorithm. No code.

The student also answers one short viva question about a file in their own `own` folder.

---

## 2 · Format

| Step | Minutes | What happens |
|---|---:|---|
| Draw | 1 | The student draws a pair number, 1 to 10. |
| Implement | 7 | The student writes the code on a lab machine or on paper. The student talks while writing. |
| Explain | 3 | The interviewer asks the explain question and one follow-up. |
| Viva | 1 | The interviewer opens one file from the student's `own` folder and asks about one line. |
| **Total** | **12** | |

- One interviewer can see 5 students in an hour, so 10 students in the 2-hour class.
- A whole section does not fit in one class with one interviewer. Options **[Decide]**:
  1. The teacher and the teaching assistants interview in parallel during the week 14 class.
  2. The interviews are spread over the week 14 class and the Thursday slot. The week 14 contest then runs for the students who are waiting.
  3. Students write the implement part together in the first 20 minutes of the class. Then each student has a 5-minute explain and viva. This is the fastest. It is less like a real interview.
- The week 14 class task (string matching) still has to be taught. With option 1 or 2 the teacher gives the first 40 minutes to it. **[Decide]**
- A student who draws a pair may not swap it.
- The 10 pairs are given to the students in week 12. The interview is not a surprise. The student must be able to do all ten.

---

## 3 · Marks

| Part | Marks | How |
|---|---:|---|
| Implement | 5 | 2 for the main idea in code. 2 for correct code on the interviewer's small test. 1 for stating the time cost correctly. |
| Explain | 3 | 1 for each marking point given in section 4, up to 3. |
| Viva on the `own` folder | 2 | 1 if the folder has the files of weeks 1–13. 1 if the student explains the line asked. |
| **Total** | **10** | |

Rules for the interviewer:

- Do not give a hint in the implement part. If the student is stuck for 2 minutes, say "tell me the idea in words" and mark the idea only.
- Small syntax slips do not lose marks on paper. Wrong logic does.
- Ask the follow-up even when the first answer is perfect.
- Write the mark and one line of feedback on the sheet in section 6 before the next student comes in.

---

## 4 · The ten pairs

Each pair has an implement task from one week and an explain question from another week.

### Pair 1

**Implement (week 2):** write `merge(a, lo, mid, hi)`. The halves `a[lo..mid]` and `a[mid+1..hi]` are sorted. Make `a[lo..hi]` sorted.
Look for: a temporary array; two indexes; the leftover part is copied; `<=` so that equal items keep their order. Cost O(n).

**Explain (week 2):** what is the worst case of quicksort, and why do we pick the pivot at random?
Marking points: (1) worst case is O(n^2), when every split is 0 and n−1; (2) with a fixed pivot, sorted input causes it; (3) a random pivot gives O(n log n) expected time on every input.
Follow-up: is merge sort or quicksort stable?

### Pair 2

**Implement (week 3):** write `siftDown(a, n, i)` for a max-heap in an array, and `buildHeap(a, n)` that uses it.
Look for: children at `2i+1` and `2i+2`; swap with the larger child; repeat until no swap; `buildHeap` runs from `n/2 − 1` down to 0.

**Explain (week 6):** how does Huffman coding build its tree, and why can no code be the start of another code?
Marking points: (1) take the two smallest frequencies, join them under a new node, put the sum back, repeat; (2) a min-heap gives the two smallest, so the cost is O(n log n); (3) every character is a leaf, so no code is a prefix of another.
Follow-up: which character gets the shortest code?

### Pair 3

**Implement (week 4):** write a stable counting sort for an array of integers from 0 to k.
Look for: count array; prefix sums; fill the output from right to left. Cost O(n + k).

**Explain (week 3):** why does `buildHeap` cost O(n) and not O(n log n)?
Marking points: (1) `siftDown` costs the height of the node, not log n; (2) half of the nodes are leaves and cost nothing, a quarter cost 1, and so on; (3) the sum is at most a constant times n.
Follow-up: what does heapsort cost in total, and does it need extra memory?

### Pair 4

**Implement (week 5):** activity selection. Given n activities with start and finish times, print the largest number that do not overlap.
Look for: sort by finish time; keep the last finish time; take an activity if its start is not before it. Cost O(n log n).

**Explain (week 4):** radix sort uses counting sort for each digit. Why must that counting sort be stable?
Marking points: (1) radix sort goes from the last digit to the first; (2) when two numbers have the same current digit, their order from the earlier digits must be kept; (3) a correct small example, or a correct statement that an unstable sort breaks the earlier order.
Follow-up: what is the cost of radix sort on n numbers of d digits?

### Pair 5

**Implement (week 7):** coin change. Given coin values and an amount, print the smallest number of coins that make the amount, or −1. Use a table.
Look for: `dp[0] = 0`; other entries start as "infinite"; `dp[x] = min(dp[x − c] + 1)`; the −1 case. Cost O(amount × coins).

**Explain (week 5):** why is it correct to sort activities by finish time? Show that sorting by start time is wrong.
Marking points: (1) the activity that finishes first leaves the most room for the rest; (2) exchange argument: in any best answer, the first activity can be replaced by the one that finishes first, and the answer is still valid and no smaller; (3) a counterexample for start time, such as one long activity that starts first and covers two short ones.
Follow-up: does greedy work for 0/1 knapsack? Give an example.

### Pair 6

**Implement (week 8):** print the length of the longest common subsequence of two strings.
Look for: table of size (n+1) × (m+1); row 0 and column 0 are 0; equal characters give diagonal + 1; else the larger of up and left. Cost O(nm).

**Explain (week 7):** coins are 1, 3 and 4 and the amount is 6. What does greedy give? What is the best answer? What does this say about greedy and DP?
Marking points: (1) greedy takes 4 + 1 + 1, three coins; (2) the best is 3 + 3, two coins; (3) greedy keeps one choice, DP tries every last coin and reuses the answers of smaller amounts.
Follow-up: what is the difference between memoisation and tabulation?

### Pair 7

**Implement (week 9):** given an undirected graph with n nodes and m edges, print the smallest number of edges from node 1 to every node, or −1.
Look for: adjacency list; `dist` filled with −1; a queue; a node's distance is set once, when it is first seen. Cost O(n + m).

**Explain (week 8):** after the LCS table is filled, how do you print the subsequence itself?
Marking points: (1) start at the bottom-right cell; (2) if the two characters are equal, take the character and move diagonally; (3) else move to the larger of up and left; the result comes out reversed.
Follow-up: what does matrix chain multiplication's `dp[i][j]` mean?

### Pair 8

**Implement (week 10):** write union-find: `find(x)` with path compression and `unite(a, b)` that returns false if `a` and `b` are already together.
Look for: `parent[x] = x` at the start; `find` sets `parent[x]` to the root; `unite` joins roots, not the nodes themselves. Union by size is a bonus, not required.

**Explain (week 9):** why does BFS give the shortest path in an unweighted graph, and why does DFS not?
Marking points: (1) BFS visits nodes in order of distance: all at distance 1, then all at distance 2; (2) so the first time a node is seen is by a shortest path; (3) DFS follows one path deep and can reach a node by a long path first.
Follow-up: which one would you use to count connected components?

### Pair 9

**Implement (week 11):** Dijkstra. Given a directed graph with non-negative weights, print the shortest distance from node 1 to every node. `priority_queue` is allowed.
Look for: `dist` as `long long`, filled with a large value; a min-heap of (distance, node); skip a popped entry that is out of date; relax each edge. Cost O((n + m) log n).

**Explain (week 10):** how does Kruskal build a minimum spanning tree, and how does it know that an edge makes a cycle?
Marking points: (1) sort the edges by weight; (2) take an edge if its two ends are in different sets, using union-find; (3) stop after n − 1 edges; the cost is O(m log m) from the sort.
Follow-up: what is the difference between Kruskal and Prim?

### Pair 10

**Implement (week 10):** topological sort with in-degrees (Kahn's method). Print one valid order, or say that the graph has a cycle.
Look for: in-degree count; queue of nodes with in-degree 0; lower the in-degree of each neighbour; a cycle exists if fewer than n nodes are printed. Cost O(n + m).

**Explain (week 11):** why can Dijkstra give a wrong answer with a negative edge? What do we use then?
Marking points: (1) Dijkstra treats a popped node as final, and a negative edge can make it smaller later; (2) Bellman-Ford relaxes every edge n − 1 times, cost O(nm); (3) one more round that still improves a distance shows a negative cycle.
Follow-up: which algorithm gives shortest paths between all pairs, and what does it cost?

### Spare explain questions

Use one of these if a student has heard the question from a friend that day.

- Week 1: when is insertion sort fast? (Nearly sorted input. It costs O(n + number of inversions).)
- Week 12: in Floyd-Warshall, which loop is the outer one and why? (The middle node k. After round k, `d[i][j]` is the best path that uses only the first k nodes in between.)
- Week 12: what does the sign of the cross product of AB and AC tell you? (Left turn, right turn, or the three points are on one line.)
- Week 13: after sorting by angle, when does Graham scan pop a point from its stack? (When the last two points and the new point do not make a left turn.)

Geometry is only in the spare list. This is on purpose: week 13 is an open question.

---

## 5 · Before the day

| When | Who | What |
|---|---|---|
| Week 12 | teacher | Give the students section 7 and the list of the ten implement tasks and ten explain questions (without the marking points). |
| Week 13 | teacher | Choose the format option of section 2. Post the time slots. |
| Week 13 | teacher and TAs | Agree on the marking by marking one volunteer together. |
| Week 14 | each interviewer | Bring ten numbered cards, this guide, a small test input for each implement task, and the mark sheets. |

The small test inputs are not written in this guide. Each interviewer should prepare one input of about 6 items for each implement task, with the answer worked by hand.

---

## 6 · Mark sheet (one line per student)

| Student ID | Pair | Implement /5 | Explain /3 | Viva /2 | Total /10 | One line of feedback |
|---|---:|---:|---:|---:|---:|---|
| | | | | | | |

Write the student ID only. Do not write names on a sheet that leaves the room.

---

## 7 · For the student

- In week 14 you have a 12-minute interview. It carries 10 marks.
- You draw one number. You write one small algorithm from a blank file in 7 minutes. Then you answer one question aloud about a different algorithm.
- You know the ten tasks and the ten questions from week 12. Practise all ten.
- Talk while you write. Say what each part of the code does.
- When you finish, say the time cost without being asked.
- If you are stuck, say your idea in words. An idea earns marks. Silence earns none.
- Bring your `own` folder with one file for each task of weeks 1 to 13. The interviewer will open one file and ask about one line.
- Practise with a friend. One writes, one asks "why?" at every step. Then change places.

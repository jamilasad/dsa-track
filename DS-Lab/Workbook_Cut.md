# CSE-2322 — Workbook cut

Which rows of the older workbook stay as `own` tasks, week by week, and why the rest go.

Workbook: `03 Problem Sets/CSE-2322_Problem_Set_14Week.xlsx`, sheet `Weekly Plan`. Row numbers below are the `#` column of that sheet.

Status: this is the lead session's recommendation. The weekly sessions wrote their sheets at the same time and could not read this file first. **Where a weekly sheet (`weeks/Wnn.json`) and this file disagree, the two must be reconciled by Jamil or the coordinator.** I did not check the weekly sheets against this list.

## 1 · What the workbook holds

| Kind of row | Rows | What happens in this build |
|---|---|---|
| LeetCode (tier T0 and T2) | 76 | Replaced by `_shared/pools/DS-Lab/leetcode_pool.csv`. Not judged here. |
| Hand-marked lab task (tier T1) | 14 | **All 14 kept.** Most are split into smaller tasks. |
| Assiut sheets, the HackerRank contests, Codeforces EDU (T0, one T2) | 99 | **21 kept, 78 go.** |
| **Total** | **189** | **35 non-LeetCode rows kept** |

The new week has 4 `own` slots (3 Core, 1 Extra). 14 teaching weeks × 4 = 56 slots. The kept rows fill 53 of them, because the large T1 tasks are split. 3 slots need a new hand-written task. Week 7 is revision and takes no new task.

## 2 · The rule used

1. **Keep every T1 task.** They are the only tasks where the student builds the structure by hand. This is the centre of the lab.
2. **Split a T1 task that holds several jobs.** One job, one slot. A student can then finish a slot in one sitting.
3. **Keep a T0 row only if it trains the week's own topic** and nothing in the new list does the same job. Examples: array insertion and deletion, row-major order, float comparison.
4. **Drop warm-up rows.** Input and output, simple loops and the 800-level Codeforces classics now belong to CP1.
5. **Drop a row when its place is taken** by the Codeforces ladder, the Thursday contest or a LeetCode Easy.

## 3 · Kept rows, by week

"Split" means one workbook row becomes more than one slot. The Core/Extra column is a proposal.

### Week 1 — Complexity, timing, what a loop costs

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 27 | T1: one pass over n integers (largest, smallest, average, count of even). Count loop runs. Time it at n = 10^3, 10^4, 10^5 | The only task that measures cost |
| 2 | Core | 21 | Assiut Sheet B-F · Multiplication table | Tagged complexity in the workbook |
| 3 | Core | 22 | Assiut Sheet B-R · Sequence of Numbers and Sum | Loop practice with a count |
| 4 | Extra | 23 | Assiut Sheet B-U · Some Sums | Same, a little longer |

### Week 2 — How numbers are stored

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 43 | T1, part 1: print the bit pattern of an int, a char, a float, a double; show a negative int | The topic of the week |
| 2 | Core | 43 | T1, part 2: write `equal(double a, double b)` with an epsilon; show one case where `==` is wrong | The topic of the week |
| 3 | Core | 36 | Assiut Sheet A-Z · Hard Compare | Float and precision |
| 4 | Extra | 39 | HackerRank SL 26 · Binary Conversion | Number to binary by hand |

Also kept as a spare: row 33, Assiut Sheet A-U · Float or int.

### Week 3 — One-dimensional arrays

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 59 | T1, part 1: insert at position K and delete by index; print how many elements moved | Syllabus operation |
| 2 | Core | 59 | T1, part 2: bubble sort; print the array after every pass | Syllabus operation |
| 3 | Core | 55 | HackerRank SL 112 · Array Insertion | Judge check for slot 1 |
| 4 | Extra | 56 | HackerRank SL 113 · Deletion by index in Array | Judge check for slot 1 |

Also kept as a spare: row 53, SL 94 · Searching (linear search).

### Week 4 — Two-dimensional arrays, row-major order, strings

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 75 | T1: `isPalindrome(int row[], int m)` on a row, then try it on a column; then transpose and matrix addition | Shows why a row and a column are not the same in memory |
| 2 | Core | 72 | HackerRank SL 145 · Row Major Order | Syllabus topic. Not on Codeforces or LeetCode |
| 3 | Core | 64 | HackerRank SL 152 · Transpose Matrix | Basic 2-D traversal |
| 4 | Extra | 74 | Assiut Sheet D-I · Palindrome | The string part of the week |

### Week 5 — Linked list 1

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 84 | T1, part 1: create a linked list of n nodes and display it | Build by hand |
| 2 | Core | 84 | T1, part 2: search the list; `insertFirst`, `insertLast` | Build by hand |
| 3 | Core | 84 | T1, part 3: `insertAt`, `deleteFirst`, `deleteAt` | Build by hand |
| 4 | Extra | 77 | Assiut Sheet D-F · Way Too Long Words | One string task, kept from the String Bank weeks |

### Week 6 — Linked list 2

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 95 | T1, part 1: reverse a singly linked list in place | Build by hand. Asked in past exams |
| 2 | Core | 95 | T1, part 2: build a two-way list of n nodes and display it both ways | Build by hand |
| 3 | Core | 95 | T1, part 3: insert and delete at both ends of the two-way list | Build by hand |
| 4 | Extra | 91 | Assiut Sheet D-M · Subsequence String | Two pointers on a string |

Also kept as a spare: row 92, Assiut Sheet D-P · Count Words.

### Week 7 — Mid lab exam

No new own task. The revision list re-uses tasks from weeks 3–6.

### Week 8 — Stack

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 107 | T1, part 1: `push` and `pop` on an array stack, with overflow and underflow checks | Build by hand |
| 2 | Core | 107 | T1, part 2: the same stack on a linked list | Build by hand |
| 3 | Core | 107 | T1, part 3: evaluate a postfix expression | Syllabus application |
| 4 | Extra | 107 | T1, part 4: infix to postfix; print the stack at every step | Syllabus application, harder |

### Week 9 — Recursion and the call stack

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 132 | T1: `int digits(int n)` by recursion, no loop; trace `digits(2026)` as stack frames | Trace first |
| 2 | Core | 133 | T1, part 1: factorial and Fibonacci, recursive and iterative; trace on paper first | Syllabus |
| 3 | Core | 114 | Assiut Sheet G-E · Base Conversion | Recursion that prints on the way back |
| 4 | Extra | 133 | T1, part 2: Tower of Hanoi for n disks | Syllabus, harder |

Also kept as a spare: row 129, Assiut Sheet G-R · Palindrome Array. The rest of Sheet G goes (see section 4).

### Week 10 — Queue, circular queue, deque, priority queue

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 142 | T1, part 1: circular queue, insert and delete, correct when empty and when full | Asked in every past final |
| 2 | Core | 142 | T1, part 2: priority queue on an array | Build by hand |
| 3 | Core | 142 | T1, part 3: deque with insert and delete at both ends | Build by hand |
| 4 | Extra | 142 | T1, part 4: priority queue on a linked list | Build by hand |

### Week 11 — Sorting

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 154 | T1, part 1: insertion sort and selection sort, each with a comparison counter | Build by hand |
| 2 | Core | 154 | T1, part 2: counting sort, stable, checked on (key, index) pairs | Build by hand |
| 3 | Core | 151 | Assiut group SL 143 · Frequency Array | The idea under counting sort |
| 4 | Extra | 154 | T1, part 3: radix sort built on the counting sort; a table of times at n = 10^3, 10^4, 10^5 | Build by hand |

Also kept as a spare: row 150, SL 128 · Sorting.

### Week 12 — Searching

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 166 | T1, part 1: `lower_bound` and `upper_bound` by hand, tested on arrays with duplicates | What this lab hands on |
| 2 | Core | 164 | Codeforces EDU · Binary Search, Step 1 | Judge check for slot 1 |
| 3 | Core | 166 | T1, part 2: one problem by binary search on the answer; write the yes/no test as a comment first | What this lab hands on |
| 4 | Extra | 167 | Codeforces EDU · Binary Search, Step 2 | Search on the answer, more practice |

### Week 13 — Trees and binary search trees

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 177 | T1, part 1: build a BST of n keys; print preorder, inorder, postorder | Build by hand |
| 2 | Core | 177 | T1, part 2: search the BST; delete a leaf and a node with one child | Build by hand |
| 3 | Core | — | **New task needed:** height of the tree and count of nodes, by recursion | Links week 9 to trees |
| 4 | Extra | 177 | T1, part 3: delete a node with two children | Build by hand, the hard case |

### Week 14 — Heaps, heapsort, priority queue

The workbook has no heap week. Row 177's second half is the heap task. It moves here.

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 177 | T1, part 4: build a max-heap of n keys in an array and display it | Build by hand |
| 2 | Core | 177 | T1, part 5: delete the maximum from the heap | Build by hand |
| 3 | Core | 177 | T1, part 6: heapsort | Build by hand |
| 4 | Extra | — | **New task needed:** a priority queue class on the heap; compare it with the week 10 array version | Closes the loop with week 10 |

### Week 15 — Hashing

Row 186 sits in week 14 of the workbook. It moves here.

| Slot | Tier | Row | Task | Why it stays |
|---|---|---|---|---|
| 1 | Core | 186 | T1, part 1: hash table, division method, linear probing | Build by hand |
| 2 | Core | 186 | T1, part 2: the same with separate chaining | Build by hand |
| 3 | Core | 186 | T1, part 3: quadratic probing; compare collision counts on the same keys | Build by hand |
| 4 | Extra | — | **New task needed:** trie with insert and search, if the class reached it; otherwise count distinct words with the student's own hash table | The trie is "if time allows" |

## 4 · Rows that go, and why

| Group | Rows (`#`) | Count | Why they go |
|---|---|---|---|
| String Bank, Assiut Sheet D | 1–15 | 15 | A self-paced list outside the weekly 16. Basic strings are CP1 work now. **Decision for Jamil**, see section 5 |
| Week 1 warm-ups, Assiut Sheets A, B, H | 16–20, 24–26 | 8 | Input, output and first loops. CP1 covers them. Rows 24–26 are 800-level Codeforces classics |
| Week 2, Assiut Sheets A, B, D, E | 31, 32, 34, 35, 37, 38, 40, 41, 42 | 9 | Character tests, primes and `getline`. CP1 material. Row 33 is a spare |
| Week 3, HackerRank and Assiut array drills | 46–51, 54, 57 | 8 | One-loop array drills. The 1000 ladder and LeetCode Easy now do this. Row 53 is a spare |
| Week 4, HackerRank matrix drills | 61–63, 65–67, 69–71, 73 | 10 | Ten drills of one skill. Three matrix tasks are enough |
| Weeks 5–6, Assiut Sheet D strings | 76, 78, 88–90 | 5 | They do not train linked lists. Row 92 is a spare |
| Week 9, Assiut Sheet G recursion | 111–113, 115–120, 122–128, 130, 131 | 18 | Twenty drills. Three of them plus the T1 tasks are enough. The rest stay as optional practice for a weak student. Row 129 is a spare |
| Week 10, Assiut Sheet H | 140, 141 | 2 | Array problems, not queue problems |
| Week 11, HackerRank sorts | 147–149 | 3 | "Sort an array" checks. The T1 task with a counter does more. Row 150 is a spare |
| **Total** | | **78** | |

Count check, run against the workbook: 35 kept + 78 gone = 113 non-LeetCode rows. 113 + 76 LeetCode rows = 189. No row is in both lists and none is missing.

## 5 · What Jamil must decide

1. **The String Bank (rows 1–15).** In the older workbook it was required by the end of week 6. This cut drops it. Keep it as unmarked optional practice, or move it to CP1?
2. **Spares.** Rows 33, 53, 92, 129 and 150 are kept as spares. They count among the 35. Use them or drop them.
3. **Three new tasks** must be written: weeks 13, 14 and 15, one each. The weekly sessions may have written their own.
4. **The HackerRank rows** (SL numbers) are in Jamil's own HackerRank contests. The tracker cannot read HackerRank. These rows need hand-marking, or a copy on VJudge.
5. **Assiut sheet rows** sit in a Codeforces group. A student must join the group to submit. Confirm the group is still open.
6. **Reconcile with the weekly sheets.** The weekly sessions chose their `own` tasks without this file.

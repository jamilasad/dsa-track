# DS-Lab · Weekly distribution

This file is built from the weekly JSON files. Do not edit it by hand.

Core = contest + home core.

| Week | Topic | Band | Contest | Home core | Home extra | Total | By kind | By rating |
|---:|---|---|---:|---:|---:|---:|---|---|
| 1 | Complexity, timing, and what a loop costs | 1000 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1000: 8, Easy: 4, own: 4 |
| 2 | How numbers are stored: ints, floats, and why == lies | 1000 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1000: 8, Easy: 4, own: 4 |
| 3 | One-dimensional arrays: traverse, insert, delete, search, bubble sort | 1000 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1000: 8, Easy: 4, own: 4 |
| 4 | Two-dimensional arrays, row-major order, strings | 1000 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1000: 8, Easy: 4, own: 4 |
| 5 | Linked list 1: pointers, nodes, traversal, search | 1100 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1100: 8, Easy: 4, own: 4 |
| 6 | Linked list 2: insert, delete, reverse, merge, the two-way list | 1100 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1100: 8, Easy: 3, Medium: 1, own: 4 |
| 7 | Mid lab exam and revision | 1100 | 3 | 4 | 4 | 11 | contest: 3, ladder: 4, own: 4 | 1100: 7, own: 4 |
| 8 | Stack: the ADT, bracket matching, postfix | 1100 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1100: 8, Easy: 3, Medium: 1, own: 4 |
| 9 | Recursion and the call stack | 1100 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1100: 8, Easy: 4, own: 4 |
| 10 | Queue, circular queue, deque, priority queue | 1100 + 1200-1300 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1100: 5, 1200: 3, Easy: 3, Medium: 1, own: 4 |
| 11 | Sorting: insertion, selection, counting and radix | 1100 + 1200-1300 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1100: 5, 1200: 3, Easy: 2, Medium: 2, own: 4 |
| 12 | Searching: binary search, lower and upper bound, search on the answer | 1100 + 1200-1300 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1100: 5, 1200: 3, Easy: 2, Medium: 2, own: 4 |
| 13 | Trees and binary search trees | 1100 + 1200-1300 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1100: 5, 1200: 3, Easy: 3, Medium: 1, own: 4 |
| 14 | Heaps, heapsort and the priority queue | 1100 + 1200-1300 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1100: 5, 1200: 3, Easy: 4, own: 4 |
| 15 | Hashing and collision handling; final practical | 1100-1300 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, own: 4 | 1100: 5, 1200: 3, Easy: 3, Medium: 1, own: 4 |
| **All** | | | 45 | 102 | 88 | 235 | contest: 45, ladder: 74, leetcode: 56, own: 60 | 1000: 32, 1100: 69, 1200: 18, Easy: 47, Medium: 9, own: 60 |

## Week 01 · Complexity, timing, and what a loop costs

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [732B · Cormen --- The Best Friend Of a Man](https://codeforces.com/problemset/problem/732/B) | 1000 | Fix violations at the latest possible position |
| 2 | core | contest | Codeforces | [2132C1 · The Cunning Seller (easy version)](https://codeforces.com/problemset/problem/2132/C1) | 1000 | tags: greedy, math (not checked) |
| 3 | core | contest | Codeforces | [2051C · Preparing for the Exam](https://codeforces.com/problemset/problem/2051/C) | 1000 | tags: constructive algorithms, implementation (not checked) |
| 4 | core | ladder | Codeforces | [1165B · Polycarp Training](https://codeforces.com/problemset/problem/1165/B) | 1000 | tags: data structures, greedy, sortings (not checked) |
| 5 | core | ladder | Codeforces | [610A · Pasha and Stick](https://codeforces.com/problemset/problem/610/A) | 1000 | tags: combinatorics, math (not checked) |
| 6 | core | leetcode | LeetCode | [LC 217 · Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Slow O(n²) check first, then sort and compare neighbours |
| 7 | core | leetcode | LeetCode | [LC 58 · Length of Last Word](https://leetcode.com/problems/length-of-last-word/) | Easy | One backward scan; the trap is spaces at the end |
| 8 | core | own | own | DS-W01-T1 · Predict, then count: five loops | own | Count loop steps and name the Big-O |
| 9 | core | own | own | DS-W01-T2 · Timing table: slow and fast duplicate check | own | Measure growth at three sizes |
| 10 | core | own | own | DS-W01-T3 · Bear and Big Brother (Assiut Sheet H-D) | own | A loop whose step count is not known in advance |
| 11 | extra | ladder | Codeforces | [1395A · Boboniu Likes to Color Balls](https://codeforces.com/problemset/problem/1395/A) | 1000 | tags: brute force, math (not checked) |
| 12 | extra | ladder | Codeforces | [165A · Supercentral Point](https://codeforces.com/problemset/problem/165/A) | 1000 | tags: implementation (not checked) |
| 13 | extra | ladder | Codeforces | [1155A · Reverse a Substring](https://codeforces.com/problemset/problem/1155/A) | 1000 | tags: implementation, sortings, strings (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 1929 · Concatenation of Array](https://leetcode.com/problems/concatenation-of-array/) | Easy | One loop builds an array of size 2n |
| 15 | extra | leetcode | LeetCode | [LC 1299 · Replace Elements with Greatest Element on Right Side](https://leetcode.com/problems/replace-elements-with-greatest-element-on-right-side/) | Easy | Replace an O(n²) double loop by one pass from the right |
| 16 | extra | own | own | DS-W01-T4 · Some Sums (Assiut Sheet B-U) | own | Running sums over one input, and the cost of the loops |

## Week 02 · How numbers are stored: ints, floats, and why == lies

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1987B · K-Sort](https://codeforces.com/problemset/problem/1987/B) | 1000 | tags: greedy (not checked) |
| 2 | core | contest | Codeforces | [2057B · Gorilla and the Exam](https://codeforces.com/problemset/problem/2057/B) | 1000 | tags: greedy, sortings (not checked) |
| 3 | core | contest | Codeforces | [1405B · Array Cancellation](https://codeforces.com/problemset/problem/1405/B) | 1000 | tags: constructive algorithms, implementation (not checked) |
| 4 | core | ladder | Codeforces | [798A · Mike and palindrome](https://codeforces.com/problemset/problem/798/A) | 1000 | tags: brute force, constructive algorithms, strings (not checked) |
| 5 | core | ladder | Codeforces | [1251A · Broken Keyboard](https://codeforces.com/problemset/problem/1251/A) | 1000 | tags: brute force, strings, two pointers (not checked) |
| 6 | core | leetcode | LeetCode | [LC 191 · Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | Easy | Read an integer bit by bit |
| 7 | core | leetcode | LeetCode | [LC 66 · Plus One](https://leetcode.com/problems/plus-one/) | Easy | Carry through an array of digits |
| 8 | core | own | own | DS-W02-T1 · Binary conversion both ways, and the int limit | own | Digit loop in base 2, and overflow |
| 9 | core | own | own | DS-W02-T2 · Float or int (Assiut Sheet A-U) | own | The type of the variable changes the answer |
| 10 | core | own | own | DS-W02-T3 · Prime check timed: to n, then to the square root | own | O(n) against O(sqrt n), counted and timed |
| 11 | extra | ladder | Codeforces | [1861B · Two Binary Strings](https://codeforces.com/problemset/problem/1861/B) | 1000 | tags: constructive algorithms, dp, greedy (not checked) |
| 12 | extra | ladder | Codeforces | [1388B · Captain Flint and a Long Voyage](https://codeforces.com/problemset/problem/1388/B) | 1000 | tags: greedy, math (not checked) |
| 13 | extra | ladder | Codeforces | [3A · Shortest path of the king](https://codeforces.com/problemset/problem/3/A) | 1000 | tags: greedy, shortest paths (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 67 · Add Binary](https://leetcode.com/problems/add-binary/) | Easy | Binary addition with a carry, on strings |
| 15 | extra | leetcode | LeetCode | [LC 168 · Excel Sheet Column Title](https://leetcode.com/problems/excel-sheet-column-title/) | Easy | Base 26 with digits from 1 to 26 |
| 16 | extra | own | own | DS-W02-T4 · Convert To Decimal 2 (Assiut Sheet B-X) | own | Positional notation, from another base to decimal |

## Week 03 · One-dimensional arrays: traverse, insert, delete, search, bubble sort

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [334A · Candy Bags](https://codeforces.com/problemset/problem/334/A) | 1000 | Pair smallest with largest to force equal sums |
| 2 | core | contest | Codeforces | [1253A · Single Push](https://codeforces.com/problemset/problem/1253/A) | 1000 | Reduce two arrays to their difference, then check its shape |
| 3 | core | contest | Codeforces | [560A · Currency System in Geraldion](https://codeforces.com/problemset/problem/560/A) | 1000 | tags: implementation, sortings (not checked) |
| 4 | core | own | own | DS-W03-T1 · Bubble sort a word, printing each pass, C and D | own | Bubble sort; count comparisons and interchanges |
| 5 | core | own | own | DS-W03-T2 · Build the IntArray class | own | Array operations inside a small class; size and capacity |
| 6 | core | own | own | DS-W03-T3 · Linear search with a comparison count | own | Linear search; best and worst case |
| 7 | core | leetcode | LeetCode | [LC 27 · Remove Element](https://leetcode.com/problems/remove-element/) | Easy | Delete in place with a write index |
| 8 | core | leetcode | LeetCode | [LC 26 · Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | Write index on a sorted array |
| 9 | core | ladder | Codeforces | [1174A · Ehab Fails to Be Thanos](https://codeforces.com/problemset/problem/1174/A) | 1000 | tags: constructive algorithms, greedy, sortings (not checked) |
| 10 | core | ladder | Codeforces | [2154B · Make it Zigzag](https://codeforces.com/problemset/problem/2154/B) | 1000 | tags: constructive algorithms, greedy (not checked) |
| 11 | extra | own | own | DS-W03-T4 · Insert into a sorted array | own | Find the place, then shift; the idea of insertion sort |
| 12 | extra | leetcode | LeetCode | [LC 485 · Max Consecutive Ones](https://leetcode.com/problems/max-consecutive-ones/) | Easy | One traversal with a running count |
| 13 | extra | leetcode | LeetCode | [LC 88 · Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy | Merge two sorted arrays from the back |
| 14 | extra | ladder | Codeforces | [2191B · MEX Reordering](https://codeforces.com/problemset/problem/2191/B) | 1000 | tags: constructive algorithms, sortings (not checked) |
| 15 | extra | ladder | Codeforces | [2144B · Maximum Cost Permutation](https://codeforces.com/problemset/problem/2144/B) | 1000 | tags: constructive algorithms, greedy (not checked) |
| 16 | extra | ladder | Codeforces | [1278A · Shuffle Hashing](https://codeforces.com/problemset/problem/1278/A) | 1000 | tags: brute force, implementation, strings (not checked) |

## Week 04 · Two-dimensional arrays, row-major order, strings

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1221A · 2048 Game](https://codeforces.com/problemset/problem/1221/A) | 1000 | tags: brute force, greedy, math (not checked) |
| 2 | core | contest | Codeforces | [2120B · Square Pool](https://codeforces.com/problemset/problem/2120/B) | 1000 | tags: geometry (not checked) |
| 3 | core | contest | Codeforces | [1107B · Digital root](https://codeforces.com/problemset/problem/1107/B) | 1000 | tags: math, number theory (not checked) |
| 4 | core | own | own | DS-W04-T1 · Address calculator: row-major and column-major | own | The address formula, checked against real memory |
| 5 | core | own | own | DS-W04-T2 · Matrix multiplication with a count | own | Three loops; matching sizes |
| 6 | core | own | own | DS-W04-T3 · Pattern matching with a comparison count | own | A string as an array; count comparisons |
| 7 | core | leetcode | LeetCode | [LC 28 · Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | Pattern matching with two loops |
| 8 | core | leetcode | LeetCode | [LC 1672 · Richest Customer Wealth](https://leetcode.com/problems/richest-customer-wealth/) | Easy | Row sums and their maximum |
| 9 | core | ladder | Codeforces | [1111A · Superhero Transformation](https://codeforces.com/problemset/problem/1111/A) | 1000 | tags: implementation, strings (not checked) |
| 10 | core | ladder | Codeforces | [1223B · Strings Equalization](https://codeforces.com/problemset/problem/1223/B) | 1000 | tags: strings (not checked) |
| 11 | extra | own | own | DS-W04-T4 · Sparse matrix check and triplet list | own | Count zeros; store only what is needed |
| 12 | extra | leetcode | LeetCode | [LC 1768 · Merge Strings Alternately](https://leetcode.com/problems/merge-strings-alternately/) | Easy | Walk two strings together |
| 13 | extra | leetcode | LeetCode | [LC 566 · Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Row-major numbering with / and % |
| 14 | extra | ladder | Codeforces | [462A · Appleman and Easy Task](https://codeforces.com/problemset/problem/462/A) | 1000 | tags: brute force, implementation (not checked) |
| 15 | extra | ladder | Codeforces | [2039B · Shohag Loves Strings](https://codeforces.com/problemset/problem/2039/B) | 1000 | tags: constructive algorithms, greedy, implementation, strings (not checked) |
| 16 | extra | ladder | Codeforces | [1265A · Beautiful String](https://codeforces.com/problemset/problem/1265/A) | 1000 | tags: constructive algorithms, greedy (not checked) |

## Week 05 · Linked list 1: pointers, nodes, traversal, search

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1327A · Sum of Odd Integers](https://codeforces.com/problemset/problem/1327/A) | 1100 | tags: math (not checked) |
| 2 | core | contest | Codeforces | [1490C · Sum of Cubes](https://codeforces.com/problemset/problem/1490/C) | 1100 | tags: binary search, brute force, math (not checked) |
| 3 | core | contest | Codeforces | [227B · Effective Approach](https://codeforces.com/problemset/problem/227/B) | 1100 | tags: implementation (not checked) |
| 4 | core | ladder | Codeforces | [363B · Fence](https://codeforces.com/problemset/problem/363/B) | 1100 | tags: brute force, dp (not checked) |
| 5 | core | ladder | Codeforces | [467B · Fedor and New Game](https://codeforces.com/problemset/problem/467/B) | 1100 | tags: bitmasks, brute force, constructive algorithms, implementation (not checked) |
| 6 | core | leetcode | LeetCode | [LC 876 · Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Easy | Slow and fast pointers; the middle in one walk |
| 7 | core | leetcode | LeetCode | [LC 141 · Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Easy | Slow and fast pointers; compare addresses, not values |
| 8 | core | own | own | DS-W05-T1 · List toolkit | own | Build a list with new; length, sum, largest, count and k-th value by one walk each |
| 9 | core | own | own | DS-W05-T2 · Draw the pointers | own | Trace pointer lines by drawing the list |
| 10 | core | own | own | DS-W05-T3 · Is the list sorted? | own | Compare neighbours safely; stop a search early in a sorted list |
| 11 | extra | ladder | Codeforces | [405B · Domino Effect](https://codeforces.com/problemset/problem/405/B) | 1100 | Cut the string at the pushed dominoes and classify each gap by its two boundary letters (.., R.., ..L, R..L) — the R..L case is decided by parity alone. |
| 12 | extra | ladder | Codeforces | [1324B · Yet Another Palindrome Problem](https://codeforces.com/problemset/problem/1324/B) | 1100 | tags: brute force, strings (not checked) |
| 13 | extra | ladder | Codeforces | [1703D · Double Strings](https://codeforces.com/problemset/problem/1703/D) | 1100 | tags: brute force, data structures, strings (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 83 · Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Easy | Walk a sorted list and skip equal neighbours |
| 15 | extra | leetcode | LeetCode | [LC 160 · Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/) | Easy | Walk two lists together after removing the length difference |
| 16 | extra | own | own | DS-W05-T4 · A list of records | own | A node with several fields; search by a key; keep the best so far |

## Week 06 · Linked list 2: insert, delete, reverse, merge, the two-way list

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [2065C1 · Skibidus and Fanum Tax (easy version)](https://codeforces.com/problemset/problem/2065/C1) | 1100 | tags: binary search, dp, greedy (not checked) |
| 2 | core | contest | Codeforces | [1631B · Fun with Even Subarrays](https://codeforces.com/problemset/problem/1631/B) | 1100 | tags: dp, greedy (not checked) |
| 3 | core | contest | Codeforces | [300A · Array](https://codeforces.com/problemset/problem/300/A) | 1100 | tags: brute force, constructive algorithms, implementation (not checked) |
| 4 | core | ladder | Codeforces | [478A · Initial Bet](https://codeforces.com/problemset/problem/478/A) | 1100 | tags: implementation (not checked) |
| 5 | core | ladder | Codeforces | [1656B · Subtract Operation](https://codeforces.com/problemset/problem/1656/B) | 1100 | tags: data structures, greedy, math, two pointers (not checked) |
| 6 | core | leetcode | LeetCode | [LC 206 · Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | Reverse in place with three pointers |
| 7 | core | leetcode | LeetCode | [LC 21 · Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | Merge two sorted lists with a dummy node |
| 8 | core | own | own | DS-W06-T1 · Two-way list | own | Insert and delete at both ends of a two-way list, with no loop |
| 9 | core | own | own | DS-W06-T2 · Trace the reverse | own | Trace the three pointers of reverse by hand |
| 10 | core | own | own | DS-W06-T3 · Delete every x | own | Delete by value; the front as a special case, then the dummy node |
| 11 | extra | ladder | Codeforces | [1463A · Dungeon](https://codeforces.com/problemset/problem/1463/A) | 1100 | tags: binary search, math (not checked) |
| 12 | extra | ladder | Codeforces | [1800C2 · Powering the Hero (hard version)](https://codeforces.com/problemset/problem/1800/C2) | 1100 | tags: data structures, greedy (not checked) |
| 13 | extra | ladder | Codeforces | [2050B · Transfusion](https://codeforces.com/problemset/problem/2050/B) | 1100 | tags: brute force, greedy, math (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 234 · Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) | Easy | Join three pieces: middle, reverse, compare |
| 15 | extra | leetcode | LeetCode | [LC 19 · Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | Two pointers with a gap of n; the dummy node |
| 16 | extra | own | own | DS-W06-T4 · Playlist | own | Move both ways and delete the current node in O(1) |

## Week 07 · Mid lab exam and revision

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1797B · Li Hua and Pattern](https://codeforces.com/problemset/problem/1797/B) | 1100 | tags: constructive algorithms, greedy (not checked) |
| 2 | core | contest | Codeforces | [1997C · Even Positions](https://codeforces.com/problemset/problem/1997/C) | 1100 | tags: constructive algorithms, data structures, greedy (not checked) |
| 3 | core | contest | Codeforces | [1702C · Train and Queries](https://codeforces.com/problemset/problem/1702/C) | 1100 | tags: data structures, greedy (not checked) |
| 4 | core | ladder | Codeforces | [1669D · Colorful Stamp](https://codeforces.com/problemset/problem/1669/D) | 1100 | tags: implementation (not checked) |
| 5 | core | own | own | DS-W07-T1 · Array revision: insert, delete, bubble sort | own | Shift values in an array; count comparisons and swaps |
| 6 | core | own | own | DS-W07-T2 · String revision: no library functions | own | Walk a string by index; two pointers from both ends |
| 7 | core | own | own | DS-W07-T3 · Linked list revision: insert, delete, reverse | own | Change links safely, with the head as a special case |
| 8 | extra | ladder | Codeforces | [296A · Yaroslav and Permutations](https://codeforces.com/problemset/problem/296/A) | 1100 | tags: greedy, math (not checked) |
| 9 | extra | ladder | Codeforces | [1365A · Matrix Game](https://codeforces.com/problemset/problem/1365/A) | 1100 | tags: games, greedy, implementation (not checked) |
| 10 | extra | ladder | Codeforces | [1610B · Kalindrome Array](https://codeforces.com/problemset/problem/1610/B) | 1100 | tags: greedy, two pointers (not checked) |
| 11 | extra | own | own | DS-W07-T4 · Merge two sorted lists, then add the back links | own | Merge by moving links; turn a one-way list into a two-way list |

## Week 08 · Stack: the ADT, bracket matching, postfix

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1511B · GCD Length](https://codeforces.com/problemset/problem/1511/B) | 1100 | tags: constructive algorithms, math, number theory (not checked) |
| 2 | core | contest | Codeforces | [1739B · Array Recovery](https://codeforces.com/problemset/problem/1739/B) | 1100 | tags: constructive algorithms, greedy, math (not checked) |
| 3 | core | contest | Codeforces | [2044D · Harder Problem](https://codeforces.com/problemset/problem/2044/D) | 1100 | tags: constructive algorithms, greedy, math (not checked) |
| 4 | core | ladder | Codeforces | [1857B · Maximum Rounding](https://codeforces.com/problemset/problem/1857/B) | 1100 | tags: greedy, implementation, math (not checked) |
| 5 | core | ladder | Codeforces | [1547C · Pair Programming](https://codeforces.com/problemset/problem/1547/C) | 1100 | tags: greedy, two pointers (not checked) |
| 6 | core | leetcode | LeetCode | [LC 20 · Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | Match brackets with a stack |
| 7 | core | leetcode | LeetCode | [LC 682 · Baseball Game](https://leetcode.com/problems/baseball-game/) | Easy | Push, pop and read the top two values |
| 8 | core | own | own | DS-W08-T1 · Stack on a linked list | own | The same stack operations on nodes; push and pop at the head |
| 9 | core | own | own | DS-W08-T2 · Evaluate a postfix expression | own | Pop two operands in the right order; print the stack at every step |
| 10 | core | own | own | DS-W08-T3 · Infix to postfix | own | Operator precedence; print the stack at every step |
| 11 | extra | ladder | Codeforces | [1342B · Binary Period](https://codeforces.com/problemset/problem/1342/B) | 1100 | tags: constructive algorithms, strings (not checked) |
| 12 | extra | ladder | Codeforces | [1820B · JoJo's Incredible Adventures](https://codeforces.com/problemset/problem/1820/B) | 1100 | tags: math, strings, two pointers (not checked) |
| 13 | extra | ladder | Codeforces | [365A · Good Number](https://codeforces.com/problemset/problem/365/A) | 1100 | tags: implementation (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 496 · Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | Easy | Next greater element with a stack of waiting values |
| 15 | extra | leetcode | LeetCode | [LC 150 · Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | Postfix evaluation, checked by a judge |
| 16 | extra | own | own | DS-W08-T4 · Undo and redo with two stacks | own | Move an action between two stacks; clear redo after new typing |

## Week 09 · Recursion and the call stack

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1428C · ABBB](https://codeforces.com/problemset/problem/1428/C) | 1100 | tags: brute force, data structures, greedy, strings (not checked) |
| 2 | core | contest | Codeforces | [2036C · Anya and 1100](https://codeforces.com/problemset/problem/2036/C) | 1100 | tags: brute force, implementation (not checked) |
| 3 | core | contest | Codeforces | [1594B · Special Numbers](https://codeforces.com/problemset/problem/1594/B) | 1100 | tags: bitmasks, math (not checked) |
| 4 | core | own | own | DS-W09-T1 · Count digits by recursion | own | Cut a number with n / 10; choose the right base case |
| 5 | core | own | own | DS-W09-T2 · Factorial and Fibonacci, loop and recursion | own | Compare both forms; count the calls |
| 6 | core | own | own | DS-W09-T3 · Tower of Hanoi with a move count | own | Two recursive calls; trust the smaller call |
| 7 | core | leetcode | LeetCode | [LC 509 · Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) | Easy | Two recursive calls and two base cases |
| 8 | core | leetcode | LeetCode | [LC 231 · Power of Two](https://leetcode.com/problems/power-of-two/) | Easy | Recursion on n / 2; edge cases 0 and negative |
| 9 | core | ladder | Codeforces | [799A · Carrot Cakes](https://codeforces.com/problemset/problem/799/A) | 1100 | tags: brute force, implementation (not checked) |
| 10 | core | ladder | Codeforces | [1333B · Kind Anton](https://codeforces.com/problemset/problem/1333/B) | 1100 | tags: greedy, implementation (not checked) |
| 11 | extra | leetcode | LeetCode | [LC 1137 · N-th Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number/) | Easy | Three recursive calls; save answers to avoid repeated work |
| 12 | extra | leetcode | LeetCode | [LC 1979 · Find Greatest Common Divisor of Array](https://leetcode.com/problems/find-greatest-common-divisor-of-array/) | Easy | Euclid's gcd by recursion |
| 13 | extra | own | own | DS-W09-T4 · The Ackermann function | own | Follow a recursive definition exactly; see fast growth |
| 14 | extra | ladder | Codeforces | [1729C · Jumping on Tiles](https://codeforces.com/problemset/problem/1729/C) | 1100 | tags: constructive algorithms, strings (not checked) |
| 15 | extra | ladder | Codeforces | [2184C · Huge Pile](https://codeforces.com/problemset/problem/2184/C) | 1100 | tags: binary search, dfs and similar, dp, graphs, math (not checked) |
| 16 | extra | ladder | Codeforces | [2043B · Digits](https://codeforces.com/problemset/problem/2043/B) | 1100 | tags: math, number theory (not checked) |

## Week 10 · Queue, circular queue, deque, priority queue

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1633C · Kill the Monster](https://codeforces.com/problemset/problem/1633/C) | 1100 | tags: brute force, math (not checked) |
| 2 | core | contest | Codeforces | [1506B · Partial Replacement](https://codeforces.com/problemset/problem/1506/B) | 1100 | tags: greedy, implementation (not checked) |
| 3 | core | contest | Codeforces | [2032B · Medians](https://codeforces.com/problemset/problem/2032/B) | 1100 | tags: constructive algorithms, greedy, implementation, math (not checked) |
| 4 | core | own | own | DS-W10-T1 · Priority queue on an array and on a linked list | own | Build one structure in two ways; keep arrival order for equal priorities |
| 5 | core | own | own | DS-W10-T2 · Deque on a circular array | own | Move an index both ways around an array |
| 6 | core | own | own | DS-W10-T3 · Queue on a linked list | own | Head and tail pointers; the last-node case |
| 7 | core | leetcode | LeetCode | [LC 232 · Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Easy | Build a queue from two stacks |
| 8 | core | leetcode | LeetCode | [LC 1700 · Number of Students Unable to Eat Lunch](https://leetcode.com/problems/number-of-students-unable-to-eat-lunch/) | Easy | Simulate a queue; know when to stop |
| 9 | core | ladder | Codeforces | [1923B · Monsters Attack!](https://codeforces.com/problemset/problem/1923/B) | 1100 | tags: dp, greedy, implementation (not checked) |
| 10 | core | ladder | Codeforces | [1492B · Card Deck](https://codeforces.com/problemset/problem/1492/B) | 1100 | tags: data structures, greedy, math (not checked) |
| 11 | extra | leetcode | LeetCode | [LC 622 · Design Circular Queue](https://leetcode.com/problems/design-circular-queue/) | Medium | Your own circular queue, checked by a judge |
| 12 | extra | leetcode | LeetCode | [LC 1046 · Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Easy | Use a priority queue to take the largest |
| 13 | extra | own | own | DS-W10-T4 · First non-repeating character in a stream | own | A queue together with a count array |
| 14 | extra | ladder | Codeforces | [1793C · Dora and Search](https://codeforces.com/problemset/problem/1793/C) | 1200 | tags: constructive algorithms, data structures, two pointers (not checked) |
| 15 | extra | ladder | Codeforces | [1790D · Matryoshkas](https://codeforces.com/problemset/problem/1790/D) | 1200 | tags: data structures, greedy, sortings (not checked) |
| 16 | extra | ladder | Codeforces | [1364A · XXXXX](https://codeforces.com/problemset/problem/1364/A) | 1200 | tags: brute force, data structures, number theory, two pointers (not checked) |

## Week 11 · Sorting: insertion, selection, counting and radix

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1471B · Strange List](https://codeforces.com/problemset/problem/1471/B) | 1100 | tags: brute force, greedy, implementation, math (not checked) |
| 2 | core | contest | Codeforces | [1332A · Exercising Walk](https://codeforces.com/problemset/problem/1332/A) | 1100 | tags: greedy, implementation, math (not checked) |
| 3 | core | contest | Codeforces | [1994B · Fun Game](https://codeforces.com/problemset/problem/1994/B) | 1100 | tags: bitmasks, constructive algorithms, greedy, math (not checked) |
| 4 | core | own | own | DS-W11-T1 · Every pass of a word | own | Insertion and selection sort by hand, with comparison counters |
| 5 | core | own | own | DS-W11-T2 · Stable marks list | own | Stable counting sort on records |
| 6 | core | own | own | DS-W11-T3 · Radix sort | own | Radix sort built on a stable counting sort |
| 7 | core | leetcode | LeetCode | [LC 1051 · Height Checker](https://leetcode.com/problems/height-checker/) | Easy | Sort a copy and compare place by place |
| 8 | core | leetcode | LeetCode | [LC 169 · Majority Element](https://leetcode.com/problems/majority-element/) | Easy | Count how often each value appears |
| 9 | core | ladder | Codeforces | [1481B · New Colony](https://codeforces.com/problemset/problem/1481/B) | 1100 | tags: brute force, greedy, implementation (not checked) |
| 10 | core | ladder | Codeforces | [501B · Misha and Changing Handles](https://codeforces.com/problemset/problem/501/B) | 1100 | tags: data structures, dsu, strings (not checked) |
| 11 | extra | leetcode | LeetCode | [LC 75 · Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium | Sort three values by counting, then in one pass |
| 12 | extra | leetcode | LeetCode | [LC 451 · Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) | Medium | Count letters, then order them by count |
| 13 | extra | own | own | DS-W11-T4 · The table of times | own | Measure four sorts as n grows |
| 14 | extra | ladder | Codeforces | [1679B · Stone Age Problem](https://codeforces.com/problemset/problem/1679/B) | 1200 | tags: data structures, implementation (not checked) |
| 15 | extra | ladder | Codeforces | [961B · Lecture Sleep](https://codeforces.com/problemset/problem/961/B) | 1200 | tags: data structures, dp, implementation, two pointers (not checked) |
| 16 | extra | ladder | Codeforces | [1848B · Vika and the Bridge](https://codeforces.com/problemset/problem/1848/B) | 1200 | tags: binary search, data structures, greedy, implementation, math, sortings (not checked) |

## Week 12 · Searching: binary search, lower and upper bound, search on the answer

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1176B · Merge it!](https://codeforces.com/problemset/problem/1176/B) | 1100 | tags: math (not checked) |
| 2 | core | contest | Codeforces | [1944B · Equal XOR](https://codeforces.com/problemset/problem/1944/B) | 1100 | tags: bitmasks, constructive algorithms (not checked) |
| 3 | core | contest | Codeforces | [1574B · Combinatorics Homework](https://codeforces.com/problemset/problem/1574/B) | 1100 | tags: combinatorics, greedy, math (not checked) |
| 4 | core | own | own | DS-W12-T1 · Count in a range | own | Hand-written lower and upper bound on duplicates |
| 5 | core | own | own | DS-W12-T2 · Machines | own | Search on the answer: smallest time that works |
| 6 | core | own | own | DS-W12-T3 · Count the steps | own | Measure linear search against binary search |
| 7 | core | leetcode | LeetCode | [LC 704 · Binary Search](https://leetcode.com/problems/binary-search/) | Easy | Plain binary search with a correct loop |
| 8 | core | leetcode | LeetCode | [LC 35 · Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Easy | Lower bound on a sorted array |
| 9 | core | ladder | Codeforces | [1496B · Max and Mex](https://codeforces.com/problemset/problem/1496/B) | 1100 | tags: math (not checked) |
| 10 | core | ladder | Codeforces | [1263A · Sweet Problem](https://codeforces.com/problemset/problem/1263/A) | 1100 | tags: math (not checked) |
| 11 | extra | leetcode | LeetCode | [LC 34 · Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium | Lower and upper bound with duplicates |
| 12 | extra | leetcode | LeetCode | [LC 875 · Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Medium | Search on the answer: smallest speed that works |
| 13 | extra | own | own | DS-W12-T4 · Share the pages | own | Search on the answer: smallest largest load |
| 14 | extra | ladder | Codeforces | [1982C · Boring Day](https://codeforces.com/problemset/problem/1982/C) | 1200 | tags: binary search, data structures, dp, greedy, two pointers (not checked) |
| 15 | extra | ladder | Codeforces | [2126D · This Is the Last Time](https://codeforces.com/problemset/problem/2126/D) | 1200 | tags: data structures, greedy, sortings (not checked) |
| 16 | extra | ladder | Codeforces | [1598C · Delete Two Elements](https://codeforces.com/problemset/problem/1598/C) | 1200 | tags: data structures, dp, implementation, math, two pointers (not checked) |

## Week 13 · Trees and binary search trees

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [2228B · Remilia Plays Soku](https://codeforces.com/problemset/problem/2228/B) | 1100 | tags: games, implementation (not checked) |
| 2 | core | contest | Codeforces | [2183B · Yet Another MEX Problem](https://codeforces.com/problemset/problem/2183/B) | 1100 | tags: constructive algorithms, greedy (not checked) |
| 3 | core | contest | Codeforces | [2146B · Merging the Sets](https://codeforces.com/problemset/problem/2146/B) | 1100 | tags: greedy, implementation (not checked) |
| 4 | core | ladder | Codeforces | [1157A · Reachable Numbers](https://codeforces.com/problemset/problem/1157/A) | 1100 | tags: implementation (not checked) |
| 5 | core | ladder | Codeforces | [427B · Prison Transfer](https://codeforces.com/problemset/problem/427/B) | 1100 | tags: data structures, implementation (not checked) |
| 6 | core | leetcode | LeetCode | [LC 104 · Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | Height by recursion: 1 + the larger of the two subtrees |
| 7 | core | leetcode | LeetCode | [LC 700 · Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/) | Easy | Go left or right with one comparison at each node |
| 8 | core | own | own | DS-W13-T1 · Smallest, largest, node count, leaf count | own | Walking left or right, and counting by recursion |
| 9 | core | own | own | DS-W13-T2 · Delete from the BST, all three cases | own | Leaf, one child, two children (inorder successor) |
| 10 | core | own | own | DS-W13-T3 · Same keys, two heights | own | How the insert order decides the height and the search cost |
| 11 | extra | ladder | Codeforces | [1669E · 2-Letter Strings](https://codeforces.com/problemset/problem/1669/E) | 1200 | Count pairs in one pass: look up each possible partner in a frequency map of the items already seen |
| 12 | extra | ladder | Codeforces | [2053B · Outstanding Impressionist](https://codeforces.com/problemset/problem/2053/B) | 1200 | tags: binary search, brute force, data structures, greedy (not checked) |
| 13 | extra | ladder | Codeforces | [1730C · Minimum Notation](https://codeforces.com/problemset/problem/1730/C) | 1200 | tags: data structures, greedy, math, sortings (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 108 · Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) | Easy | Take the middle as the root, then do the same on each half |
| 15 | extra | leetcode | LeetCode | [LC 450 · Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/) | Medium | BST delete, with the two-child case, on a judge |
| 16 | extra | own | own | DS-W13-T4 · Print the tree level by level | own | A queue of node pointers |

## Week 14 · Heaps, heapsort and the priority queue

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1787B · Number Factorization](https://codeforces.com/problemset/problem/1787/B) | 1100 | tags: greedy, math, number theory (not checked) |
| 2 | core | contest | Codeforces | [488A · Giga Tower](https://codeforces.com/problemset/problem/488/A) | 1100 | tags: brute force (not checked) |
| 3 | core | contest | Codeforces | [1884B · Haunted House](https://codeforces.com/problemset/problem/1884/B) | 1100 | tags: binary search, greedy, math, two pointers (not checked) |
| 4 | core | ladder | Codeforces | [1042A · Benches](https://codeforces.com/problemset/problem/1042/A) | 1100 | tags: binary search, implementation (not checked) |
| 5 | core | ladder | Codeforces | [471A · MUH and Sticks](https://codeforces.com/problemset/problem/471/A) | 1100 | tags: implementation (not checked) |
| 6 | core | leetcode | LeetCode | [LC 703 · Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Easy | A min-heap that holds only the k largest values |
| 7 | core | leetcode | LeetCode | [LC 2558 · Take Gifts From the Richest Pile](https://leetcode.com/problems/take-gifts-from-the-richest-pile/) | Easy | Take the largest, change it, put it back |
| 8 | core | own | own | DS-W14-T1 · Min-heap class | own | Sift up and sift down with the comparison turned round |
| 9 | core | own | own | DS-W14-T2 · Heapsort in place | own | Build a max-heap, then move the largest to the end again and again |
| 10 | core | own | own | DS-W14-T3 · Two ways to build a heap | own | Counting swaps: n pushes against building from the last parent |
| 11 | extra | ladder | Codeforces | [1104B · Game with string](https://codeforces.com/problemset/problem/1104/B) | 1200 | tags: data structures, implementation, math (not checked) |
| 12 | extra | ladder | Codeforces | [1951B · Battle Cows](https://codeforces.com/problemset/problem/1951/B) | 1200 | tags: binary search, data structures, greedy (not checked) |
| 13 | extra | ladder | Codeforces | [1763B · Incinerate](https://codeforces.com/problemset/problem/1763/B) | 1200 | tags: binary search, brute force, data structures, implementation, math, sortings (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 1337 · The K Weakest Rows in a Matrix](https://leetcode.com/problems/the-k-weakest-rows-in-a-matrix/) | Easy | Order rows by (count, row index) with a heap of pairs |
| 15 | extra | leetcode | LeetCode | [LC 506 · Relative Ranks](https://leetcode.com/problems/relative-ranks/) | Easy | Take scores from largest to smallest and remember each position |
| 16 | extra | own | own | DS-W14-T4 · Clinic queue | own | A heap of structs with a tie rule |

## Week 15 · Hashing and collision handling; final practical

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1421B · Putting Bricks in the Wall](https://codeforces.com/problemset/problem/1421/B) | 1100 | tags: constructive algorithms, implementation (not checked) |
| 2 | core | contest | Codeforces | [841B · Godsend](https://codeforces.com/problemset/problem/841/B) | 1100 | tags: games, math (not checked) |
| 3 | core | contest | Codeforces | [1534B · Histogram Ugliness](https://codeforces.com/problemset/problem/1534/B) | 1100 | tags: greedy, implementation, math (not checked) |
| 4 | core | ladder | Codeforces | [755B · PolandBall and Game](https://codeforces.com/problemset/problem/755/B) | 1100 | tags: binary search, data structures, games, greedy, sortings, strings (not checked) |
| 5 | core | ladder | Codeforces | [1670B · Dorms War](https://codeforces.com/problemset/problem/1670/B) | 1100 | tags: brute force, implementation, strings (not checked) |
| 6 | core | leetcode | LeetCode | [LC 1 · Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Store value and index, and ask for the partner in one step |
| 7 | core | leetcode | LeetCode | [LC 242 · Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | A count array is the simplest hash table |
| 8 | core | own | own | DS-W15-T1 · Delete with a mark | own | Delete in linear probing without breaking a search |
| 9 | core | own | own | DS-W15-T2 · Separate chaining table | own | A hash table as an array of linked lists |
| 10 | core | own | own | DS-W15-T3 · Quadratic probing | own | A different probe step, and counting probes |
| 11 | extra | ladder | Codeforces | [701B · Cells Not Under Attack](https://codeforces.com/problemset/problem/701/B) | 1200 | tags: data structures, math (not checked) |
| 12 | extra | ladder | Codeforces | [879B · Table Tennis](https://codeforces.com/problemset/problem/879/B) | 1200 | tags: data structures, implementation (not checked) |
| 13 | extra | ladder | Codeforces | [1214C · Bad Sequence](https://codeforces.com/problemset/problem/1214/C) | 1200 | tags: data structures, greedy (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 706 · Design HashMap](https://leetcode.com/problems/design-hashmap/) | Easy | Key and value in a table you build yourself |
| 15 | extra | leetcode | LeetCode | [LC 208 · Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium | A tree with one branch for each letter |
| 16 | extra | own | own | DS-W15-T4 · Compare the three methods | own | Load factor and average probes, measured |

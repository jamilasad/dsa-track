# Algo-Lab · Weekly distribution

This file is built from the weekly JSON files. Do not edit it by hand.

Core = contest + home core.

| Week | Topic | Band | Contest | Home core | Home extra | Total | By kind | By rating |
|---:|---|---|---:|---:|---:|---:|---|---|
| 1 | Insertion sort, and the cost of a comparison | 1100 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1100: 8, Easy: 4, Medium: 1, own: 3 |
| 2 | Merge sort and quicksort | 1100 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1100: 8, Easy: 3, Medium: 2, own: 3 |
| 3 | Heaps and heapsort | 1100 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1100: 8, Easy: 1, Medium: 2, own: 5 |
| 4 | Priority queues, counting sort and radix sort | 1200 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1200: 8, Easy: 1, Medium: 1, Hard: 1, own: 5 |
| 5 | Greedy, and proving you may be greedy | 1200 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1200: 8, Easy: 1, Medium: 2, own: 5 |
| 6 | Huffman coding | 1200 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1200: 8, Easy: 2, Medium: 1, own: 5 |
| 7 | Dynamic programming: memoisation first | 1200 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1200: 8, Easy: 1, Medium: 2, own: 5 |
| 8 | DP on two sequences: LCS and matrix chain | 1200 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 4, topic: 1, own: 3 | 1200: 8, Medium: 2, Hard: 2, own: 4 |
| 9 | Graphs 1: representation, BFS, DFS | 1200 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1200: 8, Easy: 2, Medium: 3, own: 3 |
| 10 | Graphs 2: topological sort, union-find, Kruskal | 1300 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1300: 8, Medium: 5, own: 3 |
| 11 | Graphs 3: Prim, Dijkstra, Bellman-Ford | 1300 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1300: 8, Medium: 5, own: 3 |
| 12 | Floyd-Warshall, and the orientation test | 1300 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1300: 8, Medium: 5, own: 3 |
| 13 | Graham scan | 1300 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1300: 8, Easy: 1, Medium: 1, Hard: 1, own: 5 |
| 14 | String matching: naive and Rabin-Karp | 1300 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1300: 8, Easy: 2, Medium: 1, own: 5 |
| 15 | Number theory and backtracking; final | 1300 | 3 | 7 | 6 | 16 | contest: 3, ladder: 5, leetcode: 3, topic: 2, own: 3 | 1300: 8, Easy: 2, Medium: 2, Hard: 1, own: 3 |
| **All** | | | 45 | 105 | 90 | 240 | contest: 45, ladder: 75, leetcode: 46, topic: 29, own: 45 | 1100: 24, 1200: 48, 1300: 48, Easy: 20, Medium: 35, Hard: 5, own: 60 |

## Week 01 · Insertion sort, and the cost of a comparison

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1873E · Building an Aquarium](https://codeforces.com/problemset/problem/1873/E) | 1100 | tags: binary search, sortings (not checked) |
| 2 | core | contest | Codeforces | [1891B · Deja Vu](https://codeforces.com/problemset/problem/1891/B) | 1100 | tags: brute force, math, sortings (not checked) |
| 3 | core | contest | Codeforces | [1334B · Middle Class](https://codeforces.com/problemset/problem/1334/B) | 1100 | tags: greedy, sortings (not checked) |
| 4 | core | ladder | Codeforces | [456A · Laptops](https://codeforces.com/problemset/problem/456/A) | 1100 | tags: sortings (not checked) |
| 5 | core | ladder | Codeforces | [1832B · Maximum Sum](https://codeforces.com/problemset/problem/1832/B) | 1100 | tags: brute force, sortings, two pointers (not checked) |
| 6 | core | leetcode | LeetCode | [LC 912 · Sort an Array](https://leetcode.com/problems/sort-an-array/) | Medium | Submit your insertion sort. Keep the Time Limit Exceeded verdict |
| 7 | core | leetcode | LeetCode | [LC 1089 · Duplicate Zeros](https://leetcode.com/problems/duplicate-zeros/) | Easy | Shifting elements inside one array |
| 8 | core | topic | CSES | [CSES 1621 · Distinct Numbers](https://cses.fi/problemset/task/1621) | Easy | Sort first, then one scan |
| 9 | core | own | own | Algo-W01-T1 · Insertion sort with two counters | own | Count comparisons and shifts |
| 10 | core | own | own | Algo-W01-T2 · Find the one-second limit | own | Time n = 1000, 10000, 100000 and read the growth |
| 11 | extra | ladder | Codeforces | [1827A · Counting Orders](https://codeforces.com/problemset/problem/1827/A) | 1100 | tags: combinatorics, math, sortings, two pointers (not checked) |
| 12 | extra | ladder | Codeforces | [1682B · AND Sorting](https://codeforces.com/problemset/problem/1682/B) | 1100 | tags: bitmasks, constructive algorithms, sortings (not checked) |
| 13 | extra | ladder | Codeforces | [1722D · Line](https://codeforces.com/problemset/problem/1722/D) | 1100 | tags: greedy, sortings (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 2570 · Merge Two 2D Arrays by Summing Values](https://leetcode.com/problems/merge-two-2d-arrays-by-summing-values/) | Easy | The merge step on two sorted lists |
| 15 | extra | topic | CSES | [CSES 1084 · Apartments](https://cses.fi/problemset/task/1084) | Easy | Sort both lists, then two pointers |
| 16 | extra | own | own | Algo-W01-T3 · Best case and worst case | own | Compare counts on sorted, reversed and random input |

## Week 02 · Merge sort and quicksort

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1015C · Songs Compression](https://codeforces.com/problemset/problem/1015/C) | 1100 | tags: sortings (not checked) |
| 2 | core | contest | Codeforces | [1712C · Sort Zero](https://codeforces.com/problemset/problem/1712/C) | 1100 | tags: greedy, sortings (not checked) |
| 3 | core | contest | Codeforces | [1579B · Shifting Sort](https://codeforces.com/problemset/problem/1579/B) | 1100 | tags: implementation, sortings (not checked) |
| 4 | core | ladder | Codeforces | [2128B · Deque Process](https://codeforces.com/problemset/problem/2128/B) | 1100 | tags: constructive algorithms, greedy, sortings, two pointers (not checked) |
| 5 | core | ladder | Codeforces | [166A · Rank List](https://codeforces.com/problemset/problem/166/A) | 1100 | tags: binary search, implementation, sortings (not checked) |
| 6 | core | leetcode | LeetCode | [LC 215 · Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium | Quickselect: use the partition again |
| 7 | core | leetcode | LeetCode | [LC 268 · Missing Number](https://leetcode.com/problems/missing-number/) | Easy | Solve by sorting, then in one pass. Compare |
| 8 | core | topic | CSES | [CSES 1074 · Stick Lengths](https://cses.fi/problemset/task/1074) | Easy | The median, by sorting or quickselect |
| 9 | core | own | own | Algo-W02-T1 · Merge sort with a comparison counter | own | Compare the count with n log2 n |
| 10 | core | own | own | Algo-W02-T2 · Quicksort: first-element trap and random pivot | own | See the worst case, then fix it |
| 11 | extra | ladder | Codeforces | [1995B1 · Bouquet (Easy Version)](https://codeforces.com/problemset/problem/1995/B1) | 1100 | tags: binary search, brute force, greedy, sortings, two pointers (not checked) |
| 12 | extra | ladder | Codeforces | [988B · Substrings Sort](https://codeforces.com/problemset/problem/988/B) | 1100 | tags: sortings, strings (not checked) |
| 13 | extra | ladder | Codeforces | [1762B · Make Array Good](https://codeforces.com/problemset/problem/1762/B) | 1100 | tags: constructive algorithms, implementation, number theory, sortings (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 2161 · Partition Array According to Given Pivot](https://leetcode.com/problems/partition-array-according-to-given-pivot/) | Medium | Partition around a pivot, keeping order |
| 15 | extra | topic | CSES | [CSES 1640 · Sum of Two Values](https://cses.fi/problemset/task/1640) | Easy | Sort with positions, then two pointers |
| 16 | extra | own | own | Algo-W02-T3 · Count inversions with merge sort | own | Add one line to the merge step |

## Week 03 · Heaps and heapsort

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [368B · Sereja and Suffixes](https://codeforces.com/problemset/problem/368/B) | 1100 | tags: data structures, dp (not checked) |
| 2 | core | contest | Codeforces | [1669F · Eating Candies](https://codeforces.com/problemset/problem/1669/F) | 1100 | tags: binary search, data structures, greedy, two pointers (not checked) |
| 3 | core | contest | Codeforces | [1511C · Yet Another Card Deck](https://codeforces.com/problemset/problem/1511/C) | 1100 | tags: brute force, data structures, implementation, trees (not checked) |
| 4 | core | ladder | Codeforces | [519B · A and B and Compilation Errors](https://codeforces.com/problemset/problem/519/B) | 1100 | tags: data structures, implementation, sortings (not checked) |
| 5 | core | ladder | Codeforces | [355B · Vasya and Public Transport](https://codeforces.com/problemset/problem/355/B) | 1100 | Greedy choice: at each level compare buying one by one with the bundle, keep the smaller |
| 6 | core | leetcode | LeetCode | [LC 1962 · Remove Stones to Minimize the Total](https://leetcode.com/problems/remove-stones-to-minimize-the-total/) | Medium | Take the largest again and again with a max-heap |
| 7 | core | leetcode | LeetCode | [LC 1834 · Single-Threaded CPU](https://leetcode.com/problems/single-threaded-cpu/) | Medium | Sort by arrival time, then a heap of waiting tasks |
| 8 | core | topic | CSES | [CSES 1164 · Room Allocation](https://cses.fi/problemset/task/1164) | own | A min-heap of rooms by the time each one becomes free |
| 9 | core | own | own | AL-W03-T1 · Min-heap from a blank file: push, pop, top | own | Same structure as class, with the order reversed |
| 10 | core | own | own | AL-W03-T2 · Heapsort, tested against std::sort on 1000 random arrays | own | buildHeap, siftDown and a random test loop |
| 11 | extra | ladder | Codeforces | [1213B · Bad Prices](https://codeforces.com/problemset/problem/1213/B) | 1100 | tags: data structures, implementation (not checked) |
| 12 | extra | ladder | Codeforces | [1791G1 · Teleporters (Easy Version)](https://codeforces.com/problemset/problem/1791/G1) | 1100 | tags: greedy, sortings (not checked) |
| 13 | extra | ladder | Codeforces | [1324C · Frog Jumps](https://codeforces.com/problemset/problem/1324/C) | 1100 | tags: binary search, data structures, dfs and similar, greedy, implementation (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 3264 · Final Array State After K Multiplication Operations I](https://leetcode.com/problems/final-array-state-after-k-multiplication-operations-i/) | Easy | Take the smallest item k times with a heap of (value, index) |
| 15 | extra | topic | CSES | [CSES 1091 · Concert Tickets](https://cses.fi/problemset/task/1091) | own | Compare: when a heap is not enough and you need multiset |
| 16 | extra | own | own | AL-W03-T3 · Time buildHeap against n calls to insert, for n = 10^5, 10^6, 10^7 | own | Use random input and increasing input. Write two lines on what you saw |

## Week 04 · Priority queues, counting sort and radix sort

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1133C · Balanced Team](https://codeforces.com/problemset/problem/1133/C) | 1200 | tags: sortings, two pointers (not checked) |
| 2 | core | contest | Codeforces | [2051D · Counting Pairs](https://codeforces.com/problemset/problem/2051/D) | 1200 | tags: binary search, sortings, two pointers (not checked) |
| 3 | core | contest | Codeforces | [27A · Next Test](https://codeforces.com/problemset/problem/27/A) | 1200 | tags: implementation, sortings (not checked) |
| 4 | core | ladder | Codeforces | [1339B · Sorted Adjacent Differences](https://codeforces.com/problemset/problem/1339/B) | 1200 | tags: constructive algorithms, sortings (not checked) |
| 5 | core | ladder | Codeforces | [1922B · Forming Triangles](https://codeforces.com/problemset/problem/1922/B) | 1200 | tags: combinatorics, constructive algorithms, math, sortings (not checked) |
| 6 | core | leetcode | LeetCode | [LC 136 · Single Number](https://leetcode.com/problems/single-number/) | Easy | XOR of all values; compare with counting |
| 7 | core | leetcode | LeetCode | [LC 1405 · Longest Happy String](https://leetcode.com/problems/longest-happy-string/) | Medium | Greedy with a max-heap of remaining counts |
| 8 | core | topic | CSES | [CSES 1090 · Ferris Wheel](https://cses.fi/problemset/task/1090) | own | Sort first, then pair the lightest with the heaviest |
| 9 | core | own | own | AL-W04-T1 · Stable counting sort of (mark, roll) records, from a blank file | own | Prefix sums and placing from right to left |
| 10 | core | own | own | AL-W04-T2 · Radix sort 10^6 integers and time it against std::sort | own | Digit passes over a stable sort |
| 11 | extra | ladder | Codeforces | [1808B · Playing in a Casino](https://codeforces.com/problemset/problem/1808/B) | 1200 | tags: math, sortings (not checked) |
| 12 | extra | ladder | Codeforces | [1294B · Collecting Packages](https://codeforces.com/problemset/problem/1294/B) | 1200 | tags: implementation, sortings (not checked) |
| 13 | extra | ladder | Codeforces | [1681C · Double Sort](https://codeforces.com/problemset/problem/1681/C) | 1200 | tags: implementation, sortings (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 23 · Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | Heap of the current head of each list |
| 15 | extra | topic | CSES | [CSES 1632 · Movie Festival II](https://cses.fi/problemset/task/1632) | own | Greedy by end time with a multiset; compare with a priority\_queue |
| 16 | extra | own | own | AL-W04-T3 · Merge k sorted arrays with a priority\_queue and a custom comparator | own | Heap of (value, array, position) |

## Week 05 · Greedy, and proving you may be greedy

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1328C · Ternary XOR](https://codeforces.com/problemset/problem/1328/C) | 1200 | tags: greedy, implementation (not checked) |
| 2 | core | contest | Codeforces | [1539C · Stable Groups](https://codeforces.com/problemset/problem/1539/C) | 1200 | tags: greedy, sortings (not checked) |
| 3 | core | contest | Codeforces | [1537C · Challenging Cliffs](https://codeforces.com/problemset/problem/1537/C) | 1200 | tags: constructive algorithms, greedy, implementation, math (not checked) |
| 4 | core | own | own | AL-W05-T1 · Activity selection, with the failed greedy in a comment | own | Sort by finish time; keep the wrong rule and its counterexample |
| 5 | core | own | own | AL-W05-T2 · Fractional knapsack by value density | own | Sort by value per weight; take a part of the last item |
| 6 | core | leetcode | LeetCode | [LC 435 · Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Medium | Activity selection restated: keep the most, remove the rest |
| 7 | core | leetcode | LeetCode | [LC 55 · Jump Game](https://leetcode.com/problems/jump-game/) | Medium | Greedy reachability: track the farthest index |
| 8 | core | topic | CSES | [CSES 1629 · Movie Festival](https://cses.fi/problemset/task/1629) | own | CSES, Sorting and Searching: activity selection, judged |
| 9 | core | ladder | Codeforces | [1832C · Contrast Value](https://codeforces.com/problemset/problem/1832/C) | 1200 | tags: greedy, implementation (not checked) |
| 10 | core | ladder | Codeforces | [1399C · Boats Competition](https://codeforces.com/problemset/problem/1399/C) | 1200 | tags: brute force, greedy, two pointers (not checked) |
| 11 | extra | leetcode | LeetCode | [LC 13 · Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | Read left to right; a local rule decides add or subtract |
| 12 | extra | topic | CSES | [CSES 1630 · Tasks and Deadlines](https://cses.fi/problemset/task/1630) | own | CSES, Sorting and Searching: find the order and prove it by swapping two tasks |
| 13 | extra | own | own | AL-W05-T3 · Greedy tester: compare greedy with brute force | own | For up to 15 intervals, try all subsets; print the first input where a rule loses |
| 14 | extra | ladder | Codeforces | [1729D · Friends and the Restaurant](https://codeforces.com/problemset/problem/1729/D) | 1200 | tags: greedy, sortings, two pointers (not checked) |
| 15 | extra | ladder | Codeforces | [1734C · Removing Smallest Multiples](https://codeforces.com/problemset/problem/1734/C) | 1200 | tags: greedy, math (not checked) |
| 16 | extra | ladder | Codeforces | [4B · Before an Exam](https://codeforces.com/problemset/problem/4/B) | 1200 | tags: constructive algorithms, greedy (not checked) |

## Week 06 · Huffman coding

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [903C · Boxes Packing](https://codeforces.com/problemset/problem/903/C) | 1200 | tags: greedy (not checked) |
| 2 | core | contest | Codeforces | [2005B2 · The Strict Teacher (Hard Version)](https://codeforces.com/problemset/problem/2005/B2) | 1200 | tags: binary search, greedy, math, sortings (not checked) |
| 3 | core | contest | Codeforces | [2065D · Skibidus and Sigma](https://codeforces.com/problemset/problem/2065/D) | 1200 | tags: greedy, sortings (not checked) |
| 4 | core | own | own | AL-W06-T1 · Huffman coding on a real text file | own | Codes, total bits, decode, compression ratio against 8-bit ASCII |
| 5 | core | own | own | AL-W06-T2 · Least total cost of joining ropes | own | Join the two smallest each time with a min priority\_queue; print the total cost |
| 6 | core | leetcode | LeetCode | [LC 767 · Reorganize String](https://leetcode.com/problems/reorganize-string/) | Medium | Greedy with a heap: the Huffman tool used again |
| 7 | core | leetcode | LeetCode | [LC 338 · Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy | Count 1 bits for every number, using earlier answers |
| 8 | core | topic | CSES | [CSES 1161 · Stick Divisions](https://cses.fi/problemset/task/1161) | own | CSES Problem Set: the Huffman joining idea, read backwards |
| 9 | core | ladder | Codeforces | [1925B · A Balanced Problemset?](https://codeforces.com/problemset/problem/1925/B) | 1200 | tags: brute force, greedy, math, number theory (not checked) |
| 10 | core | ladder | Codeforces | [1907C · Removal of Unattractive Pairs](https://codeforces.com/problemset/problem/1907/C) | 1200 | tags: constructive algorithms, greedy, math, strings (not checked) |
| 11 | extra | leetcode | LeetCode | [LC 190 · Reverse Bits](https://leetcode.com/problems/reverse-bits/) | Easy | Move bits one at a time with shifts |
| 12 | extra | topic | CSES | [CSES 1073 · Towers](https://cses.fi/problemset/task/1073) | own | CSES, Sorting and Searching: a greedy choice kept in a multiset |
| 13 | extra | own | own | AL-W06-T3 · Decode from a code table | own | Read symbols and codes; reject a table that is not prefix-free; decode a bit string |
| 14 | extra | ladder | Codeforces | [1954C · Long Multiplication](https://codeforces.com/problemset/problem/1954/C) | 1200 | tags: greedy, math, number theory (not checked) |
| 15 | extra | ladder | Codeforces | [1454C · Sequence Transformation](https://codeforces.com/problemset/problem/1454/C) | 1200 | tags: greedy, implementation (not checked) |
| 16 | extra | ladder | Codeforces | [2003C · Turtle and Good Pairs](https://codeforces.com/problemset/problem/2003/C) | 1200 | tags: constructive algorithms, greedy, sortings, strings (not checked) |

## Week 07 · Dynamic programming: memoisation first

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [327A · Flipping Game](https://codeforces.com/problemset/problem/327/A) | 1200 | tags: brute force, dp, implementation (not checked) |
| 2 | core | contest | Codeforces | [1914D · Three Activities](https://codeforces.com/problemset/problem/1914/D) | 1200 | tags: brute force, dp, greedy, implementation, sortings (not checked) |
| 3 | core | contest | Codeforces | [1272C · Yet Another Broken Keyboard](https://codeforces.com/problemset/problem/1272/C) | 1200 | Split a string into runs and count inside each run |
| 4 | core | ladder | Codeforces | [433B · Kuriyama Mirai's Stones](https://codeforces.com/problemset/problem/433/B) | 1200 | tags: dp, implementation, sortings (not checked) |
| 5 | core | ladder | Codeforces | [1343C · Alternating Subsequence](https://codeforces.com/problemset/problem/1343/C) | 1200 | tags: dp, greedy, two pointers (not checked) |
| 6 | core | leetcode | LeetCode | [LC 322 · Coin Change](https://leetcode.com/problems/coin-change/) | Medium | Try every last coin; INF for impossible |
| 7 | core | leetcode | LeetCode | [LC 198 · House Robber](https://leetcode.com/problems/house-robber/) | Medium | A transition that skips: take or leave |
| 8 | core | topic | CSES | [CSES 1633 · Dice Combinations (CSES, Dynamic Programming)](https://cses.fi/problemset/task/1633) | own | Count the ways; sum over the last step, modulo |
| 9 | core | own | own | ALG-W07-T1 · Fibonacci three ways: recursive, memoised, tabulated | own | From a blank file. Time all three and write the memory used by each |
| 10 | core | own | own | ALG-W07-T2 · Coin change, memoised and tabulated | own | From a blank file. Both must give the same answers on your own tests |
| 11 | extra | ladder | Codeforces | [1097B · Petr and a Combination Lock](https://codeforces.com/problemset/problem/1097/B) | 1200 | tags: bitmasks, brute force, dp (not checked) |
| 12 | extra | ladder | Codeforces | [1926C · Vlad and a Sum of Sum of Digits](https://codeforces.com/problemset/problem/1926/C) | 1200 | tags: dp, implementation (not checked) |
| 13 | extra | ladder | Codeforces | [1472D · Even-Odd Game](https://codeforces.com/problemset/problem/1472/D) | 1200 | tags: dp, games, greedy, sortings (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 746 · Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) | Easy | The stairs DP with a cost on each step |
| 15 | extra | topic | CSES | [CSES 1634 · Minimizing Coins (CSES, Dynamic Programming)](https://cses.fi/problemset/task/1634) | own | Coin change again with large limits |
| 16 | extra | own | own | ALG-W07-T3 · Coin change that prints the coins used | own | Store the chosen coin per amount; walk back |

## Week 08 · DP on two sequences: LCS and matrix chain

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [2178C · First or Second](https://codeforces.com/problemset/problem/2178/C) | 1200 | tags: dp, greedy, implementation (not checked) |
| 2 | core | contest | Codeforces | [1200B · Block Adventure](https://codeforces.com/problemset/problem/1200/B) | 1200 | Greedy with one running number |
| 3 | core | contest | Codeforces | [998B · Cutting](https://codeforces.com/problemset/problem/998/B) | 1200 | tags: dp, greedy, sortings (not checked) |
| 4 | core | ladder | Codeforces | [1485B · Replace and Keep Sorted](https://codeforces.com/problemset/problem/1485/B) | 1200 | tags: dp, implementation, math (not checked) |
| 5 | core | ladder | Codeforces | [2182C · Production of Snowmen](https://codeforces.com/problemset/problem/2182/C) | 1200 | tags: brute force, combinatorics, dp (not checked) |
| 6 | core | leetcode | LeetCode | [LC 62 · Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | The simplest 2-D table |
| 7 | core | leetcode | LeetCode | [LC 1143 · Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Medium | The syllabus algorithm, judged |
| 8 | core | topic | CSES | [CSES 1639 · Edit Distance (CSES, Dynamic Programming)](https://cses.fi/problemset/task/1639) | own | A second two-sequence table with three choices |
| 9 | core | own | own | ALG-W08-T1 · LCS with reconstruction | own | From a blank file. Print the subsequence, not only the length |
| 10 | core | own | own | ALG-W08-T2 · Matrix chain: cost and brackets | own | From a blank file. Print the minimum cost and the bracket string |
| 11 | extra | ladder | Codeforces | [1245B · Restricted RPS](https://codeforces.com/problemset/problem/1245/B) | 1200 | tags: constructive algorithms, dp, greedy (not checked) |
| 12 | extra | ladder | Codeforces | [1140D · Minimum Triangulation](https://codeforces.com/problemset/problem/1140/D) | 1200 | tags: dp, greedy, math (not checked) |
| 13 | extra | ladder | Codeforces | [2244D · Yaroslav and Productivity](https://codeforces.com/problemset/problem/2244/D) | 1200 | tags: constructive algorithms, dp, greedy, math, number theory (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 1235 · Maximum Profit in Job Scheduling](https://leetcode.com/problems/maximum-profit-in-job-scheduling/) | Hard | Sort by end time; DP with binary search |
| 15 | extra | leetcode | LeetCode | [LC 10 · Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | Hard | Two-string table; handle . and \* |
| 16 | extra | own | own | ALG-W08-T3 · LCS length with two rows | own | Cut memory from O(nm) to O(m); test it against T1 |

## Week 09 · Graphs 1: representation, BFS, DFS

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [445A · DZY Loves Chessboard](https://codeforces.com/problemset/problem/445/A) | 1200 | tags: dfs and similar, implementation (not checked) |
| 2 | core | contest | Codeforces | [217A · Ice Skating](https://codeforces.com/problemset/problem/217/A) | 1200 | tags: brute force, dfs and similar, dsu, graphs (not checked) |
| 3 | core | contest | Codeforces | [1311B · WeirdSort](https://codeforces.com/problemset/problem/1311/B) | 1200 | Which positions can be sorted freely |
| 4 | core | ladder | Codeforces | [1433D · Districts Connection](https://codeforces.com/problemset/problem/1433/D) | 1200 | tags: constructive algorithms, dfs and similar (not checked) |
| 5 | core | ladder | Codeforces | [1327B · Princesses and Princes](https://codeforces.com/problemset/problem/1327/B) | 1200 | tags: brute force, graphs, greedy (not checked) |
| 6 | core | leetcode | LeetCode | [LC 1971 · Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | One traversal from the source. Start here. |
| 7 | core | leetcode | LeetCode | [LC 200 · Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | BFS or DFS on a grid; count components |
| 8 | core | topic | CSES | [CSES 1667 · Message Route](https://cses.fi/problemset/task/1667) | Easy | BFS shortest path, then print the path using parents |
| 9 | core | own | own | AL-W09-T1 · Adjacency list, BFS and DFS | own | Print BFS order, distances and DFS order from a blank file |
| 10 | core | own | own | AL-W09-T2 · Count connected components | own | Loop over all vertices and start a traversal at each unseen one |
| 11 | extra | ladder | Codeforces | [292B · Network Topology](https://codeforces.com/problemset/problem/292/B) | 1200 | tags: graphs, implementation (not checked) |
| 12 | extra | ladder | Codeforces | [1428B · Belted Rooms](https://codeforces.com/problemset/problem/1428/B) | 1200 | tags: graphs, implementation (not checked) |
| 13 | extra | ladder | Codeforces | [1559C · Mocha and Hiking](https://codeforces.com/problemset/problem/1559/C) | 1200 | tags: constructive algorithms, graphs (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 695 · Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium | The same traversal, now returning a size |
| 15 | extra | topic | CSES | [CSES 1668 · Building Teams](https://cses.fi/problemset/task/1668) | Medium | Split a graph into two groups (two colours) |
| 16 | extra | own | own | AL-W09-T3 · Friend suggestions | own | For one person, list friends of friends who are not friends, most mutual friends first |

## Week 10 · Graphs 2: topological sort, union-find, Kruskal

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [2023A · Concatenation of Arrays](https://codeforces.com/problemset/problem/2023/A) | 1300 | tags: constructive algorithms, greedy, math, sortings (not checked) |
| 2 | core | contest | Codeforces | [1810C · Make It Permutation](https://codeforces.com/problemset/problem/1810/C) | 1300 | tags: brute force, greedy, sortings (not checked) |
| 3 | core | contest | Codeforces | [2176C · Odd Process](https://codeforces.com/problemset/problem/2176/C) | 1300 | tags: greedy, sortings (not checked) |
| 4 | core | ladder | Codeforces | [94B · Friends](https://codeforces.com/problemset/problem/94/B) | 1300 | tags: graphs, implementation, math (not checked) |
| 5 | core | ladder | Codeforces | [1617C · Paprika and Permutation](https://codeforces.com/problemset/problem/1617/C) | 1300 | tags: binary search, greedy, math, sortings (not checked) |
| 6 | core | leetcode | LeetCode | [LC 207 · Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | Cycle detection with topological sort |
| 7 | core | leetcode | LeetCode | [LC 684 · Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Medium | Union-find: find the edge that closes a cycle |
| 8 | core | topic | CSES | [CSES 1675 · Road Reparation](https://cses.fi/problemset/task/1675) | Medium | Minimum spanning tree with Kruskal; report IMPOSSIBLE |
| 9 | core | own | own | AL-W10-T1 · Topological sort by in-degree | own | Trace by hand, then code; report a cycle |
| 10 | core | own | own | AL-W10-T2 · Union-find with path compression | own | find and unite from a blank file, then answer same-group queries |
| 11 | extra | ladder | Codeforces | [2187A · Restricted Sorting](https://codeforces.com/problemset/problem/2187/A) | 1300 | tags: greedy, sortings (not checked) |
| 12 | extra | ladder | Codeforces | [570B · Simple Game](https://codeforces.com/problemset/problem/570/B) | 1300 | tags: constructive algorithms, games, greedy, implementation, math (not checked) |
| 13 | extra | ladder | Codeforces | [1157B · Long Number](https://codeforces.com/problemset/problem/1157/B) | 1300 | tags: greedy (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 210 · Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | Return the order itself |
| 15 | extra | topic | CSES | [CSES 1676 · Road Construction](https://cses.fi/problemset/task/1676) | Medium | Union-find that also keeps group sizes and the number of groups |
| 16 | extra | own | own | AL-W10-T3 · Topological sort by DFS | own | Order by finish time; detect a back edge |

## Week 11 · Graphs 3: Prim, Dijkstra, Bellman-Ford

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1217A · Creating a Character](https://codeforces.com/problemset/problem/1217/A) | 1300 | A formula, then clamp it to the legal range |
| 2 | core | contest | Codeforces | [271B · Prime Matrix](https://codeforces.com/problemset/problem/271/B) | 1300 | tags: binary search, brute force, math, number theory (not checked) |
| 3 | core | contest | Codeforces | [1667A · Make it Increasing](https://codeforces.com/problemset/problem/1667/A) | 1300 | tags: brute force, greedy, math (not checked) |
| 4 | core | ladder | Codeforces | [1826C · Dreaming of Freedom](https://codeforces.com/problemset/problem/1826/C) | 1300 | tags: greedy, math, number theory (not checked) |
| 5 | core | ladder | Codeforces | [1238B · Kill \`Em All](https://codeforces.com/problemset/problem/1238/B) | 1300 | tags: greedy, sortings (not checked) |
| 6 | core | leetcode | LeetCode | [LC 743 · Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium | Dijkstra from one source |
| 7 | core | leetcode | LeetCode | [LC 1584 · Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Medium | Minimum spanning tree with Prim |
| 8 | core | topic | CSES | [CSES 1671 · Shortest Routes I](https://cses.fi/problemset/task/1671) | Medium | Dijkstra with long long distances |
| 9 | core | own | own | AL-W11-T1 · Trace Dijkstra by hand | own | 6-vertex trace before any code |
| 10 | core | own | own | AL-W11-T2 · Prim, Dijkstra, Bellman-Ford from blank | own | Implement all three; report a negative cycle |
| 11 | extra | ladder | Codeforces | [1768C · Elemental Decompress](https://codeforces.com/problemset/problem/1768/C) | 1300 | tags: constructive algorithms, greedy, implementation, sortings (not checked) |
| 12 | extra | ladder | Codeforces | [1291B · Array Sharpening](https://codeforces.com/problemset/problem/1291/B) | 1300 | tags: greedy, implementation (not checked) |
| 13 | extra | ladder | Codeforces | [1766C · Hamiltonian Wall](https://codeforces.com/problemset/problem/1766/C) | 1300 | tags: dp, implementation (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 787 · Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Medium | Bellman-Ford with a limited number of rounds |
| 15 | extra | topic | CSES | [CSES 1673 · High Score](https://cses.fi/problemset/task/1673) | Medium | Bellman-Ford and a cycle that can be used |
| 16 | extra | own | own | AL-W11-T3 · Print the shortest path | own | Path rebuilding with a parent array |

## Week 12 · Floyd-Warshall, and the orientation test

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1868A · Fill in the Matrix](https://codeforces.com/problemset/problem/1868/A) | 1300 | tags: constructive algorithms, implementation (not checked) |
| 2 | core | contest | Codeforces | [1029A · Many Equal Substrings](https://codeforces.com/problemset/problem/1029/A) | 1300 | tags: implementation, strings (not checked) |
| 3 | core | contest | Codeforces | [2200D · Portal](https://codeforces.com/problemset/problem/2200/D) | 1300 | tags: greedy, sortings (not checked) |
| 4 | core | ladder | Codeforces | [1157C1 · Increasing Subsequence (easy version)](https://codeforces.com/problemset/problem/1157/C1) | 1300 | tags: greedy (not checked) |
| 5 | core | ladder | Codeforces | [716B · Complete the Word](https://codeforces.com/problemset/problem/716/B) | 1300 | tags: greedy, two pointers (not checked) |
| 6 | core | leetcode | LeetCode | [LC 1334 · Find the City With the Smallest Number of Neighbors at a Threshold Distance](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) | Medium | All-pairs shortest paths |
| 7 | core | leetcode | LeetCode | [LC 1462 · Course Schedule IV](https://leetcode.com/problems/course-schedule-iv/) | Medium | Reachability between all pairs |
| 8 | core | topic | CSES | [CSES 1672 · Shortest Routes II](https://cses.fi/problemset/task/1672) | Medium | Floyd-Warshall with many queries |
| 9 | core | own | own | AL-W12-T1 · Floyd-Warshall with paths | own | k loop outermost; rebuild a path |
| 10 | core | own | own | AL-W12-T2 · Orientation and segment intersection | own | Cross-product test from a blank file |
| 11 | extra | ladder | Codeforces | [220A · Little Elephant and Problem](https://codeforces.com/problemset/problem/220/A) | 1300 | tags: implementation, sortings (not checked) |
| 12 | extra | ladder | Codeforces | [1322A · Unusual Competitions](https://codeforces.com/problemset/problem/1322/A) | 1300 | tags: greedy (not checked) |
| 13 | extra | ladder | Codeforces | [1585C · Minimize Distance](https://codeforces.com/problemset/problem/1585/C) | 1300 | tags: greedy (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 399 · Evaluate Division](https://leetcode.com/problems/evaluate-division/) | Medium | All-pairs idea with products |
| 15 | extra | topic | CSES | [CSES 2190 · Line Segment Intersection](https://cses.fi/problemset/task/2190) | Medium | Orientation test on segments |
| 16 | extra | own | own | AL-W12-T3 · Check Floyd-Warshall against Dijkstra | own | Testing with random graphs |

## Week 13 · Graham scan

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1942C1 · Bessie's Birthday Cake (Easy Version)](https://codeforces.com/problemset/problem/1942/C1) | 1300 | tags: geometry, greedy, math (not checked) |
| 2 | core | contest | Codeforces | [750B · New Year and North Pole](https://codeforces.com/problemset/problem/750/B) | 1300 | Simulation with rules that must always hold |
| 3 | core | contest | Codeforces | [227A · Where do I Turn?](https://codeforces.com/problemset/problem/227/A) | 1300 | tags: geometry (not checked) |
| 4 | core | ladder | Codeforces | [1307B · Cow and Friend](https://codeforces.com/problemset/problem/1307/B) | 1300 | tags: geometry, greedy, math (not checked) |
| 5 | core | ladder | Codeforces | [820B · Mister B and Angle in Polygon](https://codeforces.com/problemset/problem/820/B) | 1300 | tags: constructive algorithms, geometry, math (not checked) |
| 6 | core | leetcode | LeetCode | [LC 1232 · Check If It Is a Straight Line](https://leetcode.com/problems/check-if-it-is-a-straight-line/) | Easy | Cross product tests if points are on one line |
| 7 | core | leetcode | LeetCode | [LC 973 · K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium | Compare squared distances; no square root |
| 8 | core | topic | CSES | [CSES 2189 · Point Location Test (CSES, Geometry)](https://cses.fi/problemset/task/2189) | own | Left, right or on the line, by cross product |
| 9 | core | own | own | AL-W13-T1 · Graham scan | own | Hull in counter-clockwise order from the lowest point, from a blank file |
| 10 | core | own | own | AL-W13-T2 · Degenerate cases | own | All collinear, fewer than three points, duplicates |
| 11 | extra | ladder | Codeforces | [40A · Find Color](https://codeforces.com/problemset/problem/40/A) | 1300 | tags: constructive algorithms, geometry, implementation, math (not checked) |
| 12 | extra | ladder | Codeforces | [1271C · Shawarma Tent](https://codeforces.com/problemset/problem/1271/C) | 1300 | tags: brute force, geometry, greedy, implementation (not checked) |
| 13 | extra | ladder | Codeforces | [1165C · Good String](https://codeforces.com/problemset/problem/1165/C) | 1300 | tags: greedy (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 587 · Erect the Fence](https://leetcode.com/problems/erect-the-fence/) | Hard | Convex hull that keeps every point on the boundary |
| 15 | extra | topic | CSES | [CSES 2195 · Convex Hull (CSES, Geometry)](https://cses.fi/problemset/task/2195) | own | Your hull on a judge; check how points on an edge are counted |
| 16 | extra | own | own | AL-W13-T3 · Hull on 100,000 points, timed | own | Time the sort and the scan apart; the sort dominates |

## Week 14 · String matching: naive and Rabin-Karp

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1063A · Oh Those Palindromes](https://codeforces.com/problemset/problem/1063/A) | 1300 | tags: constructive algorithms, strings (not checked) |
| 2 | core | contest | Codeforces | [798B · Mike and strings](https://codeforces.com/problemset/problem/798/B) | 1300 | tags: brute force, dp, strings (not checked) |
| 3 | core | contest | Codeforces | [612A · The Text Splitting](https://codeforces.com/problemset/problem/612/A) | 1300 | tags: brute force, implementation, strings (not checked) |
| 4 | core | ladder | Codeforces | [598B · Queries on a String](https://codeforces.com/problemset/problem/598/B) | 1300 | tags: implementation, strings (not checked) |
| 5 | core | ladder | Codeforces | [1096B · Substring Removal](https://codeforces.com/problemset/problem/1096/B) | 1300 | tags: combinatorics, math, strings (not checked) |
| 6 | core | leetcode | LeetCode | [LC 796 · Rotate String](https://leetcode.com/problems/rotate-string/) | Easy | Naive matching first, then search for the pattern inside s + s |
| 7 | core | leetcode | LeetCode | [LC 1668 · Maximum Repeating Substring](https://leetcode.com/problems/maximum-repeating-substring/) | Easy | Search for the word repeated k times, k = 1, 2, 3 … |
| 8 | core | topic | CSES | [CSES 1753 · String Matching (CSES, String Algorithms)](https://cses.fi/problemset/task/1753) | own | Count matches with Rabin-Karp under a time limit |
| 9 | core | own | own | AL-W14-T1 · Naive matching with comparison count C | own | Count every letter comparison |
| 10 | core | own | own | AL-W14-T2 · Rabin-Karp on 1,000,000 letters | own | Report time and spurious hits |
| 11 | extra | ladder | Codeforces | [1220C · Substring Game in the Lesson](https://codeforces.com/problemset/problem/1220/C) | 1300 | tags: games, greedy, strings (not checked) |
| 12 | extra | ladder | Codeforces | [946C · String Transformation](https://codeforces.com/problemset/problem/946/C) | 1300 | tags: greedy, strings (not checked) |
| 13 | extra | ladder | Codeforces | [318B · Strings of Power](https://codeforces.com/problemset/problem/318/B) | 1300 | tags: implementation, strings, two pointers (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 5 · Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Medium | Expand around each centre |
| 15 | extra | topic | CSES | [CSES 1732 · Finding Borders (CSES, String Algorithms)](https://cses.fi/problemset/task/1732) | own | Compare prefix and suffix hashes |
| 16 | extra | own | own | AL-W14-T3 · Choose a bad modulus | own | Make a spurious hit on purpose and print the two different strings |

## Week 15 · Number theory and backtracking; final

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [2194C · Secret message](https://codeforces.com/problemset/problem/2194/C) | 1300 | tags: bitmasks, brute force, dp, math, number theory (not checked) |
| 2 | core | contest | Codeforces | [611B · New Year and Old Property](https://codeforces.com/problemset/problem/611/B) | 1300 | tags: bitmasks, brute force, implementation (not checked) |
| 3 | core | contest | Codeforces | [1155C · Alarm Clocks Everywhere](https://codeforces.com/problemset/problem/1155/C) | 1300 | tags: math, number theory (not checked) |
| 4 | core | ladder | Codeforces | [371B · Fox Dividing Cheese](https://codeforces.com/problemset/problem/371/B) | 1300 | tags: math, number theory (not checked) |
| 5 | core | ladder | Codeforces | [876B · Divisiblity of Differences](https://codeforces.com/problemset/problem/876/B) | 1300 | tags: implementation, math, number theory (not checked) |
| 6 | core | leetcode | LeetCode | [LC 202 · Happy Number](https://leetcode.com/problems/happy-number/) | Easy | Digit arithmetic and finding a repeating cycle |
| 7 | core | leetcode | LeetCode | [LC 78 · Subsets](https://leetcode.com/problems/subsets/) | Medium | Backtracking: choose, explore, un-choose |
| 8 | core | topic | CSES | [CSES 1095 · CSES, Mathematics: Exponentiation](https://cses.fi/problemset/task/1095) | Easy | Modular exponentiation by squaring |
| 9 | core | own | own | Algo-W15-T1 · Extended Euclid and modular inverse, from a blank file | own | Return gcd, x and y; use x to find an inverse |
| 10 | core | own | own | Algo-W15-T2 · N-Queens: count solutions for n = 1 to 8 | own | Prune with column and diagonal arrays |
| 11 | extra | ladder | Codeforces | [192A · Funky Numbers](https://codeforces.com/problemset/problem/192/A) | 1300 | tags: binary search, brute force, implementation (not checked) |
| 12 | extra | ladder | Codeforces | [870C · Maximum splitting](https://codeforces.com/problemset/problem/870/C) | 1300 | tags: dp, greedy, math, number theory (not checked) |
| 13 | extra | ladder | Codeforces | [2217C · Grid Covering](https://codeforces.com/problemset/problem/2217/C) | 1300 | tags: chinese remainder theorem, math, number theory (not checked) |
| 14 | extra | leetcode | LeetCode | [LC 51 · N-Queens](https://leetcode.com/problems/n-queens/) | Hard | The syllabus backtracking item, judged |
| 15 | extra | topic | CSES | [CSES 1624 · CSES, Introductory Problems: Chessboard and Queens](https://cses.fi/problemset/task/1624) | Medium | Backtracking with blocked squares |
| 16 | extra | own | own | Algo-W15-T3 · Sieve to 10^6 and fractional knapsack, from a blank file | own | Cross out multiples; sort items by value per weight |

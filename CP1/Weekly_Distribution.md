# CP1 · Weekly distribution

This file is built from the weekly JSON files. Do not edit it by hand.

Core = contest + home core.

| Week | Topic | Band | Contest | Home core | Home extra | Total | By kind | By rating |
|---:|---|---|---:|---:|---:|---:|---|---|
| 1 | Reading a problem, input and output, overflow, the six habits | 800 | 4 | 6 | 6 | 16 | contest: 4, ladder: 12 | 800: 16 |
| 2 | Casework and early exit | 800 | 4 | 6 | 6 | 16 | contest: 4, ladder: 12 | 800: 16 |
| 3 | Brute force enumeration: fix one variable, loop the other | 800-900 | 4 | 6 | 6 | 16 | contest: 4, ladder: 12 | 800: 13, 900: 3 |
| 4 | Frequency counting: array as a counter, map, set | 900 | 4 | 6 | 6 | 16 | contest: 4, ladder: 12 | 900: 16 |
| 5 | Sorting then one scan; custom comparators; pair | 900 | 4 | 6 | 6 | 16 | contest: 4, ladder: 12 | 900: 16 |
| 6 | Greedy by exchange | 900 | 4 | 6 | 6 | 16 | contest: 4, ladder: 12 | 900: 16 |
| 7 | Number theory 1: divisibility, gcd and lcm, primes and divisors to √n | 900 | 4 | 6 | 6 | 16 | contest: 4, ladder: 10, topic: 2 | 900: 16 |
| 8 | Mid contest. Debugging and stress testing | 900 | 4 | 4 | 4 | 12 | contest: 4, ladder: 8 | 900: 10, 1000: 2 |
| 9 | Simulation, run-length encoding, string scanning | 1000 | 4 | 6 | 6 | 16 | contest: 4, ladder: 12 | 1000: 16 |
| 10 | Constructive patterns | 1000 | 4 | 6 | 6 | 16 | contest: 4, ladder: 12 | 1000: 16 |
| 11 | Parity and invariants. Number theory 2: modular arithmetic | 1000 | 4 | 6 | 6 | 16 | contest: 4, ladder: 10, topic: 2 | 1000: 16 |
| 12 | Prefix sums and precomputation | 1000 | 4 | 6 | 6 | 16 | contest: 4, ladder: 12 | 1000: 16 |
| 13 | Two pointers and the sliding window | 1000 | 4 | 6 | 6 | 16 | contest: 4, ladder: 12 | 1000: 16 |
| 14 | Bits and subsets; working backwards | 1000-1100 | 4 | 6 | 6 | 16 | contest: 4, ladder: 12 | 1000: 11, 1100: 5 |
| 15 | Revision, contest strategy, final contest | 900-1100 | 4 | 4 | 4 | 12 | contest: 4, ladder: 8 | 900: 5, 1000: 6, 1100: 1 |
| **All** | | | 60 | 86 | 86 | 232 | contest: 60, ladder: 168, topic: 4 | 800: 45, 900: 82, 1000: 99, 1100: 6 |

## Week 01 · Reading a problem, input and output, overflow, the six habits

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [151A · Soft Drinking](https://codeforces.com/problemset/problem/151/A) | 800 | Take the smallest of several limits |
| 2 | core | contest | Codeforces | [431A · Black Square](https://codeforces.com/problemset/problem/431/A) | 800 | Add up a total while reading a string |
| 3 | core | contest | Codeforces | [1003A · Polycarp's Pockets](https://codeforces.com/problemset/problem/1003/A) | 800 | Count equal values |
| 4 | core | contest | Codeforces | [1196A · Three Piles of Candies](https://codeforces.com/problemset/problem/1196/A) | 800 | Large numbers and integer division |
| 5 | core | ladder | Codeforces | [1624A · Plus One on the Subset](https://codeforces.com/problemset/problem/1624/A) | 800 | Running max and running min in one pass |
| 6 | core | ladder | Codeforces | [758A · Holiday Of Equality](https://codeforces.com/problemset/problem/758/A) | 800 | Running max together with a sum; \`long long\` |
| 7 | core | ladder | Codeforces | [1206A · Choose Two Numbers](https://codeforces.com/problemset/problem/1206/A) | 800 | Running max on two arrays |
| 8 | core | ladder | Codeforces | [702A · Maximum Increase](https://codeforces.com/problemset/problem/702/A) | 800 | A running streak length and a running best |
| 9 | core | ladder | Codeforces | [1296A · Array with Odd Sum](https://codeforces.com/problemset/problem/1296/A) | 800 | Counting odd and even values while reading |
| 10 | core | ladder | Codeforces | [1234A · Equalize Prices Again](https://codeforces.com/problemset/problem/1234/A) | 800 | Average rounded up with integer division; \`long long\` |
| 11 | extra | ladder | Codeforces | [1367B · Even Array](https://codeforces.com/problemset/problem/1367/B) | 800 | Counting two kinds of mismatch in one pass; parity |
| 12 | extra | ladder | Codeforces | [22A · Second Order Statistics](https://codeforces.com/problemset/problem/22/A) | 800 | Two trackers: smallest and second smallest distinct value; sentinel |
| 13 | extra | ladder | Codeforces | [1005A · Tanya and Stairways](https://codeforces.com/problemset/problem/1005/A) | 800 | Splitting a sequence into runs; sentinel |
| 14 | extra | ladder | Codeforces | [1287A · Angry Students](https://codeforces.com/problemset/problem/1287/A) | 800 | One pass that remembers the last important position |
| 15 | extra | ladder | Codeforces | [1006A · Adjacent Replacements](https://codeforces.com/problemset/problem/1006/A) | 800 | Changing each value by its parity while reading |
| 16 | extra | ladder | Codeforces | [999A · Mishka and Contest](https://codeforces.com/problemset/problem/999/A) | 800 | Taking from both ends; early exit when both are blocked |

## Week 02 · Casework and early exit

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1669A · Division?](https://codeforces.com/problemset/problem/1669/A) | 800 | An ordered if / else chain |
| 2 | core | contest | Codeforces | [1619A · Square String?](https://codeforces.com/problemset/problem/1619/A) | 800 | Check the cheap condition first |
| 3 | core | contest | Codeforces | [1426A · Floor Number](https://codeforces.com/problemset/problem/1426/A) | 800 | One special case, then ceiling division |
| 4 | core | contest | Codeforces | [1114A · Got Any Grapes?](https://codeforces.com/problemset/problem/1114/A) | 800 | Serve the most limited demand first |
| 5 | core | ladder | Codeforces | [1915A · Odd One Out](https://codeforces.com/problemset/problem/1915/A) | 800 | Few comparisons that cover every case |
| 6 | core | ladder | Codeforces | [723A · The New Year: Meeting Friends](https://codeforces.com/problemset/problem/723/A) | 800 | Replacing many order cases with \`min\` and \`max\` |
| 7 | core | ladder | Codeforces | [1281A · Suffix Three](https://codeforces.com/problemset/problem/1281/A) | 800 | One case for each word ending; string indexing |
| 8 | core | ladder | Codeforces | [1360A · Minimal Square](https://codeforces.com/problemset/problem/1360/A) | 800 | \`max\` instead of an if-chain |
| 9 | core | ladder | Codeforces | [1311A · Add Odd or Subtract Even](https://codeforces.com/problemset/problem/1311/A) | 800 | Cases from the sign and the parity of a difference |
| 10 | core | ladder | Codeforces | [1294A · Collecting Coins](https://codeforces.com/problemset/problem/1294/A) | 800 | Maximum of three, then a divisibility check |
| 11 | extra | ladder | Codeforces | [1551A · Polycarp and Coins](https://codeforces.com/problemset/problem/1551/A) | 800 | Cases from the remainder after dividing by 3 |
| 12 | extra | ladder | Codeforces | [1451A · Subtract or Divide](https://codeforces.com/problemset/problem/1451/A) | 800 | Small special cases first, then parity |
| 13 | extra | ladder | Codeforces | [1343B · Balanced Array](https://codeforces.com/problemset/problem/1343/B) | 800 | Early exit when no answer exists, then build one |
| 14 | extra | ladder | Codeforces | [1207A · There Are Two Types Of Burgers](https://codeforces.com/problemset/problem/1207/A) | 800 | Take the better option first; \`min\` to cap an amount |
| 15 | extra | ladder | Codeforces | [1118A · Water Buying](https://codeforces.com/problemset/problem/1118/A) | 800 | Two price cases and one leftover; \`long long\` |
| 16 | extra | ladder | Codeforces | [1257A · Two Rival Students](https://codeforces.com/problemset/problem/1257/A) | 800 | \`min\` to cap an answer at its limit |

## Week 03 · Brute force enumeration: fix one variable, loop the other

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1520B · Ordinary Numbers](https://codeforces.com/problemset/problem/1520/B) | 800 | Build the candidates instead of testing every number |
| 2 | core | contest | Codeforces | [330A · Cakeminator](https://codeforces.com/problemset/problem/330/A) | 800 | Count rows and columns, then fix the overlap |
| 3 | core | contest | Codeforces | [1183A · Nearest Interesting Number](https://codeforces.com/problemset/problem/1183/A) | 800 | Try values one by one |
| 4 | core | contest | Codeforces | [1228A · Distinct Digits](https://codeforces.com/problemset/problem/1228/A) | 800 | Scan a range and test each number |
| 5 | core | ladder | Codeforces | [378A · Playing with Dice](https://codeforces.com/problemset/problem/378/A) | 800 | Enumerate the six faces, comparing absolute distance to each player |
| 6 | core | ladder | Codeforces | [711A · Bus to Udayland](https://codeforces.com/problemset/problem/711/A) | 800 | Scan each five-seat row for two adjacent free seats, stop immediately |
| 7 | core | ladder | Codeforces | [1097A · Gennady and a Card Game](https://codeforces.com/problemset/problem/1097/A) | 800 | Compare two-character tokens field by field over a small list |
| 8 | core | ladder | Codeforces | [935A · Fafa and his Company](https://codeforces.com/problemset/problem/935/A) | 800 | Leaders must divide the rest, so count divisors of n below n |
| 9 | core | ladder | Codeforces | [1015A · Points in Segments](https://codeforces.com/problemset/problem/1015/A) | 800 | Mark covered positions in a boolean array, then list the unmarked |
| 10 | core | ladder | Codeforces | [1560A · Dislike of Threes](https://codeforces.com/problemset/problem/1560/A) | 800 | Precompute the filtered sequence once, then answer queries by index |
| 11 | extra | ladder | Codeforces | [1230A · Dawid and Bags of Candies](https://codeforces.com/problemset/problem/1230/A) | 800 | Enumerate all subsets of four bags for an equal split |
| 12 | extra | ladder | Codeforces | [894A · QAQ](https://codeforces.com/problemset/problem/894/A) | 800 | Keep running counts of Q and QA to count QAQ subsequences |
| 13 | extra | ladder | Codeforces | [1512B · Almost Rectangle](https://codeforces.com/problemset/problem/1512/B) | 800 | Case-split on whether the two stars share row, column, or neither |
| 14 | extra | ladder | Codeforces | [1808A · Lucky Numbers](https://codeforces.com/problemset/problem/1808/A) | 900 | tags: brute force, implementation (not checked) |
| 15 | extra | ladder | Codeforces | [1823B · Sort with Step](https://codeforces.com/problemset/problem/1823/B) | 900 | tags: brute force, math, sortings (not checked) |
| 16 | extra | ladder | Codeforces | [1559B · Mocha and Red and Blue](https://codeforces.com/problemset/problem/1559/B) | 900 | tags: dp, greedy (not checked) |

## Week 04 · Frequency counting: array as a counter, map, set

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1794B · Not Dividing](https://codeforces.com/problemset/problem/1794/B) | 900 | tags: constructive algorithms, greedy, math (not checked) |
| 2 | core | contest | Codeforces | [1471A · Strange Partition](https://codeforces.com/problemset/problem/1471/A) | 900 | tags: greedy, math, number theory (not checked) |
| 3 | core | contest | Codeforces | [1337B · Kana and Dragon Quest game](https://codeforces.com/problemset/problem/1337/B) | 900 | tags: greedy, implementation, math (not checked) |
| 4 | core | contest | Codeforces | [1535B · Array Reodering](https://codeforces.com/problemset/problem/1535/B) | 900 | tags: brute force, greedy, math, number theory, sortings (not checked) |
| 5 | core | ladder | Codeforces | [1296B · Food Buying](https://codeforces.com/problemset/problem/1296/B) | 900 | Simulate a shrinking process; it ends fast |
| 6 | core | ladder | Codeforces | [1679A · AvtoBus](https://codeforces.com/problemset/problem/1679/A) | 900 | tags: brute force, greedy, math, number theory (not checked) |
| 7 | core | ladder | Codeforces | [1742C · Stripes](https://codeforces.com/problemset/problem/1742/C) | 900 | tags: implementation (not checked) |
| 8 | core | ladder | Codeforces | [1607B · Odd Grasshopper](https://codeforces.com/problemset/problem/1607/B) | 900 | tags: math (not checked) |
| 9 | core | ladder | Codeforces | [567A · Lineland Mail](https://codeforces.com/problemset/problem/567/A) | 900 | tags: greedy, implementation (not checked) |
| 10 | core | ladder | Codeforces | [1606A · AB Balance](https://codeforces.com/problemset/problem/1606/A) | 900 | tags: strings (not checked) |
| 11 | extra | ladder | Codeforces | [1665B · Array Cloning Technique](https://codeforces.com/problemset/problem/1665/B) | 900 | tags: constructive algorithms, greedy, sortings (not checked) |
| 12 | extra | ladder | Codeforces | [1714A · Everyone Loves to Sleep](https://codeforces.com/problemset/problem/1714/A) | 900 | tags: implementation, math (not checked) |
| 13 | extra | ladder | Codeforces | [1555A · PizzaForces](https://codeforces.com/problemset/problem/1555/A) | 900 | tags: brute force, math (not checked) |
| 14 | extra | ladder | Codeforces | [1833B · Restore the Weather](https://codeforces.com/problemset/problem/1833/B) | 900 | tags: greedy, sortings (not checked) |
| 15 | extra | ladder | Codeforces | [1771A · Hossam and Combinatorics](https://codeforces.com/problemset/problem/1771/A) | 900 | tags: combinatorics, math, sortings (not checked) |
| 16 | extra | ladder | Codeforces | [1709B · Also Try Minecraft](https://codeforces.com/problemset/problem/1709/B) | 900 | tags: data structures, dp, implementation (not checked) |

## Week 05 · Sorting then one scan; custom comparators; pair

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [801B · Valued Keys](https://codeforces.com/problemset/problem/801/B) | 900 | Think about what the answer can be, then check it |
| 2 | core | contest | Codeforces | [745A · Hongcow Learns the Cyclic Shift](https://codeforces.com/problemset/problem/745/A) | 900 | Count different strings |
| 3 | core | contest | Codeforces | [868A · Bark to Unlock](https://codeforces.com/problemset/problem/868/A) | 900 | Try every ordered pair |
| 4 | core | contest | Codeforces | [820A · Mister B and Book Reading](https://codeforces.com/problemset/problem/820/A) | 900 | Day by day simulation |
| 5 | core | ladder | Codeforces | [412B · Network Configuration](https://codeforces.com/problemset/problem/412/B) | 900 | Sort once, then read the k-th largest value directly |
| 6 | core | ladder | Codeforces | [989A · A Blend of Springtime](https://codeforces.com/problemset/problem/989/A) | 900 | Check every group of three neighbouring characters |
| 7 | core | ladder | Codeforces | [981A · Antipalindrome](https://codeforces.com/problemset/problem/981/A) | 900 | Try all substrings and keep the longest that is not a palindrome |
| 8 | core | ladder | Codeforces | [879A · Borya's Diagnosis](https://codeforces.com/problemset/problem/879/A) | 900 | Keep a running day; move each doctor's day past it by adding the period |
| 9 | core | ladder | Codeforces | [616A · Comparing Two Long Integers](https://codeforces.com/problemset/problem/616/A) | 900 | Remove leading zeros, compare lengths, then compare digit by digit |
| 10 | core | ladder | Codeforces | [299B · Ksusha the Squirrel](https://codeforces.com/problemset/problem/299/B) | 900 | Count the longest run of obstacles; reset the counter at a gap |
| 11 | extra | ladder | Codeforces | [160A · Twins](https://codeforces.com/problemset/problem/160/A) | 900 | tags: greedy, sortings (not checked) |
| 12 | extra | ladder | Codeforces | [893A · Chess For Three](https://codeforces.com/problemset/problem/893/A) | 900 | Simulation: track the two players; the third is fixed because the numbers sum to 6 |
| 13 | extra | ladder | Codeforces | [622B · The Time](https://codeforces.com/problemset/problem/622/B) | 900 | Clock arithmetic: carry with / 60, wrap the hours with % 24 |
| 14 | extra | ladder | Codeforces | [834A · The Useless Toy](https://codeforces.com/problemset/problem/834/A) | 900 | Put the arrows on a cycle of 4 and turn n % 4 steps |
| 15 | extra | ladder | Codeforces | [916A · Jamie and Alarm Snooze](https://codeforces.com/problemset/problem/916/A) | 900 | Move the clock back step by step until a digit is 7 |
| 16 | extra | ladder | Codeforces | [580A · Kefa and First Steps](https://codeforces.com/problemset/problem/580/A) | 900 | tags: brute force, dp, implementation (not checked) |

## Week 06 · Greedy by exchange

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1141B · Maximal Continuous Rest](https://codeforces.com/problemset/problem/1141/B) | 900 | Longest run on a circle |
| 2 | core | contest | Codeforces | [621A · Wet Shark and Odd and Even](https://codeforces.com/problemset/problem/621/A) | 900 | Fix the parity with the smallest change |
| 3 | core | contest | Codeforces | [1248B · Grow The Tree](https://codeforces.com/problemset/problem/1248/B) | 900 | Sort, then split into two groups |
| 4 | core | contest | Codeforces | [1197A · DIY Wooden Ladder](https://codeforces.com/problemset/problem/1197/A) | 900 | Sort and use the two largest |
| 5 | core | ladder | Codeforces | [1216B · Shooting](https://codeforces.com/problemset/problem/1216/B) | 900 | Sort from large to small; cost grows with position, so the big ones go first |
| 6 | core | ladder | Codeforces | [1011A · Stages](https://codeforces.com/problemset/problem/1011/A) | 900 | Sort the letters, then take the next letter that is at least two places ahead |
| 7 | core | ladder | Codeforces | [991B · Getting an A](https://codeforces.com/problemset/problem/991/B) | 900 | Sort, then raise the smallest grade to 5 until the average is enough |
| 8 | core | ladder | Codeforces | [1144B · Parity Alternated Deletions](https://codeforces.com/problemset/problem/1144/B) | 900 | Split by parity, then delete the smallest extra elements of the larger group |
| 9 | core | ladder | Codeforces | [839A · Arya and Bran](https://codeforces.com/problemset/problem/839/A) | 900 | Carry the leftovers forward; give at most 8 a day; stop at the target |
| 10 | core | ladder | Codeforces | [1106C · Lunar New Year and Number Division](https://codeforces.com/problemset/problem/1106/C) | 900 | Sort, then pair the smallest with the largest; use long long |
| 11 | extra | ladder | Codeforces | [1201A · Important Exam](https://codeforces.com/problemset/problem/1201/A) | 900 | For each column, choose the most frequent answer |
| 12 | extra | ladder | Codeforces | [1283B · Candies Division](https://codeforces.com/problemset/problem/1283/B) | 900 | Give everyone n / k, then give the leftovers to at most k / 2 children |
| 13 | extra | ladder | Codeforces | [1272A · Three Friends](https://codeforces.com/problemset/problem/1272/A) | 900 | The total distance is twice the range; move both ends in by one |
| 14 | extra | ladder | Codeforces | [572A · Arrays](https://codeforces.com/problemset/problem/572/A) | 900 | Compare the k-th smallest of A with the m-th largest of B |
| 15 | extra | ladder | Codeforces | [1093B · Letters Rearranging](https://codeforces.com/problemset/problem/1093/B) | 900 | Sorting breaks the palindrome unless all characters are the same |
| 16 | extra | ladder | Codeforces | [501A · Contest](https://codeforces.com/problemset/problem/501/A) | 900 | Score each player with the max of two integer formulas, then compare |

## Week 07 · Number theory 1: divisibility, gcd and lcm, primes and divisors to √n

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1374B · Multiply by 2, divide by 6](https://codeforces.com/problemset/problem/1374/B) | 900 | Count the factors 2 and 3 |
| 2 | core | contest | Codeforces | [34B · Sale](https://codeforces.com/problemset/problem/34/B) | 900 | Sort, then take only what helps |
| 3 | core | contest | Codeforces | [977B · Two-gram](https://codeforces.com/problemset/problem/977/B) | 900 | Count pairs with a map |
| 4 | core | contest | Codeforces | [439A · Devu, the Singer and Churu, the Joker](https://codeforces.com/problemset/problem/439/A) | 900 | Count the forced time first |
| 5 | core | topic | Codeforces | [999B · Reversing Encryption](https://codeforces.com/problemset/problem/999/B) | 900 | Find the divisors of n in increasing order, and reverse a prefix for each |
| 6 | core | topic | Codeforces | [26A · Almost Prime](https://codeforces.com/problemset/problem/26/A) | 900 | Count the numbers that have exactly two different prime divisors |
| 7 | core | ladder | Codeforces | [1624B · Make AP](https://codeforces.com/problemset/problem/1624/B) | 900 | Three candidates only: change a, b or c, and test divisibility |
| 8 | core | ladder | Codeforces | [1335B · Construct the String](https://codeforces.com/problemset/problem/1335/B) | 900 | Use the remainder to repeat a pattern of b letters |
| 9 | core | ladder | Codeforces | [913A · Modular Exponentiation](https://codeforces.com/problemset/problem/913/A) | 900 | Powers of two and remainder; stop early before overflow |
| 10 | core | ladder | Codeforces | [1324A · Yet Another Tetris Problem](https://codeforces.com/problemset/problem/1324/A) | 900 | Adding 2 never changes odd or even, so test all columns with % 2 |
| 11 | extra | ladder | Codeforces | [588A · Duff and Meat](https://codeforces.com/problemset/problem/588/A) | 900 | Revision: running minimum, buy at the lowest price so far |
| 12 | extra | ladder | Codeforces | [747B · Mammoth's Genome Decoding](https://codeforces.com/problemset/problem/747/B) | 900 | Count each letter, check it is possible, then fill the gaps; uses divisibility |
| 13 | extra | ladder | Codeforces | [1440B · Sum of Medians](https://codeforces.com/problemset/problem/1440/B) | 900 | Sort, then take medians from the large end; division that rounds up |
| 14 | extra | ladder | Codeforces | [1110A · Parity](https://codeforces.com/problemset/problem/1110/A) | 900 | With an even base, only the last digit decides odd or even |
| 15 | extra | ladder | Codeforces | [1462C · Unique Number](https://codeforces.com/problemset/problem/1462/C) | 900 | Use the largest digits first to keep the number short |
| 16 | extra | ladder | Codeforces | [1206B · Make Product Equal One](https://codeforces.com/problemset/problem/1206/B) | 900 | Move every value to 1 or -1, then fix the sign of the product |

## Week 08 · Mid contest. Debugging and stress testing

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | CP1-mid-A · Mid problem A, held back | 900 | exam problem |
| 2 | core | contest | Codeforces | CP1-mid-B · Mid problem B, held back | 900 | exam problem |
| 3 | core | contest | Codeforces | CP1-mid-C · Mid problem C, held back | 1000 | exam problem |
| 4 | core | contest | Codeforces | CP1-mid-D · Mid problem D, held back | 1000 | exam problem |
| 5 | core | ladder | Codeforces | [96A · Football](https://codeforces.com/problemset/problem/96/A) | 900 | tags: implementation, strings (not checked) |
| 6 | core | ladder | Codeforces | [1850D · Balanced Round](https://codeforces.com/problemset/problem/1850/D) | 900 | tags: brute force, greedy, implementation, sortings (not checked) |
| 7 | core | ladder | Codeforces | [1883B · Chemistry](https://codeforces.com/problemset/problem/1883/B) | 900 | tags: strings (not checked) |
| 8 | core | ladder | Codeforces | [1343A · Candies](https://codeforces.com/problemset/problem/1343/A) | 900 | tags: brute force, math (not checked) |
| 9 | extra | ladder | Codeforces | [1875A · Jellyfish and Undertale](https://codeforces.com/problemset/problem/1875/A) | 900 | tags: brute force, greedy (not checked) |
| 10 | extra | ladder | Codeforces | [1855B · Longest Divisors Interval](https://codeforces.com/problemset/problem/1855/B) | 900 | tags: brute force, combinatorics, greedy, math, number theory (not checked) |
| 11 | extra | ladder | Codeforces | [1668B · Social Distance](https://codeforces.com/problemset/problem/1668/B) | 900 | tags: greedy, math, sortings (not checked) |
| 12 | extra | ladder | Codeforces | [1818B · Indivisible](https://codeforces.com/problemset/problem/1818/B) | 900 | tags: constructive algorithms (not checked) |

## Week 09 · Simulation, run-length encoding, string scanning

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [1770A · Koxia and Whiteboards](https://codeforces.com/problemset/problem/1770/A) | 1000 | tags: brute force, greedy (not checked) |
| 2 | core | contest | Codeforces | [1721B · Deadly Laser](https://codeforces.com/problemset/problem/1721/B) | 1000 | tags: implementation (not checked) |
| 3 | core | contest | Codeforces | [1811B · Conveyor Belts](https://codeforces.com/problemset/problem/1811/B) | 1000 | tags: implementation, math (not checked) |
| 4 | core | contest | Codeforces | [1671B · Consecutive Points Segment](https://codeforces.com/problemset/problem/1671/B) | 1000 | tags: brute force, math, sortings (not checked) |
| 5 | core | ladder | Codeforces | [1913B · Swap and Delete](https://codeforces.com/problemset/problem/1913/B) | 1000 | tags: strings (not checked) |
| 6 | core | ladder | Codeforces | [1841B · Keep it Beautiful](https://codeforces.com/problemset/problem/1841/B) | 1000 | tags: implementation (not checked) |
| 7 | core | ladder | Codeforces | [1766B · Notepad#](https://codeforces.com/problemset/problem/1766/B) | 1000 | tags: implementation (not checked) |
| 8 | core | ladder | Codeforces | [1613B · Absent Remainder](https://codeforces.com/problemset/problem/1613/B) | 1000 | tags: greedy, implementation, sortings (not checked) |
| 9 | core | ladder | Codeforces | [699A · Launch of Collider](https://codeforces.com/problemset/problem/699/A) | 1000 | tags: implementation (not checked) |
| 10 | core | ladder | Codeforces | [1796B · Asterisk-Minor Template](https://codeforces.com/problemset/problem/1796/B) | 1000 | tags: implementation, strings (not checked) |
| 11 | extra | ladder | Codeforces | [1849B · Monsters](https://codeforces.com/problemset/problem/1849/B) | 1000 | tags: greedy, math, sortings (not checked) |
| 12 | extra | ladder | Codeforces | [1837C · Best Binary String](https://codeforces.com/problemset/problem/1837/C) | 1000 | tags: constructive algorithms, greedy (not checked) |
| 13 | extra | ladder | Codeforces | [1713B · Optimal Reduction](https://codeforces.com/problemset/problem/1713/B) | 1000 | tags: constructive algorithms, sortings (not checked) |
| 14 | extra | ladder | Codeforces | [1605B · Reverse Sort](https://codeforces.com/problemset/problem/1605/B) | 1000 | tags: greedy, sortings (not checked) |
| 15 | extra | ladder | Codeforces | [1798B · Three Sevens](https://codeforces.com/problemset/problem/1798/B) | 1000 | tags: brute force, data structures, greedy, implementation (not checked) |
| 16 | extra | ladder | Codeforces | [1802B · Settlement of Guinea Pigs](https://codeforces.com/problemset/problem/1802/B) | 1000 | tags: greedy, implementation, math (not checked) |

## Week 10 · Constructive patterns

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [124A · The number of positions](https://codeforces.com/problemset/problem/124/A) | 1000 | tags: math (not checked) |
| 2 | core | contest | Codeforces | [139A · Petr and Book](https://codeforces.com/problemset/problem/139/A) | 1000 | tags: implementation (not checked) |
| 3 | core | contest | Codeforces | [268B · Buttons](https://codeforces.com/problemset/problem/268/B) | 1000 | tags: implementation, math (not checked) |
| 4 | core | contest | Codeforces | [1256A · Payment Without Change](https://codeforces.com/problemset/problem/1256/A) | 1000 | tags: math (not checked) |
| 5 | core | ladder | Codeforces | [1831B · Array merging](https://codeforces.com/problemset/problem/1831/B) | 1000 | tags: constructive algorithms, greedy (not checked) |
| 6 | core | ladder | Codeforces | [688B · Lovely Palindromes](https://codeforces.com/problemset/problem/688/B) | 1000 | tags: constructive algorithms, math (not checked) |
| 7 | core | ladder | Codeforces | [1715B · Beautiful Array](https://codeforces.com/problemset/problem/1715/B) | 1000 | tags: constructive algorithms, greedy, math (not checked) |
| 8 | core | ladder | Codeforces | [1520C · Not Adjacent Matrix](https://codeforces.com/problemset/problem/1520/C) | 1000 | tags: constructive algorithms (not checked) |
| 9 | core | ladder | Codeforces | [1659A · Red Versus Blue](https://codeforces.com/problemset/problem/1659/A) | 1000 | tags: constructive algorithms, greedy, implementation, math (not checked) |
| 10 | core | ladder | Codeforces | [1326A · Bad Ugly Numbers](https://codeforces.com/problemset/problem/1326/A) | 1000 | tags: constructive algorithms, number theory (not checked) |
| 11 | extra | ladder | Codeforces | [1521A · Nastia and Nearly Good Numbers](https://codeforces.com/problemset/problem/1521/A) | 1000 | tags: constructive algorithms, math, number theory (not checked) |
| 12 | extra | ladder | Codeforces | [1353C · Board Moves](https://codeforces.com/problemset/problem/1353/C) | 1000 | tags: math (not checked) |
| 13 | extra | ladder | Codeforces | [1691B · Shoe Shuffling](https://codeforces.com/problemset/problem/1691/B) | 1000 | tags: constructive algorithms, greedy, implementation, two pointers (not checked) |
| 14 | extra | ladder | Codeforces | [1614B · Divan and a New Project](https://codeforces.com/problemset/problem/1614/B) | 1000 | tags: constructive algorithms, sortings (not checked) |
| 15 | extra | ladder | Codeforces | [1490B · Balanced Remainders](https://codeforces.com/problemset/problem/1490/B) | 1000 | tags: brute force, constructive algorithms, math (not checked) |
| 16 | extra | ladder | Codeforces | [1772C · Different Differences](https://codeforces.com/problemset/problem/1772/C) | 1000 | tags: constructive algorithms, greedy, math (not checked) |

## Week 11 · Parity and invariants. Number theory 2: modular arithmetic

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [864A · Fair Game](https://codeforces.com/problemset/problem/864/A) | 1000 | Count how often each value appears |
| 2 | core | contest | Codeforces | [652B · z-sort](https://codeforces.com/problemset/problem/652/B) | 1000 | Sort, then rearrange |
| 3 | core | contest | Codeforces | [939B · Hamster Farm](https://codeforces.com/problemset/problem/939/B) | 1000 | Compare remainders |
| 4 | core | contest | Codeforces | [849A · Odds and Ends](https://codeforces.com/problemset/problem/849/A) | 1000 | A parity argument |
| 5 | core | ladder | Codeforces | [1195A · Drinks Choosing](https://codeforces.com/problemset/problem/1195/A) | 1000 | Pair equal choices first. The odd leftovers then share |
| 6 | core | topic | Codeforces | [990A · Commentary Boxes](https://codeforces.com/problemset/problem/990/A) | 1000 | Use n mod m to compare building up with taking away |
| 7 | core | ladder | Codeforces | [1100A · Roman and Browser](https://codeforces.com/problemset/problem/1100/A) | 1000 | Try every remainder class modulo k and keep the best |
| 8 | core | ladder | Codeforces | [1153A · Serval and Bus](https://codeforces.com/problemset/problem/1153/A) | 1000 | First arrival at or after t, by ceiling division |
| 9 | core | ladder | Codeforces | [816A · Karen and Morning](https://codeforces.com/problemset/problem/816/A) | 1000 | Step a clock minute by minute, with wrap-around by remainder |
| 10 | core | topic | Codeforces | [13A · Numbers](https://codeforces.com/problemset/problem/13/A) | 1000 | Digits of a number in many bases by % and /, then reduce by gcd |
| 11 | extra | ladder | Codeforces | [90A · Cableway](https://codeforces.com/problemset/problem/90/A) | 1000 | Ceiling division for each group, then the latest arrival |
| 12 | extra | ladder | Codeforces | [299A · Ksusha and Array](https://codeforces.com/problemset/problem/299/A) | 1000 | The array gcd, and a check that it is present |
| 13 | extra | ladder | Codeforces | [831A · Unimodal Array](https://codeforces.com/problemset/problem/831/A) | 1000 | Track a phase that can only move forward |
| 14 | extra | ladder | Codeforces | [887A · Div. 64](https://codeforces.com/problemset/problem/887/A) | 1000 | Divisibility by 64 read from the binary digits |
| 15 | extra | ladder | Codeforces | [1023B · Pair of Toys](https://codeforces.com/problemset/problem/1023/B) | 1000 | Count values in the overlap of two ranges, with long long |
| 16 | extra | ladder | Codeforces | [1084A · The Fair Nut and Elevator](https://codeforces.com/problemset/problem/1084/A) | 1000 | Fix one floor, sum the cost, try every floor |

## Week 12 · Prefix sums and precomputation

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [230A · Dragons](https://codeforces.com/problemset/problem/230/A) | 1000 | Sort, then process in order |
| 2 | core | contest | Codeforces | [476A · Dreamoon and Stairs](https://codeforces.com/problemset/problem/476/A) | 1000 | Smallest count that is a multiple |
| 3 | core | contest | Codeforces | [1676D · X-Sum](https://codeforces.com/problemset/problem/1676/D) | 1000 | Precompute diagonal sums |
| 4 | core | contest | Codeforces | [670B · Game of Robots](https://codeforces.com/problemset/problem/670/B) | 1000 | Find the block that holds position k |
| 5 | core | ladder | Codeforces | [1277A · Happy Birthday, Polycarp!](https://codeforces.com/problemset/problem/1277/A) | 1000 | Generate the 81 numbers made of one repeated digit, then count |
| 6 | core | ladder | Codeforces | [893B · Beautiful Divisors](https://codeforces.com/problemset/problem/893/B) | 1000 | Generate the few special numbers first, then test each as a divisor |
| 7 | core | ladder | Codeforces | [620B · Grandfather Dovlet’s calculator](https://codeforces.com/problemset/problem/620/B) | 1000 | A small table of segments per digit, then sum over the range |
| 8 | core | ladder | Codeforces | [357A · Group of Students](https://codeforces.com/problemset/problem/357/A) | 1000 | Move a cut point and keep a running sum for both groups |
| 9 | core | ladder | Codeforces | [1469B · Red and Blue](https://codeforces.com/problemset/problem/1469/B) | 1000 | The best prefix sum of each of two arrays |
| 10 | core | ladder | Codeforces | [978C · Letters](https://codeforces.com/problemset/problem/978/C) | 1000 | Prefix sums of block sizes, then find the block of each query |
| 11 | extra | ladder | Codeforces | [14B · Young Photographer](https://codeforces.com/problemset/problem/14/B) | 1000 | Overlap of many segments: largest left end, smallest right end |
| 12 | extra | ladder | Codeforces | [1374C · Move Brackets](https://codeforces.com/problemset/problem/1374/C) | 1000 | Running balance and its minimum |
| 13 | extra | ladder | Codeforces | [777A · Shell Game](https://codeforces.com/problemset/problem/777/A) | 1000 | Swaps repeat with period six, so reduce n mod 6 (week 11 link) |
| 14 | extra | ladder | Codeforces | [742A · Arpa’s hard exam and Mehrdad’s naive cheat](https://codeforces.com/problemset/problem/742/A) | 1000 | Last digits repeat with period four (week 11 link) |
| 15 | extra | ladder | Codeforces | [1237A · Balanced Rating Changes](https://codeforces.com/problemset/problem/1237/A) | 1000 | Halve the numbers and alternate the rounding on odds (parity) |
| 16 | extra | ladder | Codeforces | [1447B · Numbers Box](https://codeforces.com/problemset/problem/1447/B) | 1000 | The parity of the count of negatives never changes (invariant) |

## Week 13 · Two pointers and the sliding window

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [37A · Towers](https://codeforces.com/problemset/problem/37/A) | 1000 | Sort, then count runs |
| 2 | core | contest | Codeforces | [441A · Valera and Antique Items](https://codeforces.com/problemset/problem/441/A) | 1000 | Check each group for any good item |
| 3 | core | contest | Codeforces | [385A · Bear and Raspberry](https://codeforces.com/problemset/problem/385/A) | 1000 | Scan neighbouring pairs |
| 4 | core | contest | Codeforces | [1197B · Pillars](https://codeforces.com/problemset/problem/1197/B) | 1000 | Walk in from the shape of the heights |
| 5 | core | ladder | Codeforces | [1077B · Disturbed People](https://codeforces.com/problemset/problem/1077/B) | 1000 | Scan three neighbours at a time and fix a bad pattern at once |
| 6 | core | ladder | Codeforces | [733A · Grasshopper And the String](https://codeforces.com/problemset/problem/733/A) | 1000 | Longest gap between marked positions; count the virtual end too |
| 7 | core | ladder | Codeforces | [1027A · Palindromic Twist](https://codeforces.com/problemset/problem/1027/A) | 1000 | Compare mirrored letters from both ends; the gap must be 0 or 2 |
| 8 | core | ladder | Codeforces | [1073B · Vasya and Books](https://codeforces.com/problemset/problem/1073/B) | 1000 | One pointer that only moves forward answers every query |
| 9 | core | ladder | Codeforces | [725A · Jumping Ball](https://codeforces.com/problemset/problem/725/A) | 1000 | Scan in from the left end and from the right end |
| 10 | core | ladder | Codeforces | [1040A · Palindrome Dance](https://codeforces.com/problemset/problem/1040/A) | 1000 | Pair mirrored positions and pay the cheaper colour |
| 11 | extra | ladder | Codeforces | [1199A · City Day](https://codeforces.com/problemset/problem/1199/A) | 1000 | Check each day against a window on both sides; clamp at the ends |
| 12 | extra | ladder | Codeforces | [1139B · Chocolates](https://codeforces.com/problemset/problem/1139/B) | 1000 | Sweep from right to left with a running cap; use long long |
| 13 | extra | ladder | Codeforces | [499A · Watching a movie](https://codeforces.com/problemset/problem/499/A) | 1000 | Skip in whole blocks; the remainder is what is left to watch |
| 14 | extra | ladder | Codeforces | [507A · Amr and Music](https://codeforces.com/problemset/problem/507/A) | 1000 | Sort (cost, index) pairs, then take the cheapest while the budget lasts |
| 15 | extra | ladder | Codeforces | [1203A · Circle of Students](https://codeforces.com/problemset/problem/1203/A) | 1000 | Walk around a ring in both directions with wraparound |
| 16 | extra | ladder | Codeforces | [672B · Different is Good](https://codeforces.com/problemset/problem/672/B) | 1000 | Count distinct letters; more than 26 letters is impossible |

## Week 14 · Bits and subsets; working backwards

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | [118A · String Task](https://codeforces.com/problemset/problem/118/A) | 1000 | tags: implementation, strings (not checked) |
| 2 | core | contest | Codeforces | [1342A · Road To Zero](https://codeforces.com/problemset/problem/1342/A) | 1000 | tags: greedy, math (not checked) |
| 3 | core | contest | Codeforces | [1567B · MEXor Mixup](https://codeforces.com/problemset/problem/1567/B) | 1000 | tags: bitmasks, greedy (not checked) |
| 4 | core | contest | Codeforces | [313B · Ilya and Queries](https://codeforces.com/problemset/problem/313/B) | 1100 | Prefix sums for range questions |
| 5 | core | ladder | Codeforces | [1A · Theatre Square](https://codeforces.com/problemset/problem/1/A) | 1000 | tags: math (not checked) |
| 6 | core | ladder | Codeforces | [122A · Lucky Division](https://codeforces.com/problemset/problem/122/A) | 1000 | tags: brute force, number theory (not checked) |
| 7 | core | ladder | Codeforces | [58A · Chat room](https://codeforces.com/problemset/problem/58/A) | 1000 | tags: greedy, strings (not checked) |
| 8 | core | ladder | Codeforces | [579A · Raising Bacteria](https://codeforces.com/problemset/problem/579/A) | 1000 | tags: bitmasks (not checked) |
| 9 | core | ladder | Codeforces | [1632B · Roof Construction](https://codeforces.com/problemset/problem/1632/B) | 1000 | tags: bitmasks, constructive algorithms (not checked) |
| 10 | core | ladder | Codeforces | [1979B · XOR Sequences](https://codeforces.com/problemset/problem/1979/B) | 1000 | tags: bitmasks, greedy (not checked) |
| 11 | extra | ladder | Codeforces | [1690D · Black and White Stripe](https://codeforces.com/problemset/problem/1690/D) | 1000 | tags: implementation, two pointers (not checked) |
| 12 | extra | ladder | Codeforces | [1840C · Ski Resort](https://codeforces.com/problemset/problem/1840/C) | 1000 | tags: combinatorics, math, two pointers (not checked) |
| 13 | extra | ladder | Codeforces | [1202A · You Are Given Two Binary Strings...](https://codeforces.com/problemset/problem/1202/A) | 1100 | Read binary strings from the right: lowest set bit and trailing zeros |
| 14 | extra | ladder | Codeforces | [433A · Kitahara Haruki's Gift](https://codeforces.com/problemset/problem/433/A) | 1100 | Keep only the counts; the answer is a parity condition on them |
| 15 | extra | ladder | Codeforces | [1335C · Two Teams Composing](https://codeforces.com/problemset/problem/1335/C) | 1100 | Use two facts only: the distinct count and the highest frequency |
| 16 | extra | ladder | Codeforces | [1038B · Non-Coprime Partition](https://codeforces.com/problemset/problem/1038/B) | 1100 | Show one construction and prove that the two sums share a factor |

## Week 15 · Revision, contest strategy, final contest

| # | Tier | Kind | Judge | Problem | Rating | Trains |
|---:|---|---|---|---|---|---|
| 1 | core | contest | Codeforces | CP1-final-A · Final problem A, held back | 900 | exam problem |
| 2 | core | contest | Codeforces | CP1-final-B · Final problem B, held back | 1000 | exam problem |
| 3 | core | contest | Codeforces | CP1-final-C · Final problem C, held back | 1000 | exam problem |
| 4 | core | contest | Codeforces | CP1-final-D · Final problem D, held back | 1100 | exam problem |
| 5 | core | ladder | Codeforces | [1971C · Clock and Strings](https://codeforces.com/problemset/problem/1971/C) | 900 | tags: implementation (not checked) |
| 6 | core | ladder | Codeforces | [1941C · Rudolf and the Ugly String](https://codeforces.com/problemset/problem/1941/C) | 900 | tags: dp, greedy, strings (not checked) |
| 7 | core | ladder | Codeforces | [1927B · Following the String](https://codeforces.com/problemset/problem/1927/B) | 900 | tags: constructive algorithms, greedy, strings (not checked) |
| 8 | core | ladder | Codeforces | [2132B · The Secret Number](https://codeforces.com/problemset/problem/2132/B) | 900 | tags: math (not checked) |
| 9 | extra | ladder | Codeforces | [1359A · Berland Poker](https://codeforces.com/problemset/problem/1359/A) | 1000 | tags: brute force, greedy, math (not checked) |
| 10 | extra | ladder | Codeforces | [2123C · Prefix Min and Suffix Max](https://codeforces.com/problemset/problem/2123/C) | 1000 | tags: brute force, data structures (not checked) |
| 11 | extra | ladder | Codeforces | [2114C · Need More Arrays](https://codeforces.com/problemset/problem/2114/C) | 1000 | tags: dp, greedy (not checked) |
| 12 | extra | ladder | Codeforces | [2093C · Simple Repetition](https://codeforces.com/problemset/problem/2093/C) | 1000 | tags: math, number theory (not checked) |

# CSE-1230 · C Taster — 20 very easy problems

For the last four weeks of the C course (CSE-1121/1122). Five problems a week. All are Codeforces rating 800.

Status: a proposal. The C course teacher must agree to give this list.

## 1 · Why this list

- A student meets an online judge before Competitive Programming 1 starts.
- A student arrives in CP1 with a Codeforces handle and about 20 solves.
- Every problem here can be solved in C. No C++ library is needed.
- Week 1 of CP1 can then start with the six habits, not with how to register.

## 2 · How to use it

1. In taster week 1 each student makes one Codeforces handle and gives it to the teacher. The handle is never changed.
2. Give five problems a week, in the order below. The order is easiest first inside each week.
3. A problem is done when the judge says "Accepted".
4. Whether the taster carries marks in the C course is for the C course teacher to decide. This file sets no marks.

## 3 · Where the list comes from

- All 20 are from `_shared/pools/CP1/W00_C_taster.csv`. That pool is used by no other week, so no problem here appears again in CP1.
- All 20 have `source = code-read bank`: Jamil's team read accepted solutions. The "Core idea" column is the pool's `teach_as` text, word for word.
- "Solved by" is the number of people who solved the problem on Codeforces, from the pool file.
- The "Core idea" is for the teacher. Do not print it for students. It gives the solution away.
- The grouping into four weeks and the "C skill" column are the writer's own. The statements were not re-read. Read each problem once before giving it.

## 4 · Taster week 1 — arithmetic, `if`, one formula

| # | Problem | Rating | Solved by | C skill it trains | Core idea (teacher only) | Club ladder |
|---|---|---|---|---|---|---|
| 1 | [546A · Soldier and Bananas](https://codeforces.com/problemset/problem/546/A) | 800 | 243,096 | `long long` for sums; `max` in place of `if` | Cost is k times triangular number w(w+1)/2; clamp deficit at zero |  |
| 2 | [1328A · Divisibility Problem](https://codeforces.com/problemset/problem/1328/A) | 800 | 135,912 | remainder with `%` | Steps to the next multiple equal b minus a mod b |  |
| 3 | [996A · Hit the Lottery](https://codeforces.com/problemset/problem/996/A) | 800 | 122,377 | division and remainder | Take as many of the largest bill as possible, then the next |  |
| 4 | [977A · Wrong Subtraction](https://codeforces.com/problemset/problem/977/A) | 800 | 224,811 | a loop with two cases | Simulate k steps: drop a trailing zero or decrement the last digit |  |
| 5 | [200B · Drinks](https://codeforces.com/problemset/problem/200/B) | 800 | 152,905 | accumulate while reading | Accumulate the sum while reading, then divide for the average |  |

## 5 · Taster week 2 — loops

| # | Problem | Rating | Solved by | C skill it trains | Core idea (teacher only) | Club ladder |
|---|---|---|---|---|---|---|
| 6 | [116A · Tram](https://codeforces.com/problemset/problem/116/A) | 800 | 181,468 | running max; accumulate while reading | Track a running total and its maximum in one pass |  |
| 7 | [148A · Insomnia cure](https://codeforces.com/problemset/problem/148/A) | 800 | 115,022 | loop over values; `%` | Loop over 1..d and count values divisible by any number |  |
| 8 | [732A · Buy a Shovel](https://codeforces.com/problemset/problem/732/A) | 800 | 91,147 | early exit | Find the smallest multiple of k ending in zero or r | yes |
| 9 | [271A · Beautiful Year](https://codeforces.com/problemset/problem/271/A) | 800 | 183,372 | early exit; digits with `/` and `%` | Increment until all four digits differ, checked by seen-digit array |  |
| 10 | [1702A · Round Down the Price](https://codeforces.com/problemset/problem/1702/A) | 800 | 38,566 | `long long`; powers of ten | Subtract the largest power of ten not exceeding the number | yes |

## 6 · Taster week 3 — strings as arrays of characters

| # | Problem | Rating | Solved by | C skill it trains | Core idea (teacher only) | Club ladder |
|---|---|---|---|---|---|---|
| 11 | [71A · Way Too Long Words](https://codeforces.com/problemset/problem/71/A) | 800 | 520,730 | casework on length | Abbreviate words longer than ten as first char, inner length, last char |  |
| 12 | [734A · Anton and Danik](https://codeforces.com/problemset/problem/734/A) | 800 | 201,573 | count while scanning | Count each letter in the string and compare the two counts |  |
| 13 | [110A · Nearly Lucky Number](https://codeforces.com/problemset/problem/110/A) | 800 | 205,852 | read a number as a string | Read the number as a string and count qualifying digits |  |
| 14 | [61A · Ultra-Fast Mathematician](https://codeforces.com/problemset/problem/61/A) | 800 | 139,864 | compare two strings position by position | XOR corresponding digits: print 1 exactly where the strings differ |  |
| 15 | [236A · Boy or Girl](https://codeforces.com/problemset/problem/236/A) | 800 | 290,427 | a seen array of 26; parity | Count distinct letters with a seen array and test parity | yes |

## 7 · Taster week 4 — arrays and nested loops

| # | Problem | Rating | Solved by | C skill it trains | Core idea (teacher only) | Club ladder |
|---|---|---|---|---|---|---|
| 16 | [268A · Games](https://codeforces.com/problemset/problem/268/A) | 800 | 106,608 | fix one variable, loop the other | Count ordered pairs where one team's home colour meets another's away | yes |
| 17 | [144A · Arrival of the General](https://codeforces.com/problemset/problem/144/A) | 800 | 125,029 | running max and min; index care | Count swaps moving first max forward and last min back |  |
| 18 | [469A · I Wanna Be the Guy](https://codeforces.com/problemset/problem/469/A) | 800 | 124,522 | a seen array | Union two lists into one seen array and count distinct levels |  |
| 19 | [266B · Queue at the School](https://codeforces.com/problemset/problem/266/B) | 800 | 170,812 | simulate round by round | Simulate t rounds of BG swaps, skipping the index just swapped |  |
| 20 | [510A · Fox And Snake](https://codeforces.com/problemset/problem/510/A) | 800 | 109,230 | row number with `%` | Row index modulo four selects which of three row patterns prints |  |

## 8 · What a student should be able to say after the 20

- I have a Codeforces handle and I gave it to my teacher.
- I can read the input format and the output format of a problem.
- I know what "Wrong answer", "Time limit exceeded" and "Runtime error" mean.
- I can test my program on the samples before I submit.
- I know that a sum can be too large for `int`.

## 9 · Spare problems

The pool has 30 problems. These 10 were not chosen. Most need an idea from CP1 (sorting, parity, two pointers) or are less well known. Use one as a replacement if a chosen problem is not suitable.

| Problem | Rating | Solved by | Core idea (teacher only) |
|---|---|---|---|
| [520A · Pangram](https://codeforces.com/problemset/problem/520/A) | 800 | 131,510 | A pangram is exactly 26 distinct letters after lowercasing |
| [381A · Sereja and Dima](https://codeforces.com/problemset/problem/381/A) | 800 | 93,458 | Two pointers from both ends, alternating who takes the larger end |
| [80A · Panoramix's Prediction](https://codeforces.com/problemset/problem/80/A) | 800 | 68,026 | Store a small prime table and test the two are adjacent |
| [1676B · Equal Candies](https://codeforces.com/problemset/problem/1676/B) | 800 | 62,207 | Total removals equal the sum minus n times the minimum |
| [1788A · One and Two](https://codeforces.com/problemset/problem/1788/A) | 800 | 57,234 | A running count of twos locates the balanced split point |
| [1669B · Triple](https://codeforces.com/problemset/problem/1669/B) | 800 | 57,183 | Index a count array by value to find one appearing thrice |
| [731A · Night at the Museum](https://codeforces.com/problemset/problem/731/A) | 800 | 54,131 | Distance on a letter wheel is min(d, 26-d) from the previous letter |
| [1783A · Make it Beautiful](https://codeforces.com/problemset/problem/1783/A) | 800 | 52,733 | Sort, then put the maximum first so no prefix is uniform |
| [1669C · Odd/Even Increments](https://codeforces.com/problemset/problem/1669/C) | 800 | 42,339 | Even positions must all share parity, and odd positions likewise |
| [1676C · Most Similar Words](https://codeforces.com/problemset/problem/1676/C) | 800 | 35,427 | Try all pairs and sum per-character absolute differences |

## 10 · For Jamil to decide

1. Does the C course teacher agree to give the list, and in which four weeks?
2. Does the taster carry marks in the C course, or is it only recorded?
3. Taster weeks 3 and 4 need strings and arrays. Check that the C course has taught them by then. If not, swap the week order.
4. 266B (Queue at the School) and 144A (Arrival of the General) are the hardest two here. Replace them from section 9 if the class is weak.

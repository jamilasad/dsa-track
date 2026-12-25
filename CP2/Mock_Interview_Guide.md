# CSE-2430 · Mock Interview Guide

**Marks:** 10 of 100. **When:** weeks 14 and 15.
**Shape (from the course frame):** one problem **solved aloud**, one problem **explained**.
**For:** the teacher, the TA, and the student. Section 6 is the page to give to students.

This guide is a proposal. The split of the 10 marks, the time for each student and the problem bank are not fixed by the frame. They are listed in section 8 for Jamil to decide.

---

## 1 · What the interview tests

A technical interview does not only ask "is the code right?". It asks four things:

1. Can you understand a problem and ask the right questions?
2. Can you find an approach and say why it works?
3. Can you write clean code while you talk?
4. Can you test your code and state its complexity?

This is CLO4 of the course: explain a solution aloud.

## 2 · The two parts

| Part | Time | Marks | What happens |
|---|---:|---:|---|
| **A · Solve aloud** | 12 min | 5 | The interviewer gives a problem the student has **not** seen. Easy or Medium. The student talks, plans, writes code and tests it. |
| **B · Explain** | 6 min | 5 | The interviewer picks one problem from the student's **own accepted Core list**. The student opens their own code and explains it. |
| Change-over | 2 min | — | The next student comes in |
| **Total for one student** | **20 min** | **10** | |

Part B also checks that the weekly Core work is the student's own. A student who cannot explain their own accepted code gets 0 for Part B. The teacher should then look at that student's weekly Core marks.

## 3 · Part A — the steps the student should follow

Teach these six steps in the week-14 class ("interview craft"). The interviewer marks against them.

| Step | What the student does | About |
|---|---|---|
| 1 · Repeat | Say the problem again in your own words. | 1 min |
| 2 · Ask | Ask about the limits and the edge cases. How big is n? Can the input be empty? Can numbers be negative? Are there duplicates? | 1 min |
| 3 · Example | Work one small example by hand, aloud. | 1 min |
| 4 · Plan | Say the simple (brute force) idea and its complexity. Then say a better idea. Say its complexity. Wait for the interviewer to say "go on". | 2–3 min |
| 5 · Code | Write the code. Say what each block does while you write. Use clear names. | 4–5 min |
| 6 · Test | Run your example through the code by hand. Then try one edge case. Say the final time and space complexity. | 2 min |

**A small example of the talk (LC 1 Two Sum).** This problem is only for the class demonstration. Do not use it in the real interview.

> "I get an array and a target. I must return the positions of two numbers that add up to the target. Can I use the same element twice? Is there always one answer?"
> "The simple way checks every pair. That is O(n²). A better way: I walk through the array once. For each number x, I ask if target − x was seen before. I keep the seen numbers in a hash map with their positions. That is O(n) time and O(n) memory."

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<int> twoSum(vector<int>& nums, int target) {
    unordered_map<int, int> seen;            // value -> position
    for (int i = 0; i < (int)nums.size(); i++) {
        int need = target - nums[i];
        if (seen.count(need)) {
            return {seen[need], i};
        }
        seen[nums[i]] = i;
    }
    return {};
}
```

> "Test: nums = [2, 7, 11, 15], target = 9. At i = 0 I need 7, it is not seen, I store 2. At i = 1 I need 2, it is seen at position 0. I return [0, 1]. Edge case: [3, 3] with target 6 works, because I check before I store."

## 4 · Marking

### Part A · Solve aloud (5 marks)

| Item | 0 | Half | Full | Marks |
|---|---|---|---|---:|
| Understanding | Starts to code at once | Repeats the problem, asks nothing | Repeats, asks about limits or edge cases, works an example | 1 |
| Approach | No working idea | A working idea, complexity missing or wrong | A working idea, right complexity, says why it is correct | 1.5 |
| Code | Does not run or is far from right | Right idea, small bugs | Correct and readable | 1.5 |
| Testing and talk | Silent, no test | Tests only when asked | Traces an example and an edge case without being asked; talks throughout | 1 |

A student who needs one small hint can still get full marks for Code. A student who needs the approach from the interviewer gets 0 for Approach and at most half for Code.

### Part B · Explain (5 marks)

| Item | What a full answer has | Marks |
|---|---|---:|
| The idea | The problem in one or two sentences. The key idea in plain words. | 1.5 |
| The code | Walks through their own code. Knows what each variable holds. | 1.5 |
| Complexity | Correct time and space complexity, with a reason. | 1 |
| A follow-up question | Answers one "what if" question. Examples: "What if n is 10 times larger?", "What breaks if this `<` becomes `<=`?", "Why a `long long` here?" | 1 |

**Mark sheet for one student** (print one line for each student; write the roll number, not the name)

| Roll | A problem | A1 /1 | A2 /1.5 | A3 /1.5 | A4 /1 | B problem | B1 /1.5 | B2 /1.5 | B3 /1 | B4 /1 | Total /10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | |

## 5 · For the interviewer

**Before the day**

1. Build the Part A bank (section 7). Solve every problem in it yourself first.
2. For each student, open their Codeforces handle and LeetCode profile. Pick two of their accepted Core problems for Part B: one to ask, one as a reserve. Prefer a problem from weeks 9–13.
3. Print the mark sheet. Book a quiet room or a corner of the lab.

**During the interview**

1. Be kind and plain. Many students have never done this. Start with "Take your time. Talk to me while you think."
2. Do not help in the first 4 minutes of Part A.
3. If the student is silent for 1 minute, ask "What are you thinking now?". This is not a hint.
4. If the student is stuck after 5 minutes, give **one** hint. Name the data structure or the pattern, not the solution. Write "H" on the mark sheet.
5. Stop Part A at 12 minutes, even if the code is not finished. Mark what is there.
6. In Part B the student may look at their own code. They may not look at an editorial.
7. Write the marks at once. Give the student one thing they did well and one thing to improve. It takes 30 seconds.

**Fairness**

- Do not give the same Part A problem to students who sit one after another. Rotate through the bank.
- Students who are waiting must not hear the interview.
- Two interviewers should mark the first three students together, so that their marking agrees.

## 6 · For the student (hand this section out in week 13)

**What will happen.** You come alone. It takes about 20 minutes. First you solve a new problem while you talk (12 minutes). Then you explain one problem from your own Core list (6 minutes). The interviewer chooses which one.

**How to prepare**

1. Pick 10 problems from your Core list. For each one, practise saying the idea in two sentences and the complexity in one.
2. Practise with a friend. One is the interviewer, one solves aloud. Use a timer of 12 minutes. Then change places.
3. Practise writing code without running it. Then trace it by hand.
4. Learn the six steps: repeat, ask, example, plan, code, test.

**On the day**

- Talk. A silent correct answer loses marks. A clear wrong start that you fix yourself earns marks.
- Say the simple idea first. Then improve it.
- If you are stuck, say what you tried and why it fails. Then ask for a hint. One hint costs little.
- Test your code before you say "done".
- If you do not know something, say "I am not sure". Do not guess and pretend.

**Common mistakes**

| Mistake | Do this |
|---|---|
| Writing code at once | Spend the first 4 minutes on steps 1–4 |
| Not asking about limits | Always ask how big n is |
| Saying "it is O(n)" with no reason | Say which loop gives the n |
| Forgetting the empty input or n = 1 | Try the smallest input in step 6 |
| Memorising code for Part B | Understand it. The follow-up question will show the difference |

## 7 · The Part A problem bank

The Part A problem must be one the student has not been given in the course. So it must **not** come from any week's home list or contest.

**Proposed source:** the 13 spare rows (week 0) of `_shared/pools/CP2/leetcode_pool.csv`. No weekly session uses them. They are linked-list and tree-recursion problems. These are classic interview topics, and this course does not re-teach them, so they test what the student kept from Data Structures.

| LC | Title | Difficulty | Topic |
|---|---|---|---|
| 24 | Swap Nodes in Pairs | Medium | Linked list, pointers |
| 142 | Linked List Cycle II | Medium | Linked list, slow and fast pointers |
| 287 | Find the Duplicate Number | Medium | Slow and fast pointers |
| 2095 | Delete the Middle Node of a Linked List | Medium | Linked list, slow and fast pointers |
| 2130 | Maximum Twin Sum of a Linked List | Medium | Linked list |
| 2181 | Merge Nodes in Between Zeros | Medium | Linked list |
| 2807 | Insert Greatest Common Divisors in Linked List | Medium | Linked list |
| 110 | Balanced Binary Tree | Easy | Recursion on a tree |
| 543 | Diameter of Binary Tree | Easy | Recursion on a tree |
| 559 | Maximum Depth of N-ary Tree | Easy | Recursion on a tree |
| 617 | Merge Two Binary Trees | Easy | Recursion on a tree |
| 1137 | N-th Tribonacci Number | Easy | Recursion basics. Use only as a warm-up |
| 1290 | Convert Binary Number in a Linked List to Integer | Easy | Linked list |

**Limits of this bank**

- It has 13 problems and only two topics. A section needs more variety. Students will also tell each other the problems after the first day.
- LC 287 is hard to solve in 12 minutes with the slow-and-fast method. Accept the sorting or the hash-set solution, and ask about the better one as a follow-up.
- The teacher should add 10 to 15 Mediums on arrays, hashing, two pointers and binary search that are **not** on any weekly list. This guide does not name them, because the weekly lists were still being written and a clash could not be checked.

## 8 · Time, and what Jamil must decide

**The time problem.** One interview is 20 minutes. Two 2-hour classes give 240 minutes. That is 12 students for one interviewer. A section is larger than that.

| Option | How | Cost |
|---|---|---|
| 1 · More interviewers | The teacher and 2 TAs interview in parallel in weeks 14 and 15. 36 students fit. | Needs 2 TAs who can mark. Less class time for the week-14 and week-15 topics |
| 2 · Use the Thursday slots too | Interviews also run on the two Thursdays of weeks 14 and 15, in place of part of the contest. | Contest C14 is shortened or lost for some students |
| 3 · Shorter interview | Part A 8 minutes with an Easy problem, Part B 4 minutes. 12 minutes for each student. | A weaker test of Part A |
| 4 · Extra booked slots | Students book a 20-minute slot outside class in weeks 14 and 15. | Teacher and TA hours outside the timetable |

**A mismatch to settle.** The week-15 sheet (`weeks/W15.md`) plans a **10-minute** interview and gives it only the last 40 minutes of the class. This guide plans 20 minutes. If the 10-minute plan is kept, use option 3 with Part A at 6 minutes and Part B at 3 minutes, and use Easy problems only in Part A. The mark tables in section 4 still work.

**More Part A problems.** The week-15 sheet names seven backtracking problems that are not on its home list: LC 17, LC 22, LC 40, LC 47, LC 77, LC 90, LC 784. They can join the bank. That sheet warns not to use LC 40 or LC 90 right after its Idea 2.

**Decisions for Jamil**

1. Which time option, given the real section size. And 20 minutes or 10 minutes for each student.
2. The 5 + 5 split of the 10 marks, and the mark tables in section 4.
3. Whether the week-0 spare LeetCode rows may be used as the Part A bank. The brief says weekly sessions must not use them. It does not say what they are for.
4. Whether TAs may give marks, or only the teacher.
5. Whether a student may sit the interview again after a very poor first try.

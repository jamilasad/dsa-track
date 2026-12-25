# What to check first

These points come from the 40 build sessions' own reports of 25 December 2026. Each one is something a session could not settle, or did differently from its instructions. Nothing here has been decided.

## All four courses

1. **Codeforces problems outside CP1 are not checked.** They were chosen by rating, by how many people solved them, and by the Codeforces tags. The sheets mark them "not checked" and give no hints. A teacher or TA should solve each Core problem before the week runs.
2. **Weeks 8 and 15 are unclear.** The sheets treat the Thursday contest as the mid or the final (problems A to C marked, D as practice). Decide whether the exam replaces that Thursday or is a separate sitting.
3. **Marking details are proposals.** How many solves earn a contest mark, how the weekly Core mark is counted, and the marks for each exam problem are all proposed in the course plans and need a decision.
4. **The Thursday contest is 2 hours outside the contact hours** of a 1-credit course. It needs a TA and a room every week, and the department's agreement.
5. **CSES numbers and links were written from memory.** Nobody opened them. Click each one once.
6. **About 20 LeetCode problems came from outside the common list**, where a week's pool was short. Each has a note in the `source` field of its week's `.json` file.
7. **Floor and Full are a little under 150 and 240**, because the mid weeks have shorter lists.

## CP1 (CSE-1230)

- **Exam bank:** three of the four spare sets have a 1000 where a 900 should be.
- **Week 8 home list is all rated 900** and known by tags only.
- **The lab manual's CLOs are proposed**, not taken from a department document. The CLO to PLO mapping is not written.
- **Dropping recursion, binary search and the sieve** was not checked against the approved syllabus.
- **The C taster** needs the C course teacher's agreement, and a decision on whether it carries marks.
- **The make-up sitting** is in week 15, the same week as the final.

## Data Structures Lab (CSE-2322)

- **`Workbook_Cut.md` and the weekly sheets were written at the same time**, so the `own` tasks in the two are not matched. The cut keeps 35 of the 113 non-LeetCode rows and drops the 15-row string bank.
- **Three new hand-written tasks** for weeks 13, 14 and 15 are described in one line each but not written out.
- **Marks:** assignment and lab test is 40 here (the syllabus table's heading says 10). Project is 20 and final 15, as the syllabus says; the older workbook had 15 and 20.
- **The mid lab is in week 7.** The older teaching plan had week 9.
- **Viva rounds** fit about 25 to 30 students beside the class task. A larger section needs more time.
- **Week 14 project demonstrations** fit about 5 groups in class.
- **The final practical** is inside the week 15 class (45 minutes of hashing, then a 75-minute exam). Hashing is not in it, because it is taught the same day. The two final sets test different structures.
- **Lab Test 2 includes a circular queue**, which is taught in the same week.
- **Four `own` tasks are Assiut problems.** Students must be able to join that Codeforces group, and their links are only in the `.md` sheets, not in the tracker.
- **The exam bank has no C++ model answers.**

## Algorithms Lab (CSE-2422)

- **Exam bank:** each of the four graded-contest sets has two problems and one empty slot. Add one 1100 to each contest 1 set and one 1200 to each contest 2 set.
- **Mock interviews (week 14)** do not fit in class: one interviewer sees about 10 students in two hours. The guide gives three options.
- **Graham scan (week 13):** geometry is still an open question. The week is kept and marked.
- **Five Hard LeetCode problems, not four:** LC 587 was added in week 13 as Extra.
- **LC 252 (Meeting Rooms) was left out** because it is believed to be a paid problem.
- **Week 8 has 4 LeetCode and 1 topic problem**, not 3 and 2, so that both Hard problems could be Extra.
- **The ladder problems rarely match the week's topic.** Week 10 has one graph-tagged problem; weeks 11 and 12 have none. This is allowed by the design, but worth seeing.
- **The week 11 sheet warns** that its Dijkstra demonstration may still give the right answer on the negative-edge example. Use the finished-mark version in class.
- **CLO weights:** the official weights are CLO1 70% and CLO2 30%, but the marks table tests CLO2 with about 40 marks.
- **The older teaching plan still says this lab runs beside CSE-2430.** It was not edited.

## CP2 (CSE-2430)

- **Exam bank:** all four spare sets are one step too hard (1400, 1400, 1400 for the mid), because the rows kept for them had no 1300s. The file lists six 1300s that can be swapped in.
- **Week 15's Extra ladder problems are 1400s**, not 1500 or 1600. Week 8's Extra also stops at 1400.
- **Mock interviews:** the guide plans 20 minutes a student and the week 15 sheet plans 10. Neither fits a full section in class time.
- **Week 6's Extra LeetCode problems are both Easy** (LC 455, LC 860), because the pool had only two Mediums for that week.
- **Week 10 has one Codeforces EDU task with no link** ("Cutting a graph"). Its name and section are from memory.
- **LC 239 is set in week 3** but its best method needs the deque taught in week 4. The sheets explain this.
- **Needs approval:** the 1400 target (the official CLO2 says 1200), the marks pattern (the syllabus header and its table disagree), and the move to semester 5.
- **`Spring_2027_Bridge.md`** assumes the algorithms course runs in its Autumn 2026 order, and names no easier problems, because the CP2 pools start at 1300.

## Across the pathway

- **1200 and 1400 to 1600 are thin** compared with "slightly less than 100 a rating". About 1,230 dealt problems were not used and can lengthen the lists with no repeat.
- **LeetCode is 160, with 18 Hard.** The target was 150 with 10 to 20 Hard.
- **The tracker is rebuilt on every run**, so work in a copy. The script that reads Codeforces handles has never made a live call.

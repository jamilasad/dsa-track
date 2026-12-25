#!/usr/bin/env python3
"""Build README.md, the dashboard of the repository, from the weekly JSON files.

Run from the repository root:  python3 _shared/build_dashboard.py
Run _shared/build_outputs.py first, so the task lists and trackers are current.
"""
import collections
import glob
import json
import os
import re

COURSES = [
    dict(dir='CP1', code='CSE-1230', title='Competitive Programming 1', sem=2, band='800 → 1000',
         extras=[('C taster, 20 problems', 'C_Taster_20.md')]),
    dict(dir='DS-Lab', code='CSE-2322', title='Data Structures Lab', sem=3, band='1100, plus a few 1200',
         extras=[('Workbook cut', 'Workbook_Cut.md')]),
    dict(dir='Algo-Lab', code='CSE-2422', title='Computer Algorithms Lab', sem=4, band='1200 → 1300',
         extras=[('Mock interview guide', 'Mock_Interview_Guide.md')]),
    dict(dir='CP2', code='CSE-2430', title='Competitive Programming 2', sem=5, band='1400 → 1600',
         extras=[('Mock interview guide', 'Mock_Interview_Guide.md'), ('Spring 2027 bridge', 'Spring_2027_Bridge.md')]),
]
FILES = [('Course plan', '00_Course_Plan.md'), ('Lab manual', 'Lab_Manual.md'), ('Task list', 'Task_List.md'),
         ('Weekly distribution', 'Weekly_Distribution.md'), ('Tracker (Excel)', 'Progress_Tracker.xlsx'),
         ('Exam bank', 'Exam_Bank.md'), ('TA guide', 'contests/TA_Guide.md')]


def load(path):
    try:
        with open(path, encoding='utf-8') as fh:
            return json.load(fh)
    except Exception:
        return None


def is_cf(p):
    return str(p.get('judge', 'Codeforces')).lower() == 'codeforces' and re.fullmatch(r'\d{3,4}', str(p.get('rating', '')))


def course_rows(c):
    rows, tot = [], collections.Counter()
    ratings, lc = collections.Counter(), collections.Counter()
    for w in range(1, 16):
        wk = load(f"{c['dir']}/weeks/W{w:02d}.json") or {}
        ct = load(f"{c['dir']}/contests/C{w:02d}.json") or {}
        home, contest = wk.get('problems', []) or [], ct.get('problems', []) or []
        core = len(contest) + sum(1 for p in home if str(p.get('tier', '')).lower() == 'core')
        extra = sum(1 for p in home if str(p.get('tier', '')).lower() == 'extra')
        kinds = collections.Counter(str(p.get('kind', '')).lower() for p in home)
        cf = len(contest) + sum(1 for p in home if str(p.get('judge', '')).lower() == 'codeforces')
        for p in contest + home:
            if is_cf(p) or p in contest:
                ratings[str(p.get('rating'))] += 1
            elif str(p.get('judge', '')).lower() == 'leetcode':
                lc[str(p.get('rating'))] += 1
        rows.append(dict(w=w, topic=wk.get('topic', '—'), band=wk.get('band', ''), core=core, extra=extra,
                         total=core + extra, cf=cf, lc=kinds['leetcode'], topic_n=kinds['topic'], own=kinds['own'],
                         sheet=os.path.exists(f"{c['dir']}/weeks/W{w:02d}.md"),
                         contest=os.path.exists(f"{c['dir']}/contests/C{w:02d}.md")))
        tot.update(dict(core=core, extra=extra, total=core + extra, cf=cf, lc=kinds['leetcode'],
                        topic=kinds['topic'], own=kinds['own']))
    return rows, tot, ratings, lc


def main():
    out = []
    out.append('# DSA Track — one pathway through four courses\n')
    out.append('**CP1 → Data Structures Lab → Algorithms Lab → CP2.** The aim is a student who can solve a '
               'Codeforces 1400-rated problem and pass a technical interview.\n')
    out.append('> **Status:** first full draft, built on 25 December 2026. It is for the teacher\'s review. '
               'It is not approved and it is not ready for students. Start with '
               '[what to check first](REVIEW_NOTES.md).\n')
    data = [(c, *course_rows(c)) for c in COURSES]

    out.append('## 1 · At a glance\n')
    out.append('| Course | Sem | Codeforces band | Problems | Core | Extra | Codeforces | LeetCode | Topic sets | Own tasks | Open |')
    out.append('|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|')
    g = collections.Counter()
    for c, rows, tot, ratings, lc in data:
        g.update(tot)
        out.append(f"| **{c['code']}** {c['title']} | {c['sem']} | {c['band']} | {tot['total']} | {tot['core']} | "
                   f"{tot['extra']} | {tot['cf']} | {tot['lc']} | {tot['topic']} | {tot['own']} | "
                   f"[Course plan]({c['dir']}/00_Course_Plan.md) · [weeks](#{c['dir'].lower()}) |")
    plan = '[Pathway plan](Pathway_Plan.md)' if os.path.exists('Pathway_Plan.md') else ''
    out.append(f"| **All four** | | | **{g['total']}** | **{g['core']}** | **{g['extra']}** | **{g['cf']}** | "
               f"**{g['lc']}** | **{g['topic']}** | **{g['own']}** | {plan} |")
    out.append('')
    out.append('Every week has 16 problems: **Core 10** (the floor, with the Thursday contest inside it) and '
               '**Extra 6** (the A+ part). Mid weeks are smaller.\n')

    out.append('## 2 · Codeforces problems by rating\n')
    order = ['800', '900', '1000', '1100', '1200', '1300', '1400', '1500', '1600']
    out.append('| Course | ' + ' | '.join(order) + ' | Total |')
    out.append('|---|' + '---:|' * (len(order) + 1))
    allr = collections.Counter()
    for c, rows, tot, ratings, lc in data:
        allr.update(ratings)
        out.append(f"| {c['dir']} | " + ' | '.join(str(ratings.get(r, 0) or '') for r in order) +
                   f" | {sum(ratings.get(r, 0) for r in order)} |")
    out.append('| **All** | ' + ' | '.join(f"**{allr.get(r, 0)}**" for r in order) +
               f" | **{sum(allr.get(r, 0) for r in order)}** |")
    out.append('')
    alllc = collections.Counter()
    for c, rows, tot, ratings, lc in data:
        alllc.update(lc)
    out.append(f"LeetCode: {alllc.get('Easy', 0)} Easy, {alllc.get('Medium', 0)} Medium, {alllc.get('Hard', 0)} Hard.\n")

    out.append('## 3 · The courses, week by week\n')
    for c, rows, tot, ratings, lc in data:
        out.append(f"<a id=\"{c['dir'].lower()}\"></a>\n")
        out.append(f"### {c['code']} · {c['title']} (semester {c['sem']}, band {c['band']})\n")
        links = [f"[{n}]({c['dir']}/{f})" for n, f in FILES + c['extras'] if os.path.exists(f"{c['dir']}/{f}")]
        out.append(' · '.join(links) + '\n')
        if not os.path.exists(f"{c['dir']}/Exam_Bank.md"):
            out.append('The exam bank and the TA guide for this course are kept in the teacher\'s private copy.\n')
        out.append('| Wk | Topic | Sheet | Contest | Core | Extra | Codeforces | LeetCode | Topic sets | Own |')
        out.append('|---:|---|---|---|---:|---:|---:|---:|---:|---:|')
        for r in rows:
            sheet = f"[W{r['w']:02d}]({c['dir']}/weeks/W{r['w']:02d}.md)" if r['sheet'] else 'missing'
            cont = f"[C{r['w']:02d}]({c['dir']}/contests/C{r['w']:02d}.md)" if r['contest'] else 'missing'
            out.append(f"| {r['w']} | {r['topic']} | {sheet} | {cont} | {r['core']} | {r['extra']} | {r['cf']} | "
                       f"{r['lc'] or ''} | {r['topic_n'] or ''} | {r['own'] or ''} |")
        out.append(f"| | **Total** | | | **{tot['core']}** | **{tot['extra']}** | **{tot['cf']}** | **{tot['lc']}** | "
                   f"**{tot['topic']}** | **{tot['own']}** |")
        out.append('')

    out.append('## 4 · Checks\n')
    checks = open('_shared/CHECKS.md', encoding='utf-8').read() if os.path.exists('_shared/CHECKS.md') else ''
    repeats = 'none' if re.search(r'## 4[^\n]*\n\s*\nNone', checks) else 'see the file'
    present = sum(1 for c, rows, *_ in data for r in rows if r['sheet'])
    contests = sum(1 for c, rows, *_ in data for r in rows if r['contest'])
    out.append(f"- Weekly sheets present: **{present} of 60**. Contests present: **{contests} of 60**.")
    out.append(f"- Problems used more than once: **{repeats}**. Full report: [_shared/CHECKS.md](_shared/CHECKS.md).")
    out.append('- Only CP1\'s Codeforces problems carry a technique read from accepted code. In the other three '
               'courses they were chosen by rating, solve count and tags, and the sheets say "not checked".\n')

    out.append('## 5 · How this is built\n')
    out.append('- [ABOUT.md](ABOUT.md): what each file is and what to know before trusting it.')
    out.append('- [BRIEF.md](BRIEF.md) and each course\'s `FRAME.md`: the instructions the 40 build sessions followed.')
    out.append('- `python3 _shared/build_outputs.py` rebuilds every task list, weekly distribution and tracker. '
               '`python3 _shared/build_dashboard.py` rebuilds this page.')
    out.append('')
    open('README.md', 'w', encoding='utf-8').write('\n'.join(out))
    print(f"README.md written: {g['total']} problems, {present} sheets, {contests} contests")


if __name__ == '__main__':
    main()

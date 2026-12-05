"""v6 step: schedule and due dates (Dec 4, 2026).

Usage: python3 s10_schedule_dates.py <unzipped course dir> [figure dir, unused]

1. HD: Booleans & Complex Forms moves from Fri 3/5 to Fri 2/12, so students practice
   Boolean construction before Individual Project Concept Sketches (2/19).
2. Class Schedule page: the Friday DUE cells match the Canvas assignments and their titles.
   Lectures, labs and the Gantt image are unchanged. The Quick Start pacing section comes off
   the page; each Your Track page keeps its own pacing.
3. Syllabus grade table: the Rapid Hand Drawing dates match Canvas.
4. Grade Breakdown page is deleted. The syllabus grade table covers it.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cclib import Course, rd, wr

X = sys.argv[1]
c = Course(X)


def swap(path, old, new):
    s = rd(path)
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"s10: expected 1 match in {os.path.basename(path)}, found {n}: {old[:90]}")
    wr(path, s.replace(old, new))


# ---------- 1. Booleans & Complex Forms due 2/12, 11:59 pm EST ----------
it = c.item('HD: Booleans & Complex Forms')
settings = os.path.join(X, it['ref'], 'assignment_settings.xml')
swap(settings, '<due_at>2027-03-06T04:59:00</due_at>', '<due_at>2027-02-13T04:59:00</due_at>')
swap(settings, '<all_day_date>2027-03-05</all_day_date>', '<all_day_date>2027-02-12</all_day_date>')

# ---------- 2. Class Schedule due cells ----------
TD = '<td style="border-color: #000000; border-style: solid;">'
BLUE, GREEN, PURPLE = '#236fa1', '#145630', '#843fa1'  # skill building, individual, team


def due(color, text, when=''):
    tail = f' {when}' if when else ''
    return f'<span style="color: {color};">{text} <strong>DUE</strong>{tail}</span>'


def cell(*items):
    return TD + '<br><br>'.join(items) + '</td>'


SCHEDULE = [
    # Week 4, Fri 2/5
    (TD + f'<span style="color: {BLUE};">HD: Cubes <strong>DUE</strong></span><br><br>'
          f'<span style="color: {GREEN};">Individual Project Concepts <strong>DUE</strong></span></td>',
     cell(due(BLUE, 'HD: Cubes &amp; Cylinders'), due(GREEN, 'Individual Project 1: Proposal'))),
    # Week 5, Fri 2/12
    (TD + f'<span style="color: {PURPLE};">Team Proposal <strong>DUE</strong></span></td>',
     cell(due(BLUE, 'HD: Booleans &amp; Complex Forms'), due(PURPLE, 'Team Proposal'))),
    # Week 6, Fri 2/19
    (TD + f'<span style="color: {BLUE};">HD: Cylinders <strong>DUE</strong></span></td>',
     cell(due(GREEN, 'Individual Project 2: Concept Sketches'))),
    # Week 7, Fri 2/26
    (TD + f'<span style="color: {GREEN};">Individual Project CAD <strong>DUE</strong></span></td>',
     cell(due(GREEN, 'Individual Project 3: CAD and Embodiment'))),
    # Week 8, Fri 3/5
    (TD + f'<span style="color: {BLUE};">HD: Booleans &amp; Complex Forms &amp; '
          f'First SolidWorks Module <strong>DUE</strong></span></td>',
     cell(due(BLUE, 'First SolidWorks Module'))),
    # Week 10, Fri 3/19
    (TD + f'\n<p><span style="color: {PURPLE};">Brand DNA Analysis &amp; <br>'
          f'Team Concept Sketches <strong>DUE</strong></span></p>\n</td>',
     cell(f'<span style="color: {PURPLE};">Brand DNA Analysis &amp; <br>'
          f'Team Concept Sketches <strong>DUE</strong></span>',
          due(GREEN, 'Individual Project 4a: Engineering Drawings Draft'))),
    # Week 11: peer review Tue 3/23, Final Fri 3/26
    (TD + f'<span style="color: {GREEN};">Individual Project Engineering Drawings '
          f'<strong>DUE</strong></span></td>',
     cell(due(GREEN, 'Individual Project 4a: Peer Review', 'Tue 3/23'),
          due(GREEN, 'Individual Project 4b: Engineering Drawing Package (Final)'))),
    # Week 15, Fri 4/23
    (TD + f'\n<p><span style="color: {PURPLE};">Team project CAD parts '
          f'<strong>DUE</strong></span>&nbsp;</p>\n</td>',
     cell(due(PURPLE, 'Team Project: Individual Part CAD &amp; Engineering Drawings'))),
]
sched = c.page_file('Class Schedule')
for old, new in SCHEDULE:
    swap(sched, old, new)

# Quick Start pacing section comes off the Class Schedule (the Your Track pages keep their own pacing).
s = rd(sched)
start = s.find('<h2>SolidWorks Quick Start Pacing</h2>')
end = s.find('</table>', start) + len('</table>')
assert start > 0 and s.count('<h2>SolidWorks Quick Start Pacing</h2>') == 1, 's10: QS pacing heading'
assert 'Suggested by' in s[start:end] and 'Suggested by' not in s[end:], 's10: QS pacing table'
wr(sched, s[:start].rstrip('\n') + '\n' + s[end:].lstrip('\n'))

# ---------- 3. Syllabus grade table ----------
swap(os.path.join(X, 'course_settings', 'syllabus.html'),
     'Ortho &amp; Iso 1/22, Cubes 2/5, Cylinders 2/19, Booleans &amp; Complex Forms 3/5',
     'Ortho &amp; Iso 1/22, Cubes and Cylinders 2/5, Booleans &amp; Complex Forms 2/12')

# ---------- 4. Delete Grade Breakdown ----------
gb = c.item('Grade Breakdown')
c.remove_item('Grade Breakdown', gb['module'], delete_content=True)

c.save()
print(f's10 done: Booleans due 2/12, {len(SCHEDULE)} schedule cells, syllabus hand drawing dates, Grade Breakdown deleted')

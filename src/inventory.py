"""Inventory a Canvas course export or build folder (Dec 2, 2026).

Usage: python3 inventory.py <unzipped export dir> [out.csv]

Writes one row per module item, in course order:
module, position, type, state, title, points, group, due (local, America/New_York), requirement.
Then lists assignment groups with weights and drop rules.

Use it to compare a package against the Build Manifest, or two packages against each other
(diff the CSVs). It reads only; it never changes the folder."""
import os, re, sys, csv, glob, html
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

X = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else None
CS = os.path.join(X, 'course_settings')

def rd(p): return open(p, encoding='utf-8').read()
def tag(s, t):
    m = re.search(rf'<{t}>(.*?)</{t}>', s, re.S)
    return html.unescape(m.group(1).strip()) if m else ''

# assignment groups
groups = {}
for g in re.findall(r'<assignmentGroup identifier="([^"]+)">(.*?)</assignmentGroup>', rd(os.path.join(CS, 'assignment_groups.xml')), re.S):
    gid, body = g
    drops = re.findall(r'<drop_type>(.*?)</drop_type>\s*<drop_count>(.*?)</drop_count>', body)
    groups[gid] = dict(title=tag(body, 'title'), weight=tag(body, 'group_weight'),
                       rules='; '.join(f'{a} {b}' for a, b in drops))

def local(due):
    if not due: return ''
    d = datetime.fromisoformat(due).replace(tzinfo=timezone.utc)  # exports store UTC
    return d.astimezone(ZoneInfo('America/New_York')).strftime('%Y-%m-%d %H:%M')

# graded items by resource identifier
graded = {}
for f in glob.glob(os.path.join(X, '*', 'assessment_meta.xml')):
    s = rd(f)
    qid = re.search(r'<quiz identifier="([^"]+)"', s).group(1)
    a = re.search(r'<assignment identifier="[^"]+">(.*?)</assignment>', s, re.S)
    ab = a.group(1) if a else ''
    graded[qid] = dict(points=tag(s, 'points_possible'), quiz_type=tag(s, 'quiz_type'),
                       due=tag(ab, 'due_at') or tag(s, 'due_at'),
                       group=groups.get(tag(ab, 'assignment_group_identifierref'), {}).get('title', ''))
for f in glob.glob(os.path.join(X, '*', 'assignment_settings.xml')):
    s = rd(f)
    aid = re.search(r'<assignment identifier="([^"]+)"', s).group(1)
    graded[aid] = dict(points=tag(s, 'points_possible'), quiz_type='', due=tag(s, 'due_at'),
                       group=groups.get(tag(s, 'assignment_group_identifierref'), {}).get('title', ''))

TYPES = {'WikiPage': 'Page', 'Quizzes::Quiz': 'Quiz', 'Assignment': 'Assign', 'ContextModuleSubHeader': 'Header',
         'ExternalUrl': 'Link', 'Attachment': 'File', 'DiscussionTopic': 'Discussion', 'ContextExternalTool': 'Tool'}
rows = []
mm = rd(os.path.join(CS, 'module_meta.xml'))
for mid, mod in re.findall(r'<module identifier="([^"]+)">(.*?)</module>', mm, re.S):
    mtitle = tag(mod, 'title')
    reqs = {}
    for r in re.findall(r'<completionRequirement type="([^"]+)">(.*?)</completionRequirement>', mod, re.S):
        ref = re.search(r'<identifierref>(.*?)</identifierref>', r[1])
        if ref: reqs[ref.group(1)] = r[0].replace('must_', '').replace('min_score', 'score')
    for iid, it in re.findall(r'<item identifier="([^"]+)">(.*?)</item>', mod, re.S):
        ref = tag(it, 'identifierref')
        g = graded.get(ref, {})
        typ = TYPES.get(tag(it, 'content_type'), tag(it, 'content_type'))
        if g.get('quiz_type') in ('survey', 'graded_survey'): typ = 'Survey' if g['quiz_type'] == 'graded_survey' else 'Survey (ungraded)'
        rows.append(dict(module=mtitle, position=tag(it, 'position'), type=typ,
                         state='P' if tag(it, 'workflow_state') == 'active' else 'U', title=tag(it, 'title'),
                         points=g.get('points', ''), group=g.get('group', ''), due=local(g.get('due', '')),
                         requirement=reqs.get(iid, '')))

cols = ['module', 'position', 'type', 'state', 'title', 'points', 'group', 'due', 'requirement']
w = csv.DictWriter(open(OUT, 'w', newline='', encoding='utf-8') if OUT else sys.stdout, fieldnames=cols)
w.writeheader(); w.writerows(rows)
print(f'\n{len(rows)} module items in {len(set(r["module"] for r in rows))} modules', file=sys.stderr)
for g in groups.values():
    print(f'group: {g["title"]} | {g["weight"]}% | {g["rules"] or "no rule"}', file=sys.stderr)

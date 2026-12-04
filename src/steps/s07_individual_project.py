"""v4 step: Individual Project revision for Spring 2027 (Dec 4, 2026).

Usage: python3 s07_individual_project.py <unzipped course dir> <figure dir>
   figure dir: the PNGs made by individual_project/figs.py (one per figure in figs.FIGS)

Sources: src/individual_project/ (page files, spec.py for assignments and rubrics). See its README.

1. Pages
   - Mechanical Contraption Project Introduction becomes "Individual Project: Start Here"
     (requirements table, timeline, which milestone becomes which report section). The hero GIF and
     the Inspiration list are carried over from the current page.
   - Technical Report Glossary becomes "Writing Standards" (writing hints merged with the glossary), published.
   - Engineering Drawing Best Practices gets the vendor, reading-order and Five Fundamentals sections on top,
     moved here from the drawing assignment. Its detailed practices are unchanged. The Self-Review
     Checklist moves to the 4b assignment page.
   - Design Tool: Functions Tree: the color-coded slider crank tree replaces the old tree image and its text
     version (the figure's alt text carries the text), and a "Good and poor function trees" section with the
     poor tree, then a "Common joints and their degrees of freedom" figure, goes before "Going forward".
   - Peer Review Assignment (empty, unpublished) is deleted.
2. Assignments, all in the Individual Project group (30 points = 30%), each with a rewritten page
   (purpose, what to submit, steps, how it's graded, common mistakes) and a matching rubric:
   1 Proposal 2.5 (2/5), 2 Concept Sketches 2.5 (2/19, new, split from the proposal),
   3 CAD and Embodiment 10 (2/26), 4a Engineering Drawings (Peer Review) 2 (draft 3/19, review 3/23, new,
   named peer review, assigned by hand within each section), 4b Engineering Drawing Package (Final) 3 (3/26,
   now published), 5 Report 10 (4/16).
3. Syllabus grade table: the Individual Project rows match the six milestones.
4. Module order: Start Here, the standards pages and references, then the six milestones in order.
   The unpublished planning pages (fit coupon and others) stay unpublished at the end."""
import os, re, sys, html, shutil
from urllib.parse import quote
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'individual_project'))
from cclib import Course, rd, wr, gid, esc
import spec, figs
from render import render, source

X = sys.argv[1]
FIGS = sys.argv[2] if len(sys.argv) > 2 else None
FIGDIR = 'Uploaded Media/individual_project'
c = Course(X)
WC = os.path.join(X, 'wiki_content')
RUB = os.path.join(X, 'course_settings', 'rubrics.xml')


# ---------- helpers ----------
def page_ref(title):
    f = os.path.basename(c.page_file(title))
    m = re.search(rf'<resource identifier="([^"]+)" type="webcontent" href="wiki_content/{re.escape(f)}"', c.man)
    assert m, title
    return m.group(1)

def assign_dir(title):
    it = c.item(title, spec.MODULE)
    assert it['type'] == 'Assignment', title
    return os.path.join(X, it['ref'])

def assign_html(d):
    return next(os.path.join(d, f) for f in os.listdir(d) if f.endswith('.html'))

def body_of(s):
    return re.search(r'<body>(.*)</body>', s, re.S).group(1)

def set_body(path, new_body):
    s = rd(path)
    i, j = s.index('<body>') + len('<body>'), s.index('</body>')
    wr(path, s[:i] + '\n' + new_body.strip() + '\n' + s[j:])

def set_field(s, tag, value):
    s2, n = re.subn(rf'<{tag}>.*?</{tag}>|<{tag}/>', f'<{tag}>{value}</{tag}>', s, count=1, flags=re.S)
    assert n, tag
    return s2

def first_ul(s, after):
    """The <ul> list (with any nested lists) that starts after the text `after`."""
    i = s.index('<ul', s.index(after)); depth = 0
    for m in re.finditer(r'<(/?)ul\b[^>]*>', s[i:]):
        depth += -1 if m.group(1) else 1
        if depth == 0: return s[i:i + m.end()]
    raise AssertionError('unclosed list')

def rename_item(title, new, published=None):
    it = c.item(title, spec.MODULE)
    mx = c.module(spec.MODULE)[0]
    xml = it['xml'].replace(f'<title>{esc(title)}</title>', f'<title>{esc(new)}</title>')
    if published is not None:
        xml = re.sub(r'<workflow_state>.*?</workflow_state>', f'<workflow_state>{"active" if published else "unpublished"}</workflow_state>', xml)
    c.mm = c.mm.replace(mx, mx.replace(it['xml'], xml))


# ---------- 0. carry-over blocks from the current items ----------
intro = rd(c.page_file('Mechanical Contraption Project Introduction'))
ib = body_of(intro)
blocks = {
    'intro_hero': re.match(r'\s*(<p>.*?</p>)', ib, re.S).group(1),
    'intro_inspiration': ib[ib.index('<h2>Inspiration</h2>'):].strip(),
}
assert '<img' in blocks['intro_hero']
dpk = rd(assign_html(assign_dir('3D Printing Project - Engineering Drawing Package')))
blocks['drawing_tutorial'] = body_of(dpk)[body_of(dpk).index('<h2>Basic Drawing Creation Tutorial</h2>'):].strip()
rpt = body_of(rd(assign_html(assign_dir('3D Printing Project - Report'))))
blocks['report_examples'] = first_ul(rpt, 'Examples from Past Students')
assert blocks['report_examples'].count('$IMS-CC-FILEBASE$') >= 3
heroes = {}
for a in spec.ASSIGNMENTS:
    if 'old' in a:
        b = body_of(rd(assign_html(assign_dir(a['old']))))
        m = re.match(r'\s*(<p>(?:<strong>)?<img [^>]*>(?:</strong>)?</p>)', b)
        if m: heroes[a['key']] = m.group(1)


# ---------- 1. clone the two new assignments ----------
def clone_assignment(src_title, new_title):
    src = assign_dir(src_title); old_id = os.path.basename(src)
    nid = gid(); dst = os.path.join(X, nid)
    shutil.copytree(src, dst)
    h = assign_html(dst); slug = re.sub(r'[^a-z0-9]+', '-', new_title.lower()).strip('-') + '.html'
    os.rename(h, os.path.join(dst, slug))
    a = os.path.join(dst, 'assignment_settings.xml')
    wr(a, rd(a).replace(f'identifier="{old_id}"', f'identifier="{nid}"'))
    c.add_resource(f'    <resource identifier="{nid}" type="associatedcontent/imscc_xmlv1p1/learning-application-resource" href="{nid}/{slug}">\n'
                   f'      <file href="{nid}/{slug}"/>\n      <file href="{nid}/assignment_settings.xml"/>\n    </resource>\n')
    c.insert_item(spec.MODULE, c.item_xml('Assignment', new_title, nid), after_title=src_title)
    return nid

by_key = {a['key']: a for a in spec.ASSIGNMENTS}
for a in spec.ASSIGNMENTS:
    if 'clone_of' in a:
        a['_id'] = clone_assignment(by_key[a['clone_of']]['old'], a['title'])


# ---------- 2. rename existing assignments (module items; settings below) ----------
for a in spec.ASSIGNMENTS:
    if 'old' in a:
        a['_id'] = os.path.basename(assign_dir(a['old']))
        rename_item(a['old'], a['title'], published=True)
    else:
        rename_item(a['title'], a['title'], published=True)


# ---------- 3. pages: rename, delete ----------
for new, old, _, _ in spec.PAGES:
    if old != new:
        f = c.page_file(old); s = rd(f)
        s = s.replace(f'<title>{esc(old)}</title>', f'<title>{esc(new)}</title>').replace('content="unpublished"', 'content="active"')
        wr(f, s)
        rename_item(old, new, published=True)
for t in spec.DELETE_PAGES:
    ref = page_ref(t)
    for it in c.items():
        if it['ref'] == ref: c.remove_item(it['title'], it['module'], delete_content=False)
    c.delete_resource(ref)


# ---------- 4. resolve and write content ----------
ids = {a['title']: a['_id'] for a in spec.ASSIGNMENTS}
def resolve(kind, arg):
    if kind == 'page': return f'$WIKI_REFERENCE$/pages/{page_ref(arg)}'
    if kind == 'assign': return f'$CANVAS_OBJECT_REFERENCE$/assignments/{ids[arg]}'
    if kind == 'file':
        assert os.path.exists(os.path.join(X, 'web_resources', arg)), arg
        return '$IMS-CC-FILEBASE$/' + quote(arg)
    if kind == 'block': return blocks[arg]
    if kind == 'fig':
        rel = f'{FIGDIR}/{arg}.png'
        if rel not in added_figs:
            src = os.path.join(FIGS or '', arg + '.png')
            assert FIGS and os.path.exists(src), f'figure {arg}.png missing from the figure dir'
            os.makedirs(os.path.join(X, 'web_resources', FIGDIR), exist_ok=True)
            shutil.copy(src, os.path.join(X, 'web_resources', rel))
            c.add_file('web_resources/' + rel); added_figs.add(rel)
        return (f'<p><img style="max-width: 100%; height: auto;" src="$IMS-CC-FILEBASE$/{quote(rel)}" '
                f'alt="{html.escape(figs.alt(arg))}" width="{figs.width(arg)}"></p>')
    raise AssertionError(kind)
added_figs = set()

for new, old, src, kind in spec.PAGES:
    f = c.page_file(new)
    if kind == 'replace':
        set_body(f, render(source(src), resolve))
    elif kind.startswith('swap:'):
        # replace from the <p> holding the first marker through the end of the second marker
        b = body_of(rd(f)); m1, m2 = kind[len('swap:'):].split('|')
        assert b.count(m1) == 1, (new, m1)
        i = b.rindex('<p', 0, b.index(m1)); j = b.index(m2, i) + len(m2)
        set_body(f, b[:i] + render(source(src), resolve) + b[j:])
    elif kind.startswith('before:'):
        b = body_of(rd(f)); marker = kind[len('before:'):]
        assert b.count(marker) == 1 and 'Good and poor function trees' not in b, new
        set_body(f, b.replace(marker, render(source(src), resolve) + '\n' + marker))
    else:
        top = render(source(src[0]), resolve)
        tail = ''.join(render(source(t), resolve) for t in src[1:])
        b = body_of(rd(f))
        assert 'The Five Fundamentals' not in b, 'already applied'
        set_body(f, top + '\n<h2>Detailed Practices</h2>\n' + b.strip() + '\n' + tail)


# ---------- 5. assignment settings, bodies and rubrics ----------
group = c.group_id('Individual Project')
rub = rd(RUB)

def rubric_xml(rid, a):
    def crit(n, p, *texts):
        cid = gid()[:12]
        rts = ''.join(
            f'          <rating>\n            <description>{lv}</description>\n            <points>{round(p * k, 2)}</points>\n'
            f'            <criterion_id>{cid}</criterion_id>\n            <long_description>{esc(t)}</long_description>\n'
            f'            <id>{cid}_r{i}</id>\n          </rating>\n'
            for i, ((lv, k), t) in enumerate(zip(spec.LEVELS, texts + ('Not present.',))))
        return (f'      <criterion>\n        <criterion_id>{cid}</criterion_id>\n        <points>{p}</points>\n'
                f'        <description>{esc(n)}</description>\n        <long_description></long_description>\n'
                f'        <criterion_use_range>false</criterion_use_range>\n        <ratings>\n{rts}        </ratings>\n      </criterion>\n')
    return (f'<rubric identifier="{rid}">\n    <read_only>false</read_only>\n    <title>{esc(a["title"])}</title>\n'
            f'    <reusable>false</reusable>\n    <public>false</public>\n    <points_possible>{a["points"]}</points_possible>\n'
            f'    <hide_score_total>false</hide_score_total>\n    <free_form_criterion_comments>false</free_form_criterion_comments>\n'
            f'    <rating_order>descending</rating_order>\n    <criteria>\n' + ''.join(crit(*cr) for cr in a['rubric']) +
            '    </criteria>\n  </rubric>')

for a in spec.ASSIGNMENTS:
    d = os.path.join(X, a['_id'])
    sp = os.path.join(d, 'assignment_settings.xml'); s = rd(sp)
    old_rid = re.search(r'<rubric_identifierref>(.*?)</rubric_identifierref>', s).group(1)
    if 'old' in a:
        rid = old_rid
        rub, n = re.subn(rf'<rubric identifier="{rid}">.*?</rubric>', lambda m: rubric_xml(rid, a), rub, count=1, flags=re.S)
        assert n, a['title']
    else:
        rid = gid()
        rub = rub.replace('</rubrics>', '  ' + rubric_xml(rid, a) + '\n</rubrics>')
    s = re.sub(r'<title>.*?</title>', f'<title>{esc(a["title"])}</title>', s, count=1)
    for tag, val in (('due_at', a['due']), ('all_day_date', a['day']), ('points_possible', f"{a['points']}"),
                     ('allowed_extensions', a['ext']), ('workflow_state', 'published'), ('rubric_identifierref', rid),
                     ('assignment_group_identifierref', group), ('rubric_use_for_grading', 'true'),
                     ('submission_types', 'online_upload')):
        s = set_field(s, tag, val)
    pr = a.get('peer_review')
    s = set_field(s, 'peer_reviews', 'true' if pr else 'false')
    s = set_field(s, 'peer_review_count', pr['count'] if pr else 0)
    s = set_field(s, 'automatic_peer_reviews', 'true' if pr and pr['automatic'] else 'false')
    s = set_field(s, 'anonymous_peer_reviews', 'true' if pr and pr['anonymous'] else 'false')
    s = re.sub(r'\s*<peer_reviews_due_at>.*?</peer_reviews_due_at>', '', s)
    if pr: s = s.replace('</anonymous_peer_reviews>', f'</anonymous_peer_reviews>\n  <peer_reviews_due_at>{pr["due"]}</peer_reviews_due_at>', 1)
    wr(sp, s)
    h = assign_html(d); hs = rd(h)
    hs = re.sub(r'<title>.*?</title>', f'<title>Assignment: {esc(a["title"])}</title>', hs, count=1)
    wr(h, hs)
    set_body(h, heroes.get(a['key'], '') + '\n' + render(source(a['page']), resolve, a))
wr(RUB, rub)


# ---------- 6. syllabus grade table ----------
syl = os.path.join(X, 'course_settings', 'syllabus.html'); s = rd(syl)
i = s.index('<td>Individual Project (30%)</td>'); i = s.rindex('<tr>', 0, i); j = s.rindex('<tr>', 0, s.index('<td>Team Project (30%)</td>'))
rows = [('Individual Project (30%)', 'Mechanical Contraption Proposal', '2.5', '2/5'), ('', 'Concept Sketches', '2.5', '2/19'),
        ('', 'CAD and Embodiment', '10', '2/26'), ('', 'Engineering Drawings (Peer Review)', '2', '3/19 draft, 3/23 review'),
        ('', 'Engineering Drawing Package (Final)', '3', '3/26'), ('', 'Report', '10', '4/16')]
wr(syl, s[:i] + ''.join(f'<tr>\n<td>{a}</td>\n<td>{b}</td>\n<td>{w}</td>\n<td>{d}</td>\n</tr>\n' for a, b, w, d in rows) + s[j:])


# ---------- 7. module order ----------
mx = c.module(spec.MODULE)[0]
items = c.items(spec.MODULE)
first = [next(i for i in items if i['title'] == t) for t in spec.ORDER]
rest = [i for i in items if i['title'] not in spec.ORDER]
new = re.sub(r'<items>.*</items>', lambda m: '<items>\n' + '\n'.join(i['xml'] for i in first + rest) + '\n    </items>', mx, count=1, flags=re.S)
c.mm = c.mm.replace(mx, c._renumber(new))

c.save()
print('s07 done:', ', '.join(f"{a['title']} {a['points']:g}" for a in spec.ASSIGNMENTS))

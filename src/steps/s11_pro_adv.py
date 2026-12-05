"""v6 step: Pro-Adv built on the MySolidWorks CSWPA prep courses (Dec 4, 2026).

Usage: python3 s11_pro_adv.py <unzipped course dir> [figure dir, unused]

Pro-Adv: CSWP Advanced Prep was four unpublished placeholders. It now requires four CSWPA sample
exam sets from the MySolidWorks training paths: Drawing Tools, Sheet Metal, Weldments and Surfacing.
Each section is a short page (why it matters, the path, the sample exams) and a 0 pt upload quiz
for the final part files plus one reflection question. Mold Tools and the CSWE course move to an
optional Going Further page. Drawing Tools goes first so CSWP students meet it the week the
Individual Project drawing draft is due. The CSWP Your Track pacing rows follow the new order.
Page sources: src/pro_adv/pages/.
"""
import os, re, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from cclib import Course, rd, wr, gid, esc, q_upload, q_essay, write_qti

X = sys.argv[1]
c = Course(X)
MOD = 'Pro-Adv: CSWP Advanced Prep'
PAGES = os.path.join(SRC, 'pro_adv', 'pages')

# (new page title, old page title or None, source, new quiz title, old quiz title, sample exams named)
SECTIONS = [
    ('Pro-Adv Drawing Tools', 'Pro-Adv Mold Tools', '00_drawing_tools.html',
     'Pro-Adv Drawing Tools Sample Exams', 'Pro-Adv Mold Tools Practice', 'CSWPA-Drawing Tools Sample Exam Part 1 and Part 2'),
    ('Pro-Adv Sheet Metal', 'Pro-Adv Sheet Metal', '01_sheet_metal.html',
     'Pro-Adv Sheet Metal Sample Exams', 'Pro-Adv Sheet Metal Practice', 'CSWPA-Sheet Metal Sample Exam Part 1 and Part 2'),
    ('Pro-Adv Weldments', 'Pro-Adv Weldments', '02_weldments.html',
     'Pro-Adv Weldments Sample Exams', 'Pro-Adv Weldments Practice', 'CSWPA-Weldments Sample Exam Part 1 and Part 2'),
    ('Pro-Adv Surfacing', 'Pro-Adv Surfacing', '03_surfacing.html',
     'Pro-Adv Surfacing Sample Exam', 'Pro-Adv Surfacing Practice', 'the CSWPA-Surfacing Sample Exam'),
]
FURTHER = ('Pro-Adv Going Further: Mold Tools and CSWE', 'pro-adv-going-further-mold-tools-and-cswe', '04_going_further.html')


def rename_item(old, new):
    it = c.item(old, MOD)
    nx = it['xml'].replace(f'<title>{esc(old)}</title>', f'<title>{esc(new)}</title>')
    nx = nx.replace('<workflow_state>unpublished</workflow_state>', '<workflow_state>active</workflow_state>')
    c.mm = c.mm.replace(it['xml'], nx)


def page_html(title, ident, body):
    return (f'<html>\n<head>\n<meta http-equiv="Content-Type" content="text/html; charset=utf-8"/>\n<title>{esc(title)}</title>\n'
            f'<meta name="identifier" content="{ident}"/>\n<meta name="editing_roles" content="teachers"/>\n'
            f'<meta name="workflow_state" content="active"/>\n<meta name="editor_type" content="rce"/>\n</head>\n<body>\n{body}</body>\n</html>\n')


# ---------- 1. quizzes: rename, publish, rewrite ----------
quiz_ids = {}
for _, _, _, qnew, qold, exams in SECTIONS:
    d = c.quiz_dir(qold); qid = os.path.basename(d); quiz_ids[qnew] = qid
    meta = os.path.join(d, 'assessment_meta.xml'); s = rd(meta)
    s = s.replace(f'<title>{esc(qold)}</title>', f'<title>{esc(qnew)}</title>')
    s = s.replace('<available>false</available>', '<available>true</available>')
    s = s.replace('<workflow_state>unpublished</workflow_state>', '<workflow_state>published</workflow_state>')
    desc = (f'<p>Upload your final files from {exams}, then answer one question. '
            'Submitting completes this section of Pro-Adv. It is not graded.</p>')
    s = re.sub(r'<description>.*?</description>', '<description>' + html.escape(desc) + '</description>', s, flags=re.S)
    assert s.count(f'<title>{esc(qnew)}</title>') == 2, qnew
    wr(meta, s)
    write_qti(X, qid, qnew, [
        q_upload(f'<p>Upload your final SolidWorks files from {exams}. Zip them if there are several.</p>'),
        q_essay('<p>Which sample exam question took you the longest, and what will you do differently next time?</p>'),
    ], attempts='unlimited')
    rename_item(qold, qnew)


def resolve(body):
    body = re.sub(r'\{\{quiz:(.*?)\}\}', lambda m: f'$CANVAS_OBJECT_REFERENCE$/quizzes/{quiz_ids[m.group(1)]}', body)
    def page(m):
        f = os.path.basename(c.page_file(m.group(1)))
        r = re.search(rf'<resource identifier="([^"]+)" type="webcontent" href="wiki_content/{re.escape(f)}"', c.man)
        return '$WIKI_REFERENCE$/pages/' + r.group(1)
    body = re.sub(r'\{\{page:(.*?)\}\}', page, body)
    assert '{{' not in body
    return body


# ---------- 2. section pages: rename, publish, rewrite ----------
for pnew, pold, src, *_ in SECTIONS:
    f = c.page_file(pold)
    ident = re.search(r'<meta name="identifier" content="([^"]+)"', rd(f)).group(1)
    wr(f, page_html(pnew, ident, resolve(rd(os.path.join(PAGES, src)))))
    rename_item(pold, pnew)

# ---------- 3. Going Further page (optional, no requirement) ----------
title, slug, src = FURTHER
pid = gid()
wr(os.path.join(X, 'wiki_content', slug + '.html'), page_html(title, pid, resolve(rd(os.path.join(PAGES, src)))))
c.add_resource(f'    <resource identifier="{pid}" type="webcontent" href="wiki_content/{slug}.html">\n'
               f'      <file href="wiki_content/{slug}.html"/>\n    </resource>\n')
c.insert_item(MOD, c.item_xml('WikiPage', title, pid), at_end=True)

# ---------- 4. module order: Drawing Tools, Sheet Metal, Weldments, Surfacing, Going Further ----------
order = [t for s in SECTIONS for t in (s[0], s[3])] + [title]
mx = c.module(MOD)[0]
items = {i['title']: i['xml'] for i in c.items(MOD)}
assert sorted(items) == sorted(order), sorted(items)
new = re.sub(r'<items>.*</items>', lambda m: '<items>\n' + '\n'.join(items[t] for t in order) + '\n    </items>', mx, count=1, flags=re.S)
c.mm = c.mm.replace(mx, c._renumber(new))

# ---------- 5. CSWP Your Track pacing ----------
yt = c.page_file('QS Your Track: CSWP'); s = rd(yt)
for date, qold in (('3/19', 'Pro-Adv Sheet Metal Practice'), ('3/26', 'Pro-Adv Weldments Practice'),
                   ('4/2', 'Pro-Adv Surfacing Practice'), ('4/9', 'Pro-Adv Mold Tools Practice')):
    assert s.count(f'<tr><td>Fri {date}</td>') == 1, date
PACE = [('3/19', 'Pro-Adv Drawing Tools Sample Exams', ''), ('3/26', 'Pro-Adv Sheet Metal Sample Exams', ''),
        ('4/2', 'Pro-Adv Weldments Sample Exams', ''), ('4/9', 'Pro-Adv Surfacing Sample Exam', ', <strong>Pro-Adv Wrap-Up</strong>')]
rows = ''.join(f'<tr><td>Fri {d}</td><td><a title="{esc(q)}" href="$CANVAS_OBJECT_REFERENCE$/quizzes/{quiz_ids[q]}">{esc(q)}</a>{tail}</td></tr>\n'
               for d, q, tail in PACE)
i = s.index('<tr><td>Fri 3/19</td>'); j = s.index('</tr>', s.index('<tr><td>Fri 4/9</td>')) + len('</tr>\n')
assert 'Pro-Adv Mold Tools Practice' in s[i:j] and 'Pro-Adv' not in s[j:s.index('</table>', j)]
wr(yt, s[:i] + rows + s[j:])

c.save()
print('s11 done: Pro-Adv requires Drawing Tools, Sheet Metal, Weldments and Surfacing sample exams; Going Further page added')

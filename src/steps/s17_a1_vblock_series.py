"""v6 step: the A1 V-Block series at the top of A1 (Dec 6, 2026).

Usage: python3 s17_a1_vblock_series.py <unzipped course dir> <figure dir>

The V-Block series replaces A1 Multi-Body Modeling (V-Block) and A1 Measurement Practice and their
solution pages (A1 lesson plan, Dec 4). Order at the top of A1:

  A1 V-Block (page)                                   src/a1_vblock/pages/vblock
  A1 Yoke (page)                                      src/a1_vblock/pages/yoke
  A1 Thumbscrew (page, unpublished draft)             src/a1_vblock/pages/thumbscrew
  A1 V-Block Assembly (page, unpublished draft)       src/a1_vblock/pages/assembly
  A1 V-Block Series: Modeling and Assembly (quiz)     the Multi-Body Modeling quiz, rewritten
  A1 Stack-Up: Yoke and V-Block (page)                src/a1_vblock/pages/stackup
  A1 Yoke Clearance Configurations (page, unpublished draft)  src/a1_vblock/pages/configs
  A1 V-Block Series: Final Check (quiz)               the Measurement Practice quiz, rewritten

The Modeling Checks that were on the V-Block and Yoke pages now live in the first quiz (each page
builder writes quiz.json). Thumbscrew, assembly and Clearance answers come from Marty: until a value
in VALUES is filled in, its question is left out and the step says so.

Figure dir: a1_vblock_figures.zip (or an unzipped a1_vblock/ folder) holding a1_vblock/{vblock,yoke,stackup}/
with every PNG the page bodies and quiz.json name (the page builders' images/ folders), and
VBlock_Multiview.pdf, Yoke_Multiview.pdf, Thumbscrew_Multiview.pdf. The figures ship as one zip because
Dropbox on Windows folds names that differ only in case.
"""
import os, re, sys, json, html, shutil, tempfile, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from cclib import Course, rd, wr, gid, esc, q_text, q_numeric, q_upload, write_qti

X, FIGS = sys.argv[1], sys.argv[2]
ZIP = os.path.join(FIGS, 'a1_vblock_figures.zip')
FIGROOT = FIGS   # the zip wins over a loose a1_vblock/ folder
if os.path.exists(ZIP):
    FIGROOT = tempfile.mkdtemp(); zipfile.ZipFile(ZIP).extractall(FIGROOT)
assert os.path.isdir(os.path.join(FIGROOT, 'a1_vblock')), f's17: no {ZIP} or a1_vblock/ folder'
c = Course(X)
MOD = 'A1: Making Perfect Parts (CSWA)'
PAGES = os.path.join(SRC, 'a1_vblock', 'pages')
FOLDER = 'A1 V-Block Series'
WR = os.path.join(X, 'web_resources', FOLDER)
MARGIN = 0.1            # grams: two decimal places, small rounding slack
PTS = 2.0

# Answers still to come from Marty's files (None = question left out for now).
VALUES = {
    'thumbscrew_mass': None,      # g, AISI 304 or as the drawing states
    'assembly_mass': None,        # g, Default yoke
    'assembly_longest': None,     # mm, longest overall dimension
    'clearance_yoke_mass': None,  # g, yoke in its Clearance configuration
    'clearance_assembly_mass': None,  # g, assembly with the Clearance yoke
}

# ---------- files ----------
added = set()
def add_file(rel_src, sub):
    """Copy one figure into web_resources/A1 V-Block Series/<sub>/ and register it once."""
    dst_rel = f'{FOLDER}/{sub}/{os.path.basename(rel_src)}' if sub else f'{FOLDER}/{os.path.basename(rel_src)}'
    if dst_rel in added: return dst_rel
    src = os.path.join(FIGROOT, 'a1_vblock', sub, rel_src) if sub else os.path.join(FIGS, rel_src)
    assert os.path.exists(src), f's17: missing figure {src}'
    dst = os.path.join(X, 'web_resources', dst_rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy(src, dst); c.add_file('web_resources/' + dst_rel); added.add(dst_rel)
    return dst_rel

def fix_images(body, sub):
    def rep(m):
        rel = add_file(m.group(1), sub)
        return 'src="$IMS-CC-FILEBASE$/' + rel.replace(' ', '%20') + '"'
    return re.sub(r'src="images/([\w.-]+\.png)"', rep, body)

def page_html(title, ident, body, state='active'):
    return (f'<html>\n<head>\n<meta http-equiv="Content-Type" content="text/html; charset=utf-8"/>\n<title>{esc(title)}</title>\n'
            f'<meta name="identifier" content="{ident}"/>\n<meta name="editing_roles" content="teachers"/>\n'
            f'<meta name="workflow_state" content="{state}"/>\n<meta name="editor_type" content="rce"/>\n</head>\n<body>\n{body}</body>\n</html>\n')

def drawing_link(pdf, label):
    rel = add_file(pdf, '')
    return f'<a href="$IMS-CC-FILEBASE$/{rel.replace(" ", "%20")}">{esc(label)}</a>'

# ---------- 1. retire the old items ----------
for t in ('A1 Multi-Body Modeling Solution', 'A1 Measurement Practice Solution'):
    c.remove_item(t, MOD, delete_content=True)

# ---------- 2. pages ----------
PAGE_DEFS = [  # (title, folder, sub for figures, published)
    ('A1 V-Block', 'vblock', 'vblock', True),
    ('A1 Yoke', 'yoke', 'yoke', True),
    ('A1 Thumbscrew', 'thumbscrew', '', False),
    ('A1 V-Block Assembly', 'assembly', '', False),
    ('A1 Stack-Up: Yoke and V-Block', 'stackup', 'stackup', True),
    ('A1 Yoke Clearance Configurations', 'configs', '', False),
]
page_xml = {}
for title, folder, sub, pub in PAGE_DEFS:
    body = rd(os.path.join(PAGES, folder, 'body.html'))
    body = fix_images(body, sub)
    if folder == 'vblock': body = '<p>Drawing: ' + drawing_link('VBlock_Multiview.pdf', 'VBlock_Multiview.pdf') + '</p>\n' + body
    if folder == 'yoke': body = '<p>Drawing: ' + drawing_link('Yoke_Multiview.pdf', 'Yoke_Multiview.pdf') + '</p>\n' + body
    if folder == 'thumbscrew': add_file('Thumbscrew_Multiview.pdf', '')
    assert '—' not in body and '–' not in body, title
    slug = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
    pid = gid()
    wr(os.path.join(X, 'wiki_content', slug + '.html'), page_html(title, pid, body, 'active' if pub else 'unpublished'))
    c.add_resource(f'    <resource identifier="{pid}" type="webcontent" href="wiki_content/{slug}.html">\n'
                   f'      <file href="wiki_content/{slug}.html"/>\n    </resource>\n')
    page_xml[title] = c.item_xml('WikiPage', title, pid, published=pub)

# ---------- 3. quizzes ----------
def quiz_items(folder, sub, head):
    items = [q_text(f'<h2>{esc(head)}</h2>')]
    for it in json.load(open(os.path.join(PAGES, folder, 'quiz.json'))):
        if it[0] == 'text':
            items.append(q_text(fix_images(it[1], sub)))
        else:
            prompt = re.sub(r'<strong>Quiz question \d+\.</strong>\s*', '', it[1])
            items.append(q_numeric(f'<p>{prompt}</p>', float(it[2]), MARGIN, PTS))
    return items

def value_q(key, prompt):
    v = VALUES[key]
    if v is None:
        print(f's17: {key} not set yet, question left out'); return []
    return [q_numeric(prompt, float(v), MARGIN, PTS)]

def rewrite_quiz(old, new, desc, items):
    d = c.quiz_dir(old); qid = os.path.basename(d)
    pts = sum(PTS for i in items if 'numerical_question' in i)
    meta = os.path.join(d, 'assessment_meta.xml'); s = rd(meta)
    s = s.replace(f'<title>{esc(old)}</title>', f'<title>{esc(new)}</title>')
    s = re.sub(r'<description>.*?</description>', '<description>' + html.escape(desc) + '</description>', s, flags=re.S)
    s = re.sub(r'<points_possible>[\d.]+</points_possible>', f'<points_possible>{pts}</points_possible>', s)
    s = s.replace('<available>false</available>', '<available>true</available>')
    s = re.sub(r'<allowed_attempts>-?\d+</allowed_attempts>', '<allowed_attempts>-1</allowed_attempts>', s)
    assert s.count(f'<title>{esc(new)}</title>') == 2, new
    wr(meta, s)
    write_qti(X, qid, new, items, attempts='unlimited')
    it = c.item(old, MOD)
    c.mm = c.mm.replace(it['xml'], it['xml'].replace(f'<title>{esc(old)}</title>', f'<title>{esc(new)}</title>'))
    return qid, pts

Q1, Q2 = 'A1 V-Block Series: Modeling and Assembly', 'A1 V-Block Series: Final Check'
q1_items = (quiz_items('vblock', 'vblock', 'V-Block') + quiz_items('yoke', 'yoke', 'Yoke')
            + [q_text('<h2>Thumbscrew</h2><p>Open your thumbscrew and check its material, then Evaluate tab, Mass Properties.</p>')]
            + value_q('thumbscrew_mass', '<p>What is the mass of the thumbscrew in grams? Enter it to two decimal places.</p>')
            + [q_text('<h2>Assembly</h2><p>Open your V-Block assembly with the Default yoke. Evaluate tab, Mass Properties.</p>')]
            + value_q('assembly_mass', '<p>What is the mass of the assembly in grams? Enter it to two decimal places.</p>')
            + value_q('assembly_longest', '<p>Measure the longest overall dimension of the assembly. What is it in millimeters, to two decimal places?</p>')
            + [q_upload('<p>Upload your V-block, yoke, thumbscrew and assembly files, zipped (Pack and Go), with every part set back to its drawing dimensions.</p>')])
q1, p1 = rewrite_quiz('A1 Multi-Body Modeling (V-Block)', Q1,
                      '<p>Change your V-block and yoke, measure the mass, then check the thumbscrew and the assembly. '
                      'Units MMGS, two decimal places. Unlimited attempts.</p>', q1_items)

q2_items = ([q_text('<p>Do this after the Stack-Up page and Yoke Clearance Configurations.</p>')]
            + value_q('clearance_yoke_mass', '<p>Make the Clearance configuration of your yoke active. What is its mass in grams, to two decimal places?</p>')
            + value_q('clearance_assembly_mass', '<p>In the assembly, switch the yoke to its Clearance configuration. What is the assembly mass in grams, to two decimal places?</p>')
            + [q_upload('<p>Upload your yoke with both configurations, Default and Clearance, and the assembly, zipped (Pack and Go).</p>')])
q2, p2 = rewrite_quiz('A1 Measurement Practice', Q2,
                      '<p>Add the stack-up clearances to your yoke as a configuration, then measure. Units MMGS, two decimal places. Unlimited attempts.</p>',
                      q2_items)

# ---------- 4. module order: the series first in A1 ----------
order = ['A1 V-Block', 'A1 Yoke', 'A1 Thumbscrew', 'A1 V-Block Assembly', Q1,
         'A1 Stack-Up: Yoke and V-Block', 'A1 Yoke Clearance Configurations', Q2]
qx = {t: c.remove_item(t, MOD, delete_content=False)['xml'] for t in (Q1, Q2)}
mx = c.module(MOD)[0]
block = ''.join(page_xml.get(t) or qx[t] + '\n' for t in order)
new = re.sub(r'<items>\n?', lambda m: '<items>\n' + block, mx, count=1)
c.mm = c.mm.replace(mx, c._renumber(new))
for t in ('A1 V-Block', 'A1 Yoke', 'A1 Stack-Up: Yoke and V-Block'):
    c.set_requirement(MOD, t, 'must_view')
for t in (Q1, Q2):
    c.set_requirement(MOD, t, 'must_submit')
c.save()
print(f's17 done: V-Block series at the top of A1 ({len(order)} items, {len(added)} files), {Q1} {p1} pt, {Q2} {p2} pt')

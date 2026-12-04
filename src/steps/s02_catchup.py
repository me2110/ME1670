"""v4 step: catch up the manifest decisions the v3 baseline never got, plus Marty's Dec 2 cleanup.

Usage: python3 s02_catchup.py <unzipped baseline export>

1. Course Introduction: remove Plagiarism and Verification Note, Buy a Mouse, The Dunning-Kruger Effect.
2. Remove the Flexibility Tokens module and its three assignments, and the Tokens and empty Assignments groups.
3. Late policy: missing submissions get 0, late work loses 1.4% per day (tokens claimed in comments).
4. HD: Cylinders due 2/5 (same as HD: Cubes).
5. Quick Start gates A1, A2, Pro, Pro-Adv, Certification and Speed Exercises.
6. Delete every page Marty titled "Delete ..." or "delete ...", and Good Design Practices for Solid Modeling
   (replaced by SolidWorks Part Modeling Dos and Don'ts).
7. "move to a1" pages: become A1 Customization & Shortcuts and A1 Interpreting Drawings, first in A1.
8. A1 Creative Builds 1, 2 and 4 removed (the A1 Creative Build is dropped).
9. Add How to Take the CSWA and CSWP at the top of Certification (text from the Nov 18 package, links remapped).
10. Links to the deleted flow chart page now open the flowchart PDF; links to Good Design Practices open Part Modeling Dos and Don'ts.
Then checks that no page links to a deleted page."""
import os, re, sys, glob, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cclib import Course, rd, wr, gid, esc, set_xml_field

X = sys.argv[1]
c = Course(X)
WC = os.path.join(X, 'wiki_content')

def page_ref(title):
    f = os.path.basename(c.page_file(title))
    m = re.search(rf'<resource identifier="([^"]+)" type="webcontent" href="wiki_content/{re.escape(f)}"', c.man)
    assert m, title
    return m.group(1)

def delete_page(title):
    ref = page_ref(title)
    for it in c.items():
        if it['ref'] == ref: c.remove_item(it['title'], it['module'], delete_content=False)
    c.delete_resource(ref)
    return ref

deleted_refs = []

# 1
for t in ('Plagiarism and Verification Note', 'Buy a Mouse', 'The Dunning-Kruger Effect'):
    deleted_refs.append(delete_page(t))

# 2
c.remove_module('Flexibility Tokens')
for g in ('Tokens', 'Assignments'): c.remove_group(g)

# 3
lp = os.path.join(X, 'course_settings', 'late_policy.xml')
for tag, val in (('missing_submission_deduction_enabled', 'true'), ('missing_submission_deduction', '100.0'),
                 ('late_submission_deduction_enabled', 'true'), ('late_submission_deduction', '1.4'),
                 ('late_submission_interval', 'day')):
    set_xml_field(lp, tag, val)

# 4
a = os.path.join(X, c.item('HD: Cylinders')['ref'], 'assignment_settings.xml')
set_xml_field(a, 'due_at', '2027-02-06T04:59:00', count=1)
set_xml_field(a, 'all_day_date', '2027-02-05', count=1)

# 5
QS = 'SolidWorks Quick Start: Coilover Build'
for m in ('A1: Making Perfect Parts (CSWA)', 'A2: Putting It All Together (CSWA)', 'Pro: CSWP Prep',
          'Pro-Adv: CSWP Advanced Prep', 'Certification', 'Speed Exercises (Optional Practice)'):
    c.set_prereq(m, QS)

# 6
flow_ref = page_ref('Delete Parametric Flow Chart + SW Feature Guide')
gdp_ref = page_ref('Good Design Practices for Solid Modeling')
titles = [html.unescape(re.search(r'<title>(.*?)</title>', rd(f)).group(1)) for f in glob.glob(os.path.join(WC, '*.html'))]
for t in titles:
    if t.lower().startswith('delete ') or t == 'Good Design Practices for Solid Modeling':
        deleted_refs.append(delete_page(t))

# 7
A1 = 'A1: Making Perfect Parts (CSWA)'
first = c.items(A1)[0]['title']
for old, new in (('move to a1  QS Customization & Shortcuts', 'A1 Customization & Shortcuts'),
                 ('move to a1 QS Interpreting Drawings', 'A1 Interpreting Drawings')):
    f = c.page_file(old); s = rd(f)
    s = s.replace(f'<title>{esc(old)}</title>', f'<title>{esc(new)}</title>').replace('content="unpublished"', 'content="active"')
    wr(f, s)
    ref = page_ref(new)
    if any(i['ref'] == ref for i in c.items()): c.remove_item(old, delete_content=False)
    c.insert_item(A1, c.item_xml('WikiPage', new, ref, published=True), before_title=first)

# 8
for t in ('A1 Creative Build 1: Free Build', 'A1 Creative Build 2: Model From Views or Images',
          'A1 Creative Build 4: Configurable Product Family (optional)'):
    c.remove_item(t, A1)

# 9
src = rd(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'how-to-take-the-cswa-and-cswp.html'))
links = {'g31012ef52387e285758288abac3eb417': page_ref('How SolidWorks Credit Works'),
         'gb31f220519861211aa540394d404a450': page_ref('Pro That One Part Solution'),
         'gfaad14a0c122e092ec884fcff04b40f2': page_ref('Pro Direct Modeling: Move and Delete Face'),
         'g469313bb5f356a6b0c9cb227d9359a6c': page_ref('Pro That Green Part Solution'),
         'gad755124812c7fcee0381c89b2de9646': page_ref('A1 Interpreting Drawings')}
src = re.sub(r'<a [^>]*gdcf794cf721c953ebbfbdd8d778888f3[^>]*>.*?</a>',
             '<a href="$IMS-CC-FILEBASE$/Uploaded%20Media%202/Parametric%20CAD%20Process%20Flowchart.pdf">Parametric CAD Flowchart</a>', src, flags=re.S)
assert 'gdcf794cf721c953ebbfbdd8d778888f3' not in src
for o, n in links.items(): src = src.replace(o, n)
src = src.replace('Review the parametric flow chart in <a', 'Review the <a').replace('QS Interpreting Drawings', 'A1 Interpreting Drawings')
assert 'QS Interpreting' not in src
pid = gid()
src = re.sub(r'<meta name="identifier" content="[^"]+"/>', f'<meta name="identifier" content="{pid}"/>', src)
wr(os.path.join(WC, 'how-to-take-the-cswa-and-cswp.html'), src)
c.add_resource(f'    <resource identifier="{pid}" type="webcontent" href="wiki_content/how-to-take-the-cswa-and-cswp.html">\n'
               f'      <file href="wiki_content/how-to-take-the-cswa-and-cswp.html"/>\n    </resource>\n')
c.insert_item('Certification', c.item_xml('WikiPage', 'How to Take the CSWA and CSWP', pid), before_title='CSWA Certificate Upload')

# 10. repoint links to deleted pages
FLOW = '$IMS-CC-FILEBASE$/Uploaded%20Media%202/Parametric%20CAD%20Process%20Flowchart.pdf'
assert os.path.exists(os.path.join(X, 'web_resources', 'Uploaded Media 2', 'Parametric CAD Process Flowchart.pdf'))
relink = {flow_ref: (FLOW, 'Parametric CAD Flowchart'),
          gdp_ref: ('$WIKI_REFERENCE$/pages/' + page_ref("SolidWorks Part Modeling Dos and Don'ts"), "SolidWorks Part Modeling Dos and Don'ts")}
for f in glob.glob(os.path.join(WC, '*.html')) + glob.glob(os.path.join(X, '*', '*.html')):
    s = rd(f); s0 = s
    for ref, (href, text) in relink.items():
        s = re.sub(rf'<a ([^>]*?)href="\$WIKI_REFERENCE\$/pages/{ref}"([^>]*)>.*?</a>',
                   lambda m: f'<a {m.group(1)}href="{href}"{re.sub(r" data-api-[a-z]+=\"[^\"]*\"", "", m.group(2))}>{esc(text)}</a>', s, flags=re.S)
    if s != s0: wr(f, s)

c.save()

# check: nothing links to a deleted page
bad = []
for f in glob.glob(os.path.join(WC, '*.html')) + glob.glob(os.path.join(X, '*', '*.html')) + glob.glob(os.path.join(X, 'non_cc_assessments', '*.qti')):
    s = rd(f)
    for r in deleted_refs:
        if r in s: bad.append((os.path.relpath(f, X), r))
print('links to deleted pages:', bad or 'none')
print('s02 done')

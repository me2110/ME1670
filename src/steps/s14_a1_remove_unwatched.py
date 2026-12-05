"""v6 step: remove unwatched A1 video pages (Dec 4, 2026).

Usage: python3 s14_a1_remove_unwatched.py <unzipped course dir> [figure dir, unused]

Marty unpublished these seven A1 video pages in the live course because students don't watch
them, then asked for them to be deleted. Six had a "View" completion requirement, removed with
the item. Links to them elsewhere keep their text and lose the link: the A1 Extruded Solids
description and the A1 Fully Defining Patterns feedback, whose sentence now ends at "the Measure tool".
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cclib import Course, rd, wr

X = sys.argv[1]
c = Course(X)

REMOVE = [
    'A1 Applying Materials, Using Measure & Mass Properties',
    'A1 Sketching Essentials: Using Smart Dimensions',
    'A1 Good Sketch Habits',
    'A1 Sketch Ninja Techniques',
    'A1 Using Extrude Boss/Extrude Cut',
    'A1 Using Modifiers: Fillet, Chamfer, Shell, and Offset',
    'A1 Quick Tip: Convert Entities and Offset',
]

# Unlink the one reference first, while the page still resolves.
ref = c.item(REMOVE[0])['ref']
qti = os.path.join(X, 'non_cc_assessments', c.quiz_dir('A1 Fully Defining Patterns').split(os.sep)[-1] + '.xml.qti')
s = rd(qti)
s, n = re.subn(r' as shown in &lt;a title="Applying Materials, Using Measure &amp;amp; Mass Properties" '
               rf'href="\$WIKI_REFERENCE\$/pages/{ref}"&gt;Applying Materials, Using Measure &amp;amp; Mass Properties\.&lt;/a&gt;',
               '.', s)
assert n == 1, f's14: Fully Defining Patterns link matched {n}'
wr(qti, s)

refs = [c.remove_item(t, delete_content=True)['ref'] for t in REMOVE]
c.save()

# Any other link to a deleted page keeps its text and loses the link (plain and XML-escaped HTML).
unlinked = 0
for root, _, files in os.walk(X):
    for f in files:
        if not f.endswith(('.html', '.qti', '.xml')):
            continue
        p = os.path.join(root, f); body = rd(p)
        if not any(r in body for r in refs):
            continue
        for r in refs:
            body, n1 = re.subn(rf'<a [^>]*href="\$WIKI_REFERENCE\$/pages/{r}"[^>]*>(.*?)</a>', r'\1', body, flags=re.S)
            body, n2 = re.subn(rf'&lt;a (?:(?!&gt;).)*?href="\$WIKI_REFERENCE\$/pages/{r}"(?:(?!&gt;).)*?&gt;(.*?)&lt;/a&gt;', r'\1', body, flags=re.S)
            unlinked += n1 + n2
        assert not any(r in body for r in refs), f's14: {p} still references a deleted page'
        wr(p, body)
print(f's14 done: {len(REMOVE)} unwatched A1 pages deleted, {unlinked + 1} links made plain text')

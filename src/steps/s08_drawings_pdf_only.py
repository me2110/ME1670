"""v6 step: SolidWorks drawing submissions accept PDF only (Dec 4, 2026).

Usage: python3 s08_drawings_pdf_only.py <unzipped course dir> [figure dir, unused]

Canvas now enforces what the pages already say: drawings are graded from the PDF. Each assignment
below gets allowed_extensions=pdf, and its text stops asking for SLDPRT or SLDASM uploads.
- Team Project - Individual Part CAD & Engineering Drawings: the "upload their CAD models ... Pack and
  Go" requirement is removed, and the Upload line says one PDF, PDF only. The COTS note about sharing
  Pack and Go files with teammates stays, since that is about working together, not submitting.
- Individual Project 4a and 4b are already PDF only (s07), so they are checked, not changed.
Individual Project 3 (CAD and Embodiment) keeps zip, stl and pdf: the STLs are what gets printed."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from cclib import Course, rd, wr

X = sys.argv[1]
c = Course(X)

def assignment(title):
    for f in os.listdir(X):
        sp = os.path.join(X, f, 'assignment_settings.xml')
        if os.path.exists(sp) and re.search(rf'<title>{re.escape(title)}</title>', rd(sp)):
            d = os.path.join(X, f)
            return sp, next(os.path.join(d, h) for h in os.listdir(d) if h.endswith('.html'))
    raise AssertionError(f'assignment not found: {title}')

def pdf_only(sp):
    s = rd(sp)
    s, n = re.subn(r'<allowed_extensions>.*?</allowed_extensions>|<allowed_extensions/>', '<allowed_extensions>pdf</allowed_extensions>', s, count=1)
    assert n and '<submission_types>online_upload</submission_types>' in s, sp
    wr(sp, s)

# Team Project drawings
sp, h = assignment('Team Project - Individual Part CAD &amp; Engineering Drawings')
pdf_only(sp)
s = rd(h)
edits = [
    ('<li>Each member will upload their CAD models to this assignment. Use Pack and Go if you have chosen to use subassemblies.</li>\n', ''),
    ('<strong>All drawings in .PDF format. (SolidWorks files will not be graded)</strong>',
     '<strong>One PDF of your part drawings. This assignment accepts PDF files only.</strong>'),
]
for a, b in edits:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
wr(h, s)

# already PDF only, from s07
for t in ('Individual Project 4a: Engineering Drawings (Peer Review)', 'Individual Project 4b: Engineering Drawing Package (Final)'):
    sp, _ = assignment(t)
    assert '<allowed_extensions>pdf</allowed_extensions>' in rd(sp), t

c.save()
print('s08 done: Team Project drawings accept PDF only; Individual Project 4a and 4b already PDF only')

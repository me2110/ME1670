"""v4 step: "Select faces, planes or axes, never edges" on SolidWorks Assembly Dos and Don'ts (Dec 7, 2026).

Adds item 6 as the first item under "2. Mates", with the avoid/preferred figure asm_edge_face
(dd_figkit/figs_edge.py: the Spring Seat with its hole edge selected under Avoid and the hole face under Preferred,
each with a Mate Selections box). Every later item is renumbered (6 to 19 become 7 to 20). The same figure
replaces the a04_edge screenshot on QS Coilover: Assembly (step s19).

Usage: python3 s20_asm_dd_faces.py <unzipped baseline export> <figure dir with asm_edge_face.png>"""
import os, re, sys, uuid, html, shutil
from urllib.parse import unquote
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cclib import Course, rd, wr

X, FIGS = sys.argv[1], sys.argv[2]
c = Course(X)
page = c.page_file("SolidWorks Assembly Dos and Don'ts")
s = rd(page)
assert 'asm_edge_face.png' not in s, 'already applied'
assert s.count('<h3>6. Mate to something stable') == 1, 'item 6 not found'

def src_of(name):
    m = re.search(r'src="(\$IMS-CC-FILEBASE\$/[^"]*/' + re.escape(name) + r')"', s)
    assert m, name
    return m.group(1)
fig_src = src_of('asm_mate_chain.png').rsplit('/', 1)[0] + '/asm_edge_face.png'
folder = unquote(fig_src[len('$IMS-CC-FILEBASE$/'):].rsplit('/', 1)[0])
icon_src = src_of('swi_mates__coincident.png').rsplit('/', 1)[0] + '/swi_selection_filter__filter_faces.png'
assert os.path.exists(os.path.join(X, 'web_resources', unquote(icon_src[len('$IMS-CC-FILEBASE$/'):]))), 'Faces filter icon'

s = re.sub(r'<h3>(\d+)\. ', lambda m: f'<h3>{int(m.group(1)) + 1 if int(m.group(1)) >= 6 else m.group(1)}. ', s)
ALT = ("Two views of a stepped ring like the Spring Seat. Avoid, the circular edge of its hole is selected for a mate, "
       "shown as a thin blue line and circled in red, and Mate Selections lists Edge<1>@Spring Seat-1 in red. "
       "Preferred, the round face of the hole is selected, shaded blue, and Mate Selections lists Face<1>@Spring Seat-1 in green.")
item = ('<h3>6. Select faces, planes or axes, never edges</h3>\n'
        '<p>When you apply a mate, pick faces, planes or axes. An edge is a thin target that is easy to miss, and it is replaced '
        'whenever a chamfer or fillet touches it, which breaks every mate that used it. A face is a large target and survives those edits. '
        f'Press X to turn on the <img src="{icon_src}" alt="" width="20" height="20" style="vertical-align: middle; margin-right: 4px;">'
        'Faces filter, and check that Mate Selections says Face, not Edge.</p>\n'
        f'<p style="margin: 6px 0 18px 0;"><img src="{fig_src}" alt="{html.escape(ALT, quote=True)}" width="900" height="403" '
        'style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" loading="lazy"></p>\n')
s = s.replace('<h3>7. Mate to something stable', item + '<h3>7. Mate to something stable', 1)
shutil.copy(os.path.join(FIGS, 'asm_edge_face.png'), os.path.join(X, 'web_resources', folder, 'asm_edge_face.png'))
man = rd(c.man_path); h = html.escape(f'web_resources/{folder}/asm_edge_face.png')
man = man.replace('</resources>', f'    <resource type="webcontent" identifier="g{uuid.uuid4().hex}" href="{h}">\n'
                                  f'      <file href="{h}"/>\n    </resource>\n  </resources>', 1)
assert '—' not in item and '–' not in item
wr(page, s); wr(c.man_path, man)
print("Assembly Dos and Don'ts: item 6 added, items renumbered to", len(re.findall(r'<h3>\d+\. ', s)))

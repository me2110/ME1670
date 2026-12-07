"""v4 step: QS Coilover: Assembly page updates since v3 (Dec 7, 2026).

Replaces the page body with src/qs_assembly/canvas_body.html, the master copy built by asm_page_bundle.py
(build.py, then make_build.py). Changes from the v3 page:
  - New Step 12, Pack and Go (Submit band): save, File > Pack and Go, check Total 7, Save as zip file,
    check the zip, upload it in QS Completion. Red warnings that an .SLDASM holds only links to its parts and
    that a zip made in File Explorer leaves parts behind. Step headers now read "of 12".
  - Step 2 hint: "When applying mates, select faces, planes or axes, never edges", with the avoid/preferred
    figure asm_edge_face (dd_figkit/figs_edge.py) in place of the a04_edge screenshot.
  - Step 6.3 reshot from Marty's capture (a05_axes2): zoomed insets circle the Cylinder axis and the nut axis.

Usage: python3 s19_qs_assembly_v4.py <unzipped baseline export> <figure dir>
The figure dir holds the five new PNGs (NEW below). Every other image is already in the export."""
import os, re, sys, uuid, html, shutil
from urllib.parse import unquote
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cclib import Course, rd, wr

X, FIGS = sys.argv[1], sys.argv[2]
SRC = os.path.join(os.path.dirname(HERE), 'qs_assembly', 'canvas_body.html')
NEW = ['qsasm_a08_menu.png', 'qsasm_a08_dialog.png', 'qsasm_a08_zip.png', 'qsasm_asm_edge_face.png', 'qsasm_a05_axes2.png']
FB = '$IMS-CC-FILEBASE$/'

c = Course(X)
page = c.page_file('QS Coilover: Assembly')
s = rd(page)
assert 'qsasm_a08_menu.png' not in s, 'already applied'
a, b = s.index('<body>') + 6, s.rindex('</body>')
old = s[a:b]

def folder_of(pattern):
    m = re.search(r'src="\$IMS-CC-FILEBASE\$/([^"]*)/' + pattern + r'[^"/]*"', old)
    assert m, pattern
    return unquote(m.group(1))
img_dir = folder_of(r'qsasm_')          # QS Coilover/Assembly/images
icon_dir = folder_of(r'swi_')           # SW Icons
dd = re.search(r'<a href="([^"]*)"[^>]*>(?:[^<]*)Dos and Don', old)
assert dd, 'Dos and Don\'ts link'

body = rd(SRC)
body = re.sub(r'href="/courses/\d+/pages/[^"]*dos-and-donts[^"]*"', f'href="{dd.group(1)}"', body)
def link(m):
    f = m.group(1); d = icon_dir if f.startswith('swi_') else img_dir
    return f'src="{FB}{(d + "/" + f).replace(" ", "%20")}"'
body = re.sub(r'src="images/([^"]+)"', link, body)
assert 'src="images/' not in body

man = rd(c.man_path)
for f in NEW:
    shutil.copy(os.path.join(FIGS, f), os.path.join(X, 'web_resources', img_dir, f))
    h = html.escape(f'web_resources/{img_dir}/{f}')
    if f'href="{h}"' not in man:
        man = man.replace('</resources>', f'    <resource type="webcontent" identifier="g{uuid.uuid4().hex}" href="{h}">\n'
                                          f'      <file href="{h}"/>\n    </resource>\n  </resources>', 1)
missing = [r for r in re.findall(r'\$IMS-CC-FILEBASE\$/([^"?#]+)', body) if not os.path.exists(os.path.join(X, 'web_resources', unquote(r)))]
assert not missing, missing[:5]
assert '—' not in body and '–' not in body
wr(page, s[:a] + '\n' + body + '\n' + s[b:]); wr(c.man_path, man)
print('QS Coilover: Assembly updated,', len(NEW), 'new figures in', img_dir)

"""v4 step: Hole Patterns on Engineering Drawing Best Practices (Dec 7, 2026).

Adds a "Hole Patterns" item right after Hole Callouts: rectangular patterns tied together by centerlines that
cross on the hole centers (four for a 2 x 2), located once and then hole to hole, and bolt circles with a
centerline circle, radial centerlines, one diameter, and EQSP. Two avoid/preferred figures from
drawing_bp/figs_hole_patterns.py go in the same Canvas folder as the page's other drawing figures.

Usage: python3 s18_drawing_hole_patterns.py <unzipped baseline export> <figure dir with the two PNGs>"""
import os, re, sys, uuid, html, shutil
from urllib.parse import unquote
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cclib import Course, rd, wr

X, FIGS = sys.argv[1], sys.argv[2]
SRC = os.path.join(os.path.dirname(HERE), 'drawing_bp', 'hole_patterns.html')
W = 900
ALT = {
    'rectangular_hole_pattern': (660, "Two drawings of the same 70 by 50 plate with four holes, called out 4X diameter 3.4 THRU. "
        "The first, marked avoid, gives each hole its own center mark and locates the holes from the plate edges with 15 and 55 across "
        "and 10 and 40 up, so the 40 and 30 hole spacing is never stated. The second, marked preferred, joins the holes with four "
        "centerlines that cross at the hole centers, locates the pattern once with 15 and 10 from the edges, and gives the spacing "
        "directly as 40 and 30."),
    'bolt_circle_pattern': (730, "Two drawings of the same 60 square plate with a center bore and six holes around it, the bore "
        "centered 30 from the left and bottom edges. The first, marked avoid, gives each hole its own center mark with no circle "
        "joining them, an R20 from the center to one hole and a 60 degree angle between two holes, and the callout 6X diameter 3.4 "
        "THRU. The second, marked preferred, draws a centerline circle through the six hole centers with a radial centerline through "
        "each hole, labels the circle diameter 40, and calls out 6X diameter 3.4 THRU EQSP."),
}

c = Course(X)
page = c.page_file('Engineering Drawing Best Practices')
s = rd(page)
assert 'Hole Patterns:' not in s, 'already applied'

# the page's existing drawing figures and icons tell us where files live in this export
def src_of(name):
    m = re.search(r'src="(\$IMS-CC-FILEBASE\$/[^"]*/' + re.escape(name) + r')"', s)
    assert m, name
    return m.group(1)
fig_src = src_of('counterbore_one_callout.png')
folder = unquote(fig_src[len('$IMS-CC-FILEBASE$/'):].rsplit('/', 1)[0])
icon = (f'<img src="{src_of("swi_annotation__center_mark.png")}" alt="" width="20" height="20" '
        f'style="vertical-align: middle; margin-right: 4px;">')

frag = rd(SRC).replace('{{icon:center_mark}}', icon)
man = rd(c.man_path)
for n, (h, alt) in ALT.items():
    dst = os.path.join(X, 'web_resources', folder, n + '.png')
    shutil.copy(os.path.join(FIGS, n + '.png'), dst)
    src = fig_src.rsplit('/', 1)[0] + f'/{n}.png'
    tag = (f'<img style="max-width: 100%; height: auto;" src="{src}" alt="{html.escape(alt, quote=True)}" '
           f'width="{W}" height="{round(W * h / 1340)}" loading="lazy">')
    frag = frag.replace('{{fig:' + n + '}}', tag)
    f = html.escape(f'web_resources/{folder}/{n}.png')
    man = man.replace('</resources>', f'    <resource type="webcontent" identifier="g{uuid.uuid4().hex}" href="{f}">\n'
                                      f'      <file href="{f}"/>\n    </resource>\n  </resources>', 1)
assert '{{' not in frag

# after the Hole Callouts item, before Units and Precision
i = s.index('<strong>Units and Precision:')
i = s.rindex('<li>', 0, i)
s = s[:i] + frag.strip() + '\n' + s[i:]
wr(page, s); wr(c.man_path, man)
print('hole patterns added to', os.path.basename(page), 'figures in', folder)

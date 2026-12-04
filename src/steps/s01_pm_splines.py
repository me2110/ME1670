"""v4 step: two spline figures on SolidWorks Part Modeling Dos and Don'ts (Dec 2, 2026).

Moved here from patch_export.py, which is frozen (its output is already in the baseline).
Adds pm_spline_define and pm_spline_handles after the pm_simple_kernel figure under
"Keep sketches stupid simple". Figures come from dd_figkit/figs_spline.py.

Usage: python3 s01_pm_splines.py <unzipped baseline export> <figure dir with the two PNGs>"""
import os, re, sys, uuid, html, shutil
X, FIGS = sys.argv[1], sys.argv[2]
WR = os.path.join(X, 'web_resources'); WC = os.path.join(X, 'wiki_content')
FOLDER = 'ME1670 Dos and Donts/images'
ALT = {
 'pm_spline_define': "Avoid, a profile whose curved edge is a spline traced through five free blue points, each circled in red, labeled 10 numbers to place, status Under Defined. Preferred, the same profile with a two-point spline whose ends sit on the ends of the two flat lines, Tangent relations at both ends, status Fully Defined.",
 'pm_spline_handles': "Fully defining a spline with active handles. A three-point spline starts on the origin, rises to a point located 45 across and 25 up, and ends at a point 100 across and 10 up. Each handle is set in purple: the first at 20 degrees and 22 long, the middle one Horizontal with arms 16 and 20 long, the last at 25 degrees upward and 18 long, so the curve dips below the end point before rising into it. The handles point away from the curve, so each one is easy to see. Status Fully Defined. A legend says every point needs a location, and every handle you dragged needs a direction and a magnitude. A handle you never drag stays inactive and needs nothing.",
}
SZ = {'pm_spline_define': (900, 376), 'pm_spline_handles': (900, 457)}

page = next(os.path.join(WC, f) for f in os.listdir(WC)
            if "<title>SolidWorks Part Modeling Dos and Don&#39;ts</title>" in open(os.path.join(WC, f), encoding='utf-8').read()
            or "<title>SolidWorks Part Modeling Dos and Don'ts</title>" in open(os.path.join(WC, f), encoding='utf-8').read())
s = open(page, encoding='utf-8').read()
assert 'pm_spline_define' not in s, 'already applied'
new = []
for n in SZ:
    shutil.copy(os.path.join(FIGS, n + '.png'), os.path.join(WR, FOLDER, n + '.png'))
    new.append(f'web_resources/{FOLDER}/{n}.png')
def fig(n):
    W, H = SZ[n]
    return (f'<p style="margin: 6px 0 18px 0;"><img style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" '
            f'src="$IMS-CC-FILEBASE$/{FOLDER.replace(" ", "%20")}/{n}.png" alt="{html.escape(ALT[n], quote=True)}" '
            f'width="{W}" height="{H}" loading="lazy"></p>')
i = s.find('pm_simple_kernel.png'); assert i > 0, 'pm_simple_kernel figure'
i = s.find('</p>', i) + len('</p>')
s = s[:i] + '\n' + fig('pm_spline_define') + '\n' + fig('pm_spline_handles') + s[i:]
open(page, 'w', encoding='utf-8').write(s)
mp = os.path.join(X, 'imsmanifest.xml'); m = open(mp, encoding='utf-8').read()
add = ''.join(f'    <resource type="webcontent" identifier="g{uuid.uuid4().hex}" href="{html.escape(f)}">\n      <file href="{html.escape(f)}"/>\n    </resource>\n' for f in new)
open(mp, 'w', encoding='utf-8').write(m.replace('</resources>', add + '  </resources>', 1))
print('spline figures added to', os.path.basename(page))

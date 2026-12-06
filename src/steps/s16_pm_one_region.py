"""v4 step: pm_one_region on SolidWorks Part Modeling Dos and Don'ts (Dec 6, 2026).

Adds the avoid/acceptable/preferred figure for One enclosed region per sketch (regions picked by number,
one trimmed outline, separate features) right after the pm_overlap_combos figure, so the item shows that picking regions is
wrong, not just possible. The figure comes from dd_figkit/figs_regions.py. The same figure sits in
the trim tip of the A1 Lesson 1 V-Block tutorial.

Usage: python3 s16_pm_one_region.py <unzipped baseline export> <figure dir with pm_one_region.png>"""
import os, sys, uuid, html, shutil
X, FIGS = sys.argv[1], sys.argv[2]
WR = os.path.join(X, 'web_resources'); WC = os.path.join(X, 'wiki_content')
FOLDER = 'ME1670 Dos and Donts/images'
N = 'pm_one_region'
ALT = ("Three panels. Avoid, a square and a circle that overlap into three regions, with A and B shaded and picked in a Selected Contours box as Sketch1-Region 1 and Sketch1-Region 2, labeled picked by number. Acceptable, the same shape trimmed to one closed outline with the overlap kept as dashed construction, and nothing to pick in Selected Contours. Preferred, the square and the circle split into separate features, Boss-Extrude1 from Sketch1, the square, and Boss-Extrude2 from Sketch2, the circle, which overshoots into the block.")
W, H = 900, 443

page = next(os.path.join(WC, f) for f in os.listdir(WC)
            if "<title>SolidWorks Part Modeling Dos and Don&#39;ts</title>" in open(os.path.join(WC, f), encoding='utf-8').read()
            or "<title>SolidWorks Part Modeling Dos and Don'ts</title>" in open(os.path.join(WC, f), encoding='utf-8').read())
s = open(page, encoding='utf-8').read()
assert N not in s, 'already applied'
shutil.copy(os.path.join(FIGS, N + '.png'), os.path.join(WR, FOLDER, N + '.png'))
fig = (f'<p style="margin: 6px 0 18px 0;"><img style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" '
       f'src="$IMS-CC-FILEBASE$/{FOLDER.replace(" ", "%20")}/{N}.png" alt="{html.escape(ALT, quote=True)}" '
       f'width="{W}" height="{H}" loading="lazy"></p>')
i = s.find('pm_overlap_combos.png'); assert i > 0, 'overlap figure'
i = s.find('</p>', i) + len('</p>')
s = s[:i] + '\n' + fig + s[i:]
open(page, 'w', encoding='utf-8').write(s)
mp = os.path.join(X, 'imsmanifest.xml'); m = open(mp, encoding='utf-8').read()
f = f'web_resources/{FOLDER}/{N}.png'
add = f'    <resource type="webcontent" identifier="g{uuid.uuid4().hex}" href="{html.escape(f)}">\n      <file href="{html.escape(f)}"/>\n    </resource>\n'
open(mp, 'w', encoding='utf-8').write(m.replace('</resources>', add + '  </resources>', 1))
print('one region figure added to', os.path.basename(page))

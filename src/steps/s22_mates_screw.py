"""v4 step: Screw mate card on Introduction to Mates (Dec 10, 2026).

Adds a "Screw, a mechanical mate" section after the Width card, with the mates_screw card from
mates_intro/cards_d.py (same layout as the other mate cards), and drops Screw from the list of mates the page
does not cover. The same card is the "New mate: Screw" Pro tip in the QS Coilover Assembly click-through.
Master copy of the page text: mates_intro/mates_make_page.py.

Usage: python3 s22_mates_screw.py <unzipped baseline export> <figure dir with mates_screw.png>"""
import os, sys, re, uuid, html, shutil
X, FIGS = sys.argv[1], sys.argv[2]
WR = os.path.join(X, 'web_resources'); WC = os.path.join(X, 'wiki_content')
N = 'mates_screw'
ALT = ("Screw card. Before, a hex nut floats tilted beside a threaded rod standing on a plate, with the nut's bore and the rod's face selected. "
       "After, the nut is on the rod's axis, a blue dash-dot line, with a blue helix arrow showing that it turns and moves along the axis together. "
       "Slide X, Slide Z, Turn X and Turn Z are removed, and Slide Y and Turn Y are tied to each other, so 5 of 6 with one motion left. "
       "Uses shown, a nut on a bolt, a lead screw that drives a carriage, and a preload nut on a coilover body at 3 mm per turn.")
W, H = 900, 510
page = next(os.path.join(WC, f) for f in os.listdir(WC) if '<title>Introduction to Mates</title>' in open(os.path.join(WC, f), encoding='utf-8').read())
s = open(page, encoding='utf-8').read()
assert N not in s, 'already applied'
m = re.search(r'src="([^"]*/)mates_width\.png"', s); assert m, 'width card'
base = m.group(1)                                   # e.g. $IMS-CC-FILEBASE$/Intro%20to%20Mates/
folder = base.replace('$IMS-CC-FILEBASE$/', '').replace('%20', ' ').rstrip('/')
shutil.copy(os.path.join(FIGS, N + '.png'), os.path.join(WR, folder, N + '.png'))
ic = lambda n, t: f'<img src="$IMS-CC-FILEBASE$/SW%20Icons/swi_mates__{n}.png" alt="" width="20" height="20" style="vertical-align: middle; margin-right: 4px;">{t}'
sec = ('<h3>Screw, a mechanical mate</h3>\n'
       '<p>Screw works like a nut on a thread. It lines up the two axes the way ' + ic('concentric', 'Concentric') + ' does, then ties the last slide to the last turn, '
       'so turning the part moves it along the axis by the pitch you enter. One motion is left, a turn and a slide together.</p>\n'
       f'<p style="margin: 6px 0 18px 0;"><img src="{base}{N}.png" alt="{html.escape(ALT, quote=True)}" width="{W}" height="{H}" '
       'style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" loading="lazy"></p>\n'
       '<p>' + ic('screw', 'Screw') + ' is under the Mechanical mates in the Mate PropertyManager. Enter Distance/revolution, the thread pitch, '
       'such as 3 mm for an M54 x 3 thread. Concentric alone would let the nut slide straight off the thread.</p>\n')
for ch in ('—', '–'): assert ch not in sec
i = s.index('<h2>3. Best practices</h2>')
s = s[:i] + sec + s[i:]
s = s.replace('Gear, Slot, Hinge, Screw, Rack Pinion', 'Gear, Slot, Hinge, Rack Pinion', 1)
open(page, 'w', encoding='utf-8').write(s)
mp = os.path.join(X, 'imsmanifest.xml'); mm = open(mp, encoding='utf-8').read()
f = f'web_resources/{folder}/{N}.png'
add = f'    <resource type="webcontent" identifier="g{uuid.uuid4().hex}" href="{html.escape(f)}">\n      <file href="{html.escape(f)}"/>\n    </resource>\n'
open(mp, 'w', encoding='utf-8').write(mm.replace('</resources>', add + '  </resources>', 1))
print('screw card added to', os.path.basename(page))

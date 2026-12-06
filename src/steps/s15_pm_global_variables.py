"""v4 step: new section 6, Variables and Configurations, on SolidWorks Part Modeling Dos and Don'ts (Dec 6, 2026).

Adds item 28, Link every use of a global variable, with the pm_global_link figure, after the last
item (Assign the material and check mass). The figure comes from dd_figkit/figs_vars.py. The same
figure sits under step 1.7 of the A1 Lesson 2 Yoke tutorial.

Usage: python3 s15_pm_global_variables.py <unzipped baseline export> <figure dir with pm_global_link.png>"""
import os, sys, uuid, html, shutil
X, FIGS = sys.argv[1], sys.argv[2]
WR = os.path.join(X, 'web_resources'); WC = os.path.join(X, 'wiki_content')
FOLDER = 'ME1670 Dos and Donts/images'
N = 'pm_global_link'
ALT = ("Avoid, a Modify box holding the plain number 20, typed to match YokeThickness. After YokeThickness changes from 20 to 25, "
       "the ring dimension shows sigma 25 but the tab still reads 20 in red and stops short of the ring, circled. Preferred, the Modify box "
       "holds equals, YokeThickness in quotes, with the equals sign and the quoted name called out. After the change both the ring and "
       "the tab show sigma 25 and finish flush, with the sigma on the dimension called out.")
W, H = 900, 430

page = next(os.path.join(WC, f) for f in os.listdir(WC)
            if "<title>SolidWorks Part Modeling Dos and Don&#39;ts</title>" in open(os.path.join(WC, f), encoding='utf-8').read()
            or "<title>SolidWorks Part Modeling Dos and Don'ts</title>" in open(os.path.join(WC, f), encoding='utf-8').read())
s = open(page, encoding='utf-8').read()
assert N not in s, 'already applied'
shutil.copy(os.path.join(FIGS, N + '.png'), os.path.join(WR, FOLDER, N + '.png'))
fig = (f'<p style="margin: 6px 0 18px 0;"><img style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" '
       f'src="$IMS-CC-FILEBASE$/{FOLDER.replace(" ", "%20")}/{N}.png" alt="{html.escape(ALT, quote=True)}" '
       f'width="{W}" height="{H}" loading="lazy"></p>')
warn = ('<div style="border-left: 6px solid #b3261e; padding: 8px 14px; background-color: #FBEAE8; margin-bottom: 18px;">'
        '<p style="margin: 0;"><strong style="color: #b3261e;">A variable is only as reliable as its links.</strong> '
        'Every dimension that carries the variable\'s design intent must be linked to it: an equals sign, the name in quotes, '
        'and a visible &Sigma; on the dimension. A dimension typed to the same number fails to update, and nothing warns you.</p></div>')
section = ('\n<h2>6. Variables and Configurations</h2>\n<h3>28. Link every use of a global variable</h3>\n'
           '<p>Global variables hold the values a part is built around, such as a thickness, a clearance or a hole size. '
           'To use one, type <strong>=</strong> in the Modify box and pick the variable, so the box reads <strong>="YokeThickness"</strong>. '
           'Then look for the <strong>&Sigma;</strong> in front of the dimension in the graphics area. No &Sigma; means no link.</p>\n'
           + warn + '\n' + fig + '\n')
i = s.find('Assign the material and check mass'); assert i > 0, 'last item'
i = s.find('</p>', s.find('<p>', i)) + len('</p>')
s = s[:i] + section + s[i:]
open(page, 'w', encoding='utf-8').write(s)
mp = os.path.join(X, 'imsmanifest.xml'); m = open(mp, encoding='utf-8').read()
f = f'web_resources/{FOLDER}/{N}.png'
add = f'    <resource type="webcontent" identifier="g{uuid.uuid4().hex}" href="{html.escape(f)}">\n      <file href="{html.escape(f)}"/>\n    </resource>\n'
open(mp, 'w', encoding='utf-8').write(m.replace('</resources>', add + '  </resources>', 1))
print('global variable section added to', os.path.basename(page))

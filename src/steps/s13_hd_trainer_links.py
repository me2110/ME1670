"""v6 step: ME1670 Perspective Trainer referenced across Rapid Hand Drawing (Dec 4, 2026).

Usage: python3 s13_hd_trainer_links.py <unzipped course dir> [figure dir, unused]

The trainer (https://me1670.martinjacobson.com/perspective-trainer/) has four modes: Build a figure,
Proportion drill, Ellipse drill and Cutting edges. Each HD page gets a short practice note at the
step the matching mode helps with:
  - HD Perspective Construction: Cubes and HD: Cubes: Build a figure and Proportion drill
  - HD Perspective Construction: Cylinders and HD: Cylinders: Ellipse drill
  - HD Perspective Construction: Booleans (cutting edges step) and HD: Booleans & Complex Forms: Cutting edges
HD: Orthographic & Isometric already links the Cutting edges mode (s12). The module item
"2-Point Perspective Trainer (practice app)", a static copy uploaded to Files, becomes a link to the
hosted trainer, which stays current. The uploaded copy stays in Files.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cclib import Course, rd, wr, gid, esc

X = sys.argv[1]
c = Course(X)
URL = 'https://me1670.martinjacobson.com/perspective-trainer/'
MOD = 'Rapid Hand Drawing'
A = f'<a href="{URL}" target="_blank">ME1670 Perspective Trainer</a>'


def insert(path, anchor, text, before=True):
    s = rd(path)
    n = s.count(anchor)
    if n != 1:
        raise SystemExit(f's13: anchor matched {n} times in {os.path.basename(path)}: {anchor[:80]}')
    wr(path, s.replace(anchor, text + anchor if before else anchor + text))


def assignment_file(title):
    d = os.path.join(X, c.item(title, MOD)['ref'])
    return os.path.join(d, [f for f in os.listdir(d) if f.endswith('.html')][0])


# ---------- lessons ----------
insert(c.page_file('HD Perspective Construction: Cubes'),
       '<h2><strong>How to Construct Cubes (Practical Application)</strong></h2>',
       f'<h2><strong>Practice in the Perspective Trainer</strong></h2>\n'
       f'<p>The {A} checks this construction for you. In <strong>Build a figure</strong>, every line is colored by the '
       f'direction it runs, so a line that misses its vanishing point shows up in the wrong color. The '
       f'<strong>Proportion drill</strong> gives you round after round of setting proportions, the step where most cubes go wrong.</p>\n')

insert(c.page_file('HD Perspective Construction: Cylinders'),
       '<h2><strong>Constructing Vertical Cylinders in Two-Point Perspective</strong></h2>',
       f'<h2><strong>Practice in the Perspective Trainer</strong></h2>\n'
       f'<p>The <strong>Ellipse drill</strong> in the {A} gives you quick, repeated practice setting ellipses. '
       f'Use it until the degree and the angle of the minor axis start to feel automatic.</p>\n')

p = c.page_file('HD Perspective Construction: Booleans'); s = rd(p)
k = s.index('<li><strong>Walk the edges to find the cutting edges.</strong>'); e = s.index('</li>', k)
assert s.count('<li><strong>Walk the edges to find the cutting edges.</strong>') == 1
wr(p, s[:e] + f'<br>Not sure about an edge? The <strong>Cutting edges</strong> mode in the {A} lets you mark the cutting edges on a solid and check your answer.' + s[e:])

# ---------- assignments ----------
p = assignment_file('HD: Cubes'); s = rd(p)
i = s.rindex('</ol>')
wr(p, s[:i + 5] + f'\n<p>Warm up in the {A} first. <strong>Build a figure</strong> shows any line that misses its vanishing point, '
                 f'and the <strong>Proportion drill</strong> trains your eye for depth.</p>' + s[i + 5:])

p = assignment_file('HD: Cylinders'); s = rd(p)
i = s.rindex('</ol>')
wr(p, s[:i + 5] + f'\n<p>Warm up with the <strong>Ellipse drill</strong> in the {A} first.</p>' + s[i + 5:])

insert(assignment_file('HD: Booleans & Complex Forms'), '<h2>Complex Forms (Construction from Cross-Sections)</h2>',
       f'<p>Use the <strong>Cutting edges</strong> mode in the {A} to practice deciding which edges become cutting edges.</p>\n')

# ---------- module item: uploaded copy becomes the hosted trainer ----------
old = c.item('2-Point Perspective Trainer (practice app)', MOD)
iid = gid()
new = (f'      <item identifier="{iid}">\n        <content_type>ExternalUrl</content_type>\n'
       f'        <workflow_state>active</workflow_state>\n        <title>ME1670 Perspective Trainer (practice app)</title>\n'
       f'        <identifierref>{iid}</identifierref>\n        <url>{URL}</url>\n        <position>0</position>\n'
       f'        <new_tab>true</new_tab>\n        <indent>0</indent>\n        <link_settings_json>null</link_settings_json>\n      </item>\n')
mx = c.module(MOD)[0]
assert mx.count(old['xml']) == 1
c.mm = c.mm.replace(mx, c._renumber(mx.replace(old['xml'], new)))

c.save()
print('s13 done: Perspective Trainer linked from 6 HD pages; module item points to the hosted trainer')

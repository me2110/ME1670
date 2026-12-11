"""v6 step: HD: Orthographic & Isometric simplified (Dec 4, 2026).

Usage: python3 s12_hd_ortho_iso.py <unzipped course dir> <figure dir>

1. One drawing per figure instead of an underlay and an overlay: students construct lightly and
   darken the final lines over the construction, so two pages are submitted instead of four.
2. The rubric collapses to one proficiency criterion per figure (1.5 pts each, 3 total) covering
   construction, layout and line weights.
3. The Orthographic Bracket template PDF is replaced with Marty's Dec 4 version. The step copies
   Multiview_-_Bracket_Orthographic_accessible.pdf from the figure dir over the file in Uploaded
   Media, so the link in the assignment keeps working. Binary kept out of the repo, in Dropbox
   Canvas Build/build-figures/.
4. The assignment links the ME1670 Perspective Trainer's Cutting edges mode for help.
5. The HD Orthographic & Isometric Views lesson drops its two "Trace the overlay" steps to match.
"""
import os, re, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cclib import Course, rd, wr, gid, esc

X, FIGS = sys.argv[1], sys.argv[2]
c = Course(X)
TITLE = 'HD: Orthographic & Isometric'
PDF = 'Multiview_-_Bracket_Orthographic_accessible.pdf'
TRAINER = 'https://me1670.martinjacobson.com/perspective-trainer/'
LEVELS = (('Proficient', 1.0), ('Approaching', 0.65), ('Developing', 0.35), ('Missing', 0.0))

# ---------- 1. bracket template PDF ----------
src = os.path.join(FIGS, PDF); dst = os.path.join(X, 'web_resources', 'Uploaded Media', PDF)
assert os.path.exists(src), f's12: {PDF} missing from the figure dir'
assert os.path.exists(dst), f's12: {PDF} missing from the package'
shutil.copyfile(src, dst)

# ---------- 2. assignment body ----------
it = c.item(TITLE)
d = os.path.join(X, it['ref'])
page = os.path.join(d, 'hd-orthographic-and-isometric.html'); s = rd(page)
i = s.index('<p>This is about geometry'); j = s.index('</body>')
house_link = re.search(r'<p><a class="instructure_file_link[^>]*House[^>]*>.*?</a></p>', s).group(0)
bracket_link = re.search(r'<p><a class="instructure_file_link[^>]*Bracket[^>]*>.*?</a></p>', s).group(0)
body = f'''<p>This is about geometry, not appearance. Every line should come from the object's sizes, counted on the template's dot grid (one dot space is one unit). Construct lightly, then darken the final lines over the construction. Leave the construction visible: it shows how you found each line.</p>

<h2>Isometric House (orthographic to isometric)</h2>
<p>The template gives the front, top, and right side views. Draw the isometric in the upper right quadrant.</p>
{house_link}
<p>Construct the house along the isometric axes: the bounding box, each volume blocked in, the sloped roof edges located by their ends, and the arch fitted in an isometric square on its face. Then darken the object lines and give the outline the heaviest line.</p>

<h2>Orthographic Bracket (isometric to orthographic)</h2>
<p>The template gives the isometric. Draw the front, top, and right side views in their quadrants, in third-angle projection.</p>
{bracket_link}
<p>Box each view from the overall sizes and line the views up with projection lines. Project every feature between views. Draw each circle in the view that looks down its axis, with centerlines, and show edges you can't see as hidden lines. Then darken the final lines over the construction.</p>

<h2>Need help finding edges?</h2>
<p>Not sure which edges a cut or a notch creates? The Cutting edges mode in the <a href="{TRAINER}" target="_blank">ME1670 Perspective Trainer</a> can help you work out the edges on a solid and check your answer.</p>

<h2>How it's graded</h2>
<p>Each drawing gets one proficiency score that covers three things:</p>
<ul>
<li><strong>Construction.</strong> Every line is located from the object's sizes, and the construction that located it is still visible.</li>
<li><strong>Layout.</strong> Each drawing sits in its quadrant, and the orthographic views line up in third-angle projection.</li>
<li><strong>Line weights.</strong> Light construction, darker object lines and the heaviest outline. Hidden lines are dashed and centerlines are thin.</li>
</ul>

<h2>Submitting</h2>
<p>Submit two pages: the house isometric and the bracket orthographic views. Scans or digital sketches are fine, as separate files or one PDF. Apple HEIC files aren't accepted.</p>
'''
wr(page, s[:i] + body + s[j:])

# ---------- 2b. lesson page: one drawing, no traced overlay ----------
lesson = c.page_file('HD Orthographic & Isometric Views'); s = rd(lesson)
old = ('<p>Both directions use the same line weights as the perspective pages. The underlay keeps light construction '
       'under darker object lines and outlines. The overlay is traced with no construction.</p>')
assert s.count(old) == 1, 's12: lesson line weights'
s = s.replace(old, '<p>Both directions use the same line weights as the perspective pages. Keep the construction light '
                   'and darken the object lines and outline over it. Leave the construction visible.</p>')
steps = re.findall(r'<li><strong>Trace the overlay\.</strong>.*?</li>\n?', s, re.S)
assert len(steps) == 2, f's12: overlay steps {len(steps)}'
for st in steps: s = s.replace(st, '')
assert 'overlay' not in s.lower().replace('overlay of', ''), 's12: overlay left in lesson'
wr(lesson, s)

# ---------- 3. rubric: one criterion per figure ----------
CRIT = [
    ('Isometric House', 1.5,
     'Construction: the bounding box and every volume are built along the isometric axes from the grid sizes, '
     'the roof edges are located by their ends and the arch sits in an isometric square. Layout: the isometric fills '
     'the upper right quadrant. Line weights: light construction, darker object lines, heaviest outline.',
     'One of the three falls short: a few features are placed by eye, the drawing is cramped or off its quadrant, '
     'or the line weights are hard to tell apart.',
     'Two or more fall short: features placed by eye without construction, a poor layout, or one line weight throughout.'),
    ('Orthographic Bracket', 1.5,
     'Construction: each view is boxed from the overall sizes, features are projected between views, circles are drawn '
     'in the view that looks down their axis, and hidden edges are shown. Layout: front, top and right side views sit in '
     'their quadrants in third-angle projection and line up. Line weights: light construction and projection lines, '
     'darker object lines, heaviest outline, dashed hidden lines, thin centerlines.',
     'One of the three falls short: a feature is missing or not projected between views, a view is misplaced or out of '
     'line, or the line weights are hard to tell apart.',
     'Two or more fall short: views drawn by eye without projection, views in the wrong positions, or one line weight throughout.'),
]


def crit(n, p, *texts):
    cid = gid()[:12]
    rts = ''.join(
        f'          <rating>\n            <description>{lv}</description>\n            <points>{round(p * k, 2)}</points>\n'
        f'            <criterion_id>{cid}</criterion_id>\n            <long_description>{esc(t)}</long_description>\n'
        f'            <id>{cid}_r{i}</id>\n          </rating>\n'
        for i, ((lv, k), t) in enumerate(zip(LEVELS, texts + ('Not submitted.',))))
    return (f'      <criterion>\n        <criterion_id>{cid}</criterion_id>\n        <points>{p}</points>\n'
            f'        <description>{esc(n)}</description>\n        <long_description>Construction, layout and line weights</long_description>\n'
            f'        <criterion_use_range>false</criterion_use_range>\n        <ratings>\n{rts}        </ratings>\n      </criterion>\n')


rid = re.search(r'<rubric_identifierref>(.*?)</rubric_identifierref>', rd(os.path.join(d, 'assignment_settings.xml'))).group(1)
RUB = os.path.join(X, 'course_settings', 'rubrics.xml'); r = rd(RUB)
r, n = re.subn(rf'(<rubric identifier="{rid}">.*?<criteria>\n).*?(    </criteria>)',
               lambda m: m.group(1) + ''.join(crit(*cr) for cr in CRIT) + m.group(2), r, count=1, flags=re.S)
assert n == 1, 's12: rubric'
assert sum(cr[1] for cr in CRIT) == 3.0
wr(RUB, r)

c.save()
print('s12 done: HD Orthographic & Isometric is two drawings, two rubric criteria, new bracket template')

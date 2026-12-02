"""Patch the ME1670 Canvas course export into the Spring 2027 build package (Nov 28, 2026).

Usage: python3 patch_export.py <unzipped export dir> <out.imscc>
Inputs it expects next to it:
  marked/        the 14 coilover figures after coilover_markers_run.py (marked from the export's own images)
  dd/            asm_hover_axes, asm_motion_test, asm_extract_zip (dd_markers_run.py) and
                 pm_draw_wonky, pm_drag_blue, pm_rollback_bar (figs_e.py + figs_e_markers.py),
                 pm_spline_define, pm_spline_handles (dd_figkit/figs_spline.py)
  viz/body.html, viz/images/   the Visualize page build (viz_make_page.py)
What it changes:
  1. Replaces the marked images (same names, so every link still works) and adds the new figures and Visualize images.
  2. Part Dos and Don'ts: drag figure and line under item 4, new item 5 Draw it wonky on purpose, items renumbered,
     rollback figure and text on the rollback item, two spline figures on Keep sketches stupid simple (Dec 2).
  3. Coilover pages: alt and step text for the marked figures, drag figure in the under-defined help boxes.
  4. Visualize page: body replaced with the Nov 27 build (33 figures), links pointed at web_resources/Visualize Intro/images.
  5. Manifest entries for every new file. Everything else in the export (quizzes, assignments, modules, rubrics,
     settings) is untouched."""
import os, re, sys, shutil, uuid, html, zipfile, glob
X, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
WR = os.path.join(X, 'web_resources'); WC = os.path.join(X, 'wiki_content')
FB = '$IMS-CC-FILEBASE$/'
new_files = []
def q(p): return p.replace(' ', '%20')
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
def sub1(s, old, new, label):
    n = s.count(old)
    assert n == 1, f'{label}: found {n} times'
    return s.replace(old, new)

# 1. images
for f in sorted(glob.glob(os.path.join(HERE, 'marked', '*.png'))) + sorted(glob.glob(os.path.join(HERE, 'dd', 'asm_*.png'))):
    hit = glob.glob(os.path.join(WR, '**', os.path.basename(f)), recursive=True)
    assert len(hit) == 1, f
    shutil.copy(f, hit[0])
DD = os.path.join(WR, 'ME1670 Dos and Donts', 'images')
for n in ('pm_draw_wonky', 'pm_drag_blue', 'pm_rollback_bar', 'pm_spline_define', 'pm_spline_handles'):
    shutil.copy(os.path.join(HERE, 'dd', n + '.png'), os.path.join(DD, n + '.png'))
    new_files.append(f'web_resources/ME1670 Dos and Donts/images/{n}.png')
VZ = os.path.join(WR, 'Visualize Intro', 'images'); os.makedirs(VZ, exist_ok=True)
for f in sorted(glob.glob(os.path.join(HERE, 'viz', 'images', '*.png'))):
    shutil.copy(f, VZ); new_files.append(f'web_resources/Visualize Intro/images/{os.path.basename(f)}')

def fig(path, alt, w, h, margin='6px 0 18px 0'):
    return (f'<p style="margin: {margin};"><img style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" '
            f'src="{FB}{q(path)}" alt="{html.escape(alt, quote=True)}" width="{w}" height="{h}" loading="lazy"></p>')
ALT = {
 'pm_drag_blue': "Two panels. 1, a rectangle on the origin with a height of 20, its right, top and bottom lines blue, a dashed copy stretched to the right, and a green arrow labeled Drag on the right edge, status Under Defined. 2, the same rectangle with a width of 40 added, all black, status Fully Defined.",
 'pm_draw_wonky': "Avoid, a rectangle-like sketch whose right side snapped Vertical automatically, with a red 80 degree angle dimension and the status Over Defined. Preferred, a lopsided blue four-sided sketch marked Under Defined, then the same sketch made black and Fully Defined by Horizontal and Vertical relations and dimensions of 60, 30 and 80 degrees.",
 'pm_spline_define': "Avoid, a profile whose curved edge is a spline traced through five free blue points, each circled in red, labeled 10 numbers to place, status Under Defined. Preferred, the same profile with a two-point spline whose ends sit on the ends of the two flat lines, Tangent relations at both ends, status Fully Defined.",
 'pm_spline_handles': "Fully defining a spline with active handles. A three-point spline starts on the origin, rises to a point located 45 across and 25 up, and ends at a point 100 across and 10 up. Each handle is set in purple: the first at 20 degrees and 22 long, the middle one Horizontal with arms 16 and 20 long, the last at 25 degrees upward and 18 long, so the curve dips below the end point before rising into it. The handles point away from the curve, so each one is easy to see. Status Fully Defined. A legend says every point needs a location, and every handle you dragged needs a direction and a magnitude. A handle you never drag stays inactive and needs nothing.",
 'pm_rollback_bar': "Avoid, a feature tree where Fillet2 and Chamfer2 are highlighted red, remade after Fillet1 and Chamfer1 were deleted to fit in Cut-Extrude2. Preferred, the same tree with the blue rollback bar dragged up just below the new Cut-Extrude2, a green arrow labeled Drag from the dashed end position, and Fillet1 and Chamfer1 greyed out below the bar.",
}
SZ = {'pm_drag_blue': (900, 383), 'pm_draw_wonky': (900, 430), 'pm_rollback_bar': (900, 403), 'pm_spline_define': (900, 376), 'pm_spline_handles': (900, 457)}
def ddfig(n, w=None):
    W, H = SZ[n]; w = w or W
    return fig(f'ME1670 Dos and Donts/images/{n}.png', ALT[n], w, round(H * w / W))

# 2. Part Dos and Don'ts
p = os.path.join(WC, 'solidworks-part-modeling-dos-and-donts.html'); s = rd(p)
s = sub1(s, 'Never use Fix relations or arbitrary dimensions just to turn it black.</p>',
         "Never use Fix relations or arbitrary dimensions just to turn it black. Not sure what's missing? Drag a blue line or point and watch how it moves, then press Ctrl+Z.</p>", 'pm item 4 text')
i = s.find('<h3>5. Keep sketches stupid simple</h3>'); assert i > 0
s = s[:i] + ddfig('pm_drag_blue') + '\n' + s[i:]
def renum(m):
    n = int(m.group(1)); return f'<h3>{n + 1 if n >= 5 else n}. '
s = re.sub(r'<h3>(\d+)\. ', renum, s)
i = s.find('<h3>6. Keep sketches stupid simple</h3>'); assert i > 0
new_item = ('<h3>5. Draw it wonky on purpose</h3>\n<p>Sketch shapes that are clearly wrong, then let relations and dimensions pull them into shape. '
            'A sketch drawn to look right picks up automatic relations you never chose, and they fight the dimensions you add later. '
            'SolidWorks is not a drawing program. The sketch only has to be topologically right.</p>\n' + ddfig('pm_draw_wonky') + '\n')
s = s[:i] + new_item + s[i:]
s = sub1(s, "<h3>26. Use the rollback bar</h3>\n<p>Drag it up to edit or insert features in the right place. Don't delete and redo.</p>\n",
         "<h3>26. Use the rollback bar</h3>\n<p>Drag it up to edit or insert features in the right place, then drag it back to the end. Don't delete and redo.</p>\n" + ddfig('pm_rollback_bar') + '\n', 'pm rollback')
i = s.find('pm_simple_kernel.png'); assert i > 0, 'pm_simple_kernel figure'
i = s.find('</p>', i) + len('</p>')
s = s[:i] + '\n' + ddfig('pm_spline_define') + '\n' + ddfig('pm_spline_handles') + s[i:]
assert s.count('<h3>') == 27
wr(p, s)

# 3. Coilover pages: alt text, step text, drag figure in the under-defined help boxes
ED = {
 'qs-coilover-1-piston-rod.html': [
   ('alt="The feature tree with Material right-clicked. 1, Edit Material at the top of the menu."',
    'alt="The feature tree with Material right-clicked, labeled Right-click. 1, Edit Material at the top of the menu."'),
   ('alt="The rod rotated so the far end faces the viewer. 1, the far end. 2, the first end, still selected."',
    'alt="The rod rotated so the far end faces the viewer, with an orange arrow labeled Wheel drag. 1, the far end. 2, the first end, still selected."'),
   ('1, the far end edge. 2, the list of two edges.', '1, the far end edge, labeled Ctrl+click. 2, the list of two edges.')],
 'qs-coilover-2-preload-nut.html': [
   ('alt="Slot sketch, a center rectangle 6 by 10 centered on the top quarter point of the flange edge."',
    'alt="Slot sketch, a center rectangle 6 by 10 centered on the top quarter point of the flange edge. A green arrow labeled Drag runs from the center out to a corner."')],
 'qs-coilover-3-cylinder-body.html': [
   ('2, the second corner, down and to the right."', '2, the second corner, down and to the right. A green arrow labeled Drag runs from 1 to 2."')],
 'qs-coilover-spring-seat.html': [
   ('Edit Material is boxed in red at the top of the menu."', 'Edit Material is boxed in red at the top of the menu. A Right-click label sits under the tree."'),
   ('2, the origin. 3, Midpoint in Add Relations."', '2, the origin, labeled Ctrl+click. 3, Midpoint in Add Relations."'),
   ('alt="Fillet, viewed from below. 1, the Fillet button. 2, the recess ceiling edge', 'alt="Fillet, viewed from below, with an orange arrow labeled Wheel drag for turning the view. 1, the Fillet button. 2, the recess ceiling edge'),
   ('alt="Fillet, viewed from below. 1, the Fillet button. 2, the edge where the flange meets the boss', 'alt="Fillet, viewed from below, with an orange arrow labeled Wheel drag for turning the view. 1, the Fillet button. 2, the edge where the flange meets the boss'),
   ('Turn the view to look up into the recess.', 'Turn the view (wheel drag or arrow keys) to look up into the recess.'),
   ('Turn the view to look up under the flange.', 'Turn the view (wheel drag or arrow keys) to look up under the flange.')],
 'qs-coilover-rod-end.html': [
   ('alt="Feature tree with the Material context menu open and Edit Material outlined."', 'alt="Feature tree with the Material context menu open, labeled Right-click, and Edit Material outlined."'),
   ('Chamfer endpoint (1) and neck silhouette edge (2) selected', 'Chamfer endpoint (1) and neck silhouette edge (2, Ctrl+clicked) selected'),
   ("Circle (1) and the flat's round edge (2) selected", "Circle (1) and the flat's round edge (2, Ctrl+clicked) selected"),
   ('alt="Rotated view with the back neck-to-ball edge circled (1)', 'alt="Rotated view, with an orange arrow labeled Wheel drag, the back neck-to-ball edge circled (1)'),
   ('Rotate the view (arrow keys) and click', 'Rotate the view (wheel drag or arrow keys) and click')],
}
HELP = {'qs-coilover-1-piston-rod.html': 'Drag it to see which way, then add the dimension or relation that stops it.',
        'qs-coilover-spring-seat.html': 'Drag it to see which way, then add the dimension or relation that stops it.',
        'qs-coilover-rod-end.html': 'Drag a blue line or point to see which way it can still move, then add the dimension or relation that stops it.'}
for page, edits in ED.items():
    p = os.path.join(WC, page); s = rd(p)
    for old, new in edits: s = sub1(s, old, new, f'{page}: {old[:40]}')
    if page in HELP:
        i = s.find(HELP[page]); assert i > 0, page
        j = s.find('</div>', i)
        s = s[:j] + ddfig('pm_drag_blue', 600).replace('margin: 6px 0 18px 0', 'margin: 8px 0 4px 0') + s[j:]
    wr(p, s)

# 4. Visualize page
p = os.path.join(WC, 'step-by-step-raytraced-renderings-in-solidworks-visualize.html'); s = rd(p)
body = rd(os.path.join(HERE, 'viz', 'body.html'))
body = re.sub(r'src="images/([^"]+)"', lambda m: f'src="{FB}{q("Visualize Intro/images/" + m.group(1))}"', body)
a, b = s.index('<body>') + len('<body>'), s.index('</body>')
s = s[:a] + '\n' + body + '\n' + s[b:]
wr(p, s)

# 5. manifest
p = os.path.join(X, 'imsmanifest.xml'); s = rd(p)
add = ''.join(f'    <resource type="webcontent" identifier="g{uuid.uuid4().hex}" href="{html.escape(f)}">\n      <file href="{html.escape(f)}"/>\n    </resource>\n'
              for f in new_files if f'href="{html.escape(f)}"' not in s)
s = sub1(s, '</resources>', add + '  </resources>', 'manifest')
wr(p, s)

# checks
bad = []
for f in glob.glob(os.path.join(WC, '*.html')):
    t = rd(f)
    for m in re.findall(r'\$IMS-CC-FILEBASE\$/([^"?#]+)', t):
        path = os.path.join(WR, m.replace('%20', ' '))
        if not os.path.exists(path): bad.append((os.path.basename(f), m))
changed = [os.path.join(WC, n) for n in list(ED) + ['solidworks-part-modeling-dos-and-donts.html', 'step-by-step-raytraced-renderings-in-solidworks-visualize.html']]
for f in changed:
    t = rd(f); assert '—' not in t and '–' not in t, f'dash in {f}'
    for im in re.findall(r'<img[^>]*>', t): assert 'alt="' in im, f'missing alt in {f}'
print('new files', len(new_files), '| unresolved links', len(bad))
for b_ in bad[:20]: print('  ', b_)
# zip
if os.path.exists(OUT): os.remove(OUT)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(X):
        for fn in files:
            full = os.path.join(root, fn); z.write(full, os.path.relpath(full, X))
print('wrote', OUT, os.path.getsize(OUT) // 1024 // 1024, 'MB')

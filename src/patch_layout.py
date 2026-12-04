"""Put the five QS Coilover tutorials into the feature-box layout inside the Spring 2027 build (Nov 29, 2026).
Run AFTER patch_export.py, on the same unzipped export folder:

    python3 patch_layout.py <unzipped export dir> <out.imscc>

Needs next to it: sw_tutorial_layout.py, Roboto Bold in ~/.fonts/roboto, and a layout/ folder that is a copy of
Dropbox `ME1670 Spring 2027/QS Coilover/Layout_Rebuild` (stage the whole folder, including its nut/ subfolder):
  layout/cyl_phase_thread.png   the Cylinder threaded-end phase figure with the corrected Done mass (about 949 g)
  layout/cyl_phase_eye.png      the Cylinder eye phase figure, step 6 showing the flats after the cut, new faces in red (Nov 29)
  layout/nut/*.png              Preload Nut images corrected for the Ø51 bore (Nov 29, see step 0 below)
What it does:
  0. Preload Nut Ø51 bore (Marty, Nov 29: the bore was Ø54, the major diameter, by mistake; M54x3 minor/tap drill is 51).
     Replaces the nut images in layout/nut (same names, links unchanged) and patches the page text (nut_bore51).
  1. Replaces cyl_phase_thread.png and cyl_phase_eye.png with the corrected figures (same names, links unchanged).
  2. Converts the five coilover pages in wiki_content to the layout (claude/ME1670_SW_Tutorial_Style_Guide.md Section 3):
     The Build at the top, phase bands, feature boxes with Result / Drawing, step rows with matching badges, notes under steps.
  3. Adds the Result pictures (<prefix>_pic_N.png) and badge_1..9.png to each page's QS Coilover folder.
  4. Cylinder: the pm_draw_wonky figure under the Draw wonky hint. Preload Nut: the sketch states figure moved
     from beside the key table to right under the mouse figure, same width, with real alt text (Marty, Nov 29).
  5. Manifest entries for every new file, link check, dash and alt checks, zip.
"""
import os, re, sys, glob, uuid, html, zipfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from sw_tutorial_layout import *

X, OUT = sys.argv[1], sys.argv[2]
WR = os.path.join(X, 'web_resources'); WC = os.path.join(X, 'wiki_content'); QS = os.path.join(WR, 'QS Coilover')
FB = '$IMS-CC-FILEBASE$/'
def q(p): return p.replace(' ', '%20')

PAGES = {
 'qs-coilover-1-piston-rod.html': dict(folder='Rod'),
 'qs-coilover-2-preload-nut.html': dict(folder='Preload Nut', phases=[('Body', 'nut_phase_body.png', [1, 2, 3, 4]), ('Slots and Thread', 'nut_phase_slots.png', [5, 6, 7, 8, 9])],
                                         signs={6: '~', 9: 'o'}, prefix='nut'),
 'qs-coilover-3-cylinder-body.html': dict(folder='Cylinder', phases=[('Body', 'cyl_phase_body.png', [1, 2, 3]), ('Shape the End', 'cyl_phase_end.png', [4, 5]),
                                          ('Eye', 'cyl_phase_eye.png', [6, 7, 8, 9]), ('Threaded End', 'cyl_phase_thread.png', [10, 11, 12])],
                                          signs={5: '~', 12: 'o'}, prefix='cyl'),
 'qs-coilover-spring-seat.html': dict(folder='SpringSeat'),
 'qs-coilover-rod-end.html': dict(folder='RodEnd'),
}
WONKY_ALT = ("Avoid, a rectangle-like sketch whose right side snapped Vertical automatically, with a red 80 degree angle dimension and the status Over Defined. "
             "Preferred, a lopsided blue four-sided sketch marked Under Defined, then the same sketch made black and Fully Defined by Horizontal and Vertical relations and dimensions of 60, 30 and 80 degrees.")

# 0. Preload Nut Ø51 bore: corrected images (same names, links unchanged)
NUT_IMAGES = ['nut_dwg_full', 'nut_dwg_bore', 'nut_dwg_hub', 'nut_dwg_boss1', 'nut_dwg_pattern', 'nut_dwg_chamfer', 'nut_dwg_r6',
              'nut_dwg_thread', 'nut_phase_body', 'nut_phase_slots', 'nut_oneshot_sketch', 'nut_f2_01_sketch', 'nut_f3_02_sketch',
              'nut_f9_01_thread', 'nut_mass_chamfer', 'nut_mass_pattern', 'nut_mass_fillet2', 'nut_mass_final']
for f in NUT_IMAGES:
    dst = os.path.join(QS, 'Preload Nut', f + '.png'); assert os.path.exists(dst), f'{f}.png not in the export'
    shutil.copy(os.path.join(HERE, 'layout', 'nut', f + '.png'), dst)

NUT_TEXT = [  # (old, new). Every old string must be on the page once or more.
    ('The Ø54 hole the Cylinder passes through.',
     'The Ø51 hole the Cylinder threads into. 51 is the tap drill size for M54×3: the major diameter minus the pitch.'),
    ('Sketch on the flange face with a circle dimensioned 54.', 'Sketch on the flange face with a circle dimensioned 51.'),
    ('Circle on the origin, <strong>54</strong>.', 'Circle on the origin, <strong>51</strong>.'),
    ('Hub sketch with the converted 54 circle and a new circle dimensioned 64.', 'Hub sketch with the converted 51 circle and a new circle dimensioned 64.'),
    ('The Ø54 circle appears in the sketch', 'The Ø51 circle appears in the sketch'),
    ('27 (54 divided by 2), 29 (27 plus 2)', '25.5 (51 divided by 2), 27.5 (25.5 plus 2)'),
    ('Thread PropertyManager with Metric Tap, M48x3.0, offset 10 and Blind 30.',
     'Thread PropertyManager with Metric Tap, M48x3.0, offset 10 and Blind 30. The grayed diameter reads 51.'),
    ('mass 76.18 grams, volume 28215.69', 'mass 86.97 grams, volume 32211.80'),
    ('Volume <strong>28215.69 mm³</strong>, mass <strong>76.18 grams</strong>', 'Volume <strong>32211.80 mm³</strong>, mass <strong>86.97 grams</strong>'),
    ('mass 72.31 grams, volume 26781.57', 'mass 83.10 grams, volume 30777.67'),
    ('Volume <strong>26781.57 mm³</strong>, mass <strong>72.31 grams</strong>', 'Volume <strong>30777.67 mm³</strong>, mass <strong>83.10 grams</strong>'),
    ('mass 76.61 grams, volume 28374.65', 'mass 87.40 grams, volume 32370.76'),
    ('Volume <strong>28374.65 mm³</strong>, mass <strong>76.61 grams</strong>', 'Volume <strong>32370.76 mm³</strong>, mass <strong>87.40 grams</strong>'),
    ('mass 72.20 grams, volume 26741.56', 'mass 83.23 grams, volume 30826.36'),
    ('Volume <strong>26741.56 mm³</strong>, mass <strong>72.20 grams</strong>', 'Volume <strong>30826.36 mm³</strong>, mass <strong>83.23 grams</strong>'),
    ('Center of mass <strong>Z = 6.02</strong>', 'Center of mass <strong>Z = 6.28</strong>'),
]
def nut_bore51(body):
    for old, new in NUT_TEXT:
        assert old in body, f'Preload Nut text not found: {old[:60]}'
        body = body.replace(old, new)
    for stale in ('Ø54 hole', 'dimensioned 54', '72.20', '26741.56', '76.18', '72.31', '76.61'):
        assert stale not in body, f'stale Preload Nut value left: {stale}'
    return body

# 1. corrected Cylinder phase figures (same names, links unchanged)
for f in ('cyl_phase_thread.png', 'cyl_phase_eye.png'):
    shutil.copy(os.path.join(HERE, 'layout', f), os.path.join(QS, 'Cylinder', f))

MOUSE_ALT = 'Mouse navigation. Rotate: hold the wheel down and drag. Pan: hold Ctrl and the wheel, then drag. Zoom: roll the wheel. Zoom to fit: press F.'
STATES_ALT = ('Sketch states. Under Defined, blue: something can still move, so dragging the circle changes its size. Fully Defined, black: nothing can move. '
              'Over Defined, red: two dimensions fight, so delete the extra one.')
def nut_refresher(body):
    """Marty, Nov 29: the sketch states figure was too small beside the key table. Put it right under the mouse
    figure at the same width, with real alt text on both."""
    i = body.index('<h2>Quick Refresher</h2>'); j = body.index('<h2>', i + 5); r = body[i:j]
    st = re.search(r'<p[^>]*>\s*(<img[^>]*rod_concept_states\.png[^>]*>)\s*</p>', r); assert st
    img = st.group(1)
    img = re.sub(r'width="\d+"', 'width="620"', re.sub(r'height="\d+"', 'height="191"', img))
    img = re.sub(r'alt="[^"]*"', f'alt="{STATES_ALT}"', img)
    r = r.replace(st.group(0), '')
    mo = re.search(r'<img[^>]*rod_nav_mouse\.png[^>]*>', r); assert mo
    m2 = re.sub(r'height="\d+"', 'height="231"', re.sub(r'alt="[^"]*"', f'alt="{MOUSE_ALT}"', mo.group(0)))
    r = r.replace(mo.group(0), m2 + '<br />' + img.replace('style="', 'style="margin-top: 10px; ', 1))
    return body[:i] + r + body[j:]

new_files = []
for page, c in PAGES.items():
    D = os.path.join(QS, c['folder']); before = set(os.listdir(D))
    p = os.path.join(WC, page); s = open(p, encoding='utf-8').read()
    a, b = s.index('<body>') + 6, s.rindex('</body>'); body = s[a:b]
    if 'feature-box layout' in s: sys.exit(f'{page} is already converted')
    if 'preload-nut' in page: body = nut_refresher(nut_bore51(body))
    # images the page links from other folders, copied in so the converter can read them (removed again below)
    borrowed = []
    for m in set(re.findall(r'IMS-CC-FILEBASE\$/([^"]+)"', body)):
        f = os.path.basename(unquote(m)); src = os.path.join(WR, unquote(m))
        if not os.path.exists(os.path.join(D, f)): shutil.copy(src, os.path.join(D, f)); borrowed.append(f)
    make_badges(D)
    pics = {}; signs = dict(c.get('signs', {}))
    if c.get('phases'):
        rows = []
        for _, fig, _ in c['phases']: rows += slice_phase(os.path.join(D, fig))
        n_feat = sum(len(ns) for _, _, ns in c['phases'])
        for n, r in enumerate(rows[:n_feat], 1):
            W, H = r.size
            trim_pic(r.crop((int(W * 0.245), 0, W, H))).save(os.path.join(D, f'{c["prefix"]}_pic_{n}.png')); pics[n] = f'{c["prefix"]}_pic_{n}.png'
            signs.setdefault(n, sign_of(r.crop((0, 0, int(W * 0.245), H))))
    new = convert(body, page, D, c.get('phases'), pics, signs)
    new = re.sub(r'\s*loading="lazy"', '', new)
    if 'cylinder' in page:   # 4. draw wonky figure under the hint
        k = new.find('Draw wonky.</strong>'); assert k > 0
        j = new.find('</div>', k)
        new = new[:j] + (f'<p style="margin: 8px 0 4px 0;"><img style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" '
                         f'src="{FB}{q("ME1670 Dos and Donts/images/pm_draw_wonky.png")}" alt="{html.escape(WONKY_ALT, quote=True)}" width="700" height="334"></p>') + new[j:]
    # new images live in the page's own folder
    new = re.sub(r'src="images/([^"]+)"', lambda m: f'src="{FB}{q("QS Coilover/" + c["folder"] + "/" + m.group(1))}"', new)
    for f in borrowed: os.remove(os.path.join(D, f))
    for f in sorted(set(os.listdir(D)) - before):
        if f in new: new_files.append(f'web_resources/QS Coilover/{c["folder"]}/{f}')
        else: os.remove(os.path.join(D, f))
    s = s[:a] + '\n<!-- feature-box layout, Nov 29 2026 -->\n' + new + '\n' + s[b:]
    open(p, 'w', encoding='utf-8').write(s)
    print(page, 'new files:', sum(1 for f in new_files if f'/{c["folder"]}/' in f))

# 5. manifest
mp = os.path.join(X, 'imsmanifest.xml'); m = open(mp, encoding='utf-8').read()
add = ''.join(f'    <resource type="webcontent" identifier="g{uuid.uuid4().hex}" href="{html.escape(f)}">\n      <file href="{html.escape(f)}"/>\n    </resource>\n'
              for f in new_files if f'href="{html.escape(f)}"' not in m)
assert m.count('</resources>') == 1
m = m.replace('</resources>', add + '  </resources>'); open(mp, 'w', encoding='utf-8').write(m)

# checks
bad = []
for page in PAGES:
    t = open(os.path.join(WC, page), encoding='utf-8').read()
    assert '—' not in t and '–' not in t, f'dash in {page}'
    assert 'src="images/' not in t, f'relative link left in {page}'
    for im in re.findall(r'<img[^>]*>', t): assert 'alt="' in im, f'missing alt in {page}'
    for l in re.findall(r'\$IMS-CC-FILEBASE\$/([^"?#]+)', t):
        if not os.path.exists(os.path.join(WR, unquote(l))): bad.append((page, l))
print('new files', len(new_files), '| unresolved links', len(bad)); assert not bad, bad[:10]
if os.path.exists(OUT): os.remove(OUT)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(X):
        for fn in files:
            full = os.path.join(root, fn); z.write(full, os.path.relpath(full, X))
print('wrote', OUT, os.path.getsize(OUT) // 1024 // 1024, 'MB')

"""QS Coilover 2: Preload Nut click-through from the v4 page and the figure definitions in nut_run.py (Nov 21 captures),
with each v4 figure matched to its raw capture."""
import sys, os, re, glob, json, shutil, types
import numpy as np
sys.path.insert(0, '/home/claude/ct')
from PIL import Image
from fb_convert import convert

SRC = '/home/claude/me1670/src'
DB = '/mnt/user-data/uploads/Dropbox/ME1670 Spring 2027'
RAWD = DB + '/QS Coilover/Rebuild/claude/'
PAGEIMG = '/home/claude/v4/web_resources/QS Coilover/Preload Nut'
OUT = '/home/claude/ct/nut'; IMG = OUT + '/img'
FRAME = (1920, 1040)   # maximized SolidWorks, full screen above the taskbar (like the Piston Rod)
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(IMG)

calls = {}
m = types.ModuleType('shots2'); m.shot = lambda name, src, box, items, scale=1: calls.__setitem__(name, (src, box, items, scale))
sys.modules['shots2'] = m
code = open(SRC + '/nut_run.py').read().split('from PIL import Image')[0]
exec(code, {})
# The v4 page uses the Nov 21 frames for every figure (checked Dec 9: the Nov 29 reshoots in nut_reshoot_run.py never reached it).
MK = {}
for line in open(SRC + '/coilover_markers_run.py'):
    mm = re.match(r"\s*\('(nut_[a-z0-9_]+)', (\[.*\]), (None|\d+)\),", line)
    if mm: MK[mm.group(1)] = eval(mm.group(2))

raws = sorted(f for f in glob.glob(RAWD + '2026-11-21 *-Greenshot.png') if os.path.basename(f) >= '2026-11-21 19_58_58')
cache = {}
def arr(f):
    if f not in cache: cache[f] = Image.open(f).convert('RGB')
    return cache[f]
match, figs, plates = {}, {}, {}
for name, (src, box, items, scale) in calls.items():
    if src.startswith('/'): cands = [src]                       # reshoot: source given
    elif src == 'status_comp': print('REVIEW', name, 'is a composite with no raw capture; it stays a picture step'); continue
    else: cands = raws
    f = PAGEIMG + '/' + name + '.png'
    if not os.path.exists(f): print('REVIEW no page image', name); continue
    fig = np.asarray(Image.open(f).convert('RGB')).astype(int)
    red = (fig[..., 0] > 150) & (fig[..., 1] < 90)
    best = []
    for c in cands:
        crop = arr(c).crop(box).resize((fig.shape[1], fig.shape[0]), Image.BILINEAR)
        best.append((np.abs(np.asarray(crop).astype(int) - fig).sum(2)[~red].mean(), c))
    best.sort(); err, raw = best[0]
    match[name] = {'raw': raw, 'err': round(float(err), 1), 'second': round(float(best[1][0]), 1) if len(best) > 1 else None}
    if err > 25: print('REVIEW weak match', name, match[name])
    ts = re.search(r'(\d\d)-(\d\d)?.*?(\d\d_\d\d_\d\d)', os.path.basename(raw)).group(3)
    key = 'nut_scr_' + os.path.basename(raw)[5:10].replace('-', '') + ts.replace('_', '')
    if key not in plates:
        arr(raw).crop((0, 0) + FRAME).save(f'{IMG}/{key}.png', optimize=True); plates[key] = f'{IMG}/{key}.png'
    its = []
    for it in items:
        if it[0] == 'r': its.append(('r', it[1], *it[2:6]))
        elif it[0] == 'c': its.append(('c', it[1], it[2], it[3], max(it[4], 14)))
    for it in MK.get(name, []):
        if it[0] == 't': its.append(('t', it[1], box[0] + it[2] / scale, box[1] + it[3] / scale))
        elif it[0] == 'a': its.append(('a', box[0] + it[1] / scale, box[1] + it[2] / scale, box[0] + it[3] / scale, box[1] + it[4] / scale, it[5]))
    cx = lambda v: min(max(v, 2), FRAME[0] - 2); cy = lambda v: min(max(v, 2), FRAME[1] - 2)
    its = [(i[0], i[1], cx(i[2]), cy(i[3]), cx(i[4]), cy(i[5])) if i[0] == 'r' else (i[0], i[1], min(cx(i[2]), FRAME[0] - i[4] - 1), min(cy(i[3]), FRAME[1] - i[4] - 1), i[4]) if i[0] == 'c' else i for i in its]
    figs[name] = {'plate': key, 'items': its}
json.dump(match, open(OUT + '_match.json', 'w'), indent=1)
print(len(figs), 'figures,', len(plates), 'plates')

html = open('/home/claude/v4/wiki_content/qs-coilover-2-preload-nut.html').read().split('<body>')[1].split('</body>')[0]
html = re.sub(r'<a href="[^"]*">([^<]*)</a>', r'<strong>\1</strong>', html)
html = html.replace('$IMS-CC-FILEBASE$/QS%20Coilover/Preload%20Nut/', '')
S, FIGALT, extra = convert(html, figs, plates, PAGEIMG, IMG, 'nut')
for n in extra:
    if os.path.exists(f'{PAGEIMG}/{n}'): shutil.copy(f'{PAGEIMG}/{n}', f'{IMG}/{n}')
    elif os.path.exists('/home/claude/v4/web_resources/ME1670 Dos and Donts/images/' + n): shutil.copy('/home/claude/v4/web_resources/ME1670 Dos and Donts/images/' + n, f'{IMG}/{n}')
    else: print('REVIEW missing page image', n)
for s in S: s.pop('_fig', None)
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)
print(len(S), 'steps')
# ---- review fixes and v3-era page differences ----
from fb_convert import composite
d = json.load(open(OUT + '/steps.json')); S, FIGALT = d['S'], d['FIGALT']
PLAN = {'nut_phase_body': ('<strong>The build plan, part 1: the body.</strong> 1, extrude a Ø80 flange 8 thick. 2, cut the Ø54 bore through. '
                           '3, extrude a Ø64 hub 8 thick from the bore edge. 4, chamfer three edges 2 × 45°.',
                           'Build plan, part 1. Four stages of the nut body: a Ø80 by 8 flange, a Ø54 through bore, a Ø64 by 8 hub, and 2 by 45 degree chamfers on three edges.'),
        'nut_phase_slots': ('<strong>The build plan, part 2: the slots.</strong> 5, cut one slot. 6, fillet its edges R1. 7, pattern it six times around the axis. '
                            '8, fillet R6 into the flange. 9, add the M54 × 3 thread. Done, the preload nut in 6061 alloy.',
                            'Build plan, part 2. One slot cut in the flange, its edges filleted, the slot patterned six times, an R6 fillet, and the thread, ending with the finished preload nut.')}
for s in S:
    if s.get('f') in PLAN: s['html'], FIGALT[s['f']] = PLAN[s['f']]
# Feature intros: the v3 page put RESULT and DRAWING in separate rows, so pair each Result picture with its drawing here
DW = ['boss1', 'bore', 'hub', 'chamfer', 'slot', 'r1', 'pattern', 'r6', 'thread']
for s in S:
    m = re.match(r'nut_pic_(\d)$', s.get('f') or '')
    if not m: continue
    n = int(m.group(1)); name = f'nut_feat{n}'
    composite(f'{PAGEIMG}/nut_pic_{n}.png', f'{PAGEIMG}/nut_dwg_{DW[n - 1]}.png', f'{IMG}/{name}.png')
    FIGALT[name] = f'Result of feature {n} beside the drawing, with the dimensions this feature uses highlighted.'
    s['f'] = name
for s in S:
    if s.get('sec', '').startswith('Feature') and 'DRAWING' in s.get('html', ''): s['html'] = re.sub(r'\s*DRAWING\s*', ' ', s['html'])
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)
# Marty, Dec 9: an early tutorial, so the first sketch is click by click: Front Plane, Circle, center on the origin, a second click
d = json.load(open(OUT + '/steps.json')); S, FIGALT = d['S'], d['FIGALT']
i = next(i for i, s in enumerate(S) if s.get('html', '').startswith('Sketch on <strong>Front Plane</strong>. Circle on the origin.'))
P, sec = S[i]['f'], S[i]['sec']
CIRC = '<img class="ic" src="img/swi_sketch__circle.png" alt="" width="20" height="20">'
# Marty, Dec 9: those clicks use two Piston Rod captures from Nov 21 (same Front Plane on a white background, same frame)
EXN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nut_extra')
for ts in ('17_15_06', '17_16_31'):
    Image.open(f'{EXN}/2026-11-21 {ts}-Greenshot.png').convert('RGB').crop((0, 0) + FRAME).save(f'{IMG}/nut_scr_1121{ts.replace("_", "")}.png', optimize=True)
FIGALT['nut_scr_1121171506'] = 'SolidWorks with Front Plane selected in the FeatureManager tree and shown as a blue outline. The context toolbar beside it has Sketch first.'
FIGALT['nut_scr_1121171631'] = 'A circle being sketched on Front Plane, centered on the origin, with the Circle PropertyManager open and Circle highlighted on the Sketch tab.'
FP, CI = 'nut_scr_1121171506', 'nut_scr_1121171631'
SK = '<img class="ic" src="img/swi_sketch__sketch_or_exit_sketch.png" alt="" width="20" height="20">'
S[i:i + 1] = [
    dict(sec=sec, f=FP, kind='act', act='click', t={'box': [74, 327, 162, 346]}, html='Click <strong>Front Plane</strong> in the tree.'),
    dict(sec=sec, f=FP, kind='act', act='click', t={'ring': [151, 305, 13]}, html='Click ' + SK + '<strong>Sketch</strong> on the toolbar that pops up.'),
    dict(sec=sec, f=CI, kind='act', act='click', t={'box': [160, 38, 184, 60]}, html='Sketch tab, ' + CIRC + '<strong>Circle</strong>.'),
    dict(sec=sec, f=CI, kind='act', act='click', t={'ring': [1097, 526, 14]}, html='Click the <strong>origin</strong> to place the center.'),
    dict(sec=sec, f=CI, kind='act', act='click', t={'ring': [1252, 526, 14]}, html='Move out and click again to finish the circle. Any size works, the dimension sets it next.'),
]
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)
# Marty, Dec 9: the build plan three stages at a time (the v4 images hold 4 and 6 stages, 524 px a row)
d = json.load(open(OUT + '/steps.json')); S, FIGALT = d['S'], d['FIGALT']
rows = [Image.open(f'{PAGEIMG}/nut_phase_body.png').convert('RGB').crop((0, k * 524, 1880, k * 524 + 524)) for k in range(4)] + \
       [Image.open(f'{PAGEIMG}/nut_phase_slots.png').convert('RGB').crop((0, k * 524, 1880, k * 524 + 524)) for k in range(6)]
GROUPS = [((0, 1, 2), '<strong>The build plan, stages 1 to 3.</strong> 1, extrude a Ø80 flange 8 thick. 2, cut the Ø54 bore through. 3, extrude a Ø64 hub 8 thick from the bore edge.',
           'Build plan, stages 1 to 3: a Ø80 by 8 flange, a Ø54 through bore cut in red, and a Ø64 by 8 hub added in green.'),
          ((3, 4, 5), '<strong>The build plan, stages 4 to 6.</strong> 4, chamfer three edges 2 × 45°. 5, cut one slot 6 wide and 5 deep. 6, fillet its four edges R1.',
           'Build plan, stages 4 to 6: 2 by 45 degree chamfers on three edges, one 6 by 5 slot cut in the flange, and R1 fillets on the slot edges.'),
          ((6, 7, 8), '<strong>The build plan, stages 7 to 9.</strong> 7, pattern the slot six times, 60° apart. 8, fillet R6 where the hub meets the flange. 9, add the M54 × 3 thread.',
           'Build plan, stages 7 to 9: the slot patterned six times around the axis, an R6 fillet at the hub, and the thread.'),
          ((9,), '<strong>Done.</strong> The finished preload nut, 6061-T6 aluminum, about 72 g.', 'The finished preload nut, 6061-T6 aluminum, about 72 grams.')]
i = next(i for i, s in enumerate(S) if s.get('f') == 'nut_phase_body')
assert S[i + 1].get('f') == 'nut_phase_slots'
new = []
for k, (ix, h, alt) in enumerate(GROUPS):
    im = Image.new('RGB', (1880, 524 * len(ix)), 'white')
    for j, r in enumerate(ix): im.paste(rows[r], (0, 524 * j))
    name = f'nut_plan{k + 1}'; im.save(f'{IMG}/{name}.png', optimize=True); FIGALT[name] = alt
    new.append(dict(sec=S[i]['sec'], f=name, kind='ex', html=h))
S[i:i + 2] = new
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)
# Marty, Dec 9: the right-click is on Material in the FeatureManager tree, then left clicks in the dialog
d = json.load(open(OUT + '/steps.json')); S, FIGALT = d['S'], d['FIGALT']
i = next(i for i, s in enumerate(S) if s.get('act') == 'rclick' and 'Edit Material' in s.get('html', ''))
P, sec = S[i]['f'], S[i]['sec']
EM = '<img class="ic" src="img/swi_standard__edit_material.png" alt="" width="20" height="20">'
assert S[i + 1]['html'].startswith('Save as')
S[i:i + 2] = [
    dict(sec=sec, f=P, kind='act', act='rclick', key='Right-click', t={'box': [72, 327, 156, 345]}, html='Right-click <strong>Material</strong> in the tree, then ' + EM + '<strong>Edit Material</strong>. (Here it already reads 6061 Alloy.)'),
    dict(sec=sec, f=P, kind='act', act='click', t={'box': [648, 736, 732, 762]}, html='Search <strong>6061</strong> and pick <strong>6061 Alloy</strong>.'),
    dict(sec=sec, f=P, kind='act', act='click', t={'box': [1158, 778, 1216, 806]}, html='<strong>Apply</strong>, then <strong>Close</strong>.'),
    dict(sec=sec, f=P, kind='ex', html='Save as <strong>PreloadNut.SLDPRT</strong>.'),
]
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)
# Marty, Dec 9: Fully Defined sits left of the Enhanced Graphics icon in the status bar
d = json.load(open(OUT + '/steps.json')); S, FIGALT = d['S'], d['FIGALT']
for s in S:
    if s.get('t') == {'box': [1666, 1010, 1772, 1036]}: s['t'] = {'box': [1598, 1012, 1678, 1036]}
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)
# ---- Marty, Dec 9: one action per card, and every click a card names is shown (checked step by step against each screenshot) ----
d = json.load(open(OUT + '/steps.json')); S, FIGALT = d['S'], d['FIGALT']
OK = {'ring': [61, 231, 14]}                       # the PropertyManager green check in these frames
def B(*b): return {'box': list(b)}
def R(*r): return {'ring': list(r)}
def rewrite(prefix, new, plate=None):
    i = next(i for i, s in enumerate(S) if plain_(S[i].get('html', '')).startswith(prefix))
    o = S[i]; notes = {k: o[k] for k in ('info', 'hint', 'pro', 'tryit', 'tip', 'check') if k in o}
    rows = []
    for k, (html, act, t, *rest) in enumerate(new):
        s = dict(sec=o['sec'], f=plate or o['f'], html=html)
        if act == 'ex': s['kind'] = 'ex'
        else: s.update(kind='act', act=act, t=t)
        if rest: s['key'] = rest[0]
        rows.append(s)
    for k, v in notes.items():
        tgt = rows[-1] if k != 'tryit' else next((r for r in rows if 'nstances' in r['html']), rows[-1])
        tgt[k] = v
    S[i:i + 1] = rows
def plain_(h): return re.sub(r'<[^>]+>', '', h).strip()
EXB = '<img class="ic" src="img/swi_features__extruded_boss_base.png" alt="" width="20" height="20">'
rewrite('File > New > Part.', [('<strong>File > New > Part</strong>.', 'ex', None),
        ('Check the units at the bottom right of the status bar. If they don\'t read <strong>MMGS</strong>, click there and pick MMGS.', 'click', B(1806, 1008, 1866, 1036))])
rewrite('Apply, then Close.', [('<strong>Apply</strong>.', 'click', B(1162, 783, 1212, 803)), ('<strong>Close</strong>.', 'click', B(1227, 783, 1276, 803))])
rewrite('Extruded Boss/Base. Blind, 8.', [('<strong>Extruded Boss/Base</strong>. Direction 1: <strong>Blind</strong>.', 'click', B(78, 338, 268, 366)),
        ('Depth <strong>8</strong>.', 'type', B(78, 410, 258, 438), 'Type 8')])
S[:] = [s for s in S if not (s.get('f') == 'nut_scr_1121205107' and plain_(s['html']).startswith('Green check'))]
i = next(i for i, s in enumerate(S) if plain_(s['html']).startswith('Depth') and s.get('f') == 'nut_scr_1121205107')
S.insert(i + 1, dict(sec=S[i]['sec'], f=S[i]['f'], kind='act', act='click', t=OK, html='Green check ✅.'))
rewrite('Sketch on the flange face. Circle on the origin, 54.', [('Sketch a circle on the <strong>flange face</strong>, centered on the origin, and dimension it <strong>54</strong>. It turns black: Fully Defined.', 'click', R(1096, 540, 241))])
rewrite('Extruded Cut. Direction 1 Through All', [('<strong>Extruded Cut</strong>. Direction 1: <strong>Through All</strong>.', 'click', B(78, 340, 268, 364)),
        ('Check <strong>Direction 2</strong>.', 'click', R(62, 507, 10)), ('Set it to <strong>Through All</strong> as well.', 'click', B(78, 520, 268, 546))])
j = next(i for i, s in enumerate(S) if s.get('f') == 'nut_scr_1121205202' and plain_(s['html']).startswith('Green check')); S[j]['t'] = OK
rewrite('Click the flange face, then Sketch.', [('Click the <strong>flange face</strong>, then <strong>Sketch</strong>.', 'ex', None)])
rewrite('Press W, type convert', [('Press <strong>W</strong> and type <strong>convert</strong>.', 'type', B(1502, 9, 1668, 26), 'W, convert'),
        ('Pick <strong>Convert Entities</strong>.', 'click', B(1507, 61, 1770, 74))])
rewrite('Extruded Boss/Base. Blind, 8, Merge result checked.', [('<strong>Extruded Boss/Base</strong>. Direction 1: <strong>Blind</strong>.', 'click', B(78, 340, 268, 364)),
        ('Depth <strong>8</strong>.', 'type', B(78, 410, 258, 438), 'Type 8'), ('<strong>Merge result</strong> stays checked.', 'look', B(86, 443, 190, 460))])
j = next(i for i, s in enumerate(S) if s.get('f') == 'nut_scr_1121210027' and plain_(s['html']).startswith('Green check')); S[j]['t'] = OK
rewrite('Distance 2, angle 45.', [('Distance <strong>2</strong>.', 'type', B(80, 604, 262, 632), 'Type 2'), ('Angle <strong>45</strong>. The list above should show three edges.', 'type', B(80, 640, 262, 666), 'Type 45'),
        ('Green check ✅.', 'click', OK)])
rewrite('Sketch on the flange face. Press Ctrl+8.', [('Click the <strong>flange face</strong>, then <strong>Sketch</strong>.', 'click', B(1058, 172, 1132, 272)),
        ('Press <strong>Ctrl+8</strong> to face it.', 'type', B(1058, 172, 1132, 272), 'Ctrl+8')])
rewrite('Dimension it 6 wide and 10 tall.', [('Smart Dimension it <strong>6</strong> wide and <strong>10</strong> tall. It turns black: Fully Defined.', 'click', B(1150, 178, 1218, 242)),
        ('Press <strong>Ctrl+B</strong> to exit the sketch.', 'ex', None)])
rewrite('Extruded Cut. Through All, Through All - Both.', [('<strong>Extruded Cut</strong>. Direction 1: <strong>Through All - Both</strong>.', 'click', B(78, 340, 268, 364)), ('Green check ✅.', 'click', OK)])
rewrite('Radius 1. Green check', [('Radius <strong>1</strong>.', 'type', B(78, 620, 240, 646), 'Type 1'), ('Green check ✅.', 'click', OK)])
rewrite('Features tab, click the arrow under Linear Pattern', [('<strong>Features</strong> tab: click the arrow under <strong>Linear Pattern</strong>.', 'click', B(584, 95, 626, 110)),
        ('Pick <strong>Circular Pattern</strong>.', 'click', B(585, 142, 700, 160))])
rewrite('Check Equal spacing, angle 360, instances 6.', [('Check <strong>Equal spacing</strong>.', 'click', B(78, 336, 216, 358)), ('Angle <strong>360</strong>.', 'type', B(78, 364, 240, 388), 'Type 360')])
rewrite('Features to Pattern: Fillet1 and Cut-Extrude2', [('Instances <strong>6</strong>.', 'type', B(78, 396, 240, 420), 'Type 6')])
j = next(i for i, s in enumerate(S) if plain_(s['html']).startswith('Try it: change instances'))
tryit = S[j]['html']; S[j - 1]['tryit'] = tryit.replace('<em>Try it:</em> ', '').replace('Try it: ', ''); del S[j]
j = next(i for i, s in enumerate(S) if s.get('f') == 'nut_scr_1121205421' and plain_(s['html']).startswith('Green check'))
S[j]['t'] = OK
S.insert(j, dict(sec=S[j]['sec'], f=S[j]['f'], kind='act', act='click', t=B(78, 482, 262, 532), html='Features to Pattern: click <strong>Fillet1</strong> and <strong>Cut-Extrude2</strong> in the tree. They list here.'))
rewrite('Radius 6. Green check', [('Radius <strong>6</strong>.', 'type', B(78, 598, 240, 626), 'Type 6'), ('Green check ✅.', 'click', OK)])
rewrite('Insert > Features > Thread', [('<strong>Insert > Features > Thread</strong>, or press W and search <strong>thread</strong>.', 'ex', None)])
rewrite('Location: the chamfer edge of the bore. Offset 10.', [('Thread Location: click the <strong>chamfer edge</strong> of the bore.', 'click', B(78, 368, 246, 394)),
        ('Offset <strong>10</strong>.', 'type', B(78, 450, 216, 478), 'Type 10')])
rewrite('End Condition: Blind, 30.', [('End Condition: <strong>Blind</strong>.', 'click', B(78, 546, 246, 572)), ('Depth <strong>30</strong>.', 'type', B(78, 578, 246, 606), 'Type 30')])
rewrite('Type: Metric Tap. Size: M48x3.0.', [('Type: <strong>Metric Tap</strong>.', 'click', B(50, 684, 246, 710)), ('Size: <strong>M48x3.0</strong>.', 'click', B(50, 740, 246, 766)), ('Green check ✅.', 'click', OK)])
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)

# Dec 10 (Marty): a new-part click-through from an empty SolidWorks window before the units and material step.
# The plates come from the Piston Rod captures (same 1920 x 1040 frame).
# Marty's own empty-SolidWorks captures (20_05_30 and 20_05_48, Dec 10) replace the Piston Rod plates
for k, ts in enumerate(('20_05_30', '20_05_48'), 1):
    Image.open(f'/home/claude/ct/nut_extra/2026-12-10_{ts}.png').convert('RGB').crop((0, 0, 1920, 1040)).save(f'{IMG}/nut_new{k}.png', optimize=True)
NEWICON = '<img class="ic" src="img/swi_standard__new.png" alt="" width="20" height="20">'
i = next(k for k, s in enumerate(S) if plain_(s['html']) == 'File > New > Part.')
sec = S[i]['sec']
S[i:i + 1] = [
    dict(sec=sec, f='nut_new1', kind='act', act='click', t=B(326, 4, 350, 32), html=f'Open SolidWorks. Click {NEWICON}<strong>New</strong> (the white page icon at the top left).'),
    dict(sec=sec, f='nut_new2', kind='act', act='click', t=B(628, 350, 842, 570), html='Click <strong>Part</strong>.'),
    dict(sec=sec, f='nut_new2', kind='act', act='click', t=B(1026, 722, 1101, 746), html='Click <strong>OK</strong>.')]
FIGALT['nut_new1'] = 'SolidWorks open with no document, showing the SolidWorks 2025 logo, with the New button at the top left.'
FIGALT['nut_new2'] = 'The New SOLIDWORKS Document dialog over the empty window, with Part selected and OK at the bottom right.'
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)

# Dec 10 (Marty): new thread captures. 13_40_55 shows the bore edge to pick, 13_41_27 the PropertyManager after the pick with the thread preview.
EXN10 = '/home/claude/ct/nut_extra'
for ts, key in (('13_40_55', 'nut_thr_pick'), ('13_41_27', 'nut_thr_pm')):
    Image.open(f'{EXN10}/2026-12-10 {ts}-Greenshot.png').convert('RGB').crop((0, 0, 1920, 1040)).save(f'{IMG}/{key}.png', optimize=True)
FIGALT['nut_thr_pick'] = 'Thread PropertyManager open, the bore edge of the nut highlighted in orange.'
FIGALT['nut_thr_pm'] = 'Thread PropertyManager with Edge<2> in Thread Location and the thread preview in the bore.'
i = next(k for k, s in enumerate(S) if plain_(s['html']).startswith('Insert > Features > Thread'))
j = next(k for k, s in enumerate(S) if k > i and plain_(s['html']).startswith('Green check'))
sec = S[i]['sec']; ex0 = dict(S[i], f='nut_thr_pick'); ok = S[j]
def A(html, act, t, key=None, f='nut_thr_pm'):
    d = dict(sec=sec, f=f, kind='act', act=act, t=t, html=html)
    if key: d['key'] = key
    return d
S[i:j + 1] = [ex0,
    A('Thread Location: click the <strong>inside edge of the bore</strong>, below the chamfer. It turns orange when you are on it.', 'click', R(650, 600, 22), f='nut_thr_pick'),
    A('Thread Location lists <strong>Edge&lt;2&gt;</strong> and the thread preview appears in the bore.', 'look', B(39, 314, 194, 334)),
    A('Offset <strong>10</strong>.', 'type', B(39, 397, 148, 417), 'Type 10'),
    A('End Condition: <strong>Blind</strong>.', 'click', B(39, 492, 197, 512)),
    A('Depth <strong>30</strong>.', 'type', B(39, 523, 148, 544), 'Type 30'),
    A('Type: <strong>Metric Tap</strong>.', 'click', B(8, 628, 200, 649)),
    A('Size: <strong>M48x3.0</strong>.', 'click', B(8, 678, 200, 699)),
    dict(ok, f='nut_thr_pm', t=R(15, 232, 14))]
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)

# Dec 10 (Marty): full-resolution drawing export (pasted, saved to Dropbox as 2026-12-10 16_35_00-pasted.png),
# and a note that M48x3.0 is an intentional stand-in for the drawing's M54x3.
dw = Image.open('/home/claude/ct/nut_extra/nut_drawing_full.png').convert('RGB')
dw.resize((2200, round(2200 * dw.height / dw.width)), Image.LANCZOS).save(f'{IMG}/nut_dwg_full.png', optimize=True)
k = next(k for k, s in enumerate(S) if plain_(s['html']).startswith('Size: M48x3.0'))
S[k]['info'] = ('<strong>An intentional choice.</strong> The drawing calls for <strong>M54x3</strong>, but the SolidWorks Metric Tap list has no M54x3. '
                '<strong>M48x3.0</strong> is the closest size it offers. The Thread feature here is cosmetic: it shows the thread on screen and in renders '
                'and does not drive manufacturing geometry, so the closest library size is fine. The drawing callout is what the machinist cuts.')
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)
# Dec 10 (Marty): build plan as one step, one stage per sub-step
d = json.load(open(OUT + '/steps.json')); S, FIGALT = d['S'], d['FIGALT']
exec(open('/home/claude/ct/plan_split.py').read())
split_plan(S, IMG, FIGALT, [('nut_plan1', 524), ('nut_plan2', 524), ('nut_plan3', 524), ('nut_plan4', 524)], [
    ('<strong>1.</strong> Extruded Boss/Base: a Ø80 flange 8 thick.', 'Stage 1, add: a Ø80 by 8 flange in green.'),
    ('<strong>2.</strong> Extruded Cut: the Ø54 bore, Through All.', 'Stage 2, cut: a red Ø54 through bore.'),
    ('<strong>3.</strong> Extruded Boss/Base: a Ø64 hub 8 thick from the bore edge.', 'Stage 3, add: a green Ø64 by 8 hub.'),
    ('<strong>4.</strong> Chamfer three edges 2 × 45°.', 'Stage 4: 2 by 45 degree chamfers on three edges.'),
    ('<strong>5.</strong> Cut one slot 6 wide and 5 deep.', 'Stage 5, cut: one 6 by 5 slot in the flange.'),
    ('<strong>6.</strong> Fillet the four slot edges R1.', 'Stage 6: R1 fillets on the slot edges.'),
    ('<strong>7.</strong> Pattern the slot six times, 60° apart.', 'Stage 7: the slot patterned six times around the axis.'),
    ('<strong>8.</strong> Fillet R6 where the hub meets the flange.', 'Stage 8: an R6 fillet at the hub.'),
    ('<strong>9.</strong> Add the M54 × 3 thread.', 'Stage 9: the thread on the hub.'),
    ('<strong>Done.</strong> The finished preload nut, 6061-T6 aluminum, about 72 g.', 'The finished preload nut, 6061-T6 aluminum, about 72 grams.')], 'nut')
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)

# Dec 10 (Marty): the outer-edge measure as a real click-through (21_02_31 result, 21_02_34 hover, 21_02_41 click
# with Diameter: 80mm in the status bar). Replaces the old cropped figure nut_f1_03_status.
d = json.load(open(OUT + '/steps.json')); S, FIGALT = d['S'], d['FIGALT']
for ts, key in (('21_02_31', 'nut_meas1'), ('21_02_34', 'nut_meas2'), ('21_02_41', 'nut_meas3')):
    Image.open(f'/home/claude/ct/nut_extra/2026-12-10 {ts}-Greenshot.png').convert('RGB').crop((0, 0, 1920, 1040)).save(f'{IMG}/{key}.png', optimize=True)
FIGALT['nut_meas1'] = 'The finished flange, a red disc 80 across and 8 thick, with Boss-Extrude1 at the bottom of the tree.'
FIGALT['nut_meas2'] = 'The pointer on the outer edge of the flange, which is highlighted in orange with a Boss-Extrude1 tooltip.'
FIGALT['nut_meas3'] = 'The outer edge selected, shown dotted blue, and the status bar at the bottom right reading Diameter: 80mm, Center: 0mm,0mm,8mm.'
i = next(k for k, s in enumerate(S) if s.get('f') == 'nut_f1_03_status')
o = S[i]; base = {k: v for k, v in o.items() if k in ('sec',)}
S[i:i + 1] = [
    dict(base, g_join=True, f='nut_meas1', kind='act', act='look', t=R(925, 555, 300), html='The flange: a disc 80 across and 8 thick.'),
    dict(base, g_join=True, f='nut_meas2', kind='act', act='hover', t=R(1213, 560, 16), html='Hover over the <strong>outer edge</strong> of the flange. It turns orange.'),
    dict(base, g_join=True, f='nut_meas3', kind='act', act='click', t=R(1213, 560, 16), html='Click it.'),
    dict({k: v for k, v in o.items() if k not in ('f', 'kind', 'act', 't', 'html', 'n')}, g_join=True, f='nut_meas3', kind='act', act='look',
         t=B(1434, 1014, 1668, 1033), html='The status bar shows <strong>Diameter: 80mm</strong>.')]
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)

# Dec 10 (Marty): the one-region exception card (concentric circles, nut_overlap_regions figure) belongs on 11.5,
# where the second circle goes in, not on the extrude's green check.
d = json.load(open(OUT + '/steps.json')); S, FIGALT = d['S'], d['FIGALT']
src = next(k for k, s in enumerate(S) if s.get('hint', '').startswith('<strong>One enclosed region per sketch') or 'One enclosed region per sketch, with one exception' in plain_(s.get('hint', '')))
dst = next(k for k, s in enumerate(S) if plain_(s['html']).startswith('Add a second circle on the origin'))
assert 'hint' not in S[dst] and dst < src
S[dst]['hint'] = S[src].pop('hint')
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)

# Dec 11 (Marty): the units and material plates showed the finished part. Units and save now use the Piston Rod plates
# (2026-11-21 17_14_00 and 17_14_18), and the material steps use his Dec 11 captures on an empty part
# (08_21_34 right-click, 08_21_39 menu, 08_22_00 search, 08_22_06 6061 Alloy selected; 08_21_31 is a spare).
# All raws are in Dropbox QS Coilover/Rebuild/claude. Source of every plate: src/clickthrough/capture_maps/PreloadNut.md.
d = json.load(open(OUT + '/steps.json')); S, FIGALT = d['S'], d['FIGALT']
for ts, key in (('2026-11-21 17_14_00', 'scr_171400'), ('2026-11-21 17_14_18', 'scr_171418'),
                ('2026-12-11 08_21_34', 'nut_scr_1211082134'), ('2026-12-11 08_21_39', 'nut_scr_1211082139'),
                ('2026-12-11 08_22_00', 'nut_scr_1211082200'), ('2026-12-11 08_22_06', 'nut_scr_1211082206')):
    Image.open(f'{RAWD}{ts}-Greenshot.png').convert('RGB').crop((0, 0, 1920, 1040)).save(f'{IMG}/{key}.png', optimize=True)
SAVEI = '<img class="ic" src="img/swi_standard__save.png" alt="" width="20" height="20">'
i = next(k for k, s in enumerate(S) if plain_(s['html']).startswith('Check the units at the bottom right'))
j = next(k for k, s in enumerate(S) if plain_(s['html']).startswith('Save as PreloadNut'))
sec = S[i]['sec']
def C(f, act, t, html, key=None, **kw):
    d = dict(sec=sec, f=f, kind='act', act=act, t=t, html=html, **kw)
    if key: d['key'] = key
    return d
S[i:j + 1] = [
    C('scr_171400', 'click', B(1696, 929, 1916, 952), 'Click the <strong>unit selector</strong> at the bottom right of the status bar. It should already say <strong>MMGS</strong> (millimeter, gram, second). If not, pick it.', g_new=True, gt='Check the units and save'),
    C('scr_171418', 'type', B(762, 822, 1858, 848), 'Press <strong>Ctrl+S</strong>. Type <strong>PreloadNut</strong> as the <strong>File name</strong>. Use the same folder as your other coilover parts.', 'Ctrl+S, type', p=[940, 835], kp=[1060, 804]),
    C('scr_171418', 'click', B(1656, 980, 1748, 1006), f'Click {SAVEI}<strong>Save</strong>.'),
    C('nut_scr_1211082134', 'rclick', B(26, 306, 183, 323), 'Right-click <strong>Material</strong> in the tree.', 'Right-click', p=[100, 314], kp=[122, 470], g_new=True, gt='Set the material'),
    C('nut_scr_1211082139', 'click', B(142, 327, 354, 346), f'Click {EM}<strong>Edit Material</strong>.'),
    C('nut_scr_1211082200', 'type', B(284, 252, 584, 274), 'Search <strong>6061</strong>.', 'Type 6061'),
    C('nut_scr_1211082200', 'click', B(355, 343, 437, 361), 'Pick <strong>6061 Alloy</strong>.', tip='It is under Aluminium Alloys. Pick plain <strong>6061 Alloy</strong>, not the -O, -T4 or -T6 (SS) entries.'),
    C('nut_scr_1211082206', 'click', B(882, 782, 932, 801), 'Click <strong>Apply</strong>.', info='The tree now shows <strong>6061 Alloy</strong> in place of Material &lt;not specified&gt;.'),
    C('nut_scr_1211082206', 'click', B(947, 782, 997, 801), 'Click <strong>Close</strong>.')]
FIGALT.update({
    'scr_171400': 'Status bar unit menu open with MMGS checked.',
    'scr_171418': 'Save As dialog with the File name box.',
    'nut_scr_1211082134': 'Empty part with Material <not specified> highlighted in the tree.',
    'nut_scr_1211082139': 'Right-click menu on Material, Edit Material at the top.',
    'nut_scr_1211082200': 'Material dialog with 6061 typed in the search box and the Aluminium Alloys results listed.',
    'nut_scr_1211082206': 'Material dialog with 6061 Alloy selected and its properties shown.'})
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)

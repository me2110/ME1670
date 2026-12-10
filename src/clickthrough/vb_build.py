"""A1 V-Block click-through from the v4 sources: src/a1_vblock/pages/vblock (body.html, shots.py), raw captures in Dropbox."""
import sys, os, json, re, shutil, types, pprint
sys.path.insert(0, '/home/claude/ct')
from PIL import Image
from plates import find_origin
from fb_convert import convert

SRC = '/home/claude/me1670/src/a1_vblock/pages/vblock'
DB = '/mnt/user-data/uploads/Dropbox/ME1670 Spring 2027'
OUT = '/home/claude/ct/vblock'; IMG = OUT + '/img'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(IMG)

# read the figure definitions without drawing anything
calls = []
kit = types.ModuleType('kit'); kit.shot = lambda name, src, box, items, scale=1: calls.append((name, src, box, items)) or (0, 0)
sys.modules['kit'] = kit
code = open(SRC + '/shots.py').read().split("if __name__ == '__main__':")[0]
g = {}; exec(code, g)

REF = DB + '/A1/V-Block/screenshots/2026-12-05 13_49_18-Greenshot.png'; REFXY = (124, 86); FRAME = (1606, 892)
ref = Image.open(REF)
figs, plates, origins = {}, {}, {}
for name, src, box, items in calls:
    p = src.replace('/mnt/user-data/uploads/screenshots/', DB + '/A1/V-Block/screenshots/').replace('/mnt/user-data/uploads/claude/', DB + '/QS Coilover/Rebuild/claude/')
    ts = re.search(r'(\d\d_\d\d_\d\d)', p).group(1); key = 'vb_scr_' + ts.replace('_', '')
    if key not in plates:
        im = Image.open(p)
        x, y, e = find_origin(im, ref, REFXY)
        if e > 6:
            near = min(origins, key=lambda k: abs(int(k[-6:]) - int(ts.replace('_', '')))) if origins else None
            x, y = origins[near] if near else REFXY; print('REVIEW window hidden by a dialog in', ts, 'using origin of', near)
        origins[key] = (x, y)
        im.convert('RGB').crop((x, y, x + FRAME[0], y + FRAME[1])).save(f'{IMG}/{key}.png', optimize=True)
        plates[key] = f'{IMG}/{key}.png'
    ox, oy = origins[key]
    its = []
    for it in items:
        if it[0] == 'r': its.append(('r', it[1], it[2] - ox, it[3] - oy, it[4] - ox, it[5] - oy))
        elif it[0] == 'c': its.append(('c', it[1], it[2] - ox, it[3] - oy, max(it[4], 14)))
        elif it[0] == 'z': its.append(('c', it[1], it[2] - ox, it[3] - oy, max(it[4], 14)))
        elif it[0] == 't': its.append(('t', it[1], it[2] - ox, it[3] - oy))
        elif it[0] == 'a': its.append(('a', it[1] - ox, it[2] - oy, it[3] - ox, it[4] - oy, it[5]))
    cx = lambda v: min(max(v, 2), FRAME[0] - 2); cy = lambda v: min(max(v, 2), FRAME[1] - 2)
    its = [(i[0], i[1], cx(i[2]), cy(i[3]), cx(i[4]), cy(i[5])) if i[0] == 'r' else (i[0], i[1], min(cx(i[2]), FRAME[0] - i[4] - 1), min(cy(i[3]), FRAME[1] - i[4] - 1), i[4]) if i[0] == 'c' else i for i in its]
    figs[name] = {'plate': key, 'items': its}
print(len(figs), 'figures,', len(plates), 'plates')

PAGEIMG = '/home/claude/ct/vbfig/a1_vblock/vblock'
html = open(SRC + '/body.html').read()
S, FIGALT, extra = convert(html, figs, plates, PAGEIMG, IMG, 'vb')
for n in extra:
    if os.path.exists(f'{PAGEIMG}/{n}'): shutil.copy(f'{PAGEIMG}/{n}', f'{IMG}/{n}')
    else: print('REVIEW missing page image', n)
for s in S: s.pop('_fig', None)
# Marty, Dec 9: the mouse gesture wheel is its own Pro tip on the first Smart Dimension step, not tacked onto the overshoot tip
gi = next(i for i, s in enumerate(S) if 'vb_gesture.png' in s.get('pro', ''))
k = S[gi]['pro'].index(' In a sketch, hold the right mouse button')
gesture = S[gi]['pro'][k + 1:]; S[gi]['pro'] = S[gi]['pro'][:k]
sd = next(i for i, s in enumerate(S) if s.get('html', '').find('Smart Dimension.') >= 0)
assert not S[sd].get('pro'); S[sd]['pro'] = '<strong>Faster Smart Dimension.</strong> ' + gesture
# Marty, Dec 9: the Try it figure for the symmetric lines is a short animation of the bottom ends moving together
ti = next(i for i, s in enumerate(S) if 'vb_f2_symdrag.png' in s.get('tryit', ''))
S[ti]['tryit'] = re.sub(r'<img class="tipfig" src="img/vb_f2_symdrag.png" alt="[^"]*">', '<img class="tipfig" src="img/vb_f2_symdrag.svg" alt="Animation. Two angled sketch lines hang from the top corners of a rectangle above a centerline, with a Symmetric relation. As the bottom end of the left line is dragged left along the bottom line, the right line moves out the same distance, then both move back in together.">', S[ti]['tryit'])
assert 'symdrag.svg' in S[ti]['tryit']
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vb_extra', 'vb_f2_symdrag.svg'), OUT + '/img/')
# Marty, Dec 9: no separate Direction 2 step (Through All - Both covers it)
S[:] = [s for s in S if not s.get('html', '').startswith('Direction 2 turns on and follows')]
# Marty, Dec 9: mirror intros show the mirror (plan-style copy in red plus the mirror plane), from vb_extra/mirror_figs.py
EX = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vb_extra')
for n, pl in ((3, 'Top'), (5, 'Right')):
    s = next(s for s in S if s.get('f') == f'vb_pic_{n}'); s['f'] = f'vb_pic_{n}m'
    shutil.copy(f'{EX}/vb_pic_{n}m.png', IMG)
FIGALT['vb_pic_3m'] = 'The block with the V-groove on top. The Top Plane cuts through the middle of the block as a blue translucent sheet, and a red copy of the V cut sits on the bottom face, mirrored about it.'
FIGALT['vb_pic_5m'] = 'The block with both V-grooves and the side groove on the right. The Right Plane cuts through the middle as a blue translucent sheet, and a red copy of the side groove cut sits on the left face, mirrored about it.'
# Marty, Dec 9: Features tab, Mirror is clicked on his screenshot of the part after Cut-Extrude1
s = next(s for s in S if s.get('html', '').startswith('Features tab') and 'Mirror' in s['html'])
s.update({'f': 'vb_scr_mirror_menu', 'kind': 'act', 'act': 'click', 't': {'ring': [624, 87, 16]}})
shutil.copy(f'{EX}/vb_scr_mirror_menu.png', IMG)
FIGALT['vb_scr_mirror_menu'] = 'SolidWorks with the V-block after Cut-Extrude1, a V-groove on top. The Features tab is open and Mirror sits at the bottom right of the feature tools.'
# Marty, Dec 9: Front Plane, Sketch is clicked on his screenshot of the context toolbar (full screen, fitted to the main frame like vb_scr_mirror_menu)
s = next(s for s in S if re.sub('<[^>]+>', '', s.get('html', '')).startswith('Click Front Plane in the tree, then Sketch'))
s.update({'f': 'vb_scr_front_sketch', 'kind': 'act', 'act': 'click', 't': {'ring': [115, 284, 14]}})
shutil.copy(f'{EX}/vb_scr_front_sketch.png', IMG)
FIGALT['vb_scr_front_sketch'] = 'SolidWorks with Front Plane selected in the FeatureManager tree and shown on the block. The context toolbar beside it has Sketch first, with its tooltip showing.'
exec(open('/home/claude/ct/vb_fix1.py').read())
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)
print(len(S), 'steps')

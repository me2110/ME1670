"""A1 Yoke click-through from the v4 sources: src/a1_vblock/pages/vblock (body.html, shots.py), raw captures in Dropbox."""
import sys, os, json, re, shutil, types, pprint
sys.path.insert(0, '/home/claude/ct')
from PIL import Image
from plates import find_origin
from fb_convert import convert

SRC = '/home/claude/me1670/src/a1_vblock/pages/yoke'
DB = '/mnt/user-data/uploads/Dropbox/ME1670 Spring 2027'
OUT = '/home/claude/ct/yoke'; IMG = OUT + '/img'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(IMG)

# read the figure definitions without drawing anything
calls = []
kit = types.ModuleType('kit'); kit.shot = lambda name, src, box, items, scale=1: calls.append((name, src, box, items)) or (0, 0)
sys.modules['kit'] = kit
code = open(SRC + '/shots.py').read().split("if __name__ == '__main__':")[0]
g = {}; exec(code, g)

FRAME = (1562, 958); OX, OY = 132, 54   # full-screen computer-use captures (Dec 5): the SolidWorks window sits at (132, 54), not maximized
figs, plates = {}, {}
for name, src, box, items in calls:
    if 'lib/' in src: print('REVIEW no raw capture for', name, '(pasted screenshot); it stays a picture step'); continue
    p = src.replace('/mnt/user-data/uploads/screenshots/', DB + '/A1/V-Block/screenshots/').replace('p-Greenshot', '-Greenshot')  # the 'p' copies were working copies of the same capture
    ts = re.search(r'(\d\d_\d\d_\d\d)', p).group(1); key = 'yk_scr_' + ts.replace('_', '')
    if key not in plates:
        Image.open(p).convert('RGB').crop((OX, OY, OX + FRAME[0], OY + FRAME[1])).save(f'{IMG}/{key}.png', optimize=True); plates[key] = f'{IMG}/{key}.png'
    its = []
    for it in items:
        if it[0] == 'r': its.append(('r', it[1], it[2] - OX, it[3] - OY, it[4] - OX, it[5] - OY))
        elif it[0] == 'c': its.append(('c', it[1], it[2] - OX, it[3] - OY, max(it[4], 14)))
        elif it[0] == 'z':
            _, n, x, y, r, hw, hh = it[:7]; x -= OX; y -= OY
            its.append(('c', n, x, y, max(r, 14)) if r else ('r', n, x - hw, y - hh, x + hw, y + hh))
        elif it[0] == 't': its.append(('t', it[1], it[2] - OX, it[3] - OY))
        elif it[0] == 'a': its.append(('a', it[1] - OX, it[2] - OY, it[3] - OX, it[4] - OY, it[5]))
    cx = lambda v: min(max(v, 2), FRAME[0] - 2); cy = lambda v: min(max(v, 2), FRAME[1] - 2)
    its = [(i[0], i[1], cx(i[2]), cy(i[3]), cx(i[4]), cy(i[5])) if i[0] == 'r' else (i[0], i[1], min(cx(i[2]), FRAME[0] - i[4] - 1), min(cy(i[3]), FRAME[1] - i[4] - 1), i[4]) if i[0] == 'c' else i for i in its]
    figs[name] = {'plate': key, 'items': [i for i in its if not (i[0] in ('r', 'c') and i[1] == 0)]}
print(len(figs), 'figures,', len(plates), 'plates')

PAGEIMG = '/home/claude/ct/vbfig/a1_vblock/yoke'
html = open(SRC + '/body.html').read()
S, FIGALT, extra = convert(html, figs, plates, PAGEIMG, IMG, 'yk')
for n in extra:
    if os.path.exists(f'{PAGEIMG}/{n}'): shutil.copy(f'{PAGEIMG}/{n}', f'{IMG}/{n}')
    else: print('REVIEW missing page image', n)
for s in S: s.pop('_fig', None)
# the full drawing at 2400 px, rendered from Yoke_Multiview.pdf (pdftoppm -r 300, trimmed), like the V-Block drawing
EX = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yk_extra')
shutil.copy(f'{EX}/yk_dwg_full.png', f'{IMG}/yk_dwg_full.png')
exec(open('/home/claude/ct/yk_fix1.py').read())
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)
print(len(S), 'steps')

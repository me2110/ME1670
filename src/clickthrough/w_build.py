import json as _json, sys as _sys
CFG = _json.load(open(_sys.argv[1]))
"""QS Coilover: Spring Seat click-through from the v4 package page, the targets in springseat_build_figs.py, the mouse markers in
coilover_markers_run.py, and the raw captures matched to each figure (ss_match.json)."""
import sys, os, json, re, shutil
sys.path.insert(0, '/home/claude/ct')
from PIL import Image
from fb_convert import convert

SRC = '/home/claude/me1670/src'
OUT = CFG['out']; IMG = OUT + '/img'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(IMG)
src = re.sub(r"modify_box\('[^']*'\)", 'None', open(CFG['script']).read())
g = {}; exec(src.split("if __name__=='__main__':")[0], g)
K, WIN, P, measure_label = g['K'], g['WIN'], g['P'], g['measure_label']
M = json.load(open(CFG['out'] + '_match.json'))
MK = {}
for line in open(SRC + '/coilover_markers_run.py'):
    m = re.match(r"\s*\('(%s_[a-z0-9_]+)" % CFG['prefix'] + r"', (\[.*\]), \d+\),", line)
    if m: MK[m.group(1)] = eval(m.group(2))
ox, oy = WIN[0], WIN[1]; FW, FH = WIN[2] - WIN[0], WIN[3] - WIN[1]
figs, plates = {}, {}
for name, n, crop, targets, *rest in g['FIGS']:
    mm = M[name]; ts = re.search(r'(\d\d_\d\d_\d\d)', mm['raw']).group(1); key = CFG['prefix'] + '_scr_' + ts.replace('_', '')
    im = Image.open(mm['raw']).convert('RGB')
    if key not in plates:
        im.crop(WIN).save(f'{IMG}/{key}.png', optimize=True); plates[key] = f'{IMG}/{key}.png'
    its = []
    for i, t in enumerate(targets, 1):
        t = t[:-1] if isinstance(t[-1], dict) else t
        k = t[0]
        if k == 'ring': x, y = P(t[1], t[2]); its.append(('c', i, x - ox, y - oy, 19))
        elif k == 'label':
            x, y = P(t[1], t[2]); l, tp, r, b = measure_label(im, x, y); its.append(('r', i, l - ox, tp - oy, r - ox, b - oy))
        elif k == 'box': a = P(t[1], t[2]); b = P(t[3], t[4]); its.append(('r', i, a[0] - ox, a[1] - oy, b[0] - ox, b[1] - oy))
        elif k == 'sq': x, y = P(t[1], t[2]); s = t[3] * K / 2; its.append(('r', i, x - s - ox, y - s - oy, x + s - ox, y + s - oy))
    c = mm['crop']
    for pl in (rest[1] if len(rest) > 1 else ()):
        px, py = (P(pl[0], pl[1]) if len(pl) > 5 and pl[5] == 'L' else (pl[0] + c[0], pl[1] + c[1]))
        its.append(('t', pl[2], px - ox, py - oy))
    for it in MK.get(name, []):
        if it[0] == 't': its.append(('t', it[1], it[2] + c[0] - ox, it[3] + c[1] - oy))
        else: its.append((it[0], it[1] + c[0] - ox, it[2] + c[1] - oy, it[3] + c[0] - ox, it[4] + c[1] - oy, it[5]))
    cl = lambda v, m: min(max(v, 2), m - 2)
    its = [(i[0], i[1], cl(i[2], FW), cl(i[3], FH), cl(i[4], FW), cl(i[5], FH)) if i[0] == 'r' else
           (i[0], i[1], min(cl(i[2], FW), FW - i[4] - 1), min(cl(i[3], FH), FH - i[4] - 1), i[4]) if i[0] == 'c' else i for i in its]
    figs[name] = {'plate': key, 'items': its}
print(len(figs), 'figures,', len(plates), 'plates, frame', FW, FH)

PAGEIMG = CFG['pageimg']
html = open(CFG['page']).read()
html = html.split('<body>')[1].split('</body>')[0]
html = re.sub(r'<a href="[^"]*">([^<]*)</a>', r'<strong>\1</strong>', html)
S, FIGALT, extra = convert(html, figs, plates, PAGEIMG, IMG, CFG['prefix'])
for n in extra:
    if os.path.exists(f'{PAGEIMG}/{n}'): shutil.copy(f'{PAGEIMG}/{n}', f'{IMG}/{n}')
    elif os.path.exists('/home/claude/v4/web_resources/ME1670 Dos and Donts/images/' + n): shutil.copy('/home/claude/v4/web_resources/ME1670 Dos and Donts/images/' + n, f'{IMG}/{n}')
    else: print('REVIEW missing page image', n)
for s in S: s.pop('_fig', None)
if CFG.get('fix'): exec(open(CFG['fix']).read())  # per-tutorial review fixes
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)
print(len(S), 'steps')

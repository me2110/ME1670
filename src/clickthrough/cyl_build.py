"""QS Coilover: Cylinder click-through from the v4 package page, cylinder_run.py targets (native px), markers from
coilover_markers_run.py, raw captures matched by cyl_match.py."""
import sys, os, json, re, shutil
sys.path.insert(0, '/home/claude/ct')
from PIL import Image
from plates import find_origin
from fb_convert import convert

OUT = '/home/claude/ct/cyl'; IMG = OUT + '/img'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(IMG)
DB = '/mnt/user-data/uploads/Dropbox/ME1670 Spring 2027/QS Coilover/Rebuild/claude/'
M = json.load(open('/home/claude/ct/cyl_match.json'))
MK = {}
for line in open('/home/claude/me1670/src/coilover_markers_run.py'):
    m = re.match(r"\s*\('(cyl_[a-z0-9_]+)', (\[.*\]), (None|\d+)\),", line)
    if m: MK[m.group(1)] = eval(m.group(2))
ref = Image.open(DB + '2026-11-21 21_17_42-Greenshot.png'); REFXY = (61, 44); FW, FH = 1520, 856
figs, plates, origins = {}, {}, {}
for name, mm in M.items():
    if mm['err'] > 30: print('REVIEW no raw for', name); continue
    ts = re.search(r'(\d\d_\d\d_\d\d)', mm['raw']).group(1); key = 'cyl_scr_' + ts.replace('_', '')
    if key not in plates:
        im = Image.open(mm['raw']); x, y, e = find_origin(im, ref, REFXY, search=80)
        if e > 6: print('REVIEW window match', ts, round(e, 1))
        origins[key] = (x, y); im.convert('RGB').crop((x, y, x + FW, y + FH)).save(f'{IMG}/{key}.png', optimize=True); plates[key] = f'{IMG}/{key}.png'
    ox, oy = origins[key]
    panels = mm['panels']; offs = []; xx = 0
    for p in panels: offs.append((xx - p[0], -p[1])); xx += p[2] - p[0] + 10
    cl = lambda v, m: min(max(v, 2), m - 2)
    its = []
    for it in mm['items']:
        if it[0] == 'r': its.append(('r', it[1], cl(it[2] - ox, FW), cl(it[3] - oy, FH), cl(it[4] - ox, FW), cl(it[5] - oy, FH)))
        elif it[0] == 'c':
            r = max(it[4], 14); its.append(('c', it[1], min(cl(it[2] - ox, FW), FW - r - 1), min(cl(it[3] - oy, FH), FH - r - 1), r))
    def tonative(fx, fy):
        for (dx, dy), p in zip(offs, panels):
            if p[0] + dx <= fx <= p[2] + dx: return fx - dx, fy - dy
        return fx - offs[0][0], fy - offs[0][1]
    for it in MK.get(name, []):
        if it[0] == 't': x, y = tonative(it[2], it[3]); its.append(('t', it[1], x - ox, y - oy))
        else:
            a = tonative(it[1], it[2]); b = tonative(it[3], it[4]); its.append((it[0], a[0] - ox, a[1] - oy, b[0] - ox, b[1] - oy, it[5]))
    figs[name] = {'plate': key, 'items': its}
print(len(figs), 'figures,', len(plates), 'plates')
PAGEIMG = '/home/claude/v4/web_resources/QS Coilover/Cylinder'
html = open('/home/claude/v4/wiki_content/qs-coilover-3-cylinder-body.html').read().split('<body>')[1].split('</body>')[0]
html = re.sub(r'<a href="[^"]*">([^<]*)</a>', r'<strong>\1</strong>', html)
S, FIGALT, extra = convert(html, figs, plates, PAGEIMG, IMG, 'cyl')
for n in extra:
    for d in (PAGEIMG, '/home/claude/v4/web_resources/ME1670 Dos and Donts/images'):
        if os.path.exists(f'{d}/{n}'): shutil.copy(f'{d}/{n}', f'{IMG}/{n}'); break
    else: print('REVIEW missing page image', n)
for s in S: s.pop('_fig', None)
exec(open('/home/claude/ct/cyl_fix1.py').read())
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)
print(len(S), 'steps')

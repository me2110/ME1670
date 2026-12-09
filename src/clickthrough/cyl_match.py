import re, glob, json, os, numpy as np
from PIL import Image
src = open('/home/claude/me1670/src/cylinder_run.py').read()
calls = re.findall(r"shot\('(cyl_[a-z0-9_]+)',(\d+|'[^']+'),(\[.*?\]|\([^)]*\)),(\[.*?\])\)\n", src)
RAW = sorted(glob.glob('/mnt/user-data/uploads/Dropbox/ME1670 Spring 2027/QS Coilover/Rebuild/claude/2026-11-21 [12][0-9]_*.png'))
RAW = [r for r in RAW if not re.search(r'21 1[0-7]_', r) and '20_50_' not in r]
raws = {r: np.asarray(Image.open(r).convert('RGB')).astype(int) for r in RAW}
IMG = '/home/claude/v4/web_resources/QS Coilover/Cylinder/'
out = {}
PM = lambda y1: (108,244,336,y1)
for name, n, panels, items in calls:
    panels = eval(panels); panels = [panels] if isinstance(panels[0], int) else panels
    f = IMG + name + '.png'
    if not os.path.exists(f): cands = sorted(glob.glob(IMG + name + '*.png')); f = cands[-1] if cands else None
    if not f: print('no image', name); continue
    fig = np.asarray(Image.open(f).convert('RGB')).astype(int)
    p = panels[0]; w, h = p[2] - p[0], p[3] - p[1]
    if fig.shape[0] < h or fig.shape[1] < w: print('scaled?', name, fig.shape[:2], (h, w)); continue
    sub = fig[:h, :w]; red = (sub[..., 0] > 150) & (sub[..., 1] < 90) | (sub[..., 2] > 120) & (sub[..., 1] < 80)
    sc = sorted((np.abs(r[p[1]:p[3], p[0]:p[2]] - sub).sum(2)[~red].mean(), k) for k, r in raws.items())[:2]
    out[name] = {'raw': sc[0][1], 'err': round(sc[0][0], 1), 'panels': panels, 'items': eval(items)}
    print(name, n, re.search(r'(\d\d_\d\d_\d\d)', sc[0][1]).group(1), round(sc[0][0], 1), round(sc[1][0], 1))
json.dump(out, open('cyl_match.json', 'w'), indent=1)

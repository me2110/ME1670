import sys, re, glob, json, numpy as np
from PIL import Image
sys.path.insert(0, '/home/claude/me1670/src')
src = open('/home/claude/me1670/src/springseat_build_figs.py').read()
g = {}
import re as _r; exec(_r.sub(r'^(FB|FPB)=ImageFont.*$', '', src.split("if __name__=='__main__':")[0], flags=_r.M), g)
K, WIN, P = g['K'], g['WIN'], g['P']
RAW = sorted(glob.glob('/mnt/user-data/uploads/Dropbox/ME1670 Spring 2027/QS Coilover/Rebuild/claude/2026-11-21 1[12]_*.png'))
raws = [np.asarray(Image.open(f).convert('RGB')).astype(int) for f in RAW]
IMG = '/home/claude/v4/web_resources/QS Coilover/SpringSeat/'
def crop_of(crop):
    if crop == 'full': return WIN
    if crop[0] == 'c':
        _, cx, cy, w, h = crop; cx, cy = P(cx, cy); G = (516, 250, 1470, 804)
        x0 = min(max(G[0], cx - w / 2), G[2] - w); y0 = min(max(G[1], cy - h / 2), G[3] - h); return (int(x0), int(y0), int(x0) + w, int(y0) + h)
    a = P(crop[0], crop[1]); b = P(crop[2], crop[3]); return (int(a[0]), int(a[1]), int(b[0]), int(b[1]))
out = {}
for name, n, crop, targets, *rest in g['FIGS']:
    import os
    f = IMG + name + '.png'
    if not os.path.exists(f): f2 = sorted(glob.glob(IMG + name + '*.png')); f = f2[-1] if f2 else None
    if not f: print('no image', name); continue
    fig = np.asarray(Image.open(f).convert('RGB')).astype(int)
    c = crop_of(crop); W, H = c[2] - c[0], c[3] - c[1]
    if fig.shape[1] != W or fig.shape[0] != H: print('size differs', name, fig.shape[:2], (H, W))
    h, w = min(H, fig.shape[0]), min(W, fig.shape[1])
    red = (fig[:h, :w, 0] > 150) & (fig[:h, :w, 1] < 90)
    best = sorted((np.abs(r[c[1]:c[1] + h, c[0]:c[0] + w] - fig[:h, :w]).sum(2)[~red].mean(), i) for i, r in enumerate(raws))[:2]
    out[name] = {'raw': RAW[best[0][1]], 'err': round(best[0][0], 1), 'second': round(best[1][0], 1), 'crop': c, 'n': n}
    print(name, n, re.search(r'(\d\d_\d\d_\d\d)', RAW[best[0][1]]).group(1), round(best[0][0], 1), round(best[1][0], 1))
json.dump(out, open('/home/claude/ct/ss_match.json', 'w'), indent=1)

"""Align region captures (or full-screen captures) so the SolidWorks window sits at the same pixels in every plate,
then crop all of them to one common frame. Region captures drift by a pixel or two between shots.

python3 align_plates.py out_dir ref.png other1.png other2.png ... [--crop x0 y0 x1 y1]
--crop (in reference pixels) trims the frame, e.g. 0 0 1920 1040 to drop the Windows taskbar.
Offsets are found on window chrome that never changes (logo, top-left corner); check the printed residuals are ~0."""
import sys, os, numpy as np
from PIL import Image
args = sys.argv[1:]; crop = None
if '--crop' in args:
    k = args.index('--crop'); crop = list(map(int, args[k + 1:k + 5])); args = args[:k] + args[k + 5:]
out, files = args[0], args[1:]
os.makedirs(out, exist_ok=True)
G = [np.asarray(Image.open(f).convert('L'), float) for f in files]
ref = G[0][4:30, 4:120]   # SOLIDWORKS logo, top left of the window
offs = [(0, 0)]
for g in G[1:]:
    best = min((np.abs(g[4 + dy:30 + dy, 4 + dx:120 + dx] - ref).mean(), dx, dy) for dx in range(-6, 7) for dy in range(-6, 7) if 4 + dy >= 0 and 4 + dx >= 0)
    print(f'offset dx={best[1]} dy={best[2]} residual={best[0]:.2f}'); offs.append(best[1:])
x0 = max(-dx for dx, dy in offs + [(0, 0)]); y0 = max(-dy for dx, dy in offs + [(0, 0)])
W = min(g.shape[1] - dx for g, (dx, dy) in zip(G, offs)) - x0; H = min(g.shape[0] - dy for g, (dx, dy) in zip(G, offs)) - y0
if crop: x0, y0, W, H = x0 + crop[0], y0 + crop[1], min(W, crop[2] - crop[0]), min(H, crop[3] - crop[1])
for f, (dx, dy) in zip(files, offs):
    Image.open(f).convert('RGB').crop((x0 + dx, y0 + dy, x0 + dx + W, y0 + dy + H)).save(f'{out}/{os.path.basename(f)}', optimize=True)
print(f'{len(files)} plates, frame {W}x{H}')

"""Find the PropertyManager green check (OK) in a SolidWorks screenshot: the green tick at the top left of the PM.
Returns (x, y) of its center in plate pixels, or None."""
import numpy as np
from PIL import Image
from scipy import ndimage
def find_ok(path, region=None):
    im = np.asarray(Image.open(path).convert('RGB')).astype(int); H, W = im.shape[:2]
    x0, y0, x1, y1 = region or (36, int(H * .12), int(W * .2), int(H * .42))   # x 36: skip the CommandManager's left icon strip
    a = im[y0:y1, x0:x1]; r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (g > 140) & (g - r > 50) & (g - b > 50)
    lab, n = ndimage.label(m)
    if not n: return None
    best = None
    for k in range(1, n + 1):
        ys, xs = np.nonzero(lab == k)
        if len(xs) < 25: continue
        w, h = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
        if not (8 <= w <= 40 and 6 <= h <= 40): continue
        cand = (ys.min(), xs.min(), (x0 + (xs.min() + xs.max()) / 2, y0 + (ys.min() + ys.max()) / 2, w, h))
        if best is None or cand[:2] < best[:2]: best = cand
    return best and best[2]
if __name__ == '__main__':
    import sys
    for p in sys.argv[1:]: print(p.split('/')[-1], find_ok(p))

"""Cut the 14 SolidWorks sketch relation symbols from the relations chart Marty supplied (Nov 30, 2026)
into 20 px library icons, swi_relations__<name>.png. Same framing and scale for every symbol.
Usage: rel_icons.py chart.png out_dir"""
import sys, os
import numpy as np
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB'); O = sys.argv[2]; os.makedirs(O, exist_ok=True)
XS = (225, 537); YS = (70, 133, 195, 257, 320, 382, 444)   # top left of each 50 px symbol box
NAMES = (('horizontal', 'vertical', 'coincident', 'midpoint', 'perpendicular', 'parallel', 'tangent'),
         ('equal', 'collinear', 'concentric', 'coradial', 'fixed', 'intersection', 'symmetric'))
cells = []
for c, x in enumerate(XS):
    for r, y in enumerate(YS):
        a = np.array(im.crop((x + 4, y + 4, x + 46, y + 46))).astype(int)
        alpha = np.clip((255 - a.min(2)) * 1.6, 0, 255).astype('uint8')
        cells.append((NAMES[c][r], a, alpha))
# one crop window for all: the union of every glyph's extent, made square
ext = [np.where(al > 30) for _, _, al in cells]
y0 = min(e[0].min() for e in ext); y1 = max(e[0].max() for e in ext) + 1
x0 = min(e[1].min() for e in ext); x1 = max(e[1].max() for e in ext) + 1
s = max(x1 - x0, y1 - y0) + 2; cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
for n, a, al in cells:
    g = Image.fromarray(np.dstack([a.astype('uint8'), al]), 'RGBA')
    box = (cx - s // 2, cy - s // 2, cx - s // 2 + s, cy - s // 2 + s)
    g.crop(box).resize((20, 20), Image.LANCZOS).save(f'{O}/swi_relations__{n}.png')
print('window', s, 'px -> 20 px')

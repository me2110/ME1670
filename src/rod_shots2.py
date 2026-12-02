"""Native-resolution Greenshot captures -> tight callout figures in fig/. Coordinates are native 1920x1080 pixels.
shot(name, src, panels, items, scale=1): panels is one crop box or a list of crop boxes joined left to right.
Items:
  ('r', n, x0,y0,x1,y1, anc, panel)   red box, badge n at anchor anc
  ('c', n, cx,cy,rad, dx,dy, panel)   red ring, badge n on the (dx,dy) side
  ('a', x1,y1, x2,y2, bend, heads, panel)   green drag arrow (tut_markers.py)
  ('v', x1,y1, x2,y2, bend, heads, panel)   orange view arrow (tut_markers.py)
  ('t', text, x,y, panel)             purple action pill (tut_markers.py)
Nov 28, 2026: mouse action markers added (claude/ME1670_Mouse_Action_Markers.md). Draw order: arrows, boxes and rings,
pills, badges."""
import os, glob
from PIL import Image, ImageDraw
from tut_markers import draw_markers, draw_badges, RED
os.makedirs('fig', exist_ok=True)
SRC = {int(os.path.basename(f)[:2]): f for f in glob.glob('gs/all/*.png')}
GAP = 10
SS = 4


def shot(name, src, panels, items, scale=1):
    im0 = Image.open(SRC[src] if isinstance(src, int) else src).convert('RGB')
    if isinstance(panels[0], int): panels = [panels]
    crops = [im0.crop(p) for p in panels]
    W = sum(c.width for c in crops) + GAP * (len(crops) - 1); H = max(c.height for c in crops)
    im = Image.new('RGB', (W, H), (255, 255, 255)); offs = []; x = 0
    for p, c in zip(panels, crops):
        im.paste(c, (x, 0)); offs.append((x - p[0], -p[1])); x += c.width + GAP
    if scale != 1:
        im = im.resize((int(W * scale), int(H * scale)), Image.LANCZOS)
    w1, h1 = im.size
    ov = Image.new('RGBA', (w1 * SS, h1 * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    R = int(min(max(W * scale * 0.016, 11), 26)); lw = max(3, R // 5)
    P = lambda x, y, pn=0: ((x + offs[pn][0]) * scale * SS, (y + offs[pn][1]) * scale * SS)
    marks = [it for it in items if it[0] in ('a', 'v', 't')]
    # arrows go under the boxes; pills and badges go over them
    draw_markers(d, [it for it in marks if it[0] in ('a', 'v')], P, R, SS)
    badges = []
    for it in items:
        kind = it[0]
        if kind == 'r':
            n = it[1]; a = it[2:6]; anc = it[6] if len(it) > 6 and isinstance(it[6], str) else 'tl'
            pn = it[7] if len(it) > 7 else 0
            x0, y0 = P(a[0], a[1], pn); x1, y1 = P(a[2], a[3], pn)
            d.rectangle([x0, y0, x1, y1], outline=RED, width=lw * SS)
            cx, cy = {'tl': (x0, y0), 'tr': (x1, y0), 'bl': (x0, y1), 'br': (x1, y1), 'l': (x0, (y0 + y1) / 2),
                      'r': (x1, (y0 + y1) / 2), 't': ((x0 + x1) / 2, y0), 'b': ((x0 + x1) / 2, y1)}[anc]
            badges.append((n, cx, cy))
        elif kind == 'c':
            n = it[1]; cxs, cys, rad = it[2:5]; dx, dy = (it[5], it[6]) if len(it) > 6 else (0, -1)
            pn = it[7] if len(it) > 7 else 0
            px, py = P(cxs, cys, pn); rr = rad * scale * SS
            d.ellipse([px - rr, py - rr, px + rr, py + rr], outline=RED, width=lw * SS)
            if n is not None: badges.append((n, px + dx * rr, py + dy * rr))  # dx,dy not normalized, as before
    draw_markers(d, [it for it in marks if it[0] == 't'], P, R, SS)
    draw_badges(d, badges, R, SS)
    ov = ov.resize((w1, h1), Image.LANCZOS)
    im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
    im.save(f'fig/{name}.png')
    return im.size

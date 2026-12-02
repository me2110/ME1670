"""Visualize tutorial figures. Same engine as rod_shots2.py (native crops, 4x supersampled overlay), plus:
  ('a', x1,y1,p1, x2,y2,p2, bend, heads)  green drag arrow from panel p1 point to panel p2 point. bend = sideways bow as a
                                          fraction of length (+/-). heads = 1 (end) or 2 (both ends, for sliders).
  ('t', text, x,y,p, anchor)              purple action pill ('Drag', 'Double-click', 'Slide') centered on x,y.
  ('r', n, x0,y0,x1,y1, anc, p) and ('c', n, cx,cy,rad, dx,dy, p) as before.
Coordinates are native 1920x1080 pixels of the source frame."""
import os, glob, math
from PIL import Image, ImageDraw, ImageFont
RED = (179, 38, 30); GRN = (3, 137, 61); PUR = (106, 61, 154); WHITE = (255, 255, 255)
FB = os.path.expanduser('~/.fonts/roboto/Roboto-Bold.ttf')
os.makedirs('fig', exist_ok=True)
SRC = {int(os.path.basename(f)[:2]): f for f in glob.glob('gs/all/*.png')}
GAP = 10
SS = 4

def _bez(p0, p1, p2, n=60):
    return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0], (1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in [i/n for i in range(n+1)]]

def _head(d, tip, frm, size, col, grow=0):
    ang = math.atan2(tip[1]-frm[1], tip[0]-frm[0])
    a, b = ang + math.radians(150), ang - math.radians(150)
    pts = [tip, (tip[0]+size*math.cos(a), tip[1]+size*math.sin(a)), (tip[0]+size*math.cos(b), tip[1]+size*math.sin(b))]
    if grow:  # even outline: push each edge outward by grow (inradius scaling about the incenter)
        cx = sum(p[0] for p in pts)/3; cy = sum(p[1] for p in pts)/3
        r_in = size*math.sin(math.radians(30))*math.cos(math.radians(30))/ (1+math.sin(math.radians(30)))
        k = (r_in+grow)/r_in
        pts = [(cx+(p[0]-cx)*k, cy+(p[1]-cy)*k) for p in pts]
    d.polygon(pts, fill=col)

def shot(name, src, panels, items):
    im0 = Image.open(SRC[src] if isinstance(src, int) else src).convert('RGB')
    if isinstance(panels[0], int): panels = [panels]
    crops = [im0.crop(p) for p in panels]
    W = sum(c.width for c in crops) + GAP*(len(crops)-1); H = max(c.height for c in crops)
    im = Image.new('RGB', (W, H), WHITE); offs = []; x = 0
    for p, c in zip(panels, crops):
        im.paste(c, (x, 0)); offs.append((x-p[0], -p[1])); x += c.width + GAP
    ov = Image.new('RGBA', (W*SS, H*SS), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    R = int(min(max(W*0.016, 11), 26)); lw = max(3, R//5)
    f = ImageFont.truetype(FB, int(R*1.15*SS)); fp = ImageFont.truetype(FB, int(max(14, R*0.95)*SS))
    P = lambda x, y, pn: ((x+offs[pn][0])*SS, (y+offs[pn][1])*SS)
    badges = []
    # 1) arrows under everything
    for it in items:
        if it[0] != 'a': continue
        x1, y1, p1, x2, y2, p2 = it[1:7]; bend = it[7] if len(it) > 7 else 0.15; heads = it[8] if len(it) > 8 else 1
        a, b = P(x1, y1, p1), P(x2, y2, p2)
        L = math.hypot(b[0]-a[0], b[1]-a[1]); nx, ny = -(b[1]-a[1])/L, (b[0]-a[0])/L
        c = ((a[0]+b[0])/2 + nx*bend*L, (a[1]+b[1])/2 + ny*bend*L)
        hs = lw*SS*6.0
        pts = _bez(a, c, b)
        # trim so the line stops inside the head
        def trim(pts, n):
            return pts[:-n] if n else pts
        dist = lambda q, r: math.hypot(q[0]-r[0], q[1]-r[1])
        body = [q for q in pts if dist(q, pts[-1]) > hs*0.8]
        if heads == 2: body = [q for q in body if dist(q, pts[0]) > hs*0.8]
        d.line(body, fill=WHITE, width=int(lw*SS*2.4), joint='curve')
        d.line(body, fill=GRN, width=int(lw*SS*1.4), joint='curve')
        _head(d, pts[-1], body[-1], hs, WHITE, 2*SS); _head(d, pts[-1], body[-1], hs, GRN)
        if heads == 2:
            _head(d, pts[0], body[0], hs, WHITE, 2*SS); _head(d, pts[0], body[0], hs, GRN)
        # start dot shows where the drag begins
        if heads == 1:
            r0 = lw*SS*1.6; d.ellipse([a[0]-r0-2*SS, a[1]-r0-2*SS, a[0]+r0+2*SS, a[1]+r0+2*SS], fill=WHITE); d.ellipse([a[0]-r0, a[1]-r0, a[0]+r0, a[1]+r0], fill=GRN)
    # 2) rings and boxes
    for it in items:
        if it[0] not in ('r', 'c'): continue
        kind, n = it[0], it[1]
        if kind == 'r':
            a = it[2:6]; anc = it[6] if len(it) > 6 else 'tl'; pn = it[7] if len(it) > 7 else 0
            x0, y0 = P(a[0], a[1], pn); x1, y1 = P(a[2], a[3], pn)
            d.rectangle([x0, y0, x1, y1], outline=RED, width=lw*SS)
            cx, cy = {'tl': (x0, y0), 'tr': (x1, y0), 'bl': (x0, y1), 'br': (x1, y1), 'l': (x0, (y0+y1)/2), 'r': (x1, (y0+y1)/2),
                      't': ((x0+x1)/2, y0), 'b': ((x0+x1)/2, y1)}[anc]
        else:
            cx0, cy0, rad = it[2:5]; dx, dy = (it[5], it[6]) if len(it) > 6 else (0, -1); pn = it[7] if len(it) > 7 else 0
            px, py = P(cx0, cy0, pn); rr = rad*SS
            d.ellipse([px-rr, py-rr, px+rr, py+rr], outline=RED, width=lw*SS)
            k = math.hypot(dx, dy) or 1; cx, cy = px + dx/k*rr, py + dy/k*rr
        if n is not None: badges.append((n, cx, cy))
    # 3) action pills
    for it in items:
        if it[0] != 't': continue
        txt, x, y, pn = it[1:5]
        cx, cy = P(x, y, pn); bb = d.textbbox((0, 0), txt, font=fp); tw, th = bb[2]-bb[0], bb[3]-bb[1]
        padx, pady = 10*SS, 6*SS
        box = [cx-tw/2-padx, cy-th/2-pady, cx+tw/2+padx, cy+th/2+pady]
        d.rounded_rectangle([box[0]-2*SS, box[1]-2*SS, box[2]+2*SS, box[3]+2*SS], radius=(th/2+pady+2*SS), fill=WHITE)
        d.rounded_rectangle(box, radius=(th/2+pady), fill=PUR)
        d.text((cx-(bb[0]+bb[2])/2, cy-(bb[1]+bb[3])/2), txt, font=fp, fill=WHITE)
    # 4) badges on top
    for n, cx, cy in badges:
        d.ellipse([cx-R*SS, cy-R*SS, cx+R*SS, cy+R*SS], fill=RED, outline=WHITE, width=2*SS)
        bb = d.textbbox((0, 0), str(n), font=f)
        d.text((cx-(bb[0]+bb[2])/2, cy-(bb[1]+bb[3])/2), str(n), font=f, fill=WHITE)
    ov = ov.resize((W, H), Image.LANCZOS)
    out = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
    out.save(f'fig/{name}.png')
    return out.size

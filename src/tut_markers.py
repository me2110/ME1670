"""Mouse action markers for ME1670 tutorial figures (see claude/ME1670_Mouse_Action_Markers.md).

Two ways to use it:
  mark(src, dst, items, R=None)   overlay markers on a finished figure. Coordinates are pixels of that figure.
  draw_markers(d, items, P, R, SS) the shared drawing code, used by mark() and by the shot() engines.

Items
  ('a', x1,y1, x2,y2, bend=0.15, heads=1)   green drag arrow, start dot at x1,y1 (heads=2: slider, no dot)
  ('v', x1,y1, x2,y2, bend=0.3, heads=1)    orange view arrow (rotate or pan the view), no start dot
  ('t', text, x,y)                           purple action pill centered on x,y ('Drag', 'Right-click', 'Ctrl+click',
                                             'Shift+click', 'Double-click', 'Hover', 'Slide', 'Wheel drag')
  ('c', n, cx,cy, rad, dx,dy)                red ring, badge n at the (dx,dy) side (n=None: ring only)
Arrows draw first, then rings, then pills, then badges, so badges always sit on top.
R is the badge radius in figure pixels. Default follows the shot() engines: clamp(W*0.016, 11, 26).
Older Spring Seat and Rod End figures have smaller badges, so pass R=14 for those."""
import os, math
from PIL import Image, ImageDraw, ImageFont
RED = (179, 38, 30); GRN = (3, 137, 61); ORG = (255, 140, 26); PUR = (106, 61, 154); WHITE = (255, 255, 255)
FB = os.path.expanduser('~/.fonts/roboto/Roboto-Bold.ttf')
SS = 4


def _bez(p0, p1, p2, n=60):
    return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0], (1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in [i/n for i in range(n+1)]]


def _head(d, tip, frm, size, col, grow=0):
    ang = math.atan2(tip[1]-frm[1], tip[0]-frm[0])
    a, b = ang + math.radians(150), ang - math.radians(150)
    pts = [tip, (tip[0]+size*math.cos(a), tip[1]+size*math.sin(a)), (tip[0]+size*math.cos(b), tip[1]+size*math.sin(b))]
    if grow:  # even outline: grow the triangle about its incenter so every edge moves out by `grow`
        cx = sum(p[0] for p in pts)/3; cy = sum(p[1] for p in pts)/3
        r_in = size*math.sin(math.radians(30))*math.cos(math.radians(30))/(1+math.sin(math.radians(30)))
        k = (r_in+grow)/r_in
        pts = [(cx+(p[0]-cx)*k, cy+(p[1]-cy)*k) for p in pts]
    d.polygon(pts, fill=col)


def _arrow(d, a, b, bend, heads, col, lw, SS, dot):
    L = math.hypot(b[0]-a[0], b[1]-a[1]); nx, ny = -(b[1]-a[1])/L, (b[0]-a[0])/L
    c = ((a[0]+b[0])/2 + nx*bend*L, (a[1]+b[1])/2 + ny*bend*L)
    hs = lw*SS*6.0
    pts = _bez(a, c, b)
    dist = lambda q, r: math.hypot(q[0]-r[0], q[1]-r[1])
    body = [q for q in pts if dist(q, pts[-1]) > hs*0.8]
    if heads == 2: body = [q for q in body if dist(q, pts[0]) > hs*0.8]
    d.line(body, fill=WHITE, width=int(lw*SS*2.4), joint='curve')
    d.line(body, fill=col, width=int(lw*SS*1.4), joint='curve')
    _head(d, pts[-1], body[-1], hs, WHITE, 2*SS); _head(d, pts[-1], body[-1], hs, col)
    if heads == 2:
        _head(d, pts[0], body[0], hs, WHITE, 2*SS); _head(d, pts[0], body[0], hs, col)
    elif dot:
        r0 = lw*SS*1.6
        d.ellipse([a[0]-r0-2*SS, a[1]-r0-2*SS, a[0]+r0+2*SS, a[1]+r0+2*SS], fill=WHITE)
        d.ellipse([a[0]-r0, a[1]-r0, a[0]+r0, a[1]+r0], fill=col)


def draw_markers(d, items, P, R, SS=SS, badges=None):
    """d: ImageDraw on the SS-scaled overlay. P(x, y, panel) -> overlay coords. Returns badges still to draw."""
    lw = max(3, R//5)
    fp = ImageFont.truetype(FB, int(max(14, R*0.95)*SS))
    badges = [] if badges is None else badges
    for it in items:
        if it[0] not in ('a', 'v'): continue
        x1, y1, x2, y2 = it[1:5]; bend = it[5] if len(it) > 5 else (0.15 if it[0] == 'a' else 0.3)
        heads = it[6] if len(it) > 6 else 1; pn = it[7] if len(it) > 7 else 0
        _arrow(d, P(x1, y1, pn), P(x2, y2, pn), bend, heads, GRN if it[0] == 'a' else ORG, lw, SS, it[0] == 'a')
    for it in items:
        if it[0] != 'c': continue
        n, cx0, cy0, rad = it[1:5]; dx, dy = (it[5], it[6]) if len(it) > 6 else (0, -1); pn = it[7] if len(it) > 7 else 0
        px, py = P(cx0, cy0, pn); rr = rad*SS
        d.ellipse([px-rr, py-rr, px+rr, py+rr], outline=RED, width=lw*SS)
        k = math.hypot(dx, dy) or 1
        if n is not None: badges.append((n, px+dx/k*rr, py+dy/k*rr))
    for it in items:
        if it[0] != 't': continue
        txt, x, y = it[1:4]; pn = it[4] if len(it) > 4 else 0
        cx, cy = P(x, y, pn); bb = d.textbbox((0, 0), txt, font=fp); tw, th = bb[2]-bb[0], bb[3]-bb[1]
        padx, pady = 10*SS, 6*SS
        box = [cx-tw/2-padx, cy-th/2-pady, cx+tw/2+padx, cy+th/2+pady]
        d.rounded_rectangle([box[0]-2*SS, box[1]-2*SS, box[2]+2*SS, box[3]+2*SS], radius=(th/2+pady+2*SS), fill=WHITE)
        d.rounded_rectangle(box, radius=(th/2+pady), fill=PUR)
        d.text((cx-(bb[0]+bb[2])/2, cy-(bb[1]+bb[3])/2), txt, font=fp, fill=WHITE)
    return badges


def draw_badges(d, badges, R, SS=SS):
    f = ImageFont.truetype(FB, int(R*1.15*SS))
    for n, cx, cy in badges:
        d.ellipse([cx-R*SS, cy-R*SS, cx+R*SS, cy+R*SS], fill=RED, outline=WHITE, width=2*SS)
        bb = d.textbbox((0, 0), str(n), font=f)
        d.text((cx-(bb[0]+bb[2])/2, cy-(bb[1]+bb[3])/2), str(n), font=f, fill=WHITE)


def mark(src, dst, items, R=None):
    im = Image.open(src).convert('RGB'); W, H = im.size
    R = R or int(min(max(W*0.016, 11), 26))
    ov = Image.new('RGBA', (W*SS, H*SS), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    b = draw_markers(d, items, lambda x, y, pn=0: (x*SS, y*SS), R)
    draw_badges(d, b, R)
    out = Image.alpha_composite(im.convert('RGBA'), ov.resize((W, H), Image.LANCZOS)).convert('RGB')
    os.makedirs(os.path.dirname(dst) or '.', exist_ok=True)
    out.save(dst, optimize=True)
    return out.size

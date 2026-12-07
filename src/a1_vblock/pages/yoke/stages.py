"""Yoke stage diagrams. Prism renderer for front-plane profiles with holes, extruded z -10..10.
Writes images/yk_stage_N.png, images/yk_pic_N.png, images/yk_build.png."""
import math, cairosvg, os
from PIL import Image
os.makedirs('images', exist_ok=True)
INK = '#1a1a1a'; RED = '#b3261e'; GRN = '#03893d'; GRAY = '#555'
T0, T1 = -10, 10

def arc(r, a0, a1, n=None):
    n = n or max(4, int(abs(a1 - a0) / 6))
    return [(r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def farc(cx, cy, r, a0, a1, n=8):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def circ(r, cx=0, cy=0): return [(cx + x, cy + y) for x, y in arc(r, 0, 360, 72)[:-1]]
def area(P): return sum(P[i][0]*P[(i+1) % len(P)][1] - P[(i+1) % len(P)][0]*P[i][1] for i in range(len(P))) / 2
def ccw(P): return P if area(P) > 0 else P[::-1]
def cw(P): return P if area(P) < 0 else P[::-1]
def dedup(P):
    Q = []
    for p in P:
        if not Q or math.hypot(p[0]-Q[-1][0], p[1]-Q[-1][1]) > 1e-6: Q.append(p)
    if math.hypot(Q[0][0]-Q[-1][0], Q[0][1]-Q[-1][1]) < 1e-6: Q.pop()
    return Q

YT = math.degrees(math.asin(12 / 36))      # angle from vertical where the tab side meets R36
def yoke(feet=0, tab=False, fil=False):
    """Profile after the slot cut. feet: 0, 1 (right), 2 (both)."""
    P = [(-40, -36)]
    if feet == 2: P += [(-24, -36), (-24, -24), (-30, -24)]
    else: P += [(-30, -36)]
    P += [(-30, 0), (-24, 0)] + arc(24, 180, 0) + [(24, 0), (30, 0)]
    if feet >= 1: P += [(30, -24), (24, -24), (24, -36)]
    else: P += [(30, -36)]
    P += [(40, -36), (40, 0)]
    if fil:
        xc = math.sqrt(40**2 - 16)                       # fillet centre on the shoulder, R4
        P += [(xc, 0)] + farc(xc, 4, 4, 270, 180 + math.degrees(math.atan2(4, xc)), 6)
        a_s = math.degrees(math.atan2(4, xc))
    else:
        P += [(36, 0)]; a_s = 0
    yc = math.sqrt(40**2 - 16**2)
    a_t = math.degrees(math.atan2(yc, 16))
    if tab:
        if fil:
            P += arc(36, a_s, a_t) + farc(16, yc, 4, 180 + a_t, 180, 6) + [(12, 44), (-12, 44)] + farc(-16, yc, 4, 0, -a_t, 6)
            P += arc(36, 180 - a_t, 180 - a_s)
        else:
            P += arc(36, a_s, 90 - YT) + [(12, 44), (-12, 44)] + arc(36, 90 + YT, 180)
    else:
        P += arc(36, a_s, 180 - a_s)
    if fil:
        P += farc(-xc, 4, 4, -math.degrees(math.atan2(4, xc)), -90, 6)
    else:
        P += [(-36, 0)]
    P += [(-40, 0)]
    return [ccw(dedup(P))]

BASE = [(-40, -36), (40, -36), (40, 0), (36, 0)] + arc(36, 0, 180) + [(-36, 0), (-40, 0)]
S1 = [circ(36)]
S2 = [ccw(dedup(BASE))]
S3 = [ccw(dedup(BASE)), cw(circ(24))]

E = (0.62, 0.52, 1.0); n = math.sqrt(sum(c * c for c in E)); E = tuple(c / n for c in E)
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def nrm(v): l = math.sqrt(sum(c*c for c in v)); return tuple(c/l for c in v)
RT = nrm(cross((0, 1, 0), E)); UP = cross(E, RT)
L = nrm((0.35, 0.8, 0.55))
def proj(p): return (sum(p[i]*RT[i] for i in range(3)), -sum(p[i]*UP[i] for i in range(3)))
def dot(a, b): return sum(a[i]*b[i] for i in range(3))
def shade(nn):
    k = 0.55 + 0.45 * max(0, dot(nn, L)); v = int(150 + 95 * k * 0.85); return f'rgb({v},{v},{min(255, v+4)})'

def solid(loops, ox, oy, sc, z0=T0, z1=T1, fill=None, op=1.0, stroke=INK, lw=1.3):
    """Painter-sorted side walls with crease and silhouette lines, then the front cap with even-odd holes."""
    Q = lambda p: f'{ox+proj(p)[0]*sc:.1f},{oy+proj(p)[1]*sc:.1f}'
    sides = []
    for P in loops:
        m = len(P)
        nr = []
        for i in range(m):
            a, b = P[i], P[(i+1) % m]
            nr.append(nrm((b[1]-a[1], -(b[0]-a[0]), 0)))   # outward for ccw outer, cw holes
        for i in range(m):
            a, b = P[i], P[(i+1) % m]
            if dot(nr[i], E) <= 1e-6: continue
            prv, nxt = nr[i-1], nr[(i+1) % m]
            def edge_needed(nn):
                vis = dot(nn, E) > 1e-6
                return (not vis) or dot(nn, nr[i]) < math.cos(math.radians(25))
            lines = [((a[0], a[1], z0), (b[0], b[1], z0))]
            if edge_needed(prv): lines.append(((a[0], a[1], z0), (a[0], a[1], z1)))
            if edge_needed(nxt): lines.append(((b[0], b[1], z0), (b[0], b[1], z1)))
            depth = dot(((a[0]+b[0])/2, (a[1]+b[1])/2, (z0+z1)/2), E)
            sides.append((depth, [(a[0], a[1], z1), (b[0], b[1], z1), (b[0], b[1], z0), (a[0], a[1], z0)], nr[i], lines))
    sides.sort(key=lambda s: s[0])
    out = []
    for _, pts, nn, lines in sides:
        f = fill or shade(nn)
        out.append(f'<polygon points="{" ".join(Q(p) for p in pts)}" fill="{f}" fill-opacity="{op}" stroke="{'none' if op<1 else f}" stroke-width="0.6"/>')
        for p0, p1 in lines:
            out.append(f'<line x1="{Q(p0).split(",")[0]}" y1="{Q(p0).split(",")[1]}" x2="{Q(p1).split(",")[0]}" y2="{Q(p1).split(",")[1]}" stroke="{stroke}" stroke-width="{lw}" stroke-linecap="round"/>')
    d = ' '.join('M ' + ' L '.join(Q((x, y, z1)) for x, y in P) + ' Z' for P in loops)
    out.append(f'<path d="{d}" fill="{fill or shade((0,0,1))}" fill-opacity="{op}" fill-rule="evenodd" stroke="{stroke}" stroke-width="{lw}" stroke-linejoin="round"/>')
    return out

def hole_top(ox, oy, sc, r, y=44, col=INK, fill='#3a3d42', z0=0, x0=0):
    pts = [(x0 + r*math.cos(t), y, z0 + r*math.sin(t)) for t in [i*2*math.pi/48 for i in range(48)]]
    q = ' '.join(f'{ox+proj(p)[0]*sc:.1f},{oy+proj(p)[1]*sc:.1f}' for p in pts)
    return f'<polygon points="{q}" fill="{fill}" stroke="{col}" stroke-width="1.2"/>'

def tool(loops, col, ox, oy, sc):
    return solid(loops, ox, oy, sc, -13, 13, fill=col, op=0.28, stroke=col, lw=1.4)

def bbox(loops):
    pts = [proj((x, y, z)) for P in loops for x, y in P for z in (-13, 13)]
    return min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)
FRAME = bbox([rect(-42, -62, 42, 46)])
def picture(loops, tl=None, col=RED, W=420, H=200, sc=1.55, hole=False):
    x0, y0, x1, y1 = FRAME
    ox = W/2 - (x0+x1)/2*sc; oy = H/2 - (y0+y1)/2*sc
    o = solid(loops, ox, oy, sc)
    if hole:
        o.append(hole_top(ox, oy, sc, 5.5)); o.append(hole_top(ox, oy, sc, 4.25, fill='#202226'))
    if tl: o += tool(tl, col, ox, oy, sc)
    return o

FONT = "font-family='Roboto, Arial, sans-serif'"
def text(x, y, s, sz, col=INK, w='normal', anchor='start'):
    return f"<text x='{x}' y='{y}' {FONT} font-size='{sz}' font-weight='{w}' fill='{col}' text-anchor='{anchor}'>{s}</text>"
def row(n, sign, title, sub, pic, done=None):
    W, H = 940, 200
    o = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><rect width='{W}' height='{H}' fill='white'/>"]
    if done:
        o.append(text(20, 86, 'Done', 34, INK, 'bold')); o.append(text(20, 122, title, 20, INK, 'bold'))
        o.append(f"<rect x='20' y='138' width='100' height='26' rx='13' fill='#5b6470'/>" + text(70, 156, 'AISI 304', 14, 'white', 'bold', 'middle'))
        o.append(text(132, 157, done, 17, GRAY))
    else:
        col = {'+': GRN, '−': RED}.get(sign, '#1f5fbf')
        o.append(text(20, 92, str(n), 48, INK, 'bold')); o.append(text(64, 92, sign, 40, col, 'bold'))
        o.append(text(110, 82, title, 22, INK, 'bold'))
        words = sub.split(); l1, l2 = '', ''
        for w_ in words:
            if len(l1) + len(w_) < 34 and not l2: l1 += (' ' if l1 else '') + w_
            else: l2 += (' ' if l2 else '') + w_
        o.append(text(110, 110, l1, 15, GRAY)); o.append(text(110, 130, l2, 15, GRAY))
    o.append("<g transform='translate(470,0)'>" + ''.join(pic) + '</g></svg>')
    return ''.join(o)
def pic_only(pic): return "<svg xmlns='http://www.w3.org/2000/svg' width='420' height='200'><rect width='420' height='200' fill='white'/>" + ''.join(pic) + '</svg>'
def png(svg, path, scale=2): cairosvg.svg2png(bytestring=svg.encode(), write_to=path, scale=scale)

TAB = [rect(-12, 26, 12, 44)]
STAGES = [  # n, sign, title, subtitle, before-picture, after-picture
    (1, '+', 'Ring blank', 'Circle Ø72 as R36, Mid Plane = "YokeThickness"', picture(S1), picture(S1)),
    (2, '+', 'Base', 'Corner rectangle 80 × 36, top edge midpoint on the origin', picture(S1, [ccw(rect(-40, -36, 40, 0))], GRN), picture(S2)),
    (3, '−', 'Bore', 'Circle Ø48 as R24, Through All, Both', picture(S2, [ccw(circ(24))]), picture(S3)),
    (4, '−', 'Slot', 'Center rectangle 60 × 60 on the origin, Through All, Both', picture(S3, [ccw(rect(-30, -60, 30, 0))]), picture(yoke(0))),
    (5, '+', 'Right foot', 'Corner rectangle 16 × 12 snapped to the part corner', picture(yoke(0), [ccw(rect(24, -36, 40, -24))], GRN), picture(yoke(1))),
    (6, '+', 'Mirror the foot', 'Mirror about the Right Plane', picture(yoke(1), [ccw(rect(-40, -36, -24, -24))], GRN), picture(yoke(2))),
    (7, '+', 'Top tab', 'Rectangle 24 wide, top edge 80 above the base', picture(yoke(2), TAB, GRN), picture(yoke(2, True))),
    (8, '+', 'Fillets', '4X R4 where the tab and the feet meet the ring', picture(yoke(2, True, True)), picture(yoke(2, True, True))),
    (9, '−', 'Tapped hole', 'Hole Wizard, M10 × 1.25 through, countersink Ø11 × 90°', picture(yoke(2, True, True), hole=True), picture(yoke(2, True, True), hole=True)),
]
if __name__ == '__main__':
    rows = []
    for n, s, ti, su, before, after in STAGES:
        png(row(n, s, ti, su, before), f'images/yk_stage_{n}.png'); rows.append(f'images/yk_stage_{n}.png')
        png(pic_only(after), f'images/yk_pic_{n}.png')
    png(row(0, '', 'Yoke', '', picture(yoke(2, True, True), hole=True), done='343.94 g'), 'images/yk_stage_done.png'); rows.append('images/yk_stage_done.png')
    ims = [Image.open(r) for r in rows]
    W = ims[0].width; H = sum(i.height for i in ims) + 2 * (len(ims) - 1)
    big = Image.new('RGB', (W, H), (226, 228, 232)); y = 0
    for i in ims: big.paste(i, (0, y)); y += i.height + 2
    big.save('images/yk_build.png', optimize=True); print(big.size)

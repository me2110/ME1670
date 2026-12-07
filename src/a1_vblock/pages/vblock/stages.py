"""V-block stage diagrams (Boolean build), ME1670 stage-diagram look.
Prism renderer: a front-plane profile extruded along Z (-50..50), orthographic view, Lambert gray.
Writes images/vb_stage_N.png (labeled rows), images/vb_pic_N.png (picture only), images/vb_build.png."""
import math, cairosvg, os
from PIL import Image
os.makedirs('images', exist_ok=True)
INK = '#1a1a1a'; RED = '#b3261e'; GRN = '#03893d'; GRAY = '#555'
t = math.tan(math.radians(40)); fb = 20 - 20 * t   # flat half width at V bottom

def outline(vtop, vbot, nr, nl):
    P = [(-30, -30)]
    if vbot: P += [(-20, -30), (-fb, -10), (fb, -10), (20, -30)]
    P += [(30, -30)]
    if nr: P += [(30, -6), (24, -6), (24, 6), (30, 6)]
    P += [(30, 30)]
    if vtop: P += [(20, 30), (fb, 10), (-fb, 10), (-20, 30)]
    P += [(-30, 30)]
    if nl: P += [(-30, 6), (-24, 6), (-24, -6), (-30, -6)]
    return P

E = (0.62, 0.52, 1.0); n = math.sqrt(sum(c * c for c in E)); E = tuple(c / n for c in E)
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def nrm(v): l = math.sqrt(sum(c*c for c in v)); return tuple(c/l for c in v)
RT = nrm(cross((0, 1, 0), E)); UP = cross(E, RT)
L = nrm((0.35, 0.8, 0.55))
def proj(p): return (sum(p[i]*RT[i] for i in range(3)), -sum(p[i]*UP[i] for i in range(3)))
def dot(a, b): return sum(a[i]*b[i] for i in range(3))

def faces(P, z0=-50, z1=50):
    F = []
    area = sum(P[i][0]*P[(i+1) % len(P)][1] - P[(i+1) % len(P)][0]*P[i][1] for i in range(len(P)))
    s = 1 if area > 0 else -1
    for i in range(len(P)):
        a, b = P[i], P[(i+1) % len(P)]
        nn = nrm((s*(b[1]-a[1]), -s*(b[0]-a[0]), 0))
        F.append(([(a[0], a[1], z1), (b[0], b[1], z1), (b[0], b[1], z0), (a[0], a[1], z0)], nn))
    F.append(([(x, y, z1) for x, y in P], (0, 0, 1)))
    F.append(([(x, y, z0) for x, y in P], (0, 0, -1)))
    return F

def shade(nn):
    k = 0.55 + 0.45 * max(0, dot(nn, L))
    v = int(150 + 95 * k * 0.85); return f'rgb({v},{v},{min(255, v+4)})'

def svg_prism(P, ox, oy, sc, tool=None, out=None):
    out = out if out is not None else []
    vis = [f for f in faces(P) if dot(f[1], E) > 1e-6]
    caps = [f for f in vis if abs(f[1][2]) > 0.5]; sides = [f for f in vis if abs(f[1][2]) <= 0.5]
    sides.sort(key=lambda f: sum(dot(p, E) for p in f[0]) / 4)
    for pts, nn in sides + caps:
        q = ' '.join(f'{ox+proj(p)[0]*sc:.1f},{oy+proj(p)[1]*sc:.1f}' for p in pts)
        out.append(f'<polygon points="{q}" fill="{shade(nn)}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>')
    if tool:
        for TP in tool:
            tv = [f for f in faces(TP, -56, 56) if dot(f[1], E) > 1e-6]
            tv.sort(key=lambda f: sum(dot(p, E) for p in f[0]) / len(f[0]))
            for pts, nn in tv:
                q = ' '.join(f'{ox+proj(p)[0]*sc:.1f},{oy+proj(p)[1]*sc:.1f}' for p in pts)
                out.append(f'<polygon points="{q}" fill="{RED}" fill-opacity="0.28" stroke="{RED}" stroke-width="1.4" stroke-linejoin="round"/>')
    return out

VT = [(-20, 34), (20, 34), (20, 30), (fb, 10), (-fb, 10), (-20, 30)]
VTOOL = [(-22, 42), (22, 42), (20, 30), (fb, 10), (-fb, 10), (-20, 30)]
def mirY(Q): return [(x, -y) for x, y in reversed(Q)]
NTOOL = [(24, -6), (36, -6), (36, 6), (24, 6)]
def mirX(Q): return [(-x, y) for x, y in reversed(Q)]

STAGES = [  # n, sign, title, subtitle, profile, tool
    (1, '+', 'Block', 'Center rectangle 60 × 60, extruded Mid Plane 100', outline(0, 0, 0, 0), None),
    (2, '−', 'V-groove', 'Sketch on Front, Extruded Cut Through All, Both', outline(0, 0, 0, 0), [VTOOL]),
    (3, '−', 'Mirror the V-groove', 'Mirror about the Top Plane', outline(1, 0, 0, 0), [mirY(VTOOL)]),
    (4, '−', 'Side groove', '12 × 12 square on the edge, Through All, Both', outline(1, 1, 0, 0), [NTOOL]),
    (5, '−', 'Mirror the side groove', 'Mirror about the Right Plane', outline(1, 1, 1, 0), [mirX(NTOOL)]),
]
FINAL = outline(1, 1, 1, 1)

def bbox(P):
    pts = [proj((x, y, z)) for x, y in P for z in (-56, 56)]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)

def picture(P, tool, W=420, H=200, sc=1.32):
    x0, y0, x1, y1 = bbox(P + ([p for T in tool for p in T] if tool else []))
    ox = W/2 - (x0+x1)/2*sc; oy = H/2 - (y0+y1)/2*sc
    return svg_prism(P, ox, oy, sc, tool)

FONT = "font-family='Roboto, Arial, sans-serif'"
def text(x, y, s, sz, col=INK, w='normal', anchor='start'):
    return f"<text x='{x}' y='{y}' {FONT} font-size='{sz}' font-weight='{w}' fill='{col}' text-anchor='{anchor}'>{s}</text>"

def row(n, sign, title, sub, P, tool, done=None):
    W, H = 940, 200
    o = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><rect width='{W}' height='{H}' fill='white'/>"]
    if done:
        o.append(text(20, 86, 'Done', 34, INK, 'bold'))
        o.append(text(20, 122, title, 20, INK, 'bold'))
        o.append(f"<rect x='20' y='138' width='110' height='26' rx='13' fill='#5b6470'/>" + text(75, 156, 'AISI 1020', 14, 'white', 'bold', 'middle'))
        o.append(text(142, 157, done, 17, GRAY))
    else:
        col = GRN if sign == '+' else RED
        o.append(text(20, 92, str(n), 48, INK, 'bold'))
        o.append(text(64, 92, sign, 40, col, 'bold'))
        o.append(text(110, 82, title, 22, INK, 'bold'))
        words = sub.split(); l1, l2 = '', ''
        for w_ in words:
            if len(l1) + len(w_) < 34 and not l2: l1 += (' ' if l1 else '') + w_
            else: l2 += (' ' if l2 else '') + w_
        o.append(text(110, 110, l1, 15, GRAY)); o.append(text(110, 130, l2, 15, GRAY))
    pic = picture(P, tool)
    o.append(f"<g transform='translate(470,0)'>" + ''.join(pic) + '</g>')
    o.append('</svg>')
    return ''.join(o)

def pic_only(P, tool):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='420' height='200'><rect width='420' height='200' fill='white'/>" + ''.join(picture(P, tool)) + '</svg>'

def png(svg, path, scale=2):
    cairosvg.svg2png(bytestring=svg.encode(), write_to=path, scale=scale)

rows = []
for n, s, ti, su, P, T in STAGES:
    png(row(n, s, ti, su, P, T), f'images/vb_stage_{n}.png'); rows.append(f'images/vb_stage_{n}.png')
    # result picture = the solid after the step
    after = {1: outline(0,0,0,0), 2: outline(1,0,0,0), 3: outline(1,1,0,0), 4: outline(1,1,1,0), 5: FINAL}[n]
    png(pic_only(after, None), f'images/vb_pic_{n}.png')
png(row(0, '', 'V-Block', '', FINAL, None, done='1996.55 g'), 'images/vb_stage_done.png'); rows.append('images/vb_stage_done.png')
ims = [Image.open(r) for r in rows]
W = ims[0].width; H = sum(i.height for i in ims) + 2 * (len(ims) - 1)
big = Image.new('RGB', (W, H), (226, 228, 232)); y = 0
for i in ims: big.paste(i, (0, y)); y += i.height + 2
big.save('images/vb_build.png', optimize=True)
print(big.size)

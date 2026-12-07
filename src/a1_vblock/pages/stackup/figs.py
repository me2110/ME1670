"""Yoke on V-block stack-up figures. Writes images/stk_*.png (940 wide).
Assembly coordinates in mm: yoke bore center at (0, 0), y up. The block sits between the legs with
its slot bottom on the foot bottom (y = -36), the lowest the yoke can ride."""
import math, sys, cairosvg
sys.path.insert(0, '../ykp')
from stages import yoke as yoke_profile
INK = '#1a1a1a'; BLUE = '#1f5fbf'; GRAY = '#5b6470'; RED = '#b3261e'; GRN = '#03893d'; NAVY = '#003057'
YF = '#dbe6f6'; BF = '#d9dadc'; BS = '#6b7079'
F = "font-family='Roboto, Arial, sans-serif'"
FITN = {'A': '1', 'B': '2', 'C': '3', 'D': '4'}
EX = 25                                     # tolerance exaggeration in the zoom panels
NOM = dict(W=60, H=60, h=12, loc=24, d=6)   # block: width, height, slot height, slot location from bottom, slot depth
YNOM = dict(G=60, g=48, f=12, S=36)         # yoke: between legs, between foot tips, foot height, foot bottom to shoulder

class Fig:
    def __init__(s, w, h):
        s.w, s.h = w, h
        s.o = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><rect width='{w}' height='{h}' fill='white'/>"]
    def T(s, x, y, t, sz=15, col=INK, w='normal', a='middle'):
        s.o.append(f"<text x='{x:.1f}' y='{y:.1f}' {F} font-size='{sz}' font-weight='{w}' fill='{col}' text-anchor='{a}'>{t}</text>")
    def L(s, x0, y0, x1, y1, col=INK, w=1.2, extra=''):
        s.o.append(f"<line x1='{x0:.1f}' y1='{y0:.1f}' x2='{x1:.1f}' y2='{y1:.1f}' stroke='{col}' stroke-width='{w}' {extra}/>")
    def poly(s, pts, fill, stroke, w=1.6, op=1, clip=''):
        q = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        s.o.append(f"<polygon points='{q}' fill='{fill}' fill-opacity='{op}' stroke='{stroke}' stroke-width='{w}' stroke-linejoin='round' {clip}/>")
    def rect(s, x0, y0, x1, y1, fill, op=1, stroke='none', clip=''):
        x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1))
        s.o.append(f"<rect x='{x0:.1f}' y='{y0:.1f}' width='{x1-x0:.1f}' height='{y1-y0:.1f}' fill='{fill}' fill-opacity='{op}' stroke='{stroke}' {clip}/>")
    def head(s, x, y, ang, col, n=8):
        a, b = ang + math.radians(155), ang - math.radians(155)
        s.o.append(f"<polygon points='{x:.1f},{y:.1f} {x+n*math.cos(a):.1f},{y+n*math.sin(a):.1f} {x+n*math.cos(b):.1f},{y+n*math.sin(b):.1f}' fill='{col}'/>")
    def dim(s, p0, p1, t, col=GRAY, sz=13, tw=None, off=(0, 0)):
        (x0, y0), (x1, y1) = p0, p1; ang = math.atan2(y1 - y0, x1 - x0)
        s.L(x0, y0, x1, y1, col, 1); s.head(x0, y0, ang + math.pi, col); s.head(x1, y1, ang, col)
        mx, my = (x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1]; tw = tw or 9 + 7.5 * len(t)
        s.o.append(f"<rect x='{mx-tw/2:.1f}' y='{my-10:.1f}' width='{tw:.1f}' height='18' fill='white'/>"); s.T(mx, my + 5, t, sz, col, 'bold')
    def letter(s, x, y, k, col=NAVY, r=12):
        k = FITN.get(k, k)
        s.o.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r}' fill='{col}'/>"); s.T(x, y + 5, k, 14, 'white', 'bold')
    def datum(s, x, y, k, dx, dy, lx, ly, col=INK):
        """ASME Y14.5 datum feature symbol: triangle on the face at (x, y), pointing out along (dx, dy), leader to a boxed letter at (lx, ly)."""
        px, py = -dy, dx; t = 7; hgt = 8
        ax, ay = x + dx * hgt, y + dy * hgt
        s.o.append(f"<polygon points='{x + px * t:.1f},{y + py * t:.1f} {x - px * t:.1f},{y - py * t:.1f} {ax:.1f},{ay:.1f}' fill='{col}'/>")
        s.L(ax, ay, lx, ly, col, 1.3)
        s.o.append(f"<rect x='{lx - 12:.1f}' y='{ly - 12:.1f}' width='24' height='24' fill='white' stroke='{col}' stroke-width='1.6'/>")
        s.T(lx, ly + 6, k, 16, col, 'bold')
    def circ(s, x, y, k, col, r=10):
        """Y14.5 material condition symbol: a circled M or L."""
        s.o.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r}' fill='white' stroke='{col}' stroke-width='1.6'/>"); s.T(x, y + 5, k, 13, col, 'bold')
    def pill(s, x, y, t, col, w=None, sz=13):
        w = w or 14 + 7.6 * len(t)
        s.o.append(f"<rect x='{x-w/2:.1f}' y='{y-11:.1f}' width='{w:.1f}' height='22' rx='11' fill='{col}'/>"); s.T(x, y + 5, t, sz, 'white', 'bold')
    def clip(s, cid, x0, y0, x1, y1):
        s.o.append(f"<clipPath id='{cid}'><rect x='{x0}' y='{y0}' width='{x1-x0}' height='{y1-y0}'/></clipPath>")
        return f"clip-path='url(#{cid})'"
    def save(s, name):
        s.o.append('</svg>'); cairosvg.svg2png(bytestring=''.join(s.o).encode(), write_to=f'images/{name}.png', output_width=s.w * 2)

def block(W, H, h, loc, d):
    """Block profile in assembly coordinates: centered on x = 0, slot bottom at y = -36."""
    top = -36 + (H - loc); bot = top - H; sb, st = -36, -36 + h; fl = W / 2 - d
    VO, VD = 20, 20; VF = VO - VD / math.tan(math.radians(50))
    R = [(VO, top), (W/2, top), (W/2, st), (fl, st), (fl, sb), (W/2, sb), (W/2, bot), (VO, bot), (VF, bot + VD)]
    L = [(-x, y) for x, y in reversed(R)]
    return [(VF, top - VD)] + R + L + [(-VF, top - VD)]

def yoke_local(G, g, f, S):
    """Lower yoke (legs, feet, shoulders) for the zoom panels, foot bottom at y = -36."""
    ys = -36 + S; yt = -36 + f
    R = [(24, ys), (G/2, ys), (G/2, yt), (g/2, yt), (g/2, -36), (40, -36), (40, ys + 30)]
    bore = [(24 * math.cos(math.radians(a)), ys + 24 * math.sin(math.radians(a))) for a in range(180, -1, -6)]
    return [(-x, y) for x, y in reversed(R)] + bore[1:-1] + R

def ex(v, nom): return nom + EX * (v - nom)

def zoom(fg, ox, oy, s, blk, yk, cid, title, tcol, tags):
    """Right half of the fit, exaggerated EX times. blk and yk are actual values; tags: {fit: (text, color)}."""
    x0m, x1m, y0m, y1m = 12, 44, -50, 7
    X = lambda x: ox + (x - x0m) * s; Y = lambda y: oy - (y - y1m) * s
    c = fg.clip(cid, X(x0m), Y(y1m), X(x1m), Y(y0m))
    b = {k: ex(v, NOM[k]) for k, v in blk.items()}; y = {k: ex(v, YNOM[k]) for k, v in yk.items()}
    fg.poly([(X(p), Y(q)) for p, q in yoke_local(**y)], YF, BLUE, 1.8, 1, c)
    fg.poly([(X(p), Y(q)) for p, q in block(**b)], BF, BS, 1.6, .82, c)
    # the four fits, each a strip between the faces that meet: red where they overlap, green where they clear
    top = -36 + (b['H'] - b['loc']); st = -36 + b['h']; fl = b['W'] / 2 - b['d']
    ys = -36 + y['S']; yt = -36 + y['f']
    strips = {'A': ((b['W']/2, st), (y['G']/2, min(top, ys))),
              'B': ((fl, -36), (y['g']/2, yt if fl > y['g']/2 else min(st, yt))),
              'C': ((max(fl, y['g']/2), st), (min(b['W']/2, y['G']/2), yt)),
              'D': ((24, top), (min(b['W']/2, y['G']/2), ys))}
    for k, ((ax, ay), (bx, by)) in strips.items():
        txt, col = tags[k]
        fg.rect(X(ax), Y(ay), X(bx), Y(by), col, .9, clip=c)
    fg.o.append(f"<rect x='{X(x0m)}' y='{Y(y1m)}' width='{(x1m-x0m)*s}' height='{(y1m-y0m)*s}' fill='none' stroke='{LINE}' stroke-width='1'/>")
    # labels outside the panel, with a leader to each strip
    lx = X(x1m) + 18
    spots = {'A': (b['W']/2, (st + min(top, ys)) / 2), 'B': (fl, -30), 'C': (27, st), 'D': (27.5, top)}
    rows = {'D': -2, 'A': -14, 'C': -24, 'B': -33}
    for k, (px, py) in spots.items():
        ly = Y(rows[k]); txt, col = tags[k]
        fg.L(X(px) + 3, Y(py), lx - 12, ly, GRAY, 1)
        fg.letter(lx, ly, k); fg.T(lx + 18, ly + 5, txt, 14, col, 'bold', 'start')
    fg.T(ox + (x1m - x0m) * s / 2 + 40, oy - 16, title, 16, tcol, 'bold')

LINE = '#c9d2dc'

def overview():
    fg = Fig(940, 500); s = 3.6; ox, oy = 250, 210
    X = lambda x: ox + x * s; Y = lambda y: oy - y * s
    fg.poly([(X(p), Y(q)) for p, q in yoke_profile(2, True, True)[0]], YF, BLUE, 2)
    fg.poly([(X(p), Y(q)) for p, q in block(**NOM)], BF, BS, 1.8, .9)
    fg.T(X(0), Y(-26), 'V-block', 15, BS, 'bold'); fg.T(X(0), Y(30), 'Yoke', 15, BLUE, 'bold')
    fg.T(X(0), Y(-66), 'Front view. The yoke slides on along the block, feet in the side slots.', 14, GRAY)
    fg.o.append(f"<rect x='{X(12)}' y='{Y(7)}' width='{32*s}' height='{57*s}' fill='none' stroke='{RED}' stroke-width='1.6' stroke-dasharray='6 4'/>")
    # zoom at the right: nominal, every fit line to line
    s2 = 7.0; zx, zy = 560, 40
    Z = lambda x: zx + (x - 12) * s2; W_ = lambda y: zy - (y - 7) * s2
    c = fg.clip('ov', Z(12), W_(7), Z(44), W_(-50))
    fg.poly([(Z(p), W_(q)) for p, q in yoke_local(**YNOM)], YF, BLUE, 1.8, 1, c)
    fg.poly([(Z(p), W_(q)) for p, q in block(**NOM)], BF, BS, 1.6, .82, c)
    fg.o.append(f"<rect x='{Z(12)}' y='{W_(7)}' width='{32*s2}' height='{57*s2}' fill='none' stroke='{RED}' stroke-width='1.6' stroke-dasharray='6 4'/>")
    fg.L(X(44), Y(7), Z(12), W_(7), RED, 1, "stroke-dasharray='6 4'"); fg.L(X(44), Y(-50), Z(12), W_(-50), RED, 1, "stroke-dasharray='6 4'")
    for k, (px, py) in {'A': (30, -10), 'B': (24, -30), 'C': (27, -24), 'D': (27, 0)}.items():
        fg.letter(Z(px) + {'A': 14, 'B': -16, 'C': 0, 'D': 0}[k], W_(py) + {'A': 0, 'B': 0, 'C': 14, 'D': -14}[k], k)
    fg.T(Z(28), W_(-50) + 26, 'Nominal: every fit is line to line', 15, INK, 'bold')
    fg.save('stk_overview')

def chains():
    """The yoke and the block apart, each with the dimensions that set the four fits."""
    fg = Fig(940, 430); s = 3.9
    yx, yy = 260, 70; X = lambda x: yx + x * s; Y = lambda y: yy - (y - 44) * s
    fg.poly([(X(p), Y(q)) for p, q in yoke_profile(2, True, True)[0]], YF, BLUE, 2)
    fg.dim((X(-30), Y(-10)), (X(30), Y(-10)), '60', BLUE); fg.letter(X(12), Y(-10) - 24, 'A', r=10)
    fg.dim((X(-24), Y(-31)), (X(24), Y(-31)), '48', BLUE); fg.letter(X(12), Y(-31) - 22, 'B', r=10)
    fg.L(X(40) + 3, Y(-24), X(48), Y(-24), BLUE, .8); fg.L(X(40) + 3, Y(-36), X(48), Y(-36), BLUE, .8)
    fg.dim((X(46), Y(-24)), (X(46), Y(-36)), '12', BLUE, tw=24, off=(20, 0)); fg.letter(X(46) + 44, Y(-30), 'C', r=10); fg.letter(X(46) + 68, Y(-30), 'D', r=10)
    fg.L(X(-24), Y(0), X(-50), Y(0), BLUE, .8); fg.L(X(-40) - 3, Y(-36), X(-50), Y(-36), BLUE, .8)
    fg.dim((X(-48), Y(0)), (X(-48), Y(-36)), '36', BLUE, tw=24); fg.letter(X(-48) - 26, Y(-18), 'D', r=10)
    fg.T(X(0), Y(-36) + 40, 'Yoke, every dimension ±0.1', 16, BLUE, 'bold')
    bx, by = 680, 70; P = lambda x: bx + x * s; Q = lambda y: by - (y - 0) * s
    fg.poly([(P(p), Q(q)) for p, q in block(**NOM)], BF, BS, 1.8)
    fg.L(P(-30), Q(-60) + 3, P(-30), Q(-60) + 26, BS, .8); fg.L(P(30), Q(-60) + 3, P(30), Q(-60) + 26, BS, .8)
    fg.dim((P(-30), Q(-60) + 22), (P(30), Q(-60) + 22), '60', BS); fg.letter(P(12), Q(-60) + 46, 'A', r=10)
    fg.L(P(-30) - 3, Q(0), P(-30) - 26, Q(0), BS, .8); fg.L(P(-30) - 3, Q(-60), P(-30) - 26, Q(-60), BS, .8)
    fg.dim((P(-30) - 22, Q(0)), (P(-30) - 22, Q(-60)), '60', BS, tw=24); fg.letter(P(-30) - 46, Q(-30) - 34, 'D', r=10)
    fg.L(P(30) + 3, Q(-24), P(30) + 30, Q(-24), BS, .8); fg.L(P(30) + 3, Q(-36), P(30) + 30, Q(-36), BS, .8); fg.L(P(30) + 3, Q(-60), P(30) + 30, Q(-60), BS, .8)
    fg.dim((P(30) + 26, Q(-24)), (P(30) + 26, Q(-36)), '12', BS, tw=24, off=(20, 0)); fg.letter(P(30) + 70, Q(-30), 'C', r=10); fg.letter(P(30) + 94, Q(-30), 'D', r=10)
    fg.dim((P(30) + 26, Q(-36)), (P(30) + 26, Q(-60)), '24', BS, tw=24, off=(20, 0)); fg.letter(P(30) + 70, Q(-48), 'D', r=10)
    fg.L(P(24), Q(-24) - 3, P(24), Q(-14), BS, .8); fg.L(P(30), Q(-24) - 3, P(30), Q(-14), BS, .8)
    fg.L(P(24) - 30, Q(-16), P(24), Q(-16), BS, 1); fg.head(P(24), Q(-16), 0, BS)
    fg.L(P(30), Q(-16), P(30) + 26, Q(-16), BS, 1); fg.head(P(30), Q(-16), math.pi, BS)
    fg.T(P(30) + 30, Q(-16) + 5, '2X 6', 13, BS, 'bold', 'start'); fg.letter(P(30) + 80, Q(-16), 'B', r=10)
    fg.T(P(0), Q(-60) + 70, 'V-block, every dimension ±0.1', 16, BS, 'bold')
    fg.save('stk_chains')

def case(name, blk, yk, title, tcol, tags, sub):
    fg = Fig(940, 470)
    zoom(fg, 70, 40, 6.6, blk, yk, name, title, tcol, tags)
    fg.T(70, 455, sub, 13, GRAY, 'italic', 'start')
    fg.save(name)

MMC = dict(W=60.1, H=60.1, h=11.9, loc=23.9, d=5.9)     # block, each dimension at the limit that tightens the fits
LMC = dict(W=59.9, H=59.9, h=12.1, loc=24.1, d=6.1)
YMMC = dict(G=59.9, g=47.9, f=12.1, S=35.9)               # yoke, same idea
YLMC = dict(G=60.1, g=48.1, f=11.9, S=36.1)
NEW = dict(G=60.2, g=48.4, f=11.8, S=36.3)                # new yoke nominals
NMMC = dict(G=60.1, g=48.3, f=11.9, S=36.2); NLMC = dict(G=60.3, g=48.5, f=11.7, S=36.4)

def tagset(blk, yk):
    tong = blk['W'] - 2 * blk['d']; up = blk['H'] - blk['loc']
    v = {'A': yk['G'] - blk['W'], 'B': yk['g'] - tong, 'C': blk['h'] - yk['f'], 'D': yk['S'] - up}
    out = {}
    for k, x in v.items():
        x = round(x, 2)
        out[k] = ('0, line to line' if x == 0 else ('+' if x > 0 else '') + f'{x:.1f}' + (' interference' if x < 0 else ' clearance'),
                  RED if x < 0 else GRN if x > 0 else NAVY)
    return out

def mmc_lmc():
    fg = Fig(940, 432); sub = f'Both parts within ±0.1. Tolerances drawn {EX} times actual size. Block slot bottom resting on the foot bottom.'
    zoom(fg, 30, 50, 6.0, MMC, YMMC, 'm1', 'Both parts at worst case MMC', RED, tagset(MMC, YMMC))
    zoom(fg, 500, 50, 6.0, LMC, YLMC, 'm2', 'Both parts at worst case LMC', GRN, tagset(LMC, YLMC))
    fg.T(470, 420, sub, 13, GRAY, 'normal')
    fg.save('stk_mmc_lmc')

def fixed():
    fg = Fig(940, 432); sub = f'Yoke at the new nominals, both parts within ±0.1. Tolerances drawn {EX} times actual size.'
    zoom(fg, 30, 50, 6.0, MMC, NMMC, 'f1', 'Worst case MMC: line to line', NAVY, tagset(MMC, NMMC))
    zoom(fg, 500, 50, 6.0, LMC, NLMC, 'f2', 'Worst case LMC: loosest fit', GRN, tagset(LMC, NLMC))
    fg.T(470, 420, sub, 13, GRAY, 'normal')
    fg.save('stk_fixed')

if __name__ == '__main__':
    overview(); chains(); mmc_lmc(); fixed(); print('ok')

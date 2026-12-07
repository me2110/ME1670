"""Stack-up explainer figures, version 2. Writes images/stk2_*.png at 2x.
Frame for every close-up: the block bottom face is fixed (it is where the block's vertical dimensions start),
and the yoke is pulled up so its foot tops bear on the slot tops, as they do when the thumbscrew is tightened.
Tolerances are drawn EX times actual size."""
import math
from figs import Fig, FITN, INK, BLUE, GRAY, RED, GRN, NAVY, YF, BF, BS, yoke_profile
ORG = '#d9480f'          # the dimension being varied
LIGHT = '#c9d2dc'
EX = 30
NOM = dict(W=60, H=60, h=12, loc=24, d=6)
YNOM = dict(G=60, g=48, f=12, S=36)

def clear(b, y):
    """Clearance of each fit from actual values. Space minus what fills it."""
    return {'A': y['G'] - b['W'], 'B': y['g'] - (b['W'] - b['d'] - b.get('dL', b['d'])), 'C': b['h'] - y['f'],
            'D': (y['S'] - y['f']) - (b['H'] - b['loc'] - b['h'])}

DAT = '#0b7285'          # stationary (datum) faces
YNOM['C'] = 30           # yoke: left leg inner face to the hole axis (the yoke centerline)

def geo(b, y, ex=EX):
    """Display geometry in mm. The block datums (bottom face, left face) are held still.
    The yoke datum (left leg inner face) is pushed against the block left face, and the yoke
    is pulled up until its foot tops bear on the slot tops, as when the thumbscrew is tightened."""
    E = lambda v, n: n + ex * (v - n)
    W, H, h, loc, d = (E(b[k], NOM[k]) for k in ('W', 'H', 'h', 'loc', 'd'))
    dL = E(b.get('dL', b['d']), 6)
    G, gg, f, S, C = (E(y.get(k, YNOM[k]), YNOM[k]) for k in ('G', 'g', 'f', 'S', 'C'))
    xL = -30; yb = -60
    g = dict(yb=yb, top=yb + H, sb=yb + loc, st=yb + loc + h, xL=xL, xR=xL + W, flL=xL + dL, flR=xL + W - d, Vc=xL + 30)
    g.update(yl=xL, yr=xL + G, C=xL + C, ft=g['st'], fb=g['st'] - f)
    g.update(tl=g['C'] - gg / 2, tr=g['C'] + gg / 2, sh=g['fb'] + S)
    g['xr'], g['xl'], g['xt'], g['fl'] = g['xR'], g['yr'], g['tr'], g['flR']   # right-side names used by the close-ups
    return g

def block_poly(g):
    VD = 20; VF = 20 - VD / math.tan(math.radians(50)); V = g['Vc']; t, bt = g['top'], g['yb']
    return [(V - 20, t), (V - VF, t - VD), (V + VF, t - VD), (V + 20, t), (g['xR'], t), (g['xR'], g['st']), (g['flR'], g['st']),
            (g['flR'], g['sb']), (g['xR'], g['sb']), (g['xR'], bt), (V + 20, bt), (V + VF, bt + VD), (V - VF, bt + VD), (V - 20, bt),
            (g['xL'], bt), (g['xL'], g['sb']), (g['flL'], g['sb']), (g['flL'], g['st']), (g['xL'], g['st']), (g['xL'], t)]

def yoke_poly(g):
    C, sh = g['C'], g['sh']
    pts = [(g['yl'], sh), (g['yl'], g['ft']), (g['tl'], g['ft']), (g['tl'], g['fb']), (C - 40, g['fb']), (C - 40, sh + 30),
           (C + 40, sh + 30), (C + 40, g['fb']), (g['tr'], g['fb']), (g['tr'], g['ft']), (g['yr'], g['ft']), (g['yr'], sh), (C + 24, sh)]
    pts += [(C + 24 * math.cos(math.radians(a)), sh + 24 * math.sin(math.radians(a))) for a in range(6, 180, 6)]
    return pts + [(C - 24, sh)]

def strips(g):
    """Gap or overlap at each pair of faces, both sides: (fit, x0, y0, x1, y1, signed gap)."""
    out = [('A', g['xR'], g['st'], g['yr'], min(g['top'], g['sh']), g['yr'] - g['xR']),
           ('A', g['yl'], g['st'], g['xL'], min(g['top'], g['sh']), g['xL'] - g['yl']),
           ('B', g['flR'], g['fb'], g['tr'], g['ft'], g['tr'] - g['flR']),
           ('B', g['tl'], g['fb'], g['flL'], g['ft'], g['flL'] - g['tl']),
           ('C', max(g['flR'], g['tr']), g['sb'], min(g['xR'], g['yr']), g['fb'], g['fb'] - g['sb']),
           ('C', max(g['xL'], g['yl']), g['sb'], min(g['flL'], g['tl']), g['fb'], g['fb'] - g['sb']),
           ('D', g['C'] + 24, g['top'], min(g['xR'], g['yr']), g['sh'], g['sh'] - g['top']),
           ('D', max(g['xL'], g['yl']), g['top'], g['C'] - 24, g['sh'], g['sh'] - g['top'])]
    return out

def fmt(v):
    v = round(v, 2)
    return '0' if v == 0 else f'{v:+.1f}'.replace('-', '−')

class Panel:
    def __init__(s, fg, ox, oy, sc, region=(-50, 50, -64, 9), ex=EX):
        s.fg, s.ox, s.oy, s.sc, s.r, s.ex = fg, ox, oy, sc, region, ex
    def X(s, x): return s.ox + (x - s.r[0]) * s.sc
    def Y(s, y): return s.oy - (y - s.r[3]) * s.sc
    def P(s, pts): return [(s.X(x), s.Y(y)) for x, y in pts]
    @property
    def w(s): return (s.r[1] - s.r[0]) * s.sc
    @property
    def h(s): return (s.r[3] - s.r[2]) * s.sc
    def draw(s, b, y, cid, fits='ABCD', ghost=None, frame=True, cl=True):
        fg = s.fg; g = geo(b, y, s.ex); s.g = g
        c = fg.clip(cid, s.X(s.r[0]), s.Y(s.r[3]), s.X(s.r[1]), s.Y(s.r[2]))
        fg.L(s.X(g['C']), s.Y(s.r[3]), s.X(g['C']), s.Y(s.r[2]), GRAY, 1, f"stroke-dasharray='14 4 3 4' {c}")
        fg.poly(s.P(yoke_poly(g)), YF, BLUE, 1.8, 1, c)
        fg.poly(s.P(block_poly(g)), BF, BS, 1.6, .85, c)
        if ghost:
            gg = geo(ghost[0], ghost[1], s.ex)
            pts = block_poly(gg) if ghost[2] == 'b' else yoke_poly(gg)
            q = ' '.join(f'{px:.1f},{py:.1f}' for px, py in s.P(pts))
            fg.o.append(f"<polygon points='{q}' fill='none' stroke='{INK}' stroke-width='1.2' stroke-dasharray='5 4' {c}/>")
        if cl:
            for k, x0, y0, x1, y1, v in strips(g):
                if k in fits and abs(v) > 1e-6:
                    fg.rect(s.X(x0), s.Y(y0), s.X(x1), s.Y(y1), RED if v < 0 else GRN, .9, clip=c)
        if frame:
            fg.o.append(f"<rect x='{s.X(s.r[0])}' y='{s.Y(s.r[3])}' width='{s.w}' height='{s.h}' fill='none' stroke='{LIGHT}' stroke-width='1'/>")
        return g
    def dsym(s, x, y, dx, dy, lx, ly, k):
        s.fg.datum(s.X(x), s.Y(y), k, dx, -dy, s.X(lx), s.Y(ly), DAT)
    def datum_v(s, x, y0, y1, t=None):
        s.fg.L(s.X(x), s.Y(y0), s.X(x), s.Y(y1), DAT, 4.5, "stroke-linecap='round'")
    def datum_h(s, y, x0, x1, t=None):
        s.fg.L(s.X(x0), s.Y(y), s.X(x1), s.Y(y), DAT, 4.5, "stroke-linecap='round'")
    def vdim(s, x, y0, y1, t, col=ORG, ext=(), side='r'):
        fg = s.fg
        for ex0, ey in ext: fg.L(s.X(ex0), s.Y(ey), s.X(x) + (4 if x > ex0 else -4), s.Y(ey), col, .8)
        fg.L(s.X(x), s.Y(y0), s.X(x), s.Y(y1), col, 1.2)
        a = math.pi / 2 if y1 < y0 else -math.pi / 2
        fg.head(s.X(x), s.Y(y1), a, col, 7); fg.head(s.X(x), s.Y(y0), a + math.pi, col, 7)
        tx = s.X(x) + (6 if side == 'r' else -6); tw = 8 * len(t) + 4
        fg.rect(tx - (0 if side == 'r' else tw), s.Y((y0 + y1) / 2) - 9, tx + (tw if side == 'r' else 0), s.Y((y0 + y1) / 2) + 9, 'white', .9)
        fg.T(tx, s.Y((y0 + y1) / 2) + 5, t, 13, col, 'bold', 'start' if side == 'r' else 'end')
    def hdim(s, y, x0, x1, t, col=ORG, ext=(), above=True):
        fg = s.fg
        for ex0, ey in ext: fg.L(s.X(ex0), s.Y(ey), s.X(ex0), s.Y(y) + (-4 if y > ey else 4), col, .8)
        fg.L(s.X(x0), s.Y(y), s.X(x1), s.Y(y), col, 1.2); fg.head(s.X(x1), s.Y(y), 0, col, 7); fg.head(s.X(x0), s.Y(y), math.pi, col, 7)
        tw = 8 * len(t) + 6; ty = s.Y(y) + (-6 if above else 16)
        fg.rect(s.X((x0 + x1) / 2) - tw / 2, ty - 13, s.X((x0 + x1) / 2) + tw / 2, ty + 4, 'white', .9)
        fg.T(s.X((x0 + x1) / 2), ty, t, 13, col, 'bold')

# ---------------------------------------------------------------- part 1: tolerance vs clearance
def tolerance():
    fg = Fig(940, 470); E = 100; s = 4.2; cx, base = 470, 330
    fg.T(470, 30, 'Tolerance belongs to one dimension on one part', 19, NAVY, 'bold')
    def outline(W, dash, fill, stroke, w):
        g = geo(dict(NOM, W=60 + (W - 60) * E / EX), YNOM); off = (g['xL'] + g['xR']) / 2
        q = ' '.join(f'{cx + (x - off) * s:.1f},{base - (y + 60) * s:.1f}' for x, y in block_poly(g))
        fg.o.append(f"<polygon points='{q}' fill='{fill}' stroke='{stroke}' stroke-width='{w}' {dash}/>")
    outline(60.1, '', '#fbe3d6', ORG, 0)
    outline(59.9, '', BF, BS, 0)
    outline(60.1, "stroke-dasharray='6 4'", 'none', ORG, 1.6); outline(59.9, "stroke-dasharray='6 4'", 'none', ORG, 1.6)
    outline(60, '', 'none', INK, 1.8)
    hw = lambda W: (W / 2 + (W - 60) / 2 * (E - 1)) * s
    for i, (W, t, col) in enumerate([(60.1, '60.1  largest allowed', ORG), (60, '60  nominal, the number on the drawing', INK), (59.9, '59.9  smallest allowed', ORG)]):
        y = base + 26 + i * 34
        fg.L(cx - hw(W), base + 3, cx - hw(W), y + 6, col, .7); fg.L(cx + hw(W), base + 3, cx + hw(W), y + 6, col, .7)
        fg.L(cx - hw(W), y, cx + hw(W), y, col, 1.1); fg.head(cx - hw(W), y, math.pi, col, 7); fg.head(cx + hw(W), y, 0, col, 7)
        fg.T(cx + hw(60.1) + 16, y + 5, t, 14, col, 'bold', 'start')
    fg.T(cx + hw(60.1) + 16, base - 110, 'Tolerance zone', 15, ORG, 'bold', 'start')
    fg.T(cx + hw(60.1) + 16, base - 90, 'Any side face that lands in', 13.5, GRAY, 'normal', 'start')
    fg.T(cx + hw(60.1) + 16, base - 72, 'the orange band passes.', 13.5, GRAY, 'normal', 'start')
    fg.L(cx + hw(60.1) + 12, base - 100, cx + hw(60), base - 120, ORG, 1)
    fg.T(cx - hw(60.1) - 16, base - 110, 'Width 60 ±0.1', 16, INK, 'bold', 'end')
    fg.T(cx - hw(60.1) - 16, base - 88, 'means anything', 13.5, GRAY, 'normal', 'end')
    fg.T(cx - hw(60.1) - 16, base - 70, 'from 59.9 to 60.1.', 13.5, GRAY, 'normal', 'end')
    fg.T(cx - hw(60.1) - 16, base - 44, 'Total tolerance 0.2', 13.5, ORG, 'bold', 'end')
    fg.T(470, 458, 'Drawn 100 times actual, so 0.1 shows. Every block whose width lands in the band passes inspection.', 12.5, GRAY)
    fg.save('stk2_tolerance')

def clearance():
    fg = Fig(940, 430)
    fg.T(470, 30, 'Clearance belongs to a fit between two parts', 19, NAVY, 'bold')
    s = 2.3; base = 300
    cases = [(59.8, 'Clearance +0.2', GRN, 'Gap: assembles'), (60.0, 'Line to line, 0', NAVY, 'Faces touch: just assembles'), (60.2, 'Interference −0.2', RED, 'Overlap: won\'t assemble')]
    for i, (W, t, col, lab) in enumerate(cases):
        cx = 160 + i * 310; b = dict(NOM, W=W); g = geo(b, YNOM)
        P = lambda pts: [(cx + x * s, base - (y + 60) * s) for x, y in pts]
        fg.poly(P(yoke_profile(2, True, True)[0]), YF, BLUE, 1.8)
        off = (g['xL'] + g['xR']) / 2
        fg.poly(P([(x - off, yy) for x, yy in block_poly(g)]), BF, BS, 1.6, .85)
        for sign in (1, -1):
            if W != 60:
                x0, x1 = sorted((g['xR'] - off, 30)); x0, x1 = (x0, x1) if sign > 0 else (-x1, -x0)
                fg.rect(cx + x0 * s, base - (g['st'] + 60) * s, cx + x1 * s, base - (min(g['top'], g['sh']) + 60) * s, col, .9)
        fg.T(cx, base + 30, t, 16, col, 'bold'); fg.T(cx, base + 52, lab, 14, GRAY)
    fg.T(470, 395, 'Yoke space 60 between the legs, minus the block width that fills it.', 14, INK, 'bold')
    fg.T(470, 416, 'Positive is a gap, zero is touching, negative is interference. (Drawn 30 times actual.)', 13, GRAY)
    fg.save('stk2_clearance')

def numline(fg, x0, x1, y, lo, hi, step=0.1, lab=True):
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    fg.L(x0, y, x1, y, GRAY, 1.2)
    n = round((hi - lo) / step)
    for i in range(n + 1):
        v = round(lo + i * step, 2); xx = X(v); big = abs(v * 10 - round(v * 10)) < 1e-6
        fg.L(xx, y - 5, xx, y + 5, GRAY, 1)
        if lab: fg.T(xx, y + 22, f'{v:g}', 12, GRAY)
    return X

def eats():
    fg = Fig(940, 470)
    fg.T(470, 30, 'Tolerance eats clearance', 19, NAVY, 'bold')
    X = numline(fg, 120, 820, 250, 59.8, 60.2)
    # yoke space band and block band
    fg.rect(X(59.9), 140, X(60.1), 170, BLUE, .85); fg.T(X(60.1) + 10, 161, 'Yoke space: 59.9 to 60.1', 14, BLUE, 'bold', 'start')
    fg.rect(X(59.9), 190, X(60.1), 220, BS, .85); fg.T(X(60.1) + 10, 211, 'Block width: 59.9 to 60.1', 14, BS, 'bold', 'start')
    fg.L(X(60), 120, X(60), 236, INK, 1, "stroke-dasharray='4 3'"); fg.T(X(60), 112, 'nominal 60', 13, INK)
    # tight case
    fg.T(240, 315, 'Worst case MMC: tightest pair', 16, RED, 'bold'); fg.circ(372, 310, 'M', RED)
    fg.T(250, 340, 'smallest space 59.9', 14, BLUE); fg.T(250, 360, 'largest block 60.1', 14, BS)
    fg.T(250, 388, '59.9 − 60.1 = −0.2', 16, RED, 'bold')
    fg.T(680, 315, 'Worst case LMC: loosest pair', 16, GRN, 'bold'); fg.circ(808, 310, 'L', GRN)
    fg.T(690, 340, 'largest space 60.1', 14, BLUE); fg.T(690, 360, 'smallest block 59.9', 14, BS)
    fg.T(690, 388, '60.1 − 59.9 = +0.2', 16, GRN, 'bold')
    fg.T(470, 440, 'Same nominal, line to line on the drawing. Two parts within tolerance can still land anywhere from −0.2 to +0.2.', 14, INK, 'bold')
    fg.save('stk2_eats')

# ---------------------------------------------------------------- part 2: one dimension at a time
DIMS = {   # key: (part, label, fits it changes, annotate)
    'W': ('b', 'Block width 60', 'AB'), 'd': ('b', 'One block slot depth 6', 'B'), 'h': ('b', 'Block slot height 12', 'CD'),
    'loc': ('b', 'Block slot location 24', 'D'), 'H': ('b', 'Block height 60', 'D'),
    'G': ('y', 'Yoke 60 between the legs', 'A'), 'g': ('y', 'Yoke 48 between the foot tips', 'B'),
    'f': ('y', 'Yoke foot height 12', 'CD'), 'S': ('y', 'Yoke 36, foot bottom to shoulder', 'D')}

def annotate(p, g, key, v):
    """The varied dimension in orange, starting from its stationary face in teal."""
    t = f'{v:g}'
    if key == 'W':
        p.datum_v(g['xL'], g['yb'], g['top']); p.hdim(g['yb'] - 6, g['xL'], g['xR'], t, ext=[(g['xL'], g['yb']), (g['xR'], g['yb'])]); p.fg.L(p.X(g['xL']), p.Y(g['yb'] - 6), p.X(g['xL']), p.Y(g['yb'] - 13), GRAY, .8); p.dsym(g['xL'], g['yb'] - 11, -1, 0, g['xL'] - 9, g['yb'] - 11, 'B')
    elif key == 'd':
        p.datum_v(g['xR'], g['yb'], g['sb']); p.datum_v(g['xR'], g['st'], g['top'])
        p.hdim(g['sb'] - 6, g['flR'], g['xR'], t, ext=[(g['flR'], g['sb'])], above=False)
    elif key == 'h':
        p.datum_h(g['sb'], g['xL'], g['flL']); p.vdim(-40, g['sb'], g['st'], t, ext=[(g['xL'], g['sb']), (g['xL'], g['st'])], side='l')
    elif key == 'loc':
        p.datum_h(g['yb'], g['xL'], g['Vc'] - 20); p.datum_h(g['yb'], g['Vc'] + 20, g['xR']); p.vdim(-40, g['yb'], g['sb'], t, ext=[(g['xL'], g['yb']), (g['xL'], g['sb'])], side='l'); p.dsym(-35, g['yb'], 0, -1, -35, g['yb'] - 9, 'A')
    elif key == 'H':
        p.datum_h(g['yb'], g['xL'], g['Vc'] - 20); p.datum_h(g['yb'], g['Vc'] + 20, g['xR']); p.vdim(-40, g['yb'], g['top'], t, ext=[(g['xL'], g['yb']), (g['xL'], g['top'])], side='l'); p.dsym(-35, g['yb'], 0, -1, -35, g['yb'] - 9, 'A')
    elif key == 'G':
        p.datum_v(g['yl'], g['ft'], g['sh']); p.hdim(g['sh'] + 5, g['yl'], g['yr'], t, ext=[(g['yl'], g['sh']), (g['yr'], g['sh'])])
    elif key == 'g':
        s_ = p.fg.L(p.X(g['C']), p.Y(g['fb'] - 9), p.X(g['C']), p.Y(g['sh'] + 8), DAT, 3); p.hdim(g['fb'] - 5, g['tl'], g['tr'], t, ext=[(g['tl'], g['fb']), (g['tr'], g['fb'])], above=False)
    elif key == 'f':
        p.datum_h(g['fb'], g['tr'], g['C'] + 40); p.vdim(g['C'] + 44, g['fb'], g['ft'], t, ext=[(g['C'] + 40, g['fb']), (g['yr'], g['ft'])]); p.dsym(g['C'] + 46, g['fb'], 0, -1, g['C'] + 46, g['fb'] - 9, 'A')
    elif key == 'S':
        p.datum_h(g['fb'], g['tr'], g['C'] + 40); p.vdim(g['C'] + 44, g['fb'], g['sh'], t, ext=[(g['C'] + 40, g['fb']), (g['yr'], g['sh'])]); p.dsym(g['C'] + 46, g['fb'], 0, -1, g['C'] + 46, g['fb'] - 9, 'A')

STARTS = {'W': 'Measured from the block left face, its datum (teal). The left face holds still, so the right face and right slot floor move.',
          'd': 'Each 6 is measured from its own side face (teal). Only the right slot changes here, so its floor moves.',
          'h': 'Measured from the slot bottom (teal), which the 24 locates. The slot top moves.',
          'loc': 'Measured from the block bottom face, its datum (teal). The whole slot moves up or down.',
          'H': 'Measured from the block bottom face, its datum (teal). The top face moves.',
          'G': 'Measured from the left leg inner face, the yoke datum (teal). The right leg moves.',
          'g': 'A size dimension centered on the yoke centerline (teal). Both tips move, half each.',
          'f': 'Measured from the yoke bottom, its datum (teal). The foot top is held on the slot top, so the whole yoke rides up or down.',
          'S': 'Measured from the yoke bottom, its datum (teal). The shoulder moves.'}

def onedim(key, step=0.1):
    part, lab, fits = DIMS[key]
    nom = (NOM if part == 'b' else YNOM)[key]
    fg = Fig(940, 420)
    fg.T(470, 28, f'{lab} ±0.1', 19, BLUE if part == 'y' else BS, 'bold')
    fg.T(470, 50, STARTS[key], 13.5, INK)
    for i, v in enumerate((round(nom - step, 2), nom, round(nom + step, 2))):
        b, y = dict(NOM), dict(YNOM)
        (b if part == 'b' else y)[key] = v
        if key == 'd': b['dL'] = 6
        p = Panel(fg, 8 + i * 305, 68, 2.9)
        ghost = None if v == nom else (NOM, YNOM, part)
        g = p.draw(b, y, f'{key}{i}', fits, ghost)
        annotate(p, g, key, v)
        cx = p.X(0); yy = p.Y(-64) + 42
        fg.T(cx, yy, 'nominal' if v == nom else ('smaller' if v < nom else 'larger'), 14, INK, 'bold')
        cv = clear(b, y)
        for j, k in enumerate(fits):
            x = cx - (len(fits) - 1) * 70 + j * 140
            val = cv[k]; col = NAVY if round(val, 2) == 0 else (RED if val < 0 else GRN)
            fg.letter(x - 34, yy + 30, k, r=11); fg.T(x - 18, yy + 35, fmt(val), 16, col, 'bold', 'start')
    fg.T(470, 408, 'Only this dimension changes; dashed shows nominal. Red: interference. Green: clearance. Drawn 30 times actual.', 12.5, GRAY)
    fg.save('stk2_dim_' + {'g': 'tips', 'h': 'slot_h'}.get(key, key))   # g and h would clash with G and H on Windows

# ---------------------------------------------------------------- summaries: the stack, row by row
def stack(name, fit, rows, shift=0.0, title=None):
    """rows: (label, part) each contributing ±0.1. Bars on a clearance number line, then the total."""
    n = len(rows); T = round(0.1 * n, 2)
    fg = Fig(940, 120 + 46 * (n + 1) + 40)
    fg.letter(40, 34, fit, r=14); fg.T(62, 40, title or f'Fit {FITN[fit]}: tolerance stack-up of every dimension in the chain', 18, NAVY, 'bold', 'start')
    lo, hi = -0.6, 1.0 if shift else 0.6
    X = lambda v: 360 + (v - lo) / (hi - lo) * 540
    y0 = 80
    fg.L(X(0), y0 - 10, X(0), y0 + 46 * (n + 1) + 10, INK, 1.2, "stroke-dasharray='4 3'")
    fg.T(X(0), y0 - 16, 'clearance 0', 12, INK)
    for i, (lab, part) in enumerate(rows):
        y = y0 + 20 + i * 46; col = BLUE if part == 'y' else BS
        fg.T(340, y + 5, lab, 14, col, 'bold', 'end')
        fg.rect(X(-0.1), y - 11, X(0.1), y + 11, col, .8)
        fg.T(X(0.1) + 8, y + 5, '±0.1', 13, col, 'bold', 'start')
    y = y0 + 20 + n * 46
    fg.L(40, y - 26, 900, y - 26, LIGHT, 1)
    fg.T(340, y + 5, 'Total', 15, INK, 'bold', 'end')
    a, b = round(shift - T, 2), round(shift + T, 2)
    if a < 0: fg.rect(X(a), y - 13, X(min(b, 0)), y + 13, RED, .9)
    if b > 0: fg.rect(X(max(a, 0)), y - 13, X(b), y + 13, GRN, .9)
    fg.T(X(a) - 6, y + 5, fmt(a), 14, RED if a < 0 else NAVY, 'bold', 'end'); fg.T(X(b) + 6, y + 5, fmt(b), 14, GRN, 'bold', 'start')
    Xn = X; ax = 360; ax1 = 900
    yy = y + 40
    fg.L(ax, yy, ax1, yy, GRAY, 1)
    v = lo
    while v <= hi + 1e-9:
        fg.L(Xn(v), yy - 4, Xn(v), yy + 4, GRAY, 1); fg.T(Xn(v), yy + 18, fmt(v), 11, GRAY); v = round(v + 0.1, 2)
    fg.save(name)

# ---------------------------------------------------------------- worst case pictures
MMC = dict(W=60.1, H=60.1, h=11.9, loc=23.9, d=5.9); YMMC = dict(G=59.9, g=47.9, f=12.1, S=35.9)
LMC = dict(W=59.9, H=59.9, h=12.1, loc=24.1, d=6.1); YLMC = dict(G=60.1, g=48.1, f=11.9, S=36.1)
NEWY = dict(G=60.2, g=48.4, f=11.8, S=36.3)
NMMC = dict(G=60.1, g=48.3, f=11.9, S=36.2); NLMC = dict(G=60.3, g=48.5, f=11.7, S=36.4)

def pair(name, b1, y1, t1, c1, b2, y2, t2, c2, sub):
    fg = Fig(940, 350)
    for i, (b, y, t, c) in enumerate(((b1, y1, t1, c1), (b2, y2, t2, c2))):
        p = Panel(fg, 15 + i * 470, 50, 3.3, ex=15)
        g = p.draw(b, y, f'{name}{i}')
        fg.T(p.X(0) + 50, 32, t, 17, c, 'bold')
        if 'MMC' in t or 'LMC' in t: fg.circ(p.X(0) + 50 + 4.6 * len(t) + 18, 26, 'M' if 'MMC' in t else 'L', c)
        cv = clear(b, y); lx = p.X(50) + 30
        spots = {'D': ((g['C'] + 24 + min(g['xr'], g['xl'])) / 2, (g['top'] + g['sh']) / 2), 'A': ((g['xr'] + g['xl']) / 2, (g['st'] + min(g['top'], g['sh'])) / 2),
                 'B': ((g['fl'] + g['xt']) / 2, (g['fb'] + g['ft']) / 2), 'C': ((max(g['fl'], g['xt']) + min(g['xr'], g['xl'])) / 2, (g['sb'] + g['fb']) / 2)}
        for j, k in enumerate('DACB'):
            ly = p.Y(4) + j * 50; px, py = spots[k]
            fg.L(p.X(px), p.Y(py), lx - 13, ly, GRAY, 1)
            v = cv[k]; col = NAVY if round(v, 2) == 0 else (RED if v < 0 else GRN)
            fg.letter(lx, ly, k, r=11); fg.T(lx + 18, ly + 5, fmt(v), 16, col, 'bold', 'start')
    fg.T(470, 338, sub, 12.5, GRAY)
    fg.save(name)

def nominal_fit():
    fg = Fig(940, 450)
    p = Panel(fg, 40, 30, 4.6, region=(-3, 47, -64, 9)); g = p.draw(NOM, YNOM, 'nf', cl=False)
    lx = p.X(47) + 40
    items = [('D', 'Shoulder above the block top face', (27, g['top'])), ('A', 'Leg inner face beside the block side', (30, -20)),
             ('B', 'Foot tip beside the slot floor', (24, -30)), ('C', 'Foot bottom above the slot bottom', (27, g['sb']))]
    for j, (k, t, (px, py)) in enumerate(items):
        ly = p.Y(4) + j * 70
        fg.L(p.X(px), p.Y(py), lx - 14, ly, GRAY, 1); fg.letter(lx, ly, k); fg.T(lx + 20, ly + 5, t, 15, INK, 'bold', 'start')
        fg.T(lx + 20, ly + 25, 'at nominal: 0, line to line', 13, NAVY, 'normal', 'start')
    fg.T(470, 400, 'When the thumbscrew is tightened, the feet pull up against the slot tops.', 13.5, GRAY)
    fg.T(470, 420, 'Every view below shows that position.', 13.5, GRAY)
    fg.save('stk2_fits')


def odim(fg, p0, p1, t, col, sz=13, toff=(0, 0), dot=True):
    """Dimension drawn from its stationary end (dot) to its moving end (arrow)."""
    (x0, y0), (x1, y1) = p0, p1; ang = math.atan2(y1 - y0, x1 - x0)
    fg.L(x0, y0, x1, y1, col, 1.2); fg.head(x1, y1, ang, col, 8)
    if dot: fg.o.append(f"<circle cx='{x0:.1f}' cy='{y0:.1f}' r='4' fill='{col}'/>")
    else: fg.head(x0, y0, ang + math.pi, col, 8)
    mx, my = (x0 + x1) / 2 + toff[0], (y0 + y1) / 2 + toff[1]; w = 10 + 7.5 * len(t)
    fg.o.append(f"<rect x='{mx - w/2:.1f}' y='{my - 10:.1f}' width='{w:.1f}' height='18' fill='white'/>"); fg.T(mx, my + 5, t, sz, col, 'bold')

def datums():
    fg = Fig(940, 630); s = 3.4
    fg.T(470, 28, 'Find the implied datums: the faces each dimension is measured from', 19, NAVY, 'bold')
    g = geo(NOM, YNOM)
    # ---- block, left half of the canvas
    bx, by = 260, 300; P = lambda x, y: (bx + x * s, by - (y + 30) * s)
    fg.poly([P(x, y) for x, y in block_poly(g)], BF, BS, 1.6)
    L = lambda a, b, c, d, w=4.5: fg.L(*P(a, b), *P(c, d), DAT, w, "stroke-linecap='round'")
    L(-30, -60, 30, -60); L(-30, -60, -30, 0)
    ext = lambda a, b, c, d: fg.L(*P(a, b), *P(c, d), GRAY, .7)
    ext(-30, -60, -60, -60); ext(-30, -36, -44, -36); ext(-30, -24, -44, -24); ext(-30, 0, -60, 0)
    odim(fg, P(-58, -60), P(-58, 0), '60', BS, toff=(-14, 0)); odim(fg, P(-42, -60), P(-42, -36), '24', BS, toff=(-14, 0))
    odim(fg, P(-42, -36), P(-42, -24), '12', BS, toff=(-14, 0))
    ext(-30, -60, -30, -70); ext(30, -60, 30, -70); ext(0, -60, 0, -76)
    odim(fg, P(-30, -68), P(30, -68), '60', BS, toff=(12, 0)); odim(fg, P(-30, -75), P(0, -75), '30', BS)
    fg.L(*P(0, 4), *P(0, -64), GRAY, 1, "stroke-dasharray='12 4 3 4'")
    odim(fg, P(30, -21), P(24, -21), '2X 6', BS, toff=(28, 0))
    L(30, -24, 30, 0, 3); L(30, -60, 30, -36, 3)
    fg.T(bx, by - 30 * s - 30, 'V-block', 17, BS, 'bold')
    ext(-30, -70, -30, -84)
    fg.datum(*P(-50, -60), 'A', 0, 1, *P(-50, -71)); fg.datum(*P(-30, -81), 'B', -1, 0, *P(-43, -81))
    # ---- yoke, right half
    yx, yy = 700, 300; Q = lambda x, y: (yx + x * s, yy - y * s)
    fg.poly([Q(x, y) for x, y in yoke_profile(2, True, True)[0]], YF, BLUE, 1.8)
    M = lambda a, b, c, d, w=4.5: fg.L(*Q(a, b), *Q(c, d), DAT, w, "stroke-linecap='round'")
    M(-40, -36, -24, -36); M(24, -36, 40, -36); M(-30, -24, -30, 0)
    ex2 = lambda a, b, c, d: fg.L(*Q(a, b), *Q(c, d), GRAY, .7)
    ex2(40, -36, 50, -36); ex2(30, -24, 50, -24); ex2(-24, 0, -50, 0); ex2(-40, -36, -50, -36)
    odim(fg, Q(-48, -36), Q(-48, 0), '36', BLUE, toff=(-14, 0)); odim(fg, Q(47, -36), Q(47, -24), '2X 12', BLUE, toff=(26, 0))
    odim(fg, Q(-30, -12), Q(30, -12), '60', BLUE, toff=(14, 0)); odim(fg, Q(-30, 50), Q(0, 50), '30', BLUE)
    ex2(-30, 0, -30, 52); ex2(0, 46, 0, 52)
    fg.L(*Q(0, 56), *Q(0, -44), GRAY, 1, "stroke-dasharray='12 4 3 4'")
    odim(fg, Q(-24, -42), Q(24, -42), '48', BLUE, dot=False); ex2(-24, -36, -24, -45); ex2(24, -36, 24, -45)
    fg.T(yx, yy + 62 * s - 40, 'Yoke', 17, BLUE, 'bold')
    ex2(-50, -36, -57, -36)
    fg.datum(*Q(-54, -36), 'A', 0, 1, *Q(-54, -47)); fg.datum(*Q(-30, 40), 'B', -1, 0, *Q(-43, 40))
    # ---- legend
    ly = 540
    fg.L(60, ly, 90, ly, DAT, 5, "stroke-linecap='round'"); fg.T(100, ly + 5, 'Datum face: a dimension is measured from here, so this face holds still when the value changes.', 13.5, INK, 'normal', 'start')
    fg.o.append(f"<circle cx='75' cy='{ly + 28}' r='4' fill='{GRAY}'/>"); fg.L(75, ly + 28, 92, ly + 28, GRAY, 1.2); fg.head(92, ly + 28, 0, GRAY, 8)
    fg.L(52, ly + 49, 52, ly + 73, DAT, 4.5); fg.datum(55, ly + 61, 'A', 1, 0, 80, ly + 61); fg.T(100, ly + 61, 'Datum feature symbol (ASME Y14.5): the boxed letter names the datum, the triangle sits on the face.', 13.5, INK, 'normal', 'start')
    fg.T(100, ly + 33, 'Dot: the datum end. Arrow: the end that moves. Arrows both ends: a size dimension centered on a centerline.', 13.5, INK, 'normal', 'start')
    fg.save('stk2_datums')

def shift():
    rows = [('A', 0.2, 'Yoke 60 to 60.2 between the legs'), ('B', 0.4, 'Yoke 48 to 48.4 between the foot tips'),
            ('C', 0.2, 'Yoke foot 12 to 11.8'), ('D', 0.5, 'Foot 12 to 11.8 gives 0.2, then 36 to 36.3 gives 0.3')]
    fg = Fig(940, 510)
    fg.T(470, 30, 'Slide each range right until its low end sits on 0', 19, NAVY, 'bold')
    lo, hi = -0.6, 1.3; X = lambda v: 120 + (v - lo) / (hi - lo) * 780
    y0 = 70; fg.L(X(0), y0, X(0), y0 + 4 * 86 + 6, INK, 1.2, "stroke-dasharray='4 3'"); fg.T(X(0), y0 - 6, 'clearance 0', 12, INK)
    for i, (k, T, lab) in enumerate(rows):
        y = y0 + 26 + i * 86
        fg.letter(60, y + 12, k, r=13)
        fg.rect(X(-T), y - 8, X(0), y + 8, RED, .35); fg.rect(X(0), y - 8, X(T), y + 8, GRN, .35)
        fg.T(X(-T) - 6, y + 5, 'old', 12, GRAY, 'normal', 'end')
        fg.rect(X(0), y + 16, X(2 * T), y + 32, GRN, .9)
        fg.T(X(2 * T) + 8, y + 29, f'new: 0 to {fmt(2 * T)}', 13, GRN, 'bold', 'start')
        fg.L(X(-T), y + 24, X(0) - 3, y + 24, NAVY, 1.4); fg.head(X(0) - 3, y + 24, 0, NAVY, 7)
        fg.T(X(-T) - 6, y + 29, f'shift {T:g}', 12, NAVY, 'bold', 'end')
        fg.T(X(0) + 8, y - 13, lab, 13, BLUE, 'bold', 'start')
    lx = 120; yy = y0 + 4 * 86 + 30
    fg.L(lx, yy, 900, yy, GRAY, 1); v = lo
    while v <= hi + 1e-9:
        fg.L(X(v), yy - 4, X(v), yy + 4, GRAY, 1); fg.T(X(v), yy + 18, fmt(v), 11, GRAY); v = round(v + 0.1, 2)
    fg.T(470, 496, 'Each shift equals the total tolerance of that fit. The width of each range does not change.', 13, GRAY)
    fg.save('stk2_shift')

if __name__ == '__main__':
    tolerance(); clearance(); eats(); nominal_fit()
    for k in DIMS: onedim(k)
    stack('stk2_sum_A', 'A', [('Yoke 60 between the legs', 'y'), ('Block width 60', 'b')])
    stack('stk2_sum_B', 'B', [('Yoke 48 between the foot tips', 'y'), ('Block width 60', 'b'), ('Block slot depth 6, left', 'b'), ('Block slot depth 6, right', 'b')])
    stack('stk2_sum_C', 'C', [('Yoke foot height 12', 'y'), ('Block slot height 12', 'b')])
    stack('stk2_sum_D', 'D', [('Yoke 36, foot bottom to shoulder', 'y'), ('Yoke foot height 12', 'y'), ('Block height 60', 'b'), ('Block slot location 24', 'b'), ('Block slot height 12', 'b')])
    pair('stk2_worst', MMC, YMMC, 'Both parts at worst case MMC', RED, LMC, YLMC, 'Both parts at worst case LMC', GRN,
         'Every dimension at the limit that tightens (left) or loosens (right) the fits. Drawn 15 times actual.')
    pair('stk2_fixed', MMC, NMMC, 'New yoke, worst case MMC', NAVY, LMC, NLMC, 'New yoke, worst case LMC', GRN,
         'Yoke at the new nominals, both parts within ±0.1. Drawn 15 times actual.')
    shift(); datums(); print('ok')

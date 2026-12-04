"""ME1670 Complex Forms figures: computer mouse constructed from cross-sections in true 2-point perspective.

Style matches the existing HD Perspective: Cubes and Cylinders figures:
magenta horizon, green verticals, blue length lines (length VP), orange width lines (width VP),
tinted box faces, the step's new element in bold purple, earlier construction in faded lavender,
final object lines and outline in ink.

The mouse is an implicit solid (tapered superellipsoid, flat-cut base). Sections, contour lines,
and seams are exact slices of that solid. The silhouette is the projected union of dense slices.
Run:  python3 mouse_figs.py OUTPUT_DIR
"""
import math, os, sys
import numpy as np, cairosvg
from PIL import Image, ImageDraw
from skimage import measure
from scipy.ndimage import gaussian_filter1d

W_PX, H_PX = 1200, 860
HOR, GRN, BLU, ORG = "#e23be2", "#4fcf4f", "#3aa6d4", "#f09a2a"
PUR, LAV, INK = "#8b17c9", "#c9a6e8", "#1a1a1a"
FACE_L, FACE_R = "#dff3fb", "#f7ecdf"

# ---------------- mouse solid (mm). Front of the mouse is -X, back is +X. ----------------
A = 56.0                 # half length
P_X, Q = 2.6, 2.4        # end rounding exponent, section exponent
Z0, CB = 12.0, 14.5      # bulge (widest) height, lower semi-axis (base is cut at z = 0)
X0 = -6.0                 # station of max height (slightly behind center)
def b(x):  return 29.0 * (1 + 0.32 * x / A)                        # half width, wider toward the back
def ct(x):
    k = np.where(x < X0, 0.55, 0.32)                                # front slopes down more than back
    return 26.0 * (1 - k * ((x - X0) / A) ** 2)
def f(x, y, z):
    """<= 0 inside. Vectorized."""
    c = np.where(z >= Z0, ct(x), CB)
    return (np.abs(x) / A) ** P_X + (np.abs(y) / b(x)) ** Q + (np.abs(z - Z0) / c) ** Q - 1

def _contour(F, u, v):
    cs = measure.find_contours(F, 0.0)
    if not cs: return None
    c = max(cs, key=len)
    iu, iv = np.arange(len(u)), np.arange(len(v))
    return [(float(np.interp(p[1], iu, u)), float(np.interp(p[0], iv, v))) for p in c]
def slice_x(x, n=401):
    """Section at station x: (y, z) boundary, base cut at z = 0."""
    ys = np.linspace(-40, 40, n); zs = np.linspace(-1, 45, n)
    Y, Zg = np.meshgrid(ys, zs)
    Fv = f(np.full_like(Y, x), Y, Zg); Fv = np.where(Zg < 0, 1.0, Fv)
    return _contour(Fv, ys, zs)
def slice_y0(n=601):
    xs = np.linspace(-60, 60, n); zs = np.linspace(-1, 45, n)
    X, Zg = np.meshgrid(xs, zs)
    Fv = f(X, np.zeros_like(X), Zg); Fv = np.where(Zg < 0, 1.0, Fv)
    return _contour(Fv, xs, zs)
def slice_z(z, n=601):
    xs = np.linspace(-60, 60, n); ys = np.linspace(-40, 40, n)
    X, Y = np.meshgrid(xs, ys)
    return _contour(f(X, Y, np.full_like(X, z)), xs, ys)

# extents and stations
_xs = np.linspace(-A + 0.5, A - 0.5, 60)
_wid = [max(abs(y) for y, z in slice_x(x, 201)) for x in _xs]
X_WIDE = float(_xs[int(np.argmax(_wid))])
HT = max(z for x, z in slice_y0())
WIDTH = 2 * max(_wid)
L = 2 * A
X_TALL = float(max(slice_y0(), key=lambda p: p[1])[0])
# section stations rounded to clean values (mm from center): near the front end, tallest, widest, near the back end
STATIONS = [("A", -48.0), ("B", float(round(X_TALL))), ("C", float(round(X_WIDE))), ("D", 48.0)]

# ---------------- camera: true 2-point perspective (horizontal view direction) ----------------
YAW = math.radians(-44)
D = 330.0
HOR_Y, BOX_W, BOT_MARGIN = 55.0, 620.0, 85.0
dvec = np.array([math.cos(YAW), math.sin(YAW), 0.0])
up = np.array([0, 0, 1.0]); right = np.cross(dvec, up); right /= np.linalg.norm(right)
BOXC = [(x, y, z) for x in (-A, A) for y in (-WIDTH / 2, WIDTH / 2) for z in (0, HT)]
def _setup(eye):
    C = np.array([0.0, 0.0, HT / 2]) - D * dvec + np.array([0, 0, eye])
    def pr(P):
        v = np.asarray(P, float) - C; z = v @ dvec
        return np.array([(v @ right) / z, -(v @ up) / z])
    cs = np.array([pr(p) for p in BOXC])
    F = BOX_W / (cs[:, 0].max() - cs[:, 0].min())
    return C, F, cs * F
lo, hi = 1.0, 400.0
for _ in range(60):
    eye = (lo + hi) / 2
    C, F, cs = _setup(eye)
    if HOR_Y + cs[:, 1].max() > H_PX - BOT_MARGIN: hi = eye
    else: lo = eye
C, F, cs = _setup(eye)
CX = W_PX / 2 - (cs[:, 0].min() + cs[:, 0].max()) / 2
CY = HOR_Y
def P2(P):
    v = np.asarray(P, float) - C; z = v @ dvec
    return (F * (v @ right) / z + CX, -F * (v @ up) / z + CY)
def vp(axis):
    a_ = np.asarray(axis, float); return (F * (a_ @ right) / (a_ @ dvec) + CX, CY)
VPX, VPY = vp([1, 0, 0]), vp([0, 1, 0])

# ---------------- svg helpers ----------------
S = []
def a(s): S.append(s)
CUR_W = [W_PX]
def start(w=W_PX, h=H_PX):
    S.clear(); CUR_W[0] = w
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">')
    a(f'<rect width="{w}" height="{h}" fill="white"/>')
def save(name):
    a("</svg>"); svg = "\n".join(S)
    open(name + ".svg", "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=name + ".png", output_width=CUR_W[0] * 2)
XF = [None]   # optional 2D transform (used for the magnified detail inset)
def _xf(pts):
    return [XF[0](q) for q in pts] if XF[0] else pts
def path(pts, c, w, op=1.0, close=False, fill="none"):
    pts = _xf(pts)
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    tag = "polygon" if close else "polyline"
    a(f'<{tag} points="{p}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-opacity="{op}" '
      f'stroke-linecap="round" stroke-linejoin="round"/>')
def fillpoly(pts, fill, op=1.0):
    pts = _xf(pts)
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    a(f'<polygon points="{p}" fill="{fill}" fill-opacity="{op}" stroke="none"/>')
def seg(p, q, c, w, op=1.0): path([p, q], c, w, op)
FONT = 'font-family="Roboto, Arial, Helvetica, sans-serif"'
# Text is drawn as outlined glyph paths (Roboto), so the SVGs look the same on every machine.
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
_FONT_DIR = os.path.expanduser("~/.fonts/roboto/")
_FONTS = {}
def _font(weight):
    key = "Bold" if weight == "bold" else "Regular"
    if key not in _FONTS:
        ft = TTFont(_FONT_DIR + f"Roboto-{key}.ttf")
        _FONTS[key] = (ft, ft.getGlyphSet(), ft.getBestCmap(), ft["hmtx"], ft["head"].unitsPerEm)
    return _FONTS[key]
def text_width(t, size, weight="normal"):
    ft, gs, cmap, hmtx, upm = _font(weight)
    return sum(hmtx[cmap.get(ord(ch), ".notdef")][0] for ch in t) * size / upm
def text(x, y, t, size=22, c=INK, anchor="middle", weight="normal", op=1.0, bg=None):
    ft, gs, cmap, hmtx, upm = _font(weight)
    wd = text_width(t, size, weight)
    x0 = {"middle": x - wd / 2, "start": x, "end": x - wd}[anchor]
    if bg:
        a(f'<rect x="{x0 - 5:.1f}" y="{y - size * 0.85:.1f}" width="{wd + 10:.1f}" height="{size * 1.15:.1f}" fill="{bg}"/>')
    sc = size / upm; cx = x0; d = []
    for ch in t:
        g = cmap.get(ord(ch), ".notdef")
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, cx, y)))
        cmds = pen.getCommands()
        if cmds: d.append(cmds)
        cx += hmtx[g][0] * sc
    if d:
        a(f'<path d="{" ".join(d)}" fill="{c}" fill-opacity="{op}"/>')
LABEL_FADED = False
def ext_line(p, q, c, w, op, back=0.25, fwd=0.25):
    p, q = np.array(p), np.array(q); v = q - p
    seg(tuple(p - back * v), tuple(q + fwd * v), c, w, op)
def to_vp(p, vpt, c, w, op):
    p = np.array(p); v = np.array(vpt) - p; n = v / np.linalg.norm(v)
    seg(tuple(p), tuple(p + n * 2500), c, w, op)

# ---------------- construction layers ----------------
BOX = {(i, j, k): (x, y, z) for i, x in enumerate((-A, A)) for j, y in enumerate((-WIDTH / 2, WIDTH / 2)) for k, z in enumerate((0, HT))}
def b2(i, j, k): return P2(BOX[(i, j, k)])
def horizon(op=0.9, w=4): seg((-50, CY), (W_PX + 50, CY), HOR, w, op)

def box(level):
    op, w, fop = (0.75, 5, 0.9) if level == "new" else (0.35, 4, 0.55)
    xi = 0 if C[0] < 0 else 1; yj = 0 if C[1] < 0 else 1
    fillpoly([b2(xi, 0, 0), b2(xi, 1, 0), b2(xi, 1, 1), b2(xi, 0, 1)], FACE_R, fop)   # end face (spans width)
    fillpoly([b2(0, yj, 0), b2(1, yj, 0), b2(1, yj, 1), b2(0, yj, 1)], FACE_L, fop)   # side face (spans length)
    for i in (0, 1):
        for j in (0, 1): ext_line(b2(i, j, 0), b2(i, j, 1), GRN, w, op, 0.6, 0.6)
    for j in (0, 1):
        for k in (0, 1):
            p, q = b2(0, j, k), b2(1, j, k)
            ext_line(p, q, BLU, w, op, 0.3, 0.3); to_vp(p, VPX, BLU, w, op)
    for i in (0, 1):
        for k in (0, 1):
            p, q = b2(i, 0, k), b2(i, 1, k)
            ext_line(p, q, ORG, w, op, 0.3, 0.3); to_vp(q, VPY, ORG, w, op)

def style(level, wn, wf):
    return (PUR, wn, 1.0) if level == "new" else (LAV, wf, 0.85)

def center_plane(level):
    c, w, op = style(level, 5, 2.5)
    for x in (-A, A):
        seg(P2((x, -WIDTH/2, 0)), P2((x, WIDTH/2, HT)), c, w * 0.55, op)
        seg(P2((x, WIDTH/2, 0)), P2((x, -WIDTH/2, HT)), c, w * 0.55, op)
    ext_line(P2((-A, 0, HT/2)), P2((A, 0, HT/2)), c, w, op, 0.08, 0.08)          # spine
    plane = [P2((-A, 0, 0)), P2((A, 0, 0)), P2((A, 0, HT)), P2((-A, 0, HT))]
    if level == "new": fillpoly(plane, PUR, 0.07)
    path(plane, c, w * 0.55, op, close=True)

SECT = {name: slice_x(x) for name, x in STATIONS}
def rect_for(name, x):
    pts = SECT[name]; ys = [p[0] for p in pts]; zs = [p[1] for p in pts]
    y1, y2, z1, z2 = min(ys), max(ys), max(0.0, min(zs)), max(zs)
    return [(x, y1, z1), (x, y2, z1), (x, y2, z2), (x, y1, z2)]
def section_planes(level):
    c, w, op = style(level, 4.5, 2.2)
    for name, x in STATIONS:
        R = rect_for(name, x); R2 = [P2(p) for p in R]
        if level == "new":
            fillpoly(R2, PUR, 0.06)
            seg(R2[0], R2[2], c, 1.5, 0.6); seg(R2[1], R2[3], c, 1.5, 0.6)
        path(R2, c, w, op, close=True)
        seg(P2((x, 0, R[0][2])), P2((x, 0, R[2][2])), c, w * 0.45, op)        # plane centerline from diagonals
        if level == "new" or LABEL_FADED:
            lx, ly = R2[1]; text(lx + 4, ly + 34, name, 26, c, "middle", "bold", op)
def sections(level):
    c, w, op = style(level, 5, 2.5)
    for name, x in STATIONS:
        path([P2((x, y, z)) for y, z in SECT[name]], c, w, op, close=True)

_xt = A * np.sin(np.linspace(-math.pi / 2, math.pi / 2, 400))          # denser near the ends
TOP_CL = [(float(x), float(Z0 + ct(x) * max(0.0, 1 - (abs(x) / A) ** P_X) ** (1 / Q))) for x in _xt]
WIDE_LOOP = slice_z(Z0)
BASE_LOOP = slice_z(0.01)
def contours(level):
    c, w, op = style(level, 4, 2.2)
    path([P2((x, 0, z)) for x, z in TOP_CL], c, w, op)                           # top centerline
    path([P2((x, y, Z0)) for x, y in WIDE_LOOP], c, w, op, close=True)          # widest point, both sides
    path([P2((x, y, 0)) for x, y in BASE_LOOP], c, w, op, close=True)           # bottom edge

# ---------------- silhouette: projected union of dense slices ----------------
def silhouette():
    SC = 3
    img = Image.new("L", (W_PX * SC, H_PX * SC), 0); dr = ImageDraw.Draw(img)
    for x in np.linspace(-A + 0.05, A - 0.05, 260):
        sl = slice_x(x, 161)
        if sl:
            dr.polygon([tuple(v * SC for v in P2((x, y, z))) for y, z in sl], fill=255)
    cs = measure.find_contours(np.array(img) / 255.0, 0.5)
    c = max(cs, key=len)
    P = np.array([(p[1] / SC, p[0] / SC) for p in c])
    P = np.stack([gaussian_filter1d(P[:, 0], 4, mode="wrap"), gaussian_filter1d(P[:, 1], 4, mode="wrap")], 1)
    return [tuple(p) for p in P[::3]]
SIL = silhouette()

# ---------------- object lines: button seams and scroll wheel ----------------
X_SEAM = -8.0                        # seam behind the buttons
def ztop(x, y):
    r = 1 - (abs(x) / A) ** P_X - (abs(y) / b(x)) ** Q
    return float(Z0 + ct(x) * max(0.0, r) ** (1 / Q))
# Scroll wheel: a short horizontal cylinder, axis across the mouse (y), sunk into a slot in the shell
WXC, RW, WW = -29.0, 8.0, 3.5        # wheel center station, radius, half width (mm)
ZC = ztop(WXC, 0) + 4.0 - RW         # wheel stands 4 mm proud of the shell at its crest
WX1, WX2, WY = WXC - 9.5, WXC + 9.5, 4.5   # slot (front to back), half width
def seams3d():
    xs_front = np.linspace(-A + 0.4, WX1, 80); xs_back = np.linspace(WX2, X_SEAM, 40)
    split_front = [(x, 0, ztop(x, 0)) for x in xs_front]
    split_back = [(x, 0, ztop(x, 0)) for x in xs_back]
    cross = [(X_SEAM, y, z) for y, z in sorted([(y, z) for y, z in slice_x(X_SEAM) if z > Z0 + 9])]
    xs = np.linspace(WX1, WX2, 60)
    slot = [(x, WY, ztop(x, WY)) for x in xs] + [(WX2, y, ztop(WX2, y)) for y in np.linspace(WY, -WY, 12)] + \
           [(x, -WY, ztop(x, -WY)) for x in xs[::-1]] + [(WX1, y, ztop(WX1, y)) for y in np.linspace(-WY, WY, 12)]
    return [split_front, split_back, cross, slot]
def seams():
    """2D polylines (no hidden-line removal), used for faded construction."""
    return [[P2(P) for P in ln] for ln in seams3d()]
def _behind_wheel(P):
    P = np.asarray(P, float); v = P - C; Ld = np.linalg.norm(v)
    for t in np.linspace(0.6, 1 - 0.3 / Ld, 120):
        x, y, z = C + t * v
        if abs(y) <= WW and (x - WXC) ** 2 + (z - ZC) ** 2 <= RW ** 2: return True
    return False
def seam_object_lines(c=INK, w=2.4):
    for ln in seams3d():
        run = []
        for P in ln:
            if not _behind_wheel(P): run.append(P2(P))
            else:
                if len(run) > 1: path(run, c, w)
                run = []
        if len(run) > 1: path(run, c, w)

def _inside(P):
    x, y, z = P
    if abs(x) > A or abs(y) > 40 or z < 0 or z > 45: return False
    shell = (z >= 0) and f(np.array(x), np.array(y), np.array(z)) <= 0
    wheel = abs(y) <= WW and (x - WXC) ** 2 + (z - ZC) ** 2 <= RW ** 2
    return bool(shell or wheel)
def _visible(P, tol=0.35):
    P = np.asarray(P, float); v = P - C; Ld = np.linalg.norm(v)
    for t in np.linspace(0.6, 1 - tol / Ld, 160):
        if _inside(C + t * v): return False
    return True
def _above(P): return P[2] > ztop(P[0], P[1]) + 0.05
def wheel_theta():
    a_, b_ = WXC - C[0], ZC - C[2]
    rho, phi = math.hypot(a_, b_), math.atan2(b_, a_)
    d = math.acos(-RW / rho)
    return [phi + d, phi - d]
def wheel_curves():
    th = np.linspace(0, 2 * math.pi, 241)
    out = [[(WXC + RW * math.cos(t), yy, ZC + RW * math.sin(t)) for t in th] for yy in (WW, -WW)]
    for t in wheel_theta():
        out.append([(WXC + RW * math.cos(t), yy, ZC + RW * math.sin(t)) for yy in np.linspace(-WW, WW, 30)])
    return out
def wheel_object_lines(c=INK, w=2.4):
    for crv in wheel_curves():
        run = []
        for P in crv:
            if _above(P) and _visible(P): run.append(P2(P))
            else:
                if len(run) > 1: path(run, c, w)
                run = []
        if len(run) > 1: path(run, c, w)

def wheel_construction(level):
    """Box the wheel, find face centers, fit ellipses, connect with tangent lines (the cylinder method)."""
    new = level == "new"
    bw, bop = (2.2, 0.85) if new else (1.4, 0.45)
    xs, ys, zs = (WXC - RW, WXC + RW), (-WW, WW), (ZC - RW, ZC + RW)
    Bx = lambda i, j, k: P2((xs[i], ys[j], zs[k]))
    for j in (0, 1):
        for k in (0, 1): ext_line(Bx(0, j, k), Bx(1, j, k), BLU, bw, bop, 0.25, 0.25)
    for i in (0, 1):
        for k in (0, 1): ext_line(Bx(i, 0, k), Bx(i, 1, k), ORG, bw, bop, 0.6, 0.6)
    for i in (0, 1):
        for j in (0, 1): ext_line(Bx(i, j, 0), Bx(i, j, 1), GRN, bw, bop, 0.15, 0.15)
    c, w, op = style(level, 3.2, 1.6)
    for j in (0, 1):   # diagonals find each face center
        seg(Bx(0, j, 0), Bx(1, j, 1), c, w * 0.4, op); seg(Bx(1, j, 0), Bx(0, j, 1), c, w * 0.4, op)
    ext_line(P2((WXC, -WW, ZC)), P2((WXC, WW, ZC)), c, w * 0.45, op, 0.9, 0.9)          # axis, toward the width VP
    th = np.linspace(0, 2 * math.pi, 181)
    for yy in (WW, -WW):
        path([P2((WXC + RW * math.cos(t), yy, ZC + RW * math.sin(t))) for t in th], c, w, op, close=True)
    for t in wheel_theta():
        seg(P2((WXC + RW * math.cos(t), -WW, ZC + RW * math.sin(t))), P2((WXC + RW * math.cos(t), WW, ZC + RW * math.sin(t))), c, w, op)

# detail inset (top right): same perspective, magnified about the wheel center
INSET = (612, 70, 1172, 330)     # x0, y0, x1, y1
K_IN = 1.85
def _inset_xf():
    pc = P2((WXC, 0, ZC)); ic = ((INSET[0] + INSET[2]) / 2 + 30, (INSET[1] + INSET[3]) / 2 + 13)
    return lambda q: (ic[0] + K_IN * (q[0] - pc[0]), ic[1] + K_IN * (q[1] - pc[1]))
_clip = [0]
def inset(draw_fn, title):
    x0, y0, x1, y1 = INSET
    pc = P2((WXC, 0, ZC))
    a(f'<circle cx="{pc[0]:.1f}" cy="{pc[1]:.1f}" r="46" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="7 5"/>')
    seg((pc[0] + 12, pc[1] - 44), ((x0 + x1) / 2 - 60, y1), INK, 1.4)
    _clip[0] += 1; cid = f"ins{_clip[0]}"
    a(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="white" stroke="{INK}" stroke-width="1.6"/>')
    a(f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/></clipPath><g clip-path="url(#{cid})">')
    XF[0] = _inset_xf()
    draw_fn()
    XF[0] = None
    a("</g>")
    text(x0 + 14, y0 + 26, title, 17, "#555", "start", "bold", bg="white")

# =====================================================================================
# Planning figures: third-angle multiview with cutting planes, and section views
# =====================================================================================
CPL = "26 7 7 7 7 7"      # cutting plane dash
CHN = "18 5 5 5"          # centerline dash
GRN_D, BLU_D, ORG_D = "#2f9e3a", "#1f86b8", "#d9811a"   # dimension colors (darker versions of the axis colors)
def arrowhead(x, y, ang, c, L=15, hw=4.5):
    bx, by = x - L * math.cos(ang), y - L * math.sin(ang)
    px, py = -math.sin(ang) * hw, math.cos(ang) * hw
    a(f'<polygon points="{x:.1f},{y:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{c}"/>')
def hdim(x1, x2, yd, yf1, yf2, label, c):
    for x, yf in ((x1, yf1), (x2, yf2)):
        s_ = 1 if yd > yf else -1
        seg((x, yf + 6 * s_), (x, yd + 9 * s_), c, 1.2)
    seg((x1, yd), (x2, yd), c, 1.2); arrowhead(x1, yd, math.pi, c); arrowhead(x2, yd, 0, c)
    text((x1 + x2) / 2, yd + 8, label, 22, c, bg="white")
def vdim(y1, y2, xd, xf1, xf2, label, c):
    for y, xf in ((y1, xf1), (y2, xf2)):
        s_ = 1 if xd > xf else -1
        seg((xf + 6 * s_, y), (xd + 9 * s_, y), c, 1.2)
    seg((xd, y1), (xd, y2), c, 1.2); arrowhead(xd, y1, -math.pi / 2, c); arrowhead(xd, y2, math.pi / 2, c)
    text(xd, (y1 + y2) / 2 + 8, label, 22, c, bg="white")
def dash(p, q, c, w, d, op=1.0):
    a(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{c}" stroke-width="{w}" '
      f'stroke-opacity="{op}" stroke-dasharray="{d}"/>')

def envelope(axis, n=260):
    """Orthographic silhouette: boundary of {f <= 0} projected along axis ('x', 'y', or 'z')."""
    xs = np.linspace(-60, 60, n); ys = np.linspace(-40, 40, int(n * 0.7)); zs = np.linspace(-1, 45, int(n * 0.45))
    X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
    Fv = f(X, Y, Z); Fv = np.where(Z < 0, 1.0, Fv)
    if axis == "y":   M, u, v = Fv.min(1), xs, zs      # front view (x, z)
    elif axis == "z": M, u, v = Fv.min(2), xs, ys      # top view (x, y)
    else:             M, u, v = Fv.min(0), ys, zs      # side view (y, z)
    c = max(measure.find_contours(M.T, 0.0), key=len)
    return [(float(np.interp(p[1], np.arange(len(u)), u)), float(np.interp(p[0], np.arange(len(v)), v))) for p in c]

SC_O = 4.0    # px per mm in the multiview
MV_W, MV_H = 1200, 860
def fig_multiview():
    # third angle: top view above the front view, right side view to the right of the front view
    fx0, fz0 = 110 + A * SC_O, 660           # front view origin (x = 0, z = 0) on screen
    ty0 = fz0 - HT * SC_O - 150 - (WIDTH / 2) * SC_O   # top view centerline (y = 0)
    rx0 = fx0 + A * SC_O + 170 + (WIDTH / 2) * SC_O    # right side view centerline
    FV = lambda x, z: (fx0 + x * SC_O, fz0 - z * SC_O)
    TV = lambda x, y: (fx0 + x * SC_O, ty0 + y * SC_O)
    RV = lambda y, z: (rx0 - y * SC_O, fz0 - z * SC_O)
    # projection guides between views (behind everything)
    for x in (-A, A):
        dash(FV(x, HT + 3), TV(x, WIDTH / 2 + 3), "#9aa0a6", 1.0, "5 4")
    for z in (0, HT):
        dash(FV(A + 3, z), RV(WIDTH / 2 + 3, z), "#9aa0a6", 1.0, "5 4")
    # silhouettes (outline weight)
    path([FV(x, z) for x, z in envelope("y")], INK, 3.2, close=True)
    path([TV(x, y) for x, y in envelope("z")], INK, 3.2, close=True)
    path([RV(y, z) for y, z in envelope("x")], INK, 3.2, close=True)
    # centerlines
    dash(TV(-A - 6, 0), TV(A + 6, 0), INK, 1.0, CHN)
    dash(RV(0, -4), RV(0, HT + 6), INK, 1.0, CHN)
    # object lines, top view: button split, seam behind the buttons, wheel slot and wheel
    seg(TV(-A + 0.4, 0), TV(WX1, 0), INK, 1.8); seg(TV(WX2, 0), TV(X_SEAM, 0), INK, 1.8)
    ys_seam = [y for y, z in slice_x(X_SEAM) if z > Z0 + 9]
    seg(TV(X_SEAM, min(ys_seam)), TV(X_SEAM, max(ys_seam)), INK, 1.8)
    path([TV(WX1, -WY), TV(WX2, -WY), TV(WX2, WY), TV(WX1, WY)], INK, 1.8, close=True)
    xw = [x for x in np.linspace(WXC - RW, WXC + RW, 400) if ZC + math.sqrt(max(0, RW**2 - (x - WXC)**2)) > ztop(x, WW)]
    path([TV(xw[0], -WW), TV(xw[-1], -WW), TV(xw[-1], WW), TV(xw[0], WW)], INK, 1.8, close=True)
    # object lines, front view: seam behind the buttons, wheel
    zs_seam = [z for y, z in slice_x(X_SEAM) if z > Z0 + 9]
    seg(FV(X_SEAM, min(zs_seam)), FV(X_SEAM, max(zs_seam)), INK, 1.8)
    th = np.linspace(0, math.pi, 200)
    arc = [(WXC + RW * math.cos(t), ZC + RW * math.sin(t)) for t in th]
    arc = [p for p in arc if p[1] > ztop(p[0], 0)]
    path([FV(x, z) for x, z in arc], INK, 1.8)
    dash(FV(WXC - RW - 4, ZC), FV(WXC + RW + 4, ZC), INK, 0.9, CHN); dash(FV(WXC, ZC - 4), FV(WXC, ZC + RW + 4), INK, 0.9, CHN)
    # cutting plane lines on the top view, arrows show the direction of sight (toward the nose)
    for name, x in STATIONS:
        yh = WIDTH / 2 + 7
        p1, p2 = TV(x, -yh), TV(x, yh)
        dash(p1, p2, PUR, 2.8, CPL)
        for p in (p1, p2):
            seg(p, (p[0] - 24, p[1]), PUR, 2.8); arrowhead(p[0] - 24, p[1], math.pi, PUR, 18, 6.5)
        text(p1[0] - 6, p1[1] - 14, name, 24, PUR, "middle", "bold")
        text(p2[0] - 6, p2[1] + 34, name, 24, PUR, "middle", "bold")
    # dimensions: length (blue) under the front view, width (orange) under the side view, height (green) beside it
    hdim(FV(-A, 0)[0], FV(A, 0)[0], fz0 + 62, fz0 + 2, fz0 + 2, f"{L:.0f}", BLU_D)
    hdim(RV(WIDTH / 2, 0)[0], RV(-WIDTH / 2, 0)[0], fz0 + 62, fz0 - Z0 * SC_O, fz0 - Z0 * SC_O, f"{WIDTH:.0f}", ORG_D)
    vdim(RV(0, HT)[1], RV(0, 0)[1], RV(-WIDTH / 2, 0)[0] + 62, RV(0, HT)[0], RV(-WIDTH / 2 + 6, 0)[0], f"{HT:.0f}", GRN_D)
    # view labels
    text(fx0, fz0 + 125, "FRONT", 15, "#555")
    text(TV(A, 0)[0] + 70, ty0 + 5, "TOP", 15, "#555", "start")
    text(rx0, fz0 + 125, "RIGHT SIDE", 15, "#555")

def hatch(points, spacing=9, c=INK):
    global _hid
    _hid += 1; cid = f"hc{_hid}"
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    a(f'<clipPath id="{cid}"><polygon points="{pts}"/></clipPath><g clip-path="url(#{cid})">')
    xs = [p[0] for p in points]; ys = [p[1] for p in points]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); hgt = y1 - y0
    t = x0 - hgt
    while t < x1:
        seg((t, y1), (t + hgt, y0), c, 0.9); t += spacing
    a("</g>")
_hid = 0

SC_S = 5.0    # px per mm in the section views
SV_W, SV_H = 1200, 900
def vdim_small(y1, y2, xd, xf1, xf2, label, c):
    """Short vertical dimension: arrows outside, value beside."""
    for y, xf in ((y1, xf1), (y2, xf2)):
        s_ = 1 if xd > xf else -1
        seg((xf + 6 * s_, y), (xd + 9 * s_, y), c, 1.2)
    seg((xd, y1 - 24), (xd, y2 + 24), c, 1.2)
    arrowhead(xd, y1, math.pi / 2, c); arrowhead(xd, y2, -math.pi / 2, c)
    text(xd + 12, (y1 + y2) / 2 + 8, label, 22, c, "start")
def fig_sections():
    cells = [(300, 270), (900, 270), (300, 660), (900, 660)]      # (center x, base line y) for A, B, C, D
    for (name, x), (cx, by) in zip(STATIONS, cells):
        pts = SECT[name]
        ys = [p[0] for p in pts]; zs = [p[1] for p in pts]
        zmin = max(0.0, min(zs)); zmax = max(zs)
        Pp = [(cx + y * SC_S, by - z * SC_S) for y, z in pts]       # viewed toward the nose: +y to the right
        R = [(cx + min(ys) * SC_S, by - zmin * SC_S), (cx + max(ys) * SC_S, by - zmin * SC_S),
             (cx + max(ys) * SC_S, by - zmax * SC_S), (cx + min(ys) * SC_S, by - zmax * SC_S)]
        # base line (z = 0), the mouse sits on it
        dash((R[0][0] - 40, by), (R[1][0] + 12, by), "#9aa0a6", 1.2, "5 4")
        path(R, LAV, 2.0, 0.95, close=True)                         # the section plane rectangle
        fillpoly(Pp, "#f3f5f7"); hatch(Pp)
        path(Pp, INK, 3.2, close=True)
        dash((cx, by - zmin * SC_S + 14), (cx, by - zmax * SC_S - 14), INK, 1.0, CHN)
        hdim(R[0][0], R[1][0], by + 58, R[0][1], R[1][1], f"{max(ys) - min(ys):.0f}", ORG_D)
        if zmin > 0.5:   # smaller (gap) dimension closest to the section, larger one stacked outside it
            vdim_small(R[1][1], by, R[1][0] + 44, R[1][0], R[1][0] + 12, f"{zmin:.0f}", GRN_D)
            vdim(R[2][1], R[1][1], R[1][0] + 104, R[2][0], R[1][0], f"{zmax - zmin:.0f}", GRN_D)
        else:
            vdim(R[2][1], R[1][1], R[1][0] + 52, R[2][0], R[1][0], f"{zmax - zmin:.0f}", GRN_D)
        text(cx, by + 120, f"SECTION {name}-{name}", 20, PUR, weight="bold")
    text(SV_W / 2, SV_H - 30, "Dashed gray line is the base the mouse sits on. Sections A-A and D-D sit above it.", 16, "#555")

# ---------------- figures ----------------
def f1(): horizon(); box("new")
def f2(): horizon(0.5); box("faded"); center_plane("new")
def f3(): horizon(0.5); box("faded"); center_plane("faded"); section_planes("new")
def f4():
    global LABEL_FADED
    horizon(0.5); box("faded"); center_plane("faded"); LABEL_FADED = True; section_planes("faded"); LABEL_FADED = False; sections("new")
def f5(): horizon(0.5); box("faded"); section_planes("faded"); sections("faded"); contours("new")
def f6(): horizon(0.5); box("faded"); section_planes("faded"); sections("faded"); contours("faded"); path(SIL, PUR, 5.5, close=True)
def _faded_form():
    horizon(0.5); box("faded"); section_planes("faded"); sections("faded"); contours("faded")
    path(SIL, LAV, 3.0, 0.9, close=True)
def f7():
    _faded_form()
    for ln in seams(): path(ln, LAV, 2.0, 0.9)
    wheel_construction("new")
    def detail():
        path(SIL, LAV, 3.0, 0.9, close=True); contours("faded")
        for ln in seams(): path(ln, LAV, 2.0, 0.9)
        wheel_construction("new")
    inset(detail, "DETAIL: SCROLL WHEEL (SHORT HORIZONTAL CYLINDER)")
def f8():
    horizon(0.3); box("faded"); section_planes("faded"); sections("faded"); contours("faded"); wheel_construction("faded")
    seam_object_lines()
    wheel_object_lines()
    path(SIL, INK, 5.0, close=True)
def f9():
    seam_object_lines()
    wheel_object_lines()
    path(SIL, INK, 5.0, close=True)

FIGS = [("complex_00a_multiview", fig_multiview), ("complex_00b_section_views", fig_sections), ("complex_01_box_it", f1), ("complex_02_center_plane", f2), ("complex_03_section_planes", f3),
        ("complex_04_sections", f4), ("complex_05_contour_lines", f5), ("complex_06_silhouette", f6),
        ("complex_07_scroll_wheel", f7), ("complex_08_object_and_outline", f8), ("complex_09_final_overlay", f9)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    SIZES = {"complex_00a_multiview": (MV_W, MV_H), "complex_00b_section_views": (SV_W, SV_H)}
    for n, fn in FIGS:
        start(*SIZES.get(n, (W_PX, H_PX))); fn(); save(os.path.join(out, n))
    print("stations", [(n, round(x, 1)) for n, x in STATIONS], "HT", round(HT, 1), "WIDTH", round(WIDTH, 1),
          "VPX", [round(v) for v in VPX], "VPY", [round(v) for v in VPY])

"""ME1670 Orthographic and Isometric figures: one guide block drawn both ways.

Walkthrough A builds the third-angle multiview from a given isometric.
Walkthrough B builds the isometric from the multiview.
Style matches the HD Perspective figures: construction lines in the axis colors
(blue carries length, orange carries depth, green carries height), the step's new element
in bold purple, earlier construction faded, final lines in ink.

The block is an extruded profile with a vertical through hole, in grid units (one dot space = one unit).
Visible and hidden lines are found by casting rays from each edge toward the viewer.
Run:  python3 ortho_figs.py OUTPUT_DIR
"""
import math, os, sys
import numpy as np, cairosvg
from shapely.geometry import Polygon
from shapely.ops import unary_union
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

W_PX, H_PX = 1200, 860
GRN, BLU, ORG = "#4fcf4f", "#3aa6d4", "#f09a2a"
GRN_D, BLU_D, ORG_D = "#2f9e3a", "#1f86b8", "#d9811a"
PUR, LAV, INK, GREY, DOT = "#8b17c9", "#c9a6e8", "#1a1a1a", "#555555", "#c4c4c4"
W_OUT, W_OBJ, W_HID, W_CEN = 4.6, 2.4, 2.0, 1.4
D_HID, D_CEN = "10 6", "24 6 6 6"

# ---------------- the guide block (grid units) ----------------
PROFILE = [(0, 0), (12, 0), (12, 3), (4, 3), (4, 6), (2, 9), (0, 9)]   # (x, z), extruded along y
L_, D_, H_ = 12, 8, 9
HC, HR, HZ = (8.0, 4.0), 1.0, 3.0                                      # hole center (x, y), radius, depth
_PX = np.array([p[0] for p in PROFILE], float); _PZ = np.array([p[1] for p in PROFILE], float)

def _in_profile(x, z):
    """Strictly inside the profile polygon (vectorized, small margin)."""
    inside = np.zeros_like(x, bool); n = len(PROFILE)
    for i in range(n):
        x1, z1, x2, z2 = _PX[i], _PZ[i], _PX[(i + 1) % n], _PZ[(i + 1) % n]
        crosses = ((z1 > z) != (z2 > z))
        xi = x1 + (z - z1) * (x2 - x1) / np.where(z2 - z1 == 0, 1e-12, z2 - z1)
        inside ^= crosses & (x < xi)
    dmin = np.full_like(x, 1e9)
    for i in range(n):
        x1, z1, x2, z2 = _PX[i], _PZ[i], _PX[(i + 1) % n], _PZ[(i + 1) % n]
        vx, vz = x2 - x1, z2 - z1; L2 = vx * vx + vz * vz
        t = np.clip(((x - x1) * vx + (z - z1) * vz) / L2, 0, 1)
        dmin = np.minimum(dmin, np.hypot(x - x1 - t * vx, z - z1 - t * vz))
    return inside & (dmin > 1e-4)
def inside(P):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    hole = ((x - HC[0]) ** 2 + (y - HC[1]) ** 2 < HR ** 2 - 1e-4) & (z < HZ + 1e-4)
    return _in_profile(x, z) & (y > 1e-4) & (y < D_ - 1e-4) & ~hole

def edges(view_dir):
    """3D polylines of every edge, plus the hole's silhouette lines for this view direction."""
    E = []
    n = len(PROFILE)
    for i in range(n):
        (x1, z1), (x2, z2) = PROFILE[i], PROFILE[(i + 1) % n]
        for y in (0, D_):
            E.append(np.linspace((x1, y, z1), (x2, y, z2), 120))
        E.append(np.linspace((x1, 0, z1), (x1, D_, z1), 120))
    th = np.linspace(0, 2 * math.pi, 241)
    for z in (0, HZ):
        E.append(np.stack([HC[0] + HR * np.cos(th), HC[1] + HR * np.sin(th), np.full_like(th, z)], 1))
    d = np.array(view_dir[:2], float)
    if np.linalg.norm(d) > 1e-9:
        nrm = np.array([-d[1], d[0]]) / np.linalg.norm(d)
        for s in (1, -1):
            cx, cy = HC[0] + s * HR * nrm[0], HC[1] + s * HR * nrm[1]
            E.append(np.linspace((cx, cy, 0), (cx, cy, HZ), 60))
    return E

def visibility(Pts, view_dir):
    v = np.array(view_dir, float); v /= np.linalg.norm(v)
    ts = np.arange(0.03, 30, 0.03)
    Q = Pts[:, None, :] + ts[None, :, None] * v[None, None, :]
    return ~inside(Q).any(1)

def runs(E, view_dir):
    """Split every edge into visible and hidden runs."""
    vis, hid = [], []
    for e in E:
        ok = visibility(e, view_dir)
        start = 0
        for i in range(1, len(e) + 1):
            if i == len(e) or ok[i] != ok[start]:
                seg = e[start:i + 1] if i < len(e) else e[start:i]
                if len(seg) > 1: (vis if ok[start] else hid).append(seg)
                start = i
    return vis, hid

# ---------------- svg helpers ----------------
S = []
def a(s): S.append(s)
CUR = [W_PX]
def start(w=W_PX, h=H_PX):
    S.clear(); CUR[0] = w
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">')
    a(f'<rect width="{w}" height="{h}" fill="white"/>')
def save(name):
    a("</svg>"); svg = "\n".join(S)
    open(name + ".svg", "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=name + ".png", output_width=CUR[0] * 2)
def path(pts, c, w, op=1.0, close=False, dash=None, fill="none"):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    tag = "polygon" if close else "polyline"
    d = f' stroke-dasharray="{dash}"' if dash else ""
    cap = "butt" if dash else "round"
    a(f'<{tag} points="{p}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-opacity="{op}" '
      f'stroke-linecap="{cap}" stroke-linejoin="round"{d}/>')
def seg(p, q, c, w, op=1.0, dash=None): path([p, q], c, w, op, dash=dash)
def dot(p, r, c, op=1.0): a(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{c}" fill-opacity="{op}"/>')
def ring(p, r, c, w=2.5): a(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="white" stroke="{c}" stroke-width="{w}"/>')
def arrowhead(x, y, ang, c, L=16, hw=6):
    bx, by = x - L * math.cos(ang), y - L * math.sin(ang)
    px, py = -math.sin(ang) * hw, math.cos(ang) * hw
    a(f'<polygon points="{x:.1f},{y:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{c}"/>')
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

def new_or_faded(level, c):
    """(color, width, opacity) for a construction line of axis color c."""
    return (c, 3.4, 0.9) if level == "new" else (c, 2.0, 0.35)

# ---------------- generic line work for any projection ----------------
def outline_polygon(proj):
    """Outline: boundary of the union of every projected face of the block."""
    faces = []
    n = len(PROFILE)
    for y in (0, D_):
        faces.append([proj((x, y, z)) for x, z in PROFILE])
    for i in range(n):
        (x1, z1), (x2, z2) = PROFILE[i], PROFILE[(i + 1) % n]
        faces.append([proj((x1, 0, z1)), proj((x2, 0, z2)), proj((x2, D_, z2)), proj((x1, D_, z1))])
    polys = [Polygon(f).buffer(0) for f in faces]
    polys = [p for p in polys if p.area > 1e-6]
    U = unary_union(polys).buffer(0.01).buffer(-0.01)
    return list(U.exterior.coords)

def _near_any(pts2, lines2, tol):
    """True for each 2D point within tol of any 2D polyline."""
    out = np.zeros(len(pts2), bool)
    for ln in lines2:
        A = ln[:-1]; B = ln[1:]; V = B - A; L2 = (V ** 2).sum(1); L2[L2 == 0] = 1e-12
        for k in range(0, len(pts2), 400):
            P = pts2[k:k + 400]
            t = np.clip(((P[:, None, :] - A[None]) * V[None]).sum(2) / L2[None], 0, 1)
            d = np.linalg.norm(P[:, None, :] - (A[None] + t[..., None] * V[None]), axis=2).min(1)
            out[k:k + 400] |= d < tol
    return out

def linework(proj, view_dir, unit_px, with_hidden=True):
    """Returns 2D visible runs, 2D hidden runs (minus any that coincide with visible lines), outline."""
    vis, hid = runs(edges(view_dir), view_dir)
    to2 = lambda r: np.array([proj(p) for p in r])
    V2 = [to2(r) for r in vis]
    V2 = [r for r in V2 if np.linalg.norm(r[-1] - r[0]) > 0.5 or np.ptp(r, 0).max() > 0.5]
    H2 = []
    if with_hidden:
        for r in hid:
            r2 = to2(r)
            if np.ptp(r2, 0).max() < 0.5: continue
            keep = ~_near_any(r2, V2, 0.06 * unit_px)
            st = None
            for i, k in enumerate(list(keep) + [False]):
                if k and st is None: st = i
                if not k and st is not None:
                    if i - st > 2: H2.append(r2[st:i])
                    st = None
    return V2, H2, outline_polygon(proj)

def ink(V2, H2, OUT, show_hidden=True):
    if show_hidden:
        for r in H2: path(r, INK, W_HID, dash=D_HID)
    for r in V2: path(r, INK, W_OBJ)
    path(OUT, INK, W_OUT, close=True)

# =====================================================================================
# Multiview layout (third angle), matching the assignment template:
# top view upper left, front view lower left, right side view lower right, isometric upper right.
# =====================================================================================
U = 34.0
X0, Y0 = 150.0, 742.0            # front view origin (x = 0, z = 0)
GAP = 2
YT = Y0 - (H_ + GAP) * U          # top view: y = 0 (front edge) on this line
XR = X0 + (L_ + GAP) * U          # right view: y = 0 (front edge) on this line
F = lambda x, z: (X0 + x * U, Y0 - z * U)
T = lambda x, y: (X0 + x * U, YT - y * U)
R = lambda y, z: (XR + y * U, Y0 - z * U)
PF = lambda P: F(P[0], P[2]); PT = lambda P: T(P[0], P[1]); PR = lambda P: R(P[1], P[2])
VIEWS = {"front": (PF, (0, -1, 0)), "top": (PT, (0, 0, 1)), "right": (PR, (1, 0, 0))}
LW = {k: linework(p, d, U) for k, (p, d) in VIEWS.items()}

def grid_sq():
    for i in range(-3, 30):
        for j in range(-4, 22):
            x, y = X0 + i * U, Y0 - j * U
            if 20 < x < W_PX - 20 and 30 < y < H_PX - 30 and not (x > XR - U * 0.5 and y < YT + U * 0.5):
                dot((x, y), 1.7, DOT)

# small isometric of the block in the template's upper right quadrant
SI, ISO_C = 15.0, (XR + 4.2 * U + 14, (YT - D_ * U + YT) / 2 - 8)
C30, S30 = math.cos(math.pi / 6), 0.5
def iso_raw(P): return ((P[0] + P[1]) * C30, (P[0] - P[1]) * S30 - P[2])
_ib = np.array([iso_raw((x, y, z)) for x in (0, L_) for y in (0, D_) for z in (0, H_)])
_imid = (_ib.min(0) + _ib.max(0)) / 2
def ISO_S(P):
    u, v = iso_raw(P); return (ISO_C[0] + SI * (u - _imid[0]), ISO_C[1] + SI * (v - _imid[1]))
ISO_VIEW = (1, -1, 1)
LW_ISO_S = linework(ISO_S, ISO_VIEW, SI, with_hidden=False)

def given_iso(label=True):
    for i in range(-40, 41):
        for j in range(-40, 41):
            p = ISO_S((i, j, 0))
            if XR - 6 < p[0] < XR + D_ * U + 70 and YT - D_ * U - 30 < p[1] < YT + 6:
                dot(p, 1.3, DOT)
    V2, H2, OUT = LW_ISO_S
    for r in V2: path(r, INK, 1.6)
    path(OUT, INK, 3.0, close=True)
    if label: text(XR + 8, YT + 34, "ISOMETRIC", 15, GREY, "start")

def view_labels():
    text(X0 + 8, YT - D_ * U - 16, "TOP", 15, GREY, "start")
    text(X0 + 8, Y0 + 40, "FRONT", 15, GREY, "start")
    text(XR + 8, Y0 + 40, "RIGHT SIDE", 15, GREY, "start")

EXT = 0.6
def boxes(level):
    """The three view rectangles drawn as projectors in the color of the size they carry."""
    cB, wB, oB = new_or_faded(level, BLU); cG, wG, oG = new_or_faded(level, GRN); cO, wO, oO = new_or_faded(level, ORG)
    for x in (0, L_):                                       # length: front up through top (blue)
        seg(F(x, -EXT), T(x, D_ + EXT), cB, wB, oB)
    for z in (0, H_):                                       # height: front across to right (green)
        seg(F(-EXT, z), R(D_ + EXT, z), cG, wG, oG)
    for y in (0, D_):                                       # depth: top view and right view (orange)
        seg(T(-EXT, y), T(L_ + EXT, y), cO, wO, oO)
        seg(R(y, -EXT), R(y, H_ + EXT), cO, wO, oO)

def size_labels():
    text(F(L_ / 2, 0)[0], Y0 + 40, "12", 22, BLU_D, bg="white")
    text(X0 - 30, F(0, H_ / 2)[1] + 8, "9", 22, GRN_D, bg="white")
    text(X0 - 30, T(0, D_ / 2)[1] + 8, "8", 22, ORG_D, bg="white")
    text(R(D_ / 2, 0)[0], Y0 + 40, "8", 22, ORG_D, bg="white")
    text(R(D_, H_ / 2)[0] + 30, R(0, H_ / 2)[1] + 8, "9", 22, GRN_D, bg="white")

def front_edge_marks():
    text(T(L_ / 2, 0)[0], YT + 26, "front edge", 15, ORG_D, bg="white")
    a(f'<g transform="rotate(-90 {XR - 14:.1f} {R(0, H_ / 2)[1]:.1f})">')
    text(XR - 14, R(0, H_ / 2)[1], "front edge", 15, ORG_D, bg="white")
    a("</g>")

def profile_step(level):
    c, w, op = (PUR, 3.6, 1.0) if level == "new" else (LAV, 2.2, 0.9)
    pc = lambda col: new_or_faded(level, col)
    for x in (2, 4):                                        # chamfer and step, projected up into the top view
        cc, ww, oo = pc(BLU); seg(F(x, 3 if x == 4 else 9), T(x, D_ + EXT), cc, ww * 0.8, oo)
    for z in (3, 6):                                        # step and chamfer, projected across into the right view
        cc, ww, oo = pc(GRN); seg(F(4 if z == 3 else 4, z), R(D_ + EXT, z), cc, ww * 0.8, oo)
    path([F(x, z) for x, z in PROFILE], c, w, op, close=True)
    for x in (2, 4): seg(T(x, 0), T(x, D_), c, w, op)
    for z in (3, 6): seg(R(0, z), R(D_, z), c, w, op)

def hole_step(level):
    c, w, op = (PUR, 3.6, 1.0) if level == "new" else (LAV, 2.2, 0.9)
    cc, ww, oo = new_or_faded(level, BLU)
    for x in (7, 9): seg(T(x, HC[1]), F(x, HZ + 0.4), cc, ww * 0.65, oo)
    cc, ww, oo = new_or_faded(level, ORG)
    th = np.linspace(0, 2 * math.pi, 120)
    path([T(HC[0] + HR * math.cos(t), HC[1] + HR * math.sin(t)) for t in th], c, w, op)
    # centerlines
    seg(T(HC[0] - 1.8, HC[1]), T(HC[0] + 1.8, HC[1]), c, 1.6, op, D_CEN)
    seg(T(HC[0], HC[1] - 1.8), T(HC[0], HC[1] + 1.8), c, 1.6, op, D_CEN)
    seg(F(HC[0], -0.8), F(HC[0], HZ + 0.8), c, 1.6, op, D_CEN)
    seg(R(HC[1], -0.8), R(HC[1], HZ + 0.8), c, 1.6, op, D_CEN)
    for x in (7, 9): seg(F(x, 0), F(x, HZ), c, w * 0.7, op, D_HID)
    for y in (3, 5): seg(R(y, 0), R(y, HZ), c, w * 0.7, op, D_HID)
    if level == "new":                                      # depth measured from the front edge, same in both views
        for p0, p1, lab in ((T(10.6, 0), T(10.6, HC[1]), "4"), (R(0, 4.5), R(HC[1], 4.5), "4")):
            seg(p0, p1, ORG_D, 1.4)
            ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
            arrowhead(p1[0], p1[1], ang, ORG_D, 12, 4.5); arrowhead(p0[0], p0[1], ang + math.pi, ORG_D, 12, 4.5)
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            if abs(p0[0] - p1[0]) < 1: text(mx + 16, my + 8, lab, 20, ORG_D, "start")
            else: text(mx, my - 10, lab, 20, ORG_D)
        seg(T(HC[0] + 1.8, HC[1]), T(10.9, HC[1]), ORG_D, 1.0, 0.8)
        seg(R(HC[1], HZ + 0.8), R(HC[1], 4.8), ORG_D, 1.0, 0.8)

def multiview_ink(hidden=True):
    for k in ("front", "top", "right"):
        V2, H2, OUT = LW[k]; ink(V2, H2, OUT, hidden)
    # centerlines for the hole in every view
    seg(T(HC[0] - 1.6, HC[1]), T(HC[0] + 1.6, HC[1]), INK, W_CEN, dash=D_CEN)
    seg(T(HC[0], HC[1] - 1.6), T(HC[0], HC[1] + 1.6), INK, W_CEN, dash=D_CEN)
    seg(F(HC[0], -0.6), F(HC[0], HZ + 0.6), INK, W_CEN, dash=D_CEN)
    seg(R(HC[1], -0.6), R(HC[1], HZ + 0.6), INK, W_CEN, dash=D_CEN)

def mA1(): grid_sq(); given_iso(); boxes("new"); size_labels(); front_edge_marks(); view_labels()
def mA2(): grid_sq(); given_iso(); boxes("faded"); profile_step("new"); view_labels()
def mA3(): grid_sq(); given_iso(); boxes("faded"); profile_step("faded"); hole_step("new"); view_labels()
def mA4(): grid_sq(); given_iso(); boxes("faded"); profile_step("faded"); hole_step("faded"); multiview_ink(); view_labels()
def mA5(): multiview_ink(); view_labels()

# =====================================================================================
# Line types
# =====================================================================================
def fig_line_types():
    rows = [("Outline", "Darkest. The outside boundary of each view.", INK, W_OUT, None),
            ("Object line", "Visible edges inside the outline.", INK, W_OBJ, None),
            ("Hidden line", "Edges behind the surface you're looking at. Short, even dashes.", INK, W_HID, D_HID),
            ("Centerline", "Marks the axis of a hole or cylinder. Long dash, short dash.", INK, W_CEN, D_CEN),
            ("Construction", "Light. Boxes and projection lines. Stays on the underlay only.", BLU, 2.0, None)]
    for i, (name, desc, c, w, d) in enumerate(rows):
        y = 70 + i * 62
        seg((60, y), (330, y), c, w, 0.45 if name == "Construction" else 1.0, d)
        text(370, y + 7, name, 21, INK, "start", "bold")
        text(540, y + 7, desc, 19, GREY, "start")
    text(60, 70 + 5 * 62 + 4, "Where two lines fall in the same place, the visible line wins, then hidden, then centerline.", 19, INK, "start")

# =====================================================================================
# View directions: the block with the three viewing arrows, and the views they produce
# =====================================================================================
def fig_view_directions():
    SB, C0 = 26.0, (345.0, 440.0)
    def P(Pt):
        u, v = iso_raw(Pt); return (C0[0] + SB * (u - _imid[0]), C0[1] + SB * (v - _imid[1]))
    V2, H2, OUT = linework(P, ISO_VIEW, SB, with_hidden=False)
    for r in V2: path(r, INK, W_OBJ)
    path(OUT, INK, W_OUT, close=True)
    def arrow3(p0, p1, c, lab, off):
        a0, a1 = P(p0), P(p1)
        seg(a0, a1, c, 4); arrowhead(a1[0], a1[1], math.atan2(a1[1] - a0[1], a1[0] - a0[0]), c, 22, 9)
        text(a0[0] + off[0], a0[1] + off[1], lab, 22, c, "middle", "bold")
    arrow3((6, -9, 1.5), (6, -1.2, 1.5), BLU_D, "FRONT", (-10, 30))
    arrow3((6, 6, 16.5), (6, 6, 10.2), GRN_D, "TOP", (0, -14))
    arrow3((18.5, 4, 1.5), (13.2, 4, 1.5), ORG_D, "RIGHT", (10, 34))
    # small multiview on the right, third angle
    s = 17.0; fx, fz = 700.0, 690.0
    ff = lambda P_: (fx + P_[0] * s, fz - P_[2] * s)
    tt = lambda P_: (fx + P_[0] * s, fz - (H_ + 2) * s - P_[1] * s)
    rr = lambda P_: (fx + (L_ + 2) * s + P_[1] * s, fz - P_[2] * s)
    for proj, d, lab, lp, col in ((ff, (0, -1, 0), "FRONT", (fx, fz + 34), BLU_D), (tt, (0, 0, 1), "TOP", (fx, fz - (H_ + 2 + D_) * s - 14), GRN_D),
                                  (rr, (1, 0, 0), "RIGHT SIDE", (fx + (L_ + 2) * s, fz + 34), ORG_D)):
        V2, H2, OUT = linework(proj, d, s)
        for r in H2: path(r, INK, 1.6, dash="7 5")
        for r in V2: path(r, INK, 1.9)
        path(OUT, INK, 3.4, close=True)
        text(lp[0], lp[1], lab, 17, col, "start", "bold")
    # alignment guides
    for x in (0, L_): seg(ff((x, 0, H_ + 0.3)), tt((x, -0.3, 0)), "#9aa0a6", 1.0, 1.0, "5 4")
    for z in (0, H_): seg(ff((L_ + 0.3, 0, z)), rr((-0.3, 0, z)), "#9aa0a6", 1.0, 1.0, "5 4")

# =====================================================================================
# Walkthrough B: the isometric from the multiview
# =====================================================================================
SB = 38.0
_C = (600.0, 440.0)
def P(Pt):
    u, v = iso_raw(Pt); return (_C[0] + SB * (u - _imid[0]), _C[1] + SB * (v - _imid[1]))
LW_ISO = linework(P, ISO_VIEW, SB, with_hidden=False)

def grid_iso():
    for i in range(-30, 31):
        for j in range(-30, 31):
            u, v = (i + j) * C30, (i - j) * S30
            p = (_C[0] + SB * (u - _imid[0] % C30), _C[1] + SB * (v - _imid[1]))
            q = P((i, j, 0))
            if 20 < q[0] < W_PX - 20 and 25 < q[1] < H_PX - 25: dot(q, 1.7, DOT)
    # one isometric lattice covers every z too, because the vertical step equals an x step minus a y step

AX = {0: BLU, 1: ORG, 2: GRN}
def box3(lo, hi, level, colorful=True, c_override=None):
    for ax in range(3):
        o = [k for k in range(3) if k != ax]
        for s1 in (lo[o[0]], hi[o[0]]):
            for s2 in (lo[o[1]], hi[o[1]]):
                p = [0, 0, 0]; q = [0, 0, 0]
                p[ax], q[ax] = lo[ax], hi[ax]; p[o[0]] = q[o[0]] = s1; p[o[1]] = q[o[1]] = s2
                if c_override:
                    c, w, op = c_override
                else:
                    c, w, op = new_or_faded(level, AX[ax])
                seg(P(p), P(q), c, w, op)

def angle_marks():
    o = P((L_, 0, 0))
    seg((o[0] - 150, o[1]), (o[0] + 150, o[1]), "#9aa0a6", 1.2, 1.0, "6 5")
    for sgn in (-1, 1):
        r = 88
        a0 = math.pi if sgn < 0 else 0.0
        a1 = math.pi + math.pi / 6 if sgn < 0 else -math.pi / 6
        pts = [(o[0] + r * math.cos(t), o[1] + r * math.sin(t)) for t in np.linspace(a0, a1, 20)]
        path(pts, GREY, 1.4)
        tm = (a0 + a1) / 2
        text(o[0] + (r + 30) * math.cos(tm), o[1] + (r + 30) * math.sin(tm) + 7, "30°", 18, GREY)

def iso_size_labels():
    pa, pb = P((0, 0, 0)), P((L_, 0, 0)); m = ((pa[0] + pb[0]) / 2 - 24, (pa[1] + pb[1]) / 2 + 30)
    text(m[0], m[1], "12", 22, BLU_D, bg="white")
    pa, pb = P((L_, 0, 0)), P((L_, D_, 0)); m = ((pa[0] + pb[0]) / 2 + 26, (pa[1] + pb[1]) / 2 + 28)
    text(m[0], m[1], "8", 22, ORG_D, bg="white")
    pa, pb = P((L_, 0, 0)), P((L_, 0, H_)); m = ((pa[0] + pb[0]) / 2 - 2, (pa[1] + pb[1]) / 2)
    pa2 = P((0, 0, H_ / 2)); text(pa2[0] - 30, pa2[1] + 8, "9", 22, GRN_D, bg="white")

def blockin(level):
    if level == "new":
        box3((0, 0, 0), (L_, D_, 3), level, c_override=(PUR, 3.0, 1.0))
        box3((0, 0, 0), (4, D_, H_), level, c_override=(PUR, 3.0, 1.0))
    else:
        box3((0, 0, 0), (L_, D_, 3), level, c_override=(LAV, 2.0, 0.9))
        box3((0, 0, 0), (4, D_, H_), level, c_override=(LAV, 2.0, 0.9))

def inclined(level):
    c, w, op = (PUR, 3.6, 1.0) if level == "new" else (LAV, 2.2, 0.9)
    for y in (0, D_):
        seg(P((4, y, 6)), P((2, y, 9)), c, w, op)
    seg(P((4, 0, 6)), P((4, D_, 6)), c, w, op); seg(P((2, 0, 9)), P((2, D_, 9)), c, w, op)
    if level == "new":
        for pt in ((4, 0, 6), (2, 0, 9), (4, D_, 6), (2, D_, 9)): ring(P(pt), 6, PUR, 2.5)
        # measurements along isometric lines, on the near end face
        q0, q1 = P((4.35, 0, 3)), P((4.35, 0, 6))
        seg(q0, q1, GRN_D, 1.4); arrowhead(q1[0], q1[1], -math.pi / 2, GRN_D, 12, 4.5); arrowhead(q0[0], q0[1], math.pi / 2, GRN_D, 12, 4.5)
        text(q0[0] + 12, (q0[1] + q1[1]) / 2 + 8, "3", 20, GRN_D, "start")
        q0, q1 = P((0, -0.5, 9)), P((2, -0.5, 9))
        ang = math.atan2(q1[1] - q0[1], q1[0] - q0[0])
        seg(q0, q1, BLU_D, 1.4); arrowhead(q1[0], q1[1], ang, BLU_D, 12, 4.5); arrowhead(q0[0], q0[1], ang + math.pi, BLU_D, 12, 4.5)
        text((q0[0] + q1[0]) / 2 - 6, (q0[1] + q1[1]) / 2 + 30, "2", 20, BLU_D)

def iso_hole(level):
    c, w, op = (PUR, 3.6, 1.0) if level == "new" else (LAV, 2.2, 0.9)
    cx, cy = HC
    cw = 1.6 if level == "new" else 1.4
    seg(P((cx - 1.9, cy, HZ)), P((cx + 1.9, cy, HZ)), c, cw, op, D_CEN)
    seg(P((cx, cy - 1.9, HZ)), P((cx, cy + 1.9, HZ)), c, cw, op, D_CEN)
    rh = [P((cx - HR, cy - HR, HZ)), P((cx + HR, cy - HR, HZ)), P((cx + HR, cy + HR, HZ)), P((cx - HR, cy + HR, HZ))]
    cc, ww, oo = (BLU, 2.2, 0.9) if level == "new" else (BLU, 1.6, 0.35)
    path(rh, PUR if level == "new" else LAV, 2.0 if level == "new" else 1.5, 0.8 if level == "new" else 0.8, close=True)
    th = np.linspace(0, 2 * math.pi, 121)
    path([P((cx + HR * math.cos(t), cy + HR * math.sin(t), HZ)) for t in th], c, w, op)
    if level == "new":
        for pt in ((cx + HR, cy, HZ), (cx - HR, cy, HZ), (cx, cy + HR, HZ), (cx, cy - HR, HZ)): dot(P(pt), 4.5, PUR)

def iso_ink():
    V2, H2, OUT = LW_ISO
    for r in V2: path(r, INK, W_OBJ)
    path(OUT, INK, W_OUT, close=True)

def iB1(): grid_iso(); box3((0, 0, 0), (L_, D_, H_), "new"); angle_marks(); iso_size_labels()
def iB2(): grid_iso(); box3((0, 0, 0), (L_, D_, H_), "faded"); blockin("new")
def iB3(): grid_iso(); box3((0, 0, 0), (L_, D_, H_), "faded"); blockin("faded"); inclined("new")
def iB4(): grid_iso(); box3((0, 0, 0), (L_, D_, H_), "faded"); blockin("faded"); inclined("faded"); iso_hole("new")
def iB5(): grid_iso(); box3((0, 0, 0), (L_, D_, H_), "faded"); blockin("faded"); inclined("faded"); iso_hole("faded"); iso_ink()
def iB6(): iso_ink()

FIGS = [("ortho_01_view_directions", fig_view_directions, (1200, 800)),
        ("ortho_02_line_types", fig_line_types, (1200, 420)),
        ("ortho_03_box_the_views", mA1, None), ("ortho_04_profile", mA2, None), ("ortho_05_hole", mA3, None),
        ("ortho_06_underlay", mA4, None), ("ortho_07_overlay", mA5, None),
        ("iso_01_box", iB1, None), ("iso_02_block_in", iB2, None), ("iso_03_inclined_face", iB3, None),
        ("iso_04_hole", iB4, None), ("iso_05_underlay", iB5, None), ("iso_06_overlay", iB6, None)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    only = sys.argv[2:] if len(sys.argv) > 2 else None
    for n, fn, size in FIGS:
        if only and n not in only: continue
        start(*(size or (W_PX, H_PX))); fn(); save(os.path.join(out, n))
    print("done")

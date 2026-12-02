"""ME1670 Booleans figures: a block with an arched tunnel cut through it and a cylindrical boss on top,
constructed from discrete prismatic and cylindrical volumes in true 2-point perspective.

Same style as the Complex Forms (mouse) figures and the Cubes and Cylinders pages:
magenta horizon, green verticals, blue length lines (length VP), orange width lines (width VP),
tinted box faces, each step's new volume in bold purple, earlier construction in faded lavender,
object lines and outlines in ink. All text is outlined Roboto paths.

Visible edges come from ray casting against the CSG solid. An edge is a cutting edge (outline) when the
surface just past it, on either side, is background or a farther surface; otherwise it's an object line.
Run:  python3 boolean_figs.py OUTPUT_DIR
"""
import math, os, sys
import numpy as np, cairosvg
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

W_PX, H_PX = 1200, 860
HOR, GRN, BLU, ORG = "#e23be2", "#4fcf4f", "#3aa6d4", "#f09a2a"
PUR, LAV, INK = "#8b17c9", "#c9a6e8", "#1a1a1a"
FACE_L, FACE_R = "#dff3fb", "#f7ecdf"
GRN_D, BLU_D, ORG_D = "#2f9e3a", "#1f86b8", "#d9811a"
GREY = "#555"; GUIDE = "#9aa0a6"

# ---------------- the object (mm). X = length, Y = width, Z = up. Centered on the origin in X and Y. ----------------
L, W, H = 120.0, 50.0, 50.0          # base block
XA, R_A, HS = -25.0, 15.0, 20.0      # arch tunnel: center x, radius (half width), spring height (straight sides)
XB, YB, R_B, HB = 30.0, 0.0, 15.0, 20.0   # boss: center, radius, height above the block
TOP = H + HB

def in_box(x, y, z):    return (np.abs(x) <= L / 2) & (np.abs(y) <= W / 2) & (z >= 0) & (z <= H)
def in_tunnel(x, y, z): return ((np.abs(x - XA) <= R_A) & (z <= HS)) | ((x - XA) ** 2 + (z - HS) ** 2 <= R_A ** 2)
def in_boss(x, y, z):   return ((x - XB) ** 2 + (y - YB) ** 2 <= R_B ** 2) & (z >= H) & (z <= TOP)
def inside(P):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    return (in_box(x, y, z) & ~in_tunnel(x, y, z)) | in_boss(x, y, z)

# ---------------- camera: true 2-point perspective ----------------
YAW = math.radians(-44)
D = 400.0
HOR_Y, BOX_W, BOT_MARGIN = 55.0, 640.0, 95.0
dvec = np.array([math.cos(YAW), math.sin(YAW), 0.0])
up = np.array([0, 0, 1.0]); right = np.cross(dvec, up); right /= np.linalg.norm(right)
BB = [(x, y, z) for x in (-L / 2, L / 2) for y in (-W / 2, W / 2) for z in (0, TOP)]
def _setup(eye):
    C = np.array([0.0, 0.0, TOP / 2]) - D * dvec + np.array([0, 0, eye])
    def pr(P):
        v = np.asarray(P, float) - C; z = v @ dvec
        return np.array([(v @ right) / z, -(v @ up) / z])
    cs = np.array([pr(p) for p in BB])
    F = BOX_W / (cs[:, 0].max() - cs[:, 0].min())
    return C, F, cs * F
lo, hi = 1.0, 500.0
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
NEAR_X = -L / 2 if C[0] < 0 else L / 2      # end face toward the viewer
NEAR_Y = W / 2 if C[1] > 0 else -W / 2      # long face toward the viewer

# ---------------- svg + outlined text ----------------
S = []; CUR_W = [W_PX]
def a(s): S.append(s)
def start(w=W_PX, h=H_PX):
    S.clear(); CUR_W[0] = w
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">')
    a(f'<rect width="{w}" height="{h}" fill="white"/>')
def save(name):
    a("</svg>"); svg = "\n".join(S)
    open(name + ".svg", "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=name + ".png", output_width=CUR_W[0] * 2)
def path(pts, c, w, op=1.0, close=False, fill="none", dash=None):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    tag = "polygon" if close else "polyline"
    d = f' stroke-dasharray="{dash}"' if dash else ""
    a(f'<{tag} points="{p}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-opacity="{op}" '
      f'stroke-linecap="round" stroke-linejoin="round"{d}/>')
def fillpoly(pts, fill, op=1.0):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    a(f'<polygon points="{p}" fill="{fill}" fill-opacity="{op}" stroke="none"/>')
def seg(p, q, c, w, op=1.0, dash=None): path([p, q], c, w, op, dash=dash)
def ext_line(p, q, c, w, op, back=0.25, fwd=0.25):
    p, q = np.array(p), np.array(q); v = q - p
    seg(tuple(p - back * v), tuple(q + fwd * v), c, w, op)
def to_vp(p, vpt, c, w, op):
    p = np.array(p); v = np.array(vpt) - p; n = v / np.linalg.norm(v)
    seg(tuple(p), tuple(p + n * 2500), c, w, op)

_FONT_DIR = os.path.expanduser("~/.fonts/roboto/"); _FONTS = {}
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
        pen = SVGPathPen(gs); gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, cx, y)))
        cmds = pen.getCommands()
        if cmds: d.append(cmds)
        cx += hmtx[g][0] * sc
    if d: a(f'<path d="{" ".join(d)}" fill="{c}" fill-opacity="{op}"/>')

# ---------------- 3D edges of the finished object ----------------
def line3(p, q, n=80):
    return [tuple(np.array(p) + (np.array(q) - np.array(p)) * t) for t in np.linspace(0, 1, n)]
def arc3(center, r, plane, a0, a1, n=120):
    cx_, cy_, cz_ = center; out = []
    for t in np.linspace(a0, a1, n):
        if plane == "xz": out.append((cx_ + r * math.cos(t), cy_, cz_ + r * math.sin(t)))
        else:             out.append((cx_ + r * math.cos(t), cy_ + r * math.sin(t), cz_))
    return out
def boss_tangent_angles():
    """Angles on the boss circle where the line of sight grazes the cylinder (its silhouette lines)."""
    ths = np.linspace(0, 2 * math.pi, 7201)
    g = R_B + (XB - C[0]) * np.cos(ths) + (YB - C[1]) * np.sin(ths)
    return [float(ths[i]) for i in range(len(ths) - 1) if g[i] * g[i + 1] < 0]

def object_edges():
    x0, x1, y0, y1 = -L / 2, L / 2, -W / 2, W / 2
    xl, xr = XA - R_A, XA + R_A
    E = []
    for z in (0, H):                                    # edges along X
        for y in (y0, y1):
            if z == 0: E += [line3((x0, y, z), (xl, y, z)), line3((xr, y, z), (x1, y, z))]
            else:      E += [line3((x0, y, z), (x1, y, z))]
    for x in (x0, x1):                                  # edges along Y
        for z in (0, H): E.append(line3((x, y0, z), (x, y1, z)))
    for x in (x0, x1):                                  # vertical edges
        for y in (y0, y1): E.append(line3((x, y, 0), (x, y, H)))
    for y in (y0, y1):                                  # arch opening on both long faces
        E += [line3((xl, y, 0), (xl, y, HS)), line3((xr, y, 0), (xr, y, HS)), arc3((XA, y, HS), R_A, "xz", 0, math.pi)]
    for x in (xl, xr): E.append(line3((x, y0, 0), (x, y1, 0)))   # bottom edges of the tunnel walls
    E.append(arc3((XB, YB, H), R_B, "xy", 0, 2 * math.pi, 240))  # boss base circle
    E.append(arc3((XB, YB, TOP), R_B, "xy", 0, 2 * math.pi, 240))
    for t in boss_tangent_angles():                     # boss silhouette lines
        px, py = XB + R_B * math.cos(t), YB + R_B * math.sin(t)
        E.append(line3((px, py, H), (px, py, TOP), 40))
    return E

# ---------------- visibility and classification ----------------
def visible(P, step=0.35, inside_fn=None):
    inside_fn = inside_fn or inside
    P = np.atleast_2d(np.asarray(P, float))
    out = np.ones(len(P), bool)
    for i, p in enumerate(P):
        v = C - p; dist = np.linalg.norm(v); u = v / dist
        ts = np.arange(0.9, dist, step)
        out[i] = not inside_fn(p[None, :] + ts[:, None] * u[None, :]).any()
    return out
def ray_depth(sx, sy, tmax=900.0, step=0.35):
    d = dvec + ((sx - CX) / F) * right - ((sy - CY) / F) * up
    d = d / np.linalg.norm(d)
    ts = np.arange(step, tmax, step)
    hits = inside(C[None, :] + ts[:, None] * d[None, :])
    i = np.argmax(hits)
    return ts[i] if hits[i] else np.inf
def classify_points(run3, run2, off=4.0, thresh=5.0):
    """Per point: True (cutting edge) if either side, just past the edge on screen, is background or much farther."""
    n = len(run3); out = np.zeros(n, bool)
    for k in range(n):
        i0, i1 = max(0, k - 1), min(n - 1, k + 1)
        q = np.array(run2[i1]) - np.array(run2[i0])
        if np.linalg.norm(q) < 1e-6: continue
        nrm = np.array([-q[1], q[0]]) / np.linalg.norm(q)
        p = np.array(run2[k]); t0 = np.linalg.norm(np.array(run3[k]) - C)
        for s_ in (1, -1):
            d1 = ray_depth(*(p + s_ * off * nrm)); d2 = ray_depth(*(p + s_ * 2 * off * nrm))
            if not np.isfinite(d1): out[k] = True; break
            # a continuous surface changes depth at a steady rate; a cutting edge jumps
            if np.isfinite(d2) and (d1 - t0) - (d2 - d1) > thresh: out[k] = True; break
    # samples right at a corner probe past the end of the edge; give them their neighbors' class
    ends = [k for k in range(n) if min(np.hypot(*np.subtract(run2[k], run2[0])), np.hypot(*np.subtract(run2[k], run2[-1]))) < 18]
    inner = [k for k in range(n) if k not in ends]
    for k in ends:
        if inner: out[k] = out[min(inner, key=lambda j: abs(j - k))]
    # smooth with a running majority so isolated flips don't split an edge
    w = 4; sm = out.copy()
    for k in range(n):
        seg_ = out[max(0, k - w):k + w + 1]; sm[k] = seg_.sum() * 2 > len(seg_)
    return sm

def visible_runs(edges, inside_fn):
    runs = []
    for e in edges:
        vis = visible(e, inside_fn=inside_fn); run = []
        for p, v in zip(e, vis):
            if v: run.append(p)
            else:
                if len(run) > 1: runs.append(run)
                run = []
        if len(run) > 1: runs.append(run)
    return runs

def build_lines():
    runs = []
    for e in object_edges():
        vis = visible(e); run = []
        for p, v in zip(e, vis):
            if v: run.append(p)
            else:
                if len(run) > 1: runs.append(run)
                run = []
        if len(run) > 1: runs.append(run)
    out = []
    for r3 in runs:
        r2 = [P2(p) for p in r3]
        if sum(np.hypot(*np.subtract(r2[i + 1], r2[i])) for i in range(len(r2) - 1)) < 3: continue
        cls = classify_points(r3, r2)
        start_i = 0
        for k in range(1, len(r3) + 1):
            if k == len(r3) or cls[k] != cls[start_i]:
                piece = r2[start_i:min(k + 1, len(r2))]          # overlap one point so pieces join
                if len(piece) > 1: out.append((piece, "cut" if cls[start_i] else "obj"))
                start_i = k
    return out


# =====================================================================================
# Drafting helpers (planning figures)
# =====================================================================================
CHN = "18 5 5 5"; HID = "9 5"
def arrowhead(x, y, ang, c, L_=15, hw=4.5):
    bx, by = x - L_ * math.cos(ang), y - L_ * math.sin(ang)
    px, py = -math.sin(ang) * hw, math.cos(ang) * hw
    a(f'<polygon points="{x:.1f},{y:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{c}"/>')
def hdim(x1, x2, yd, yf1, yf2, label, c):
    for x, yf in ((x1, yf1), (x2, yf2)):
        s_ = 1 if yd > yf else -1
        seg((x, yf + 6 * s_), (x, yd + 9 * s_), c, 1.2)
    seg((x1, yd), (x2, yd), c, 1.2)
    lo_, hi_ = min(x1, x2), max(x1, x2)
    arrowhead(lo_, yd, math.pi, c); arrowhead(hi_, yd, 0, c)
    text((x1 + x2) / 2, yd + 8, label, 22, c, bg="white")
def vdim(y1, y2, xd, xf1, xf2, label, c):
    for y, xf in ((y1, xf1), (y2, xf2)):
        s_ = 1 if xd > xf else -1
        seg((xf + 6 * s_, y), (xd + 9 * s_, y), c, 1.2)
    seg((xd, y1), (xd, y2), c, 1.2)
    lo_, hi_ = min(y1, y2), max(y1, y2)
    arrowhead(xd, lo_, -math.pi / 2, c); arrowhead(xd, hi_, math.pi / 2, c)
    text(xd, (y1 + y2) / 2 + 8, label, 22, c, bg="white")
def leader(tx, ty, ex, ey, label, c=INK, side=1):
    seg((tx, ty), (ex, ey), c, 1.2); arrowhead(tx, ty, math.atan2(ty - ey, tx - ex), c)
    seg((ex, ey), (ex + side * 16, ey), c, 1.2)
    text(ex + side * 22, ey + 8, label, 22, c, "start" if side > 0 else "end")
def dline(p, q, c, w, d): seg(p, q, c, w, dash=d)

# =====================================================================================
# 00a  Planning multiview (third angle). Front view looks at the arch face, matching the perspective.
# =====================================================================================
SC_O = 3.6
MV_W, MV_H = 1200, 870
def fig_multiview():
    fx0, fz0 = 430, 690                     # front view: x = 0 at fx0 (+X to the LEFT, as in the perspective), z = 0 at fz0
    ty0 = fz0 - TOP * SC_O - 70 - (W / 2) * SC_O   # top view: y = 0 here, +Y (front face) toward the front view
    rx0 = fx0 + (L / 2) * SC_O + 150 + (W / 2) * SC_O
    FV = lambda x, z: (fx0 - x * SC_O, fz0 - z * SC_O)
    TV = lambda x, y: (fx0 - x * SC_O, ty0 + y * SC_O)
    RV = lambda y, z: (rx0 - y * SC_O, fz0 - z * SC_O)       # looking from the -X end, +Y toward the front view
    xl, xr = XA - R_A, XA + R_A
    # projection guides
    for x in (L / 2, -L / 2): dline(FV(x, TOP + 3), TV(x, W / 2 + 3), GUIDE, 1.0, "5 4")
    for z in (0, H, TOP): dline(FV(-L / 2 - 3, z), RV(W / 2 + 3, z), GUIDE, 1.0, "5 4")
    # FRONT: block outline with the arch opening, boss
    outline = [FV(L/2, 0), FV(xr, 0), FV(xr, HS)] + [FV(XA + R_A * math.cos(t), HS + R_A * math.sin(t)) for t in np.linspace(0, math.pi, 60)] \
              + [FV(xl, HS), FV(xl, 0), FV(-L/2, 0), FV(-L/2, H), FV(L/2, H)]
    path(outline, INK, 3.2, close=True)
    path([FV(XB - R_B, H), FV(XB - R_B, TOP), FV(XB + R_B, TOP), FV(XB + R_B, H)], INK, 3.2)
    dline(FV(XB, H - 8), FV(XB, TOP + 8), INK, 1.0, CHN)
    dline(FV(XA, -8), FV(XA, HS + R_A + 8), INK, 1.0, CHN)
    dline(FV(xr - 8, HS), FV(xl + 8, HS), INK, 1.0, CHN)
    # TOP: block, boss circle, hidden tunnel walls
    path([TV(L/2, -W/2), TV(-L/2, -W/2), TV(-L/2, W/2), TV(L/2, W/2)], INK, 3.2, close=True)
    path([TV(XB + R_B * math.cos(t), YB + R_B * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)], INK, 3.2, close=True)
    for x in (xl, xr): dline(TV(x, -W/2), TV(x, W/2), INK, 1.6, HID)
    dline(TV(XB, -W/2 - 8), TV(XB, R_B + 8), INK, 1.0, CHN); dline(TV(XB - R_B - 8, YB), TV(XB + R_B + 8, YB), INK, 1.0, CHN)
    dline(TV(XA, -W/2 - 8), TV(XA, W/2 + 8), INK, 1.0, CHN)
    # RIGHT SIDE (from the -X end): block end, boss, hidden arch crown
    path([RV(-W/2, 0), RV(W/2, 0), RV(W/2, H), RV(-W/2, H)], INK, 3.2, close=True)
    path([RV(-R_B, H), RV(-R_B, TOP), RV(R_B, TOP), RV(R_B, H)], INK, 3.2)
    dline(RV(-W/2, HS + R_A), RV(W/2, HS + R_A), INK, 1.6, HID)
    dline(RV(0, H - 8), RV(0, TOP + 8), INK, 1.0, CHN)
    # dimensions: length (blue), width (orange), height (green)
    yb1, yb2 = fz0 + 55, fz0 + 105
    hdim(FV(XA, 0)[0], FV(-L/2, 0)[0], yb1, fz0 + 8, fz0, f"{XA + L/2:.0f}", BLU_D)          # arch located from the near end
    hdim(FV(L/2, 0)[0], FV(-L/2, 0)[0], yb2, fz0, fz0, f"{L:.0f}", BLU_D)
    ytop = TV(0, -W/2)[1] - 50                                                                   # boss located on the top view, where it's a circle
    hdim(TV(L/2, 0)[0], TV(XB, 0)[0], ytop, TV(L/2, -W/2)[1], TV(XB, -R_B - 8)[1], f"{L/2 - XB:.0f}", BLU_D)
    xd1 = FV(L/2, 0)[0] - 55
    vdim(FV(0, 0)[1], FV(0, H)[1], xd1, FV(L/2, 0)[0], FV(L/2, H)[0], f"{H:.0f}", GRN_D)
    vdim(FV(0, H)[1], FV(0, TOP)[1], xd1, FV(L/2, H)[0], FV(XB + R_B, TOP)[0], f"{HB:.0f}", GRN_D)
    vdim(FV(0, 0)[1], FV(0, HS)[1], FV(-L/2, 0)[0] + 55, FV(-L/2, 0)[0], FV(xl, HS)[0], f"{HS:.0f}", GRN_D)
    vdim(TV(0, -W/2)[1], TV(0, W/2)[1], TV(L/2, 0)[0] - 55, TV(L/2, -W/2)[0], TV(L/2, W/2)[0], f"{W:.0f}", ORG_D)
    t = math.radians(130); tx, ty = FV(XA + R_A * math.cos(t), HS + R_A * math.sin(t))
    leader(tx, ty, tx + 75, FV(0, H)[1] - 40, f"R{R_A:.0f}", INK, 1)
    cxp, cyp = TV(XB, YB); ex, ey = cxp - 95, TV(0, W/2)[1] + 48         # leader points at the circle's center
    dx, dy = cxp - ex, cyp - ey; dl = math.hypot(dx, dy)
    leader(cxp - dx / dl * R_B * SC_O, cyp - dy / dl * R_B * SC_O, ex, ey, f"Ø{2 * R_B:.0f}", INK, -1)
    text(fx0, fz0 + 150, "FRONT", 15, GREY)
    text(TV(-L/2, 0)[0] + 60, ty0 + 5, "TOP", 15, GREY, "start")
    text(rx0, fz0 + 150, "RIGHT SIDE", 15, GREY)

# =====================================================================================
# 00b  Primitives: block minus tunnel plus boss equals the part
# =====================================================================================
def tunnel_inside(P):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    return in_tunnel(x, y, z) & (np.abs(y) <= W / 2) & (z >= 0)
def block_inside(P):
    return in_box(P[..., 0], P[..., 1], P[..., 2])
def boss_inside(P):
    return in_boss(P[..., 0], P[..., 1], P[..., 2])
def box_edges(x0, x1, y0, y1, z0, z1):
    E = []
    for y in (y0, y1):
        for z in (z0, z1): E.append(line3((x0, y, z), (x1, y, z)))
    for x in (x0, x1):
        for z in (z0, z1): E.append(line3((x, y0, z), (x, y1, z)))
        for y in (y0, y1): E.append(line3((x, y, z0), (x, y, z1)))
    return E
def tunnel_tangent_thetas():
    ths = np.linspace(0, math.pi, 3601)
    g = R_A + (XA - C[0]) * np.cos(ths) + (HS - C[2]) * np.sin(ths)
    return [float(ths[i]) for i in range(len(ths) - 1) if g[i] * g[i + 1] < 0]
def tunnel_edges():
    xl, xr = XA - R_A, XA + R_A; E = []
    for y in (-W/2, W/2):
        E += [line3((xl, y, 0), (xr, y, 0)), line3((xl, y, 0), (xl, y, HS)), line3((xr, y, 0), (xr, y, HS)), arc3((XA, y, HS), R_A, "xz", 0, math.pi)]
    for x in (xl, xr): E.append(line3((x, -W/2, 0), (x, W/2, 0)))
    for t in tunnel_tangent_thetas() + [math.pi / 2]:
        px, pz = XA + R_A * math.cos(t), HS + R_A * math.sin(t)
        E.append(line3((px, -W/2, pz), (px, W/2, pz)))
    for x in (xl, xr):  # straight wall silhouettes are the vertical corner lines already
        pass
    return E
def boss_edges():
    E = [arc3((XB, YB, H), R_B, "xy", 0, 2 * math.pi, 240), arc3((XB, YB, TOP), R_B, "xy", 0, 2 * math.pi, 240)]
    for t in boss_tangent_angles():
        px, py = XB + R_B * math.cos(t), YB + R_B * math.sin(t)
        E.append(line3((px, py, H), (px, py, TOP), 40))
    return E

PR_W, PR_H = 1200, 470
def fig_primitives(lines_final):
    cells = [("block", 150), ("tunnel", 430), ("boss", 680), ("part", 980)]
    def mapper(runs2, cx, cy, sc):
        xs = [p[0] for r in runs2 for p in r]; ys = [p[1] for r in runs2 for p in r]
        mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        return lambda p: (cx + (p[0] - mx) * sc, cy + (p[1] - my) * sc)
    # use one scale for all pieces so their sizes compare honestly
    full = [r for r, k in lines_final]
    xs = [p[0] for r in full for p in r]; ys = [p[1] for r in full for p in r]
    sc = 250 / (max(xs) - min(xs))
    cy = 215
    pieces = {
        "block": [[P2(p) for p in r] for r in visible_runs(box_edges(-L/2, L/2, -W/2, W/2, 0, H), block_inside)],
        "tunnel": [[P2(p) for p in r] for r in visible_runs(tunnel_edges(), tunnel_inside)],
        "boss": [[P2(p) for p in r] for r in visible_runs(boss_edges(), boss_inside)],
    }
    # center each piece where it sits in the finished part, relative to the part's center, then place in its cell
    pmx, pmy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    def place(runs2, cx, keep_offset=False):
        rx = [p[0] for r in runs2 for p in r]; ry = [p[1] for r in runs2 for p in r]
        mx, my = (min(rx) + max(rx)) / 2, (min(ry) + max(ry)) / 2
        return [[(cx + (p[0] - mx) * sc, cy + (p[1] - pmy) * sc) for p in r] for r in runs2]
    def width(runs2): rx = [p[0] for r in runs2 for p in r]; return (max(rx) - min(rx)) * sc
    order = [("block", pieces["block"]), ("tunnel", pieces["tunnel"]), ("boss", pieces["boss"]), ("part", full)]
    gap = 110; total = sum(width(r) for _, r in order) + gap * 3
    xcur = (PR_W - total) / 2; centers = {}
    for k, r in order: centers[k] = xcur + width(r) / 2; xcur += width(r) + gap
    for r in place(pieces["block"], centers["block"]): path(r, INK, 2.6)
    for r in place(pieces["tunnel"], centers["tunnel"]): path(r, PUR, 3.0)
    for r in place(pieces["boss"], centers["boss"]): path(r, PUR, 3.0)
    fin = place(full, centers["part"])
    for r, (r0, k) in zip(fin, lines_final): path(r, INK, 4.2 if k == "cut" else 2.0)
    ops = [((centers["block"] + width(pieces["block"]) / 2 + centers["tunnel"] - width(pieces["tunnel"]) / 2) / 2, "−", PUR),
           ((centers["tunnel"] + width(pieces["tunnel"]) / 2 + centers["boss"] - width(pieces["boss"]) / 2) / 2, "+", PUR),
           ((centers["boss"] + width(pieces["boss"]) / 2 + centers["part"] - width(full) / 2) / 2, "=", INK)]
    for x, sym, c in ops: text(x, cy + 14, sym, 54, c, "middle", "bold")
    for k, lab, c in (("block", "BLOCK", GREY), ("tunnel", "SUBTRACT THE TUNNEL", PUR), ("boss", "ADD THE BOSS", PUR), ("part", "THE PART", GREY)):
        text(centers[k], 405, lab, 16, c, "middle", "bold")
    for k, lab in (("block", "a box"), ("tunnel", "a box plus a horizontal cylinder"), ("boss", "a vertical cylinder")):
        text(centers[k], 432, lab, 15, GREY)

# =====================================================================================
# Perspective construction steps
# =====================================================================================
def horizon(op=0.9, w=4): seg((-50, CY), (W_PX + 50, CY), HOR, w, op)
def box_construction(level):
    op, w, fop = (0.75, 5, 0.9) if level == "new" else (0.35, 4, 0.5)
    b = {(i, j, k): P2((x, y, z)) for i, x in enumerate((-L/2, L/2)) for j, y in enumerate((-W/2, W/2)) for k, z in enumerate((0, H))}
    xi = 0 if NEAR_X < 0 else 1; yj = 1 if NEAR_Y > 0 else 0
    fillpoly([b[(xi, 0, 0)], b[(xi, 1, 0)], b[(xi, 1, 1)], b[(xi, 0, 1)]], FACE_R, fop)
    fillpoly([b[(0, yj, 0)], b[(1, yj, 0)], b[(1, yj, 1)], b[(0, yj, 1)]], FACE_L, fop)
    for i in (0, 1):
        for j in (0, 1): ext_line(b[(i, j, 0)], b[(i, j, 1)], GRN, w, op, 0.6, 0.6)
    for j in (0, 1):
        for k in (0, 1):
            p, q = b[(0, j, k)], b[(1, j, k)]
            ext_line(p, q, BLU, w, op, 0.25, 0.25); to_vp(q, VPX, BLU, w, op)
    for i in (0, 1):
        for k in (0, 1):
            p, q = b[(i, 0, k)], b[(i, 1, k)]
            ext_line(p, q, ORG, w, op, 0.3, 0.3); to_vp(p, VPY, ORG, w, op)
def vstyle(level, wn=4.0, wf=2.0):
    return (PUR, wn, 1.0) if level == "new" else (LAV, wf, 0.85)
def box3(x0, x1, y0, y1, z0, z1, c, w, op):
    for e in box_edges(x0, x1, y0, y1, z0, z1): path([P2(p) for p in (e[0], e[-1])], c, w, op)
def tunnel_construction(level):
    c, w, op = vstyle(level)
    xl, xr = XA - R_A, XA + R_A
    box3(xl, xr, -W/2, W/2, 0, HS + R_A, c, w, op)                     # the tunnel's bounding prism
    for y in (-W/2, W/2):
        sq = [(xl, y, HS - R_A), (xr, y, HS - R_A), (xr, y, HS + R_A), (xl, y, HS + R_A)]
        path([P2(p) for p in sq], c, w * 0.6, op, close=True)          # square that holds the circle
        seg(P2(sq[0]), P2(sq[2]), c, 1.4, op * 0.8); seg(P2(sq[1]), P2(sq[3]), c, 1.4, op * 0.8)
        path([P2(p) for p in arc3((XA, y, HS), R_A, "xz", 0, 2 * math.pi, 160)], c, w * 0.9, op, close=True)
        seg(P2((xl, y, HS)), P2((xr, y, HS)), c, 1.4, op * 0.8)       # spring line
    ext_line(P2((XA, -W/2, HS)), P2((XA, W/2, HS)), c, w * 0.6, op, 0.25, 0.25)   # cylinder axis
    if level == "new":
        lx, ly = P2((XA, W/2, HS + R_A)); text(lx - 4, ly - 26, "SUBTRACT", 22, PUR, "middle", "bold")
def boss_construction(level):
    c, w, op = vstyle(level)
    x0, x1, y0, y1 = XB - R_B, XB + R_B, YB - R_B, YB + R_B
    box3(x0, x1, y0, y1, H, TOP, c, w * 0.7, op)                        # square prism that holds the cylinder
    for z in (H, TOP):
        sq = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
        seg(P2(sq[0]), P2(sq[2]), c, 1.4, op * 0.8); seg(P2(sq[1]), P2(sq[3]), c, 1.4, op * 0.8)
        path([P2(p) for p in arc3((XB, YB, z), R_B, "xy", 0, 2 * math.pi, 200)], c, w * 0.9, op, close=True)
    ext_line(P2((XB, YB, H)), P2((XB, YB, TOP)), c, w * 0.5, op, 0.35, 0.35)       # axis
    for t in boss_tangent_angles():
        px, py = XB + R_B * math.cos(t), YB + R_B * math.sin(t)
        seg(P2((px, py, H)), P2((px, py, TOP)), c, w * 0.9, op)
    if level == "new":
        lx, ly = P2((XB, YB, TOP + R_B * 0.2)); text(lx, ly - 52, "ADD", 22, PUR, "middle", "bold")
def object_lines(c=INK, w=2.4, only=None):
    for r2, k in LINES:
        if only is None or k == only: path(r2, c, w)

def s1(): horizon(); box_construction("new")
def s2(): horizon(0.5); box_construction("faded"); tunnel_construction("new")
def s3(): horizon(0.5); box_construction("faded"); tunnel_construction("faded"); boss_construction("new")
def s4():
    horizon(0.4); box_construction("faded"); tunnel_construction("faded"); boss_construction("faded")
    object_lines(INK, 2.4)
def s5():
    horizon(0.4); box_construction("faded"); tunnel_construction("faded"); boss_construction("faded")
    object_lines(INK, 2.4, "obj"); object_lines(PUR, 5.0, "cut")
def s6():
    horizon(0.3); box_construction("faded"); tunnel_construction("faded"); boss_construction("faded")
    object_lines(INK, 2.4, "obj"); object_lines(INK, 5.0, "cut")
def s7():
    object_lines(INK, 2.4, "obj"); object_lines(INK, 5.0, "cut")

LINES = []
FIGS = [("boolean_00a_multiview", lambda: fig_multiview(), (MV_W, MV_H)),
        ("boolean_00b_primitives", lambda: fig_primitives(LINES), (PR_W, PR_H)),
        ("boolean_01_base_block", s1, (W_PX, H_PX)), ("boolean_02_subtract_tunnel", s2, (W_PX, H_PX)),
        ("boolean_03_add_boss", s3, (W_PX, H_PX)), ("boolean_04_object_lines", s4, (W_PX, H_PX)),
        ("boolean_05_cutting_edges", s5, (W_PX, H_PX)), ("boolean_06_underlay", s6, (W_PX, H_PX)),
        ("boolean_07_overlay", s7, (W_PX, H_PX))]
if __name__ == "__main__" and "--test" not in sys.argv:
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    LINES = build_lines()
    for n, fn, size in FIGS:
        start(*size); fn(); save(os.path.join(out, n))
    print("VPX", [round(v) for v in VPX], "VPY", [round(v) for v in VPY], "lines", len(LINES))

if __name__ == "__main__" and "--test" in sys.argv:
    LINES = build_lines()
    print(len(LINES), "visible runs;", sum(k == "cut" for _, k in LINES), "cut")

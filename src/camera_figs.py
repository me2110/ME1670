"""ME1670 HD: Booleans & Complex Forms assignment, Boolean example deliverables.
A simple SLR camera (Canon FT style): a body box, a pentaprism housing (a truncated pyramid),
a lens that's a plain cylinder, and two dials. Three pages, in the style a student submits:
  1. third-angle multiview with three line weights
  2. perspective construction: light construction, object lines, cutting edges
  3. traced overlay: object lines and cutting edges only
Run:  python3 camera_figs.py OUTPUT_DIR
"""
import math, os, sys
import numpy as np
import boolean_figs as bf
from hd3d import Persp, line3, circle3, circle_pt, box_edges

INK = bf.INK
CON = "#8db4d9"          # construction: one light, receding blue
GREY = "#555555"
W_OUT, W_OBJ = 5.0, 2.4

# ---------------- the camera (mm). x across, y depth (lens toward +y), z up ----------------
BX, BY, BZ = 70.0, 20.0, 68.0                    # body half width, half depth, height
PB, PBY, PT, PTY, PZ = 28.0, 20.0, 15.0, 9.0, 92.0   # prism base and top half sizes, top height
LR, LZ, LY0, LY1 = 28.0, 34.0, 20.0, 66.0         # lens radius, axis height, back and front
DIALS = [(44.0, -3.0, 11.0, 77.0), (-46.0, -3.0, 11.0, 79.0)]   # x, y, r, top z (shutter dial, rewind knob)

def inside(P):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    body = (np.abs(x) <= BX) & (np.abs(y) <= BY) & (z >= 0) & (z <= BZ)
    t = (z - BZ) / (PZ - BZ)
    prism = (z >= BZ) & (z <= PZ) & (np.abs(x) <= PB - (PB - PT) * t) & (np.abs(y) <= PBY - (PBY - PTY) * t)
    lens = (x ** 2 + (z - LZ) ** 2 <= LR ** 2) & (y >= LY0) & (y <= LY1)
    out = body | prism | lens
    for dx, dy, r, zt in DIALS:
        out |= ((x - dx) ** 2 + (y - dy) ** 2 <= r * r) & (z >= BZ) & (z <= zt)
    return out

BBOX = ((-BX, BX), (-BY, LY1), (0, PZ))
CAM = Persp(inside, BBOX, yaw_deg=-40, dist=520.0, box_w=760.0, hor_y=-40.0, bot_margin=80.0)
P2 = CAM.P2

def prism_corners(z):
    t = (z - BZ) / (PZ - BZ); hx = PB - (PB - PT) * t; hy = PBY - (PBY - PTY) * t
    return [(-hx, -hy, z), (hx, -hy, z), (hx, hy, z), (-hx, hy, z)]

def edges():
    E = box_edges(-BX, BX, -BY, BY, 0, BZ, 90)
    base, top = prism_corners(BZ), prism_corners(PZ)
    for i in range(4):
        E.append(line3(top[i], top[(i + 1) % 4], 50)); E.append(line3(base[i], top[i], 50))
    for x in (-PB, PB): E.append(line3((x, -PBY, BZ), (x, PBY, BZ), 50))
    for y in (LY0, LY1): E.append(circle3((0, y, LZ), LR, "y", 240))
    for t in CAM.cyl_tangents((0, 0, LZ), LR, "y"):
        p0 = circle_pt((0, LY0, LZ), LR, "y", t); p1 = circle_pt((0, LY1, LZ), LR, "y", t)
        E.append(line3(p0, p1, 50))
    for dx, dy, r, zt in DIALS:
        for z in (BZ, zt): E.append(circle3((dx, dy, z), r, "z", 160))
        for t in CAM.cyl_tangents((dx, dy, 0), r, "z"):
            px, py, _ = circle_pt((dx, dy, 0), r, "z", t); E.append(line3((px, py, BZ), (px, py, zt), 20))
    return E

# ---------------- perspective construction (one light color) ----------------
def ext(p3, q3, w=1.6, back=0.18, fwd=0.18):
    bf.ext_line(P2(p3), P2(q3), CON, w, 1.0, back, fwd)

def box_con(x0, x1, y0, y1, z0, z1, w=1.6, ex=0.18):
    for e in box_edges(x0, x1, y0, y1, z0, z1, 2): ext(e[0], e[-1], w, ex, ex)

def construction():
    box_con(-BX, BX, -BY, BY, 0, BZ, 1.8, 0.22)
    f = [(-BX, BY, 0), (BX, BY, 0), (BX, BY, BZ), (-BX, BY, BZ)]          # front face diagonals find the lens center
    bf.seg(P2(f[0]), P2(f[2]), CON, 1.2); bf.seg(P2(f[1]), P2(f[3]), CON, 1.2)
    box_con(-PB, PB, -PBY, PBY, BZ, PZ, 1.4, 0.12)                         # the prism's bounding box
    top = prism_corners(PZ)
    bf.path([P2(p) for p in top], CON, 1.4, close=True)
    for x in (-PB, PB): bf.seg(P2((x, 0, PZ)), P2((x, 0, BZ)), CON, 1.0)
    for y in (LY0, LY1):                                                   # lens: square prism, diagonals, ellipses
        sq = [(-LR, y, LZ - LR), (LR, y, LZ - LR), (LR, y, LZ + LR), (-LR, y, LZ + LR)]
        bf.path([P2(p) for p in sq], CON, 1.4, close=True)
        bf.seg(P2(sq[0]), P2(sq[2]), CON, 1.0); bf.seg(P2(sq[1]), P2(sq[3]), CON, 1.0)
        bf.path([P2(p) for p in circle3((0, y, LZ), LR, "y", 160)], CON, 1.6, close=True)
    for x in (-LR, LR):
        for z in (LZ - LR, LZ + LR): bf.seg(P2((x, LY0, z)), P2((x, LY1, z)), CON, 1.2)
    ext((0, LY0, LZ), (0, LY1, LZ), 1.0, 0.1, 0.25)
    for dx, dy, r, zt in DIALS:
        box_con(dx - r, dx + r, dy - r, dy + r, BZ, zt, 1.1, 0.1)
        for z in (BZ, zt): bf.path([P2(p) for p in circle3((dx, dy, z), r, "z", 120)], CON, 1.3, close=True)

LINES = []
def ink(lines=None):
    for r2, k in (lines or LINES):
        bf.path(r2, INK, W_OUT if k == "cut" else W_OBJ)

def fig_underlay(): construction(); ink()
def fig_overlay(): ink()

# ---------------- multiview (third angle) ----------------
S_O = 2.9
MV_W, MV_H = 1200, 860
FX0, FZ0 = 130 + BX * S_O, 690            # front view: object x = 0, z = 0
TY0 = FZ0 - PZ * S_O - 60 - LY1 * S_O    # top view: y = 0 line (front edge toward the front view)
RX0 = FX0 + BX * S_O + 70 + LY1 * S_O    # right side view: y = 0 line (front edge toward the front view)
# front view looks at the lens (from +y): screen right is -x. Right side view looks from -x: screen right is -y.
FV = lambda x, z: (FX0 - x * S_O, FZ0 - z * S_O)
TV = lambda x, y: (FX0 - x * S_O, TY0 + y * S_O)
RV = lambda y, z: (RX0 - y * S_O, FZ0 - z * S_O)
CHN = "18 5 5 5"

def rect_pts(f, a0, a1, b0, b1):
    return [f(a0, b0), f(a1, b0), f(a1, b1), f(a0, b1)]
def circ_pts(f, ca, cb, r, n=160):
    return [f(ca + r * math.cos(t), cb + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]

def view(shapes, extra_lines=()):
    """Every shape's edges as object lines, then the union's boundary as the outline."""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    for pts in shapes: bf.path(pts, INK, W_OBJ, close=True)
    for ln in extra_lines: bf.path(ln, INK, W_OBJ)
    U = unary_union([Polygon(p).buffer(0) for p in shapes])
    bf.path(list(U.exterior.coords), INK, W_OUT, close=True)

def fig_multiview():
    # light projection lines tie the views together
    for x in (BX, -BX, PB, -PB, PT, -PT, LR, -LR):
        bf.seg(FV(x, -8), TV(x, -BY - 10), CON, 1.1)
    for z in (0, BZ, PZ, LZ - LR, LZ + LR, DIALS[1][3]):
        bf.seg(FV(BX + 8, z), RV(-BY - 10, z), CON, 1.1)
    # front view
    dial_r = [rect_pts(FV, dx - r, dx + r, BZ, zt) for dx, dy, r, zt in DIALS]
    view([rect_pts(FV, -BX, BX, 0, BZ), [FV(-PB, BZ), FV(-PT, PZ), FV(PT, PZ), FV(PB, BZ)], *dial_r,
          circ_pts(FV, 0, LZ, LR)])
    bf.seg(FV(0, LZ - LR - 8), FV(0, LZ + LR + 8), INK, 1.0, dash=CHN); bf.seg(FV(-LR - 8, LZ), FV(LR + 8, LZ), INK, 1.0, dash=CHN)
    # top view
    corners = [[TV(sx * PB, sy * PBY), TV(sx * PT, sy * PTY)] for sx in (-1, 1) for sy in (-1, 1)]
    view([rect_pts(TV, -BX, BX, -BY, BY), rect_pts(TV, -LR, LR, BY, LY1), rect_pts(TV, -PB, PB, -PBY, PBY),
          rect_pts(TV, -PT, PT, -PTY, PTY)] + [circ_pts(TV, dx, dy, r) for dx, dy, r, zt in DIALS], corners)
    bf.seg(TV(0, BY - 6), TV(0, LY1 + 8), INK, 1.0, dash=CHN)
    for dx, dy, r, zt in DIALS:
        bf.seg(TV(dx - r - 5, dy), TV(dx + r + 5, dy), INK, 1.0, dash=CHN); bf.seg(TV(dx, dy - r - 5), TV(dx, dy + r + 5), INK, 1.0, dash=CHN)
    # right side view (from -x): the rewind knob is nearest and hides the shutter dial behind it
    dx, dy, r, zt = DIALS[1]
    view([rect_pts(RV, -BY, BY, 0, BZ), rect_pts(RV, BY, LY1, LZ - LR, LZ + LR),
          [RV(-PBY, BZ), RV(-PTY, PZ), RV(PTY, PZ), RV(PBY, BZ)], rect_pts(RV, dy - r, dy + r, BZ, zt)])
    bf.seg(RV(BY - 6, LZ), RV(LY1 + 8, LZ), INK, 1.0, dash=CHN)
    # a few overall sizes
    bf.hdim(FV(BX, 0)[0], FV(-BX, 0)[0], FZ0 + 52, FZ0 + 2, FZ0 + 2, "140", INK)
    bf.vdim(FV(0, PZ)[1], FV(0, 0)[1], FV(BX, 0)[0] - 56, FV(PT, PZ)[0], FV(BX, 0)[0], "92", INK)
    bf.hdim(RV(BY, 0)[0], RV(-BY, 0)[0], FZ0 + 52, FZ0 + 2, FZ0 + 2, "40", INK)
    bf.hdim(RV(LY1, 0)[0], RV(BY, 0)[0], FZ0 + 52, FZ0 - (LZ - LR) * S_O + 4, FZ0 + 2, "46", INK)
    xl = RV(LY1, 0)[0]
    bf.vdim(RV(0, LZ + LR)[1], RV(0, LZ - LR)[1], xl - 52, xl, xl, "Ø56", INK)
    bf.text(FV(BX, 0)[0], FZ0 + 112, "FRONT", 15, GREY, "start")
    bf.text(TV(BX, 0)[0], TV(0, -BY)[1] - 14, "TOP", 15, GREY, "start")
    bf.text(RV(LY1, 0)[0], FZ0 + 112, "RIGHT SIDE", 15, GREY, "start")

FIGS = [("camera_01_multiview", fig_multiview, (MV_W, MV_H)),
        ("camera_02_construction", fig_underlay, (1200, 860)),
        ("camera_03_overlay", fig_overlay, (1200, 860))]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    only = sys.argv[2:]
    if not only or any(n != "camera_01_multiview" for n in only):
        LINES[:] = CAM.build_lines(edges(), step=0.5)
    for n, fn, size in FIGS:
        if only and n not in only: continue
        bf.start(*size); fn(); bf.save(os.path.join(out, n))
    print("done", len(LINES))

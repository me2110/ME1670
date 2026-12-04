"""ME1670 HD: Booleans & Complex Forms assignment, Complex Forms example deliverables: a wine glass.
A revolved form, so every cross-section is a circle. Four pages, in the style a student submits:
  1. orthographic multiview (front, top, right side) with cutting plane lines A to E
  2. section views A-A to E-E
  3. perspective construction: light construction, object lines, outlines
  4. traced overlay: object lines and outlines only
Run:  python3 wine_figs.py OUTPUT_DIR
"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
from skimage import measure
from scipy.ndimage import gaussian_filter1d
import boolean_figs as bf
from hd3d import Persp, circle3

INK, GREY = bf.INK, "#555555"
CON = "#8db4d9"
PURC = bf.PUR
W_OUT, W_OBJ = 5.0, 2.4
ORG_D = bf.ORG_D

# ---------------- the glass (mm), revolved about z ----------------
H_ = 180.0; RMAX = 42.0; WALL = 2.0
Z_FOOT, Z_CONE, Z_BOWL, Z_WIDE = 2.0, 9.0, 77.0, 125.0
def r_out(z):
    z = np.asarray(z, float); r = np.zeros_like(z)
    r = np.where(z <= Z_FOOT, 36.0, r)
    cone = 36.0 - (36.0 - 5.0) * (z - Z_FOOT) / (Z_CONE - Z_FOOT)
    r = np.where((z > Z_FOOT) & (z <= Z_CONE), cone, r)
    stem = 4.0 + 1.2 * np.exp(-np.abs(z - Z_CONE) / 3.0) + 1.6 * np.exp(-np.abs(Z_BOWL + 4 - z) / 4.0)
    low = RMAX * np.sqrt(np.clip(1 - ((z - Z_WIDE) / 48.0) ** 2, 0, 1))
    up = RMAX - 8.0 * ((z - Z_WIDE) / (H_ - Z_WIDE)) ** 2
    bowl = np.where(z <= Z_WIDE, low, up)
    r = np.where(z > Z_CONE, np.maximum(stem, np.where(z >= Z_BOWL, bowl, 0)), r)
    return np.where((z < 0) | (z > H_), 0.0, r)
def r_in(z):
    z = np.asarray(z, float)
    return np.where(z >= Z_BOWL + 6, np.maximum(r_out(z) - WALL, 0), 0.0)
def inside(P):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    r = np.hypot(x, y)
    return (z >= 0) & (z <= H_) & (r <= r_out(z)) & ~(r < r_in(z))

R_RIM = float(r_out(H_))
STATIONS = [("A", H_ - 4.0), ("B", Z_WIDE), ("C", 95.0), ("D", 40.0), ("E", 1.0)]

CAM = Persp(inside, ((-RMAX, RMAX), (-RMAX, RMAX), (0, H_)), yaw_deg=-44, dist=620.0, box_w=330.0,
            eye=175.0, tmax=1400.0)
P2 = CAM.P2

# ---------------- silhouette: union of every projected circle ----------------
def silhouette(SC=3):
    img = Image.new("L", (1200 * SC, 860 * SC), 0); dr = ImageDraw.Draw(img)
    for z in np.linspace(0, H_, 500):
        r = float(r_out(z))
        if r <= 0: continue
        dr.polygon([tuple(v * SC for v in P2(p)) for p in circle3((0, 0, z), r, "z", 160)], fill=255)
    c = max(measure.find_contours(np.array(img) / 255.0, 0.5), key=len)
    P = np.array([(p[1] / SC, p[0] / SC) for p in c])
    P = np.stack([gaussian_filter1d(P[:, 0], 2, mode="wrap"), gaussian_filter1d(P[:, 1], 2, mode="wrap")], 1)
    return [tuple(p) for p in P[::2]]

def visible_runs(pts3):
    vis = CAM.visible(pts3, step=0.5, start=0.6); runs, run = [], []
    for p, v in zip(pts3, vis):
        if v: run.append(P2(p))
        else:
            if len(run) > 1: runs.append(run)
            run = []
    if len(run) > 1: runs.append(run)
    return runs

SIL = []
RIM, FOOT_TOP = [], []
def ink():
    for r in FOOT_TOP: bf.path(r, INK, W_OBJ)
    for r in RIM: bf.path(r, INK, W_OUT)
    bf.path(SIL, INK, W_OUT, close=True)

# ---------------- perspective construction (one light color) ----------------
def sq(z, r): return [(-r, -r, z), (r, -r, z), (r, r, z), (-r, r, z)]
def construction():
    for z in (0.0, H_):                                                 # bounding box, extended a little
        s = sq(z, RMAX)
        for i in range(4): bf.ext_line(P2(s[i]), P2(s[(i + 1) % 4]), CON, 1.6, 1.0, 0.15, 0.15)
        bf.seg(P2(s[0]), P2(s[2]), CON, 1.0); bf.seg(P2(s[1]), P2(s[3]), CON, 1.0)
    for x in (-RMAX, RMAX):
        for y in (-RMAX, RMAX): bf.ext_line(P2((x, y, 0)), P2((x, y, H_)), CON, 1.6, 1.0, 0.06, 0.06)
    bf.ext_line(P2((0, 0, 0)), P2((0, 0, H_)), CON, 1.2, 1.0, 0.05, 0.05)        # the spine
    for name, z in STATIONS:                                            # section planes, each with its circle
        r = float(r_out(z)); s = sq(z, r)
        bf.path([P2(p) for p in s], CON, 1.4, close=True)
        bf.seg(P2(s[0]), P2(s[2]), CON, 0.9); bf.seg(P2(s[1]), P2(s[3]), CON, 0.9)
        bf.path([P2(p) for p in circle3((0, 0, z), r, "z", 160)], CON, 1.8, close=True)
        lx, ly = max((P2(p) for p in s), key=lambda q: q[0]); bf.text(lx + 10, ly + 8, name, 20, CON, "start", "bold")

def fig_underlay(): construction(); ink()
def fig_overlay(): ink()

# ---------------- multiview ----------------
S_O = 2.4
FX0, FZ0 = 340.0, 790.0                    # front view: axis x, base z
TY0 = FZ0 - H_ * S_O - 75 - RMAX * S_O       # top view center (y = 0)
RX0 = FX0 + RMAX * S_O * 2 + 170             # right side view axis
FV = lambda x, z: (FX0 + x * S_O, FZ0 - z * S_O)
RV = lambda x, z: (RX0 + x * S_O, FZ0 - z * S_O)
TV = lambda x, y: (FX0 + x * S_O, TY0 + y * S_O)
CHN = "18 5 5 5"; CPL = "26 7 7 7 7 7"; HID = "9 5"
def profile_poly(f):
    zs = np.linspace(0, H_, 400); rs = r_out(zs)
    right = [f(r, z) for r, z in zip(rs, zs)]
    left = [f(-r, z) for r, z in zip(rs[::-1], zs[::-1])]
    return right + left
def side_view(f):
    bf.path(profile_poly(f), INK, W_OUT, close=True)
    bf.seg(f(-36.0, Z_FOOT), f(36.0, Z_FOOT), INK, W_OBJ)               # top edge of the foot
    bf.seg(f(0, -6), f(0, H_ + 8), INK, 1.0, dash=CHN)
def fig_multiview():
    for z in (0, Z_FOOT, H_, Z_WIDE):
        bf.seg(FV(-RMAX - 6, z), RV(RMAX + 10, z), CON, 1.1)
    for x in (-RMAX, RMAX, -R_RIM, R_RIM, -36, 36):
        bf.seg(FV(x, -6), TV(x, -RMAX - 8), CON, 1.1)
    side_view(FV); side_view(RV)
    # top view: widest point is the outline, rim in front of it, the foot hidden below the bowl
    th = np.linspace(0, 2 * math.pi, 200)
    bf.path([TV(RMAX * math.cos(t), RMAX * math.sin(t)) for t in th], INK, W_OUT, close=True)
    for r in (R_RIM, R_RIM - WALL):
        bf.path([TV(r * math.cos(t), r * math.sin(t)) for t in th], INK, W_OBJ, close=True)
    bf.path([TV(36 * math.cos(t), 36 * math.sin(t)) for t in th], INK, 1.6, dash=HID, close=True)
    bf.seg(TV(-RMAX - 8, 0), TV(RMAX + 8, 0), INK, 1.0, dash=CHN); bf.seg(TV(0, -RMAX - 8), TV(0, RMAX + 8), INK, 1.0, dash=CHN)
    # cutting planes on the front view, arrows looking down
    for name, z in STATIONS:
        p1, p2 = FV(-RMAX - 14, z), FV(RMAX + 14, z)
        bf.seg(p1, p2, PURC, 2.6, dash=CPL)
        for p in (p1, p2):
            bf.seg(p, (p[0], p[1] + 22), PURC, 2.6); bf.arrowhead(p[0], p[1] + 22, math.pi / 2, PURC, 16, 6)
        bf.text(p1[0] - 12, p1[1] + 8, name, 22, PURC, "end", "bold")
    bf.vdim(FV(0, H_)[1], FV(0, 0)[1], FV(-RMAX, 0)[0] - 100, FV(-R_RIM, H_)[0], FV(-36, 0)[0], "180", bf.GRN_D)
    bf.hdim(RV(-RMAX, 0)[0], RV(RMAX, 0)[0], FZ0 + 50, RV(-RMAX, Z_WIDE)[1], RV(RMAX, Z_WIDE)[1], "Ø84", ORG_D)
    bf.text(FV(-RMAX, 0)[0], FZ0 + 50, "FRONT", 15, GREY, "start")
    bf.text(TV(RMAX, 0)[0] + 30, TY0 + 5, "TOP", 15, GREY, "start")
    bf.text(RV(RMAX, 0)[0] + 20, FZ0 + 10, "RIGHT SIDE", 15, GREY, "start")

def fig_sections():
    cells = [(220, 230), (600, 230), (980, 230), (400, 620), (800, 620)]
    S = 3.0
    for (name, z), (cx, cy) in zip(STATIONS, cells):
        ro = float(r_out(z)); ri = float(r_in(z))
        th = np.linspace(0, 2 * math.pi, 160, endpoint=False)
        outer = [(cx + ro * S * math.cos(t), cy + ro * S * math.sin(t)) for t in th]
        if ri > 0:
            inner = [(cx + ri * S * math.cos(t), cy + ri * S * math.sin(t)) for t in th]
            ring = outer + [outer[0]] + inner[::-1] + [inner[0]]
            bf.fillpoly(ring, "#f3f5f7"); bf.hatch(ring)
            bf.a(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in outer)}" fill="white" fill-opacity="0" stroke="none"/>')
            bf.path(outer, INK, 3.2, close=True); bf.path(inner, INK, 3.2, close=True)
        else:
            bf.fillpoly(outer, "#f3f5f7"); bf.hatch(outer); bf.path(outer, INK, 3.2, close=True)
        bf.seg((cx - ro * S - 12, cy), (cx + ro * S + 12, cy), INK, 1.0, dash=CHN)
        bf.seg((cx, cy - ro * S - 12), (cx, cy + ro * S + 12), INK, 1.0, dash=CHN)
        lab = f"Ø{2 * ro:.0f}" + (f"  WALL {WALL:.0f}" if ri > 0 else "")
        bf.text(cx, cy + max(ro * S, 20) + 46, lab, 20, ORG_D)
        bf.text(cx, cy + max(ro * S, 20) + 78, f"SECTION {name}-{name}", 20, PURC, "middle", "bold")
    bf.text(600, 840, "Every section of a revolved form is a circle. Only the size changes, so note each diameter.", 16, GREY)

_hid = [0]
def _hatch(points, spacing=9, c=INK):
    _hid[0] += 1; cid = f"wh{_hid[0]}"
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    bf.a(f'<clipPath id="{cid}"><polygon points="{pts}" clip-rule="evenodd"/></clipPath><g clip-path="url(#{cid})">')
    xs = [p[0] for p in points]; ys = [p[1] for p in points]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); hgt = y1 - y0
    t = x0 - hgt
    while t < x1:
        bf.seg((t, y1), (t + hgt, y0), c, 0.9); t += spacing
    bf.a("</g>")
bf.hatch = _hatch

FIGS = [("wineglass_01_multiview", fig_multiview, (1200, 860)), ("wineglass_02_section_views", fig_sections, (1200, 880)),
        ("wineglass_03_construction", fig_underlay, (1200, 860)), ("wineglass_04_overlay", fig_overlay, (1200, 860))]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    SIL[:] = silhouette()
    RIM[:] = visible_runs(circle3((0, 0, H_), R_RIM, "z", 360))
    FOOT_TOP[:] = visible_runs(circle3((0, 0, Z_FOOT), 36.0, "z", 360))
    for n, fn, size in FIGS:
        bf.start(*size); fn(); bf.save(os.path.join(out, n))
    print("done")

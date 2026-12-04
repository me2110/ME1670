"""ME1670 Complex Forms page, "First, Think Simple": how the Ribbon is built, in three steps.
  1. Box it: a 2.0 cube.
  2. Remove two corner cubes (1.6 each) at opposite corners. What's left is a square loop of bars.
  3. Round the six bends (R.9 outside, R.5 inside) and ink the object lines and cutting edges.
Step 3 is the step 2 loop swept as a square bar with rounded bends (inside_sweep, swept_edges).
The ring-intersection code (ring_profile, inside3, probe_arcs, silhouettes) is an earlier approach, kept for reference. Units are tenths of an inch.
Run:  python3 ribbon_figs.py OUTPUT_DIR
"""
import math, os, sys
import numpy as np
import shapely
from shapely.geometry import Polygon
from skimage import measure
import boolean_figs as bf
from hd3d import Persp, line3, box_edges

S_, T_, RO, RI = 20.0, 4.0, 9.0, 5.0       # cube side, wall, outside and inside bend radii
HI = S_ - T_

# world (x, y, z) <-> canonical q, where the removed corners are q = 0 and q = S_
FLIP = [c == "1" for c in os.environ.get("RIBBON_FLIP", "101")]   # which world axes are mirrored to reach the canonical frame
def to_q(P):
    P = np.asarray(P, float)
    return np.stack([S_ - P[..., k] if FLIP[k] else P[..., k] for k in range(3)], -1)
to_w = to_q

# ---------------- step 2: cube minus two corner cubes ----------------
def inside2(P):
    q = to_q(P); e = 1e-4
    inb = (q > e).all(-1) & (q < S_ - e).all(-1)
    return inb & (q.max(-1) > HI + e) & (q.min(-1) < T_ - e)

# ---------------- step 3: three rounded square rings, intersected ----------------
def ring_profile(n=90):
    def rounded_square(a, b, r, m):
        """Square [a, b]^2 with the (a, a) and (b, b) corners rounded to radius r, counterclockwise."""
        pts = [(a + r + r * math.cos(t), a + r + r * math.sin(t)) for t in np.linspace(math.pi, 1.5 * math.pi, m)]
        pts += [(b, a)]
        pts += [(b - r + r * math.cos(t), b - r + r * math.sin(t)) for t in np.linspace(0, 0.5 * math.pi, m)]
        pts += [(a, b)]
        return pts
    outer = rounded_square(0, S_, RO, n); inner = rounded_square(T_, HI, RI, n)
    return Polygon(outer, [inner[::-1]])
PROF = ring_profile()
PROF_PREP = PROF; shapely.prepare(PROF_PREP)
PAIRS = {0: (1, 2), 1: (0, 2), 2: (0, 1)}       # extrusion axis -> profile coordinates
def in_ring(q, ax):
    i, j = PAIRS[ax]
    return shapely.contains_xy(PROF_PREP, q[..., i].ravel(), q[..., j].ravel()).reshape(q.shape[:-1])
def inside3(P):
    q = to_q(P)
    return in_ring(q, 0) & in_ring(q, 1) & in_ring(q, 2)
def sdf(q, ax):
    i, j = PAIRS[ax]
    u, v = q[..., i].ravel(), q[..., j].ravel()
    d = shapely.distance(PROF.boundary, shapely.points(u, v))
    ins = shapely.contains_xy(PROF_PREP, u, v)
    return np.where(ins, -d, d).reshape(q.shape[:-1])

# ---------------- edges ----------------
GRID = (0.0, T_, HI, S_)
def axis_lines():
    L = []
    for ax in range(3):
        i, j = PAIRS[ax]
        for a in GRID:
            for b in GRID:
                pts = np.zeros((241, 3)); pts[:, ax] = np.linspace(0, S_, 241); pts[:, i] = a; pts[:, j] = b
                L.append((pts, ax))
    return L
def probe_edges(lines, inside_q, e=0.06):
    """Keep the parts of candidate lines where 1 or 3 of the 4 surrounding quadrants are solid."""
    out = []
    for pts, ax in lines:
        i, j = PAIRS[ax]; cnt = np.zeros(len(pts), int)
        for si in (-1, 1):
            for sj in (-1, 1):
                p = pts.copy(); p[:, i] += si * e; p[:, j] += sj * e
                cnt += inside_q(p).astype(int)
        ok = (cnt == 1) | (cnt == 3)
        run = []
        for p, k in zip(pts, ok):
            if k: run.append(p)
            else:
                if len(run) > 2: out.append(np.array(run))
                run = []
        if len(run) > 2: out.append(np.array(run))
    return out
def inside2_q(q):
    e = 1e-4
    return (q > e).all(-1) & (q < S_ - e).all(-1) & (q.max(-1) > HI + e) & (q.min(-1) < T_ - e)
def inside3_q(q): return in_ring(q, 0) & in_ring(q, 1) & in_ring(q, 2)

def arc_candidates():
    """Quarter arcs of every rounded profile corner, on every plane where a face can end."""
    C = []
    for ax in range(3):
        i, j = PAIRS[ax]
        for (cu, cv, a0) in ((RO, RO, math.pi), (S_ - RO, S_ - RO, 0.0)):
            for r, (du, dv) in ((RO, (0, 0)), (RI, (T_ - 0, T_ - 0))):
                # inner arcs share the outer arc's center
                for plane in GRID:
                    th = np.linspace(a0, a0 + math.pi / 2, 120)
                    P = np.zeros((len(th), 3)); P[:, ax] = plane
                    P[:, i] = cu + r * np.cos(th); P[:, j] = cv + r * np.sin(th)
                    C.append((P, ax, (cu, cv)))
    return C
def probe_arcs(cands, inside_q, e=0.06):
    out = []
    for P, ax, (cu, cv) in cands:
        i, j = PAIRS[ax]
        rad = np.zeros_like(P); rad[:, i] = P[:, i] - cu; rad[:, j] = P[:, j] - cv
        rad /= np.linalg.norm(rad, axis=1, keepdims=True)
        axv = np.zeros(3); axv[ax] = 1
        cnt = np.zeros(len(P), int)
        for sa in (-1, 1):
            for sr in (-1, 1):
                cnt += inside_q(P + sa * e * axv + sr * e * rad).astype(int)
        ok = (cnt == 1) | (cnt == 3)
        run = []
        for p, k in zip(P, ok):
            if k: run.append(p)
            else:
                if len(run) > 2: out.append(np.array(run))
                run = []
        if len(run) > 2: out.append(np.array(run))
    return out

def silhouettes(cam):
    """Generator lines where the line of sight grazes each rounded bend's cylinder."""
    out = []
    names = "xyz"
    for ax in range(3):
        i, j = PAIRS[ax]
        for (cu, cv, a0) in ((RO, RO, math.pi), (S_ - RO, S_ - RO, 0.0)):
            for r, sgn in ((RO, -1), (RI, 1)):
                ctr = [0.0, 0.0, 0.0]; ctr[i], ctr[j] = cu, cv
                for t in cam.cyl_tangents(tuple(ctr), r, names[ax]):
                    tt = (t - a0) % (2 * math.pi)
                    if tt > math.pi / 2: continue
                    P = np.zeros((241, 3)); P[:, ax] = np.linspace(0, S_, 241)
                    P[:, i] = cu + r * math.cos(t); P[:, j] = cv + r * math.sin(t)
                    rad = np.zeros(3); rad[i], rad[j] = math.cos(t), math.sin(t)
                    ok = inside3_q(P + sgn * 0.06 * rad) & ~inside3_q(P - sgn * 0.06 * rad)
                    run = []
                    for p_, k in zip(P, ok):
                        if k: run.append(p_)
                        else:
                            if len(run) > 2: out.append(np.array(run))
                            run = []
                    if len(run) > 2: out.append(np.array(run))
    return out

LOOP = [tuple(to_w(np.array(v, float))) for v in [(S_, 0, 0), (S_, 0, S_), (0, 0, S_), (0, S_, S_), (0, S_, 0), (S_, S_, 0)]]
def bar_range(v):            # the bar occupies [0, T_] next to a 0 face and [HI, S_] next to an S_ face
    return (0.0, T_) if v == 0 else (HI, S_)
def _bars_and_bends():
    n = len(LOOP); bars, bends = [], []
    for a in range(n):
        Va, Vb = np.array(LOOP[a], float), np.array(LOOP[(a + 1) % n], float)
        k = int(np.argmax(np.abs(Vb - Va))); p1, p2 = [m for m in range(3) if m != k]
        bars.append((k, min(Va[k], Vb[k]) + RO, max(Va[k], Vb[k]) - RO, p1, bar_range(Va[p1]), p2, bar_range(Va[p2])))
    for b in range(n):
        V = np.array(LOOP[b], float); Vp = np.array(LOOP[b - 1], float); Vn = np.array(LOOP[(b + 1) % n], float)
        k1 = int(np.argmax(np.abs(V - Vp))); k2 = int(np.argmax(np.abs(Vn - V))); m = 3 - k1 - k2
        u1 = np.zeros(3); u1[k1] = 1 if V[k1] == S_ else -1
        u2 = np.zeros(3); u2[k2] = 1 if V[k2] == S_ else -1
        bends.append((V - RO * u1 - RO * u2, u1, u2, m, bar_range(V[m])))
    return bars, bends
def inside_sweep(P, e=0.03):
    """The filleted Ribbon: a square bar swept around the loop (straight runs plus quarter-annulus bends)."""
    P = np.asarray(P, float); out = np.zeros(P.shape[:-1], bool)
    bars, bends = _bars_and_bends()
    for k, lo, hi, p1, r1, p2, r2 in bars:
        out |= (P[..., k] >= lo - e) & (P[..., k] <= hi + e) & (P[..., p1] > r1[0] + e) & (P[..., p1] < r1[1] - e) & \
               (P[..., p2] > r2[0] + e) & (P[..., p2] < r2[1] - e)
    for c, u1, u2, m, mr in bends:
        d = P - c; d[..., m] = 0
        a1, a2 = d @ u1, d @ u2; rr = np.hypot(a1, a2)
        out |= (a1 >= -e) & (a2 >= -e) & (rr > RI + e) & (rr < RO - e) & (P[..., m] > mr[0] + e) & (P[..., m] < mr[1] - e)
    return out
def swept_edges(cam):
    """The Ribbon as a square bar swept around the loop: 4 rails (straight runs and quarter arcs) plus bend silhouettes."""
    E = []
    n = len(LOOP)
    for a in range(n):
        Va, Vb = np.array(LOOP[a], float), np.array(LOOP[(a + 1) % n], float)
        k = int(np.argmax(np.abs(Vb - Va))); p1, p2 = [m for m in range(3) if m != k]
        lo = min(Va[k], Vb[k]) + RO; hi = max(Va[k], Vb[k]) - RO          # straight run between the bends
        for o1 in bar_range(Va[p1]):
            for o2 in bar_range(Va[p2]):
                P0 = np.zeros(3); P0[k] = lo; P0[p1] = o1; P0[p2] = o2
                P1 = P0.copy(); P1[k] = hi
                E.append(np.array(line3(P0, P1, 30)))
    names = "xyz"
    for b in range(n):
        V = np.array(LOOP[b], float); Vp = np.array(LOOP[b - 1], float); Vn = np.array(LOOP[(b + 1) % n], float)
        k1 = int(np.argmax(np.abs(V - Vp))); k2 = int(np.argmax(np.abs(Vn - V))); m = 3 - k1 - k2
        u1 = np.zeros(3); u1[k1] = 1 if V[k1] == S_ else -1      # outward, toward the vertex
        u2 = np.zeros(3); u2[k2] = 1 if V[k2] == S_ else -1
        c = V - RO * u1 - RO * u2
        mr = bar_range(V[m])
        for r in (RO, RI):
            th = np.linspace(0, math.pi / 2, 90)
            for mv in mr:
                P = c[None, :] + r * (np.cos(th)[:, None] * u1[None, :] + np.sin(th)[:, None] * u2[None, :])
                P[:, m] = mv
                E.append(P)
            # silhouette generators on this bend's cylinder
            ctr = c.copy(); ctr[m] = 0
            for t in cam.cyl_tangents(tuple(ctr), r, names[m]):
                d = np.zeros(3); i, j = [q for q in range(3) if q != m]; d[i], d[j] = math.cos(t), math.sin(t)
                # keep it only if it falls inside this bend's quarter
                if d @ u1 < -1e-9 or d @ u2 < -1e-9: continue
                P0 = c + r * d; P0[m] = mr[0]; P1 = P0.copy(); P1[m] = mr[1]
                E.append(np.array(line3(P0, P1, 20)))
    return E

PROF_VIS = PROF.buffer(-0.03); shapely.prepare(PROF_VIS)
def inside3_vis(P):
    q = to_q(P); ok = np.ones(q.shape[:-1], bool)
    for ax in range(3):
        i, j = PAIRS[ax]
        ok &= shapely.contains_xy(PROF_VIS, q[..., i].ravel(), q[..., j].ravel()).reshape(q.shape[:-1])
    return ok

def to_world_lines(L): return [to_w(np.asarray(p)) for p in L]

# ---------------- camera, shared by all three steps ----------------
CAM2 = Persp(inside2, ((0, S_), (0, S_), (0, S_)), yaw_deg=-44, dist=110.0, box_w=560.0, hor_y=60.0,
             bot_margin=95.0, tmax=150.0, vis_start=0.12)
CAM3 = Persp(lambda P: inside_sweep(P), ((0, S_), (0, S_), (0, S_)), yaw_deg=-44, dist=110.0, box_w=560.0, hor_y=60.0,
             bot_margin=95.0, tmax=150.0, vis_start=0.12)
P2 = CAM2.P2
VPX, VPY = CAM2.vp([1, 0, 0]), CAM2.vp([0, 1, 0])

def cube_construction(level):
    op, w = (0.85, 4.5) if level == "new" else (0.35, 3.0)
    for e in box_edges(0, S_, 0, S_, 0, S_, 2):
        a3, b3 = np.array(e[0]), np.array(e[-1]); d = np.argmax(np.abs(b3 - a3))
        c = (bf.BLU, bf.ORG, bf.GRN)[d]
        bf.ext_line(P2(a3), P2(b3), c, w, op, 0.18, 0.18)

def corner_cubes(level):
    c, w, op = (bf.PUR, 2.2, 0.75) if level == "new" else (bf.LAV, 2.0, 0.8)
    for lo, hi in (((0, 0, 0), (HI, HI, HI)), ((T_, T_, T_), (S_, S_, S_))):
        qa, qb = np.array(lo, float), np.array(hi, float)
        wa, wb = to_w(qa), to_w(qb)
        x0, x1 = sorted((wa[0], wb[0])); y0, y1 = sorted((wa[1], wb[1])); z0, z1 = sorted((wa[2], wb[2]))
        for e in box_edges(x0, x1, y0, y1, z0, z1, 2): bf.seg(P2(e[0]), P2(e[-1]), c, w, op)

LINES2, LINES3 = [], []
def ink(lines, w_obj=2.6, w_cut=5.2, c=bf.INK):
    for r2, k in lines: bf.path(r2, c, w_cut if k == "cut" else w_obj)
def faded(lines):
    for r2, k in lines: bf.path(r2, bf.LAV, 2.4, 0.9)

def step1(): cube_construction("new")
def step2(): cube_construction("faded"); corner_cubes("new"); ink(LINES2)
def step3(): cube_construction("faded"); faded(LINES2); ink(LINES3)

# ---------------- the figure: three panels ----------------
FW, FH = 1500, 600
REG = None
def fig():
    global REG
    bf.start(FW, FH)
    labels = [("1", "Box it", "a 2.0 cube"), ("2", "Remove two corner cubes", "1.6 cubes at opposite corners"),
              ("3", "Round the bends", "R.9 outside, R.5 inside, then ink")]
    for k, (fn, lab) in enumerate(zip((step1, step2, step3), labels)):
        px0 = k * 500 + 10; pw, ph, py0 = 480, 440, 20
        rx0, ry0, rx1, ry1 = REG
        s = min(pw / (rx1 - rx0), ph / (ry1 - ry0))
        ox = px0 + (pw - s * (rx1 - rx0)) / 2 - s * rx0; oy = py0 + (ph - s * (ry1 - ry0)) / 2 - s * ry0
        bf.a(f'<clipPath id="rp{k}"><rect x="{px0}" y="{py0}" width="{pw}" height="{ph}"/></clipPath>')
        bf.a(f'<g clip-path="url(#rp{k})"><g transform="translate({ox:.2f},{oy:.2f}) scale({s:.4f})">')
        fn()
        bf.a("</g></g>")
        n, t, sub = lab
        bf.text(px0 + pw / 2, 515, f"{n}. {t}", 22, bf.PUR if k else bf.INK, "middle", "bold")
        bf.text(px0 + pw / 2, 545, sub, 18, "#555555")
    for x in (500, 1000): bf.seg((x, 40), (x, 560), "#dddddd", 1.5)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    e2 = to_world_lines(probe_edges(axis_lines(), inside2_q))
    e3 = swept_edges(CAM3)
    LINES2[:] = CAM2.build_lines(e2, step=0.06, thresh=0.6, min_px=30)
    LINES3[:] = CAM3.build_lines(e3, step=0.06, thresh=0.6, min_px=30)
    corners = np.array([P2(p) for p in [(x, y, z) for x in (0, S_) for y in (0, S_) for z in (0, S_)]])
    REG = (corners[:, 0].min() - 90, corners[:, 1].min() - 70, corners[:, 0].max() + 90, corners[:, 1].max() + 70)
    fig(); bf.save(os.path.join(out, "ribbon_think_simple_steps"))
    print("done", len(LINES2), len(LINES3))

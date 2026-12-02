"""ME1670 Booleans page, Common Pitfalls: seven AVOID / PREFERRED figures drawn from the same block model
as boolean_figs.py (block, arched tunnel, cylindrical boss). Each panel reuses the lesson's construction
functions inside a clipped, scaled SVG group. Header and caption layout follow the figure style guide.
Run:  python3 boolean_pitfalls.py OUTPUT_DIR
"""
import math, os, sys, re
import numpy as np
sys.argv_saved = list(sys.argv)
import boolean_figs as bf

W, H = 1340, 640
DIV = 660
RED, OKG, GREY = "#b3261e", "#03893d", "#555555"
FULL = (255, 250, 945, 790)        # scene region (x0, y0, x1, y1) holding the whole part
ZOOM = (440, 430, 900, 790)        # scene region around the tunnel opening
_cid = [0]

def start():
    bf.S.clear(); bf.CUR_W[0] = W
    bf.a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    bf.a(f'<rect width="{W}" height="{H}" fill="white"/>')
    bf.seg((DIV, 30), (DIV, H - 30), "#cfcfcf", 1.5)

def header(asub, psub):
    bf.seg((52, 38), (76, 62), RED, 5); bf.seg((76, 38), (52, 62), RED, 5)
    bf.text(92, 60, "AVOID", 26, RED, "start", "bold")
    bf.text(92 + bf.text_width("AVOID", 26, "bold") + 14, 60, asub, 20, GREY, "start")
    bf.path([(DIV + 52, 50), (DIV + 62, 62), (DIV + 82, 36)], OKG, 5)
    bf.text(DIV + 96, 60, "PREFERRED", 26, OKG, "start", "bold")
    bf.text(DIV + 96 + bf.text_width("PREFERRED", 26, "bold") + 14, 60, psub, 20, GREY, "start")

def caps(xc, lines, y=H - 66):
    for i, l in enumerate(lines): bf.text(xc, y + i * 26, l, 19, bf.INK)

def panel(side, draw, region, recolor=None):
    """Draw a scene function into the left (0) or right (1) panel, scaled to fit and clipped."""
    px0 = 20 if side == 0 else DIV + 20
    pw, ph, py0 = DIV - 40, 470 - 90, 88
    rx0, ry0, rx1, ry1 = region
    s = min(pw / (rx1 - rx0), ph / (ry1 - ry0))
    ox = px0 + (pw - s * (rx1 - rx0)) / 2 - s * rx0
    oy = py0 + (ph - s * (ry1 - ry0)) / 2 - s * ry0
    _cid[0] += 1; cid = f"pc{_cid[0]}"
    bf.a(f'<clipPath id="{cid}"><rect x="{px0}" y="{py0}" width="{pw}" height="{ph}"/></clipPath>')
    bf.a(f'<g clip-path="url(#{cid})"><g transform="translate({ox:.2f},{oy:.2f}) scale({s:.4f})">')
    n0 = len(bf.S)
    draw()
    if recolor:
        for i in range(n0, len(bf.S)): bf.S[i] = recolor(bf.S[i])
    bf.a("</g></g>")

# ---------------- scene pieces ----------------
XL, XR = bf.XA - bf.R_A, bf.XA + bf.R_A
NY, FY = bf.NEAR_Y, -bf.NEAR_Y
def near_square():
    return [(XL, NY, bf.HS - bf.R_A), (XR, NY, bf.HS - bf.R_A), (XR, NY, bf.HS + bf.R_A), (XL, NY, bf.HS + bf.R_A)]
def arch_pts(y):
    return [(XL, y, 0), (XL, y, bf.HS)] + bf.arc3((bf.XA, y, bf.HS), bf.R_A, "xz", math.pi, 0, 80) + [(XR, y, bf.HS), (XR, y, 0)]

def _bbox(pts3, pad=6):
    P = np.array([bf.P2(p) for p in pts3]); return P.min(0) - pad, P.max(0) + pad
def floating_arch():
    """The tunnel and boss inked with no block around them."""
    tb = _bbox([(x, y, z) for x in (XL, XR) for y in (NY, FY) for z in (0, bf.HS + bf.R_A)])
    bb = _bbox([(bf.XB + dx, bf.YB + dy, z) for dx in (-bf.R_B, bf.R_B) for dy in (-bf.R_B, bf.R_B) for z in (bf.H, bf.TOP)])
    for r2, k in LINES_FULL:
        R = np.array(r2)
        for lo, hi in (tb, bb):
            if (R >= lo).all() and (R <= hi).all():
                bf.path(r2, bf.INK, 5.0 if k == "cut" else 2.4)
    bf.path([bf.P2(p) for p in arch_pts(NY)], bf.INK, 2.4)

def half_tunnel():
    c, w, op = bf.vstyle("new")
    sq = near_square()
    bf.path([bf.P2(p) for p in sq], c, w * 0.6, op, close=True)
    bf.path([bf.P2(p) for p in bf.arc3((bf.XA, NY, bf.HS), bf.R_A, "xz", 0, math.pi, 80)], c, w * 0.9, op)
    bf.seg(bf.P2((XL, NY, bf.HS)), bf.P2((XR, NY, bf.HS)), c, 1.4, op * 0.8)
    for x in (XL, XR): bf.seg(bf.P2((x, NY, 0)), bf.P2((x, NY, bf.HS)), c, w * 0.9, op)
    # only the visible top edges of the prism, stopped short by eye
    bf.seg(bf.P2((XL, NY, bf.HS + bf.R_A)), bf.P2((XL, NY * 0.25, bf.HS + bf.R_A)), c, w * 0.7, op)

def rounded_rect_arch():
    rc = bf.R_A * 0.55; top = bf.HS + bf.R_A
    pts = [(XL, NY, 0), (XL, NY, top - rc)]
    pts += [(XL + rc - rc * math.cos(t), NY, top - rc + rc * math.sin(t)) for t in np.linspace(0, math.pi / 2, 20)]
    pts += [(XR - rc + rc * math.sin(t), NY, top - rc + rc * math.cos(t)) for t in np.linspace(0, math.pi / 2, 20)]
    pts += [(XR, NY, top - rc), (XR, NY, 0)]
    bf.path([bf.P2(p) for p in pts], bf.INK, 3.0)

def constructed_arch():
    c, w, op = bf.vstyle("new")
    sq = near_square()
    bf.path([bf.P2(p) for p in sq], c, w * 0.6, op, close=True)
    bf.seg(bf.P2(sq[0]), bf.P2(sq[2]), c, 1.6, op * 0.8); bf.seg(bf.P2(sq[1]), bf.P2(sq[3]), c, 1.6, op * 0.8)
    bf.seg(bf.P2((XL, NY, bf.HS)), bf.P2((XR, NY, bf.HS)), c, 1.6, op * 0.8)
    bf.seg(bf.P2((bf.XA, NY, bf.HS - bf.R_A)), bf.P2((bf.XA, NY, bf.HS + bf.R_A)), c, 1.6, op * 0.8)
    bf.path([bf.P2(p) for p in bf.arc3((bf.XA, NY, bf.HS), bf.R_A, "xz", 0, 2 * math.pi, 160)], c, w * 0.6, op * 0.7, close=True)
    bf.path([bf.P2(p) for p in arch_pts(NY)], bf.INK, 3.0)

def wrong_plane_ellipse():
    c, w, op = bf.vstyle("new")
    bf.path([bf.P2(p) for p in near_square()], bf.LAV, 2.2, 0.9, close=True)
    ctr = (bf.XA, NY, bf.HS)
    bf.path([bf.P2(p) for p in bf.arc3(ctr, bf.R_A, "xy", 0, 2 * math.pi, 160)], RED, 3.2, close=True)
    p, q = bf.P2((bf.XA, NY, bf.HS - bf.R_A * 0.9)), bf.P2((bf.XA, NY, bf.HS + bf.R_A * 0.9))
    bf.seg(p, q, RED, 1.6, 1.0, "8 5")

def right_plane_ellipse():
    c, w, op = bf.vstyle("new")
    bf.path([bf.P2(p) for p in near_square()], bf.LAV, 2.2, 0.9, close=True)
    bf.path([bf.P2(p) for p in bf.arc3((bf.XA, NY, bf.HS), bf.R_A, "xz", 0, 2 * math.pi, 160)], c, 3.4, 1.0, close=True)
    bf.ext_line(bf.P2((bf.XA, NY, bf.HS)), bf.P2((bf.XA, FY, bf.HS)), c, 1.8, 0.9, 0.9, 0.2)

# ---------- pitfall 1: eyeballing openings ----------
def _boss_outline(xc, yc, r, z0, z1, c, w, op=1.0, dash=None):
    """A vertical cylinder outline: full top ellipse, front half of the bottom, two side lines."""
    top = [bf.P2(p) for p in bf.arc3((xc, yc, z1), r, "xy", 0, 2 * math.pi, 160)]
    bot3 = bf.arc3((xc, yc, z0), r, "xy", 0, 2 * math.pi, 160)
    bot = [bf.P2(p) for p in bot3]
    i0 = int(np.argmin([q[0] for q in bot])); i1 = int(np.argmax([q[0] for q in bot]))
    # the half of the bottom ellipse nearer the viewer is the lower half on screen
    a, b = sorted((i0, i1)); arc1 = bot[a:b + 1]; arc2 = bot[b:] + bot[:a + 1]
    d1 = np.mean([np.linalg.norm(np.array(bot3[k]) - np.array(bf.C)) for k in range(a, b + 1)])
    d2 = np.mean([np.linalg.norm(np.array(bot3[k % len(bot3)]) - np.array(bf.C)) for k in list(range(b, len(bot3))) + list(range(0, a + 1))])
    front = arc1 if d1 < d2 else arc2
    if dash is None:                                     # solid: hide what's behind it
        from scipy.spatial import ConvexHull
        pts = np.array(top + bot); hull = ConvexHull(pts)
        bf.fillpoly([tuple(pts[k]) for k in hull.vertices], "white")
    bf.path(top, c, w, op, close=True, dash=dash); bf.path(front, c, w, op, dash=dash)
    j0 = int(np.argmin([q[0] for q in top])); j1 = int(np.argmax([q[0] for q in top]))
    bf.seg(top[j0], bot[i0], c, w, op, dash=dash); bf.seg(top[j1], bot[i1], c, w, op, dash=dash)

def _arch_outline(xc, half, spring, y, c, w, op=1.0, dash=None):
    pts = [(xc - half, y, 0), (xc - half, y, spring)] + bf.arc3((xc, y, spring), half, "xz", math.pi, 0, 80) + \
          [(xc + half, y, spring), (xc + half, y, 0)]
    bf.path([bf.P2(p) for p in pts], c, w, op, dash=dash)

def block_ink():
    L2, W2, H = bf.L / 2, bf.W / 2, bf.H
    NX = bf.NEAR_X; FX = -NX
    sil = [(FX, NY, 0), (NX, NY, 0), (NX, -NY, 0), (NX, -NY, H), (FX, -NY, H), (FX, NY, H)]
    bf.path([bf.P2(p) for p in sil], bf.INK, 5.0, close=True)
    for q in ((NX, NY, 0), (FX, NY, H)): bf.seg(bf.P2((NX, NY, H)), bf.P2(q), bf.INK, 2.4)
    bf.seg(bf.P2((NX, NY, H)), bf.P2((NX, -NY, H)), bf.INK, 2.4)

def eyeballed():
    """Arch and boss placed by eye, with the plan's locations dashed for comparison."""
    block_ink()
    _arch_outline(bf.XA, bf.R_A, bf.HS, NY, GREY, 1.8, 0.8, "9 6")
    _boss_outline(bf.XB, bf.YB, bf.R_B, bf.H, bf.TOP, GREY, 1.8, 0.8, "9 6")
    _arch_outline(bf.XA + 9, bf.R_A * 0.8, bf.HS + 6, NY, bf.INK, 3.0)
    _boss_outline(bf.XB + 13, bf.YB + 6, bf.R_B * 0.72, bf.H, bf.TOP - 4, bf.INK, 3.0)

def laid_out():
    """Openings located from the block's edges, then fitted in the squares the layout makes."""
    c, w, op = bf.PUR, 2.2, 0.9
    L2, W2 = bf.L / 2, bf.W / 2
    for x in (XL, XR):                                   # tunnel sides on the near face, carried over the top
        bf.seg(bf.P2((x, NY, 0)), bf.P2((x, NY, bf.H)), c, w, op)
        bf.seg(bf.P2((x, NY, bf.H)), bf.P2((x, FY, bf.H)), c, w * 0.7, op * 0.8)
    for z in (bf.HS, bf.HS + bf.R_A):                    # spring line and top of the arch across the near face
        bf.seg(bf.P2((-L2, NY, z)), bf.P2((L2, NY, z)), c, w * 0.7, op * 0.8)
    for x in (bf.XB - bf.R_B, bf.XB + bf.R_B):           # the boss square on the top face
        bf.seg(bf.P2((x, -W2, bf.H)), bf.P2((x, W2, bf.H)), c, w * 0.7, op * 0.8)
    for y in (bf.YB - bf.R_B, bf.YB + bf.R_B):
        bf.seg(bf.P2((-L2, y, bf.H)), bf.P2((L2, y, bf.H)), c, w * 0.7, op * 0.8)
    sq = [(bf.XB - bf.R_B, bf.YB - bf.R_B, bf.H), (bf.XB + bf.R_B, bf.YB - bf.R_B, bf.H),
          (bf.XB + bf.R_B, bf.YB + bf.R_B, bf.H), (bf.XB - bf.R_B, bf.YB + bf.R_B, bf.H)]
    bf.seg(bf.P2(sq[0]), bf.P2(sq[2]), c, 1.4, op * 0.8); bf.seg(bf.P2(sq[1]), bf.P2(sq[3]), c, 1.4, op * 0.8)
    for x in (XL, XR, bf.XB - bf.R_B, bf.XB + bf.R_B):   # marks measured on the block's edges from the plan
        px, py = bf.P2((x, NY, 0)) if x in (XL, XR) else bf.P2((x, NY, bf.H))
        bf.a(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="{bf.PUR}"/>')
    overlay(LINES_FULL)

# ---------- pitfall 3: two arcs meeting in a cusp ----------
def _bez(p0, p1, p2, p3, n=60):
    t = np.linspace(0, 1, n)[:, None]
    P = [np.array(q, float) for q in (p0, p1, p2, p3)]
    return (1 - t) ** 3 * P[0] + 3 * (1 - t) ** 2 * t * P[1] + 3 * (1 - t) * t ** 2 * P[2] + t ** 3 * P[3]
def cusp_arch():
    """Each half is tangent to its vertical, but the halves are different curves and meet in a point."""
    sq = near_square()
    bf.path([bf.P2(p) for p in sq], bf.LAV, 2.0, 0.8, close=True)
    peak = (bf.XA, bf.HS + bf.R_A + 1.0)
    left = _bez((XL, bf.HS), (XL, bf.HS + 8), (peak[0] - 7, peak[1] - 4), peak)          # tighter bend
    right = _bez((XR, bf.HS), (XR, bf.HS + 13), (peak[0] + 6, peak[1] - 2.5), peak)      # fuller bend
    for half in (left, right):
        bf.path([bf.P2((x, NY, z)) for x, z in half], bf.INK, 3.0)
    for x in (XL, XR): bf.seg(bf.P2((x, NY, 0)), bf.P2((x, NY, bf.HS)), bf.INK, 3.0)
    px, py = bf.P2((peak[0], NY, peak[1]))
    bf.a(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="16" fill="none" stroke="{RED}" stroke-width="3"/>')

def tangent_dots():
    for p in ((XL, NY, bf.HS), (bf.XA, NY, bf.HS + bf.R_A), (XR, NY, bf.HS)):
        px, py = bf.P2(p); bf.a(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="{OKG}"/>')

# ---------- pitfall 4: minor axis at the wrong angle ----------
def _ellipse_fit(P):
    """Center, semi-axes, and the minor-axis direction of the ellipse through 2D points."""
    x, y = P[:, 0], P[:, 1]
    D = np.stack([x * x, x * y, y * y, x, y, np.ones_like(x)], 1)
    a, b, c, d, e, f = np.linalg.svd(D)[2][-1]
    M = np.array([[a, b / 2], [b / 2, c]]); ctr = np.linalg.solve(2 * M, [-d, -e])
    k = ctr @ M @ ctr - f
    vals, vecs = np.linalg.eigh(M / k)
    semi = 1 / np.sqrt(vals)                 # eigh sorts ascending: the first value is the major axis
    return ctr, semi[0], semi[1], vecs[:, 1]
def _tunnel_ellipse():
    P = np.array([bf.P2(p) for p in bf.arc3((bf.XA, NY, bf.HS), bf.R_A, "xz", 0, 2 * math.pi, 240)])
    return P, _ellipse_fit(P)
def _minor_axis(ctr, bmin, u, c, w, op, ext=2.4, dash=None):
    p, q = ctr - u * bmin * ext, ctr + u * bmin * ext
    bf.seg(tuple(p), tuple(q), c, w, op, dash)
def to_vp_axis(c, w, op):
    p = bf.P2((bf.XA, NY + (NY - FY) * 0.25, bf.HS)); bf.to_vp(p, bf.VPY, c, w, op)
    q = np.array(bf.P2((bf.XA, NY, bf.HS))); v = np.array(bf.VPY) - q; v = v / np.linalg.norm(v)
    t = (ZOOM[2] - 60 - q[0]) / v[0]; lx, ly = q + v * t
    bf.text(lx, ly - 16, "to VP", 20, c, "middle", "bold")
def tilted_ellipse():
    P, (ctr, amaj, bmin, u) = _tunnel_ellipse()
    bf.path([bf.P2(p) for p in near_square()], bf.LAV, 2.0, 0.8, close=True)
    to_vp_axis(bf.LAV, 2.2, 1.0)
    th = math.radians(24); R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    Q = (P - ctr) @ R.T + ctr
    bf.path([tuple(q) for q in Q], RED, 3.4, close=True)
    _minor_axis(ctr, bmin, R @ u, RED, 2.4, 1.0, 3.2, "10 6")
def aligned_ellipse():
    P, (ctr, amaj, bmin, u) = _tunnel_ellipse()
    c, w, op = bf.vstyle("new")
    bf.path([bf.P2(p) for p in near_square()], bf.LAV, 2.0, 0.8, close=True)
    bf.path([tuple(q) for q in P], c, 3.4, 1.0, close=True)
    to_vp_axis(c, 2.4, 1.0)

LINES_FULL = []
LINES_NODEPTH = []
def overlay(lines, all_heavy=False):
    for r2, k in lines:
        bf.path(r2, bf.INK, 5.0 if (all_heavy or k == "cut") else 2.4)

def construction_all():
    bf.horizon(0.3); bf.box_construction("faded"); bf.tunnel_construction("faded"); bf.boss_construction("faded")

CONSTR_COLORS = [bf.GRN, bf.BLU, bf.ORG, bf.LAV, bf.HOR, bf.PUR]
def trace_dark(sv):
    for c in CONSTR_COLORS: sv = sv.replace(f'stroke="{c}"', f'stroke="{bf.INK}"')
    sv = re.sub(r'stroke-opacity="[0-9.]+"', 'stroke-opacity="1"', sv)
    sv = re.sub(r'fill-opacity="[0-9.]+"', 'fill-opacity="0.25"', sv)
    sv = re.sub(r'stroke-width="([0-9.]+)"', lambda m: f'stroke-width="{max(2.6, float(m.group(1)) * 0.9):.1f}"', sv)
    return sv

# ---------------- figures ----------------
def fig1():
    start(); header("openings placed by eye", "laid out from the block")
    panel(0, lambda: (bf.box_construction("faded"), eyeballed()), FULL)
    panel(1, lambda: (bf.box_construction("faded"), laid_out()), FULL)
    caps(330, ["Placed by eye, the arch and boss drift from where", "the plan puts them (dashed). Every size is a guess."])
    caps(1000, ["Mark each opening on the block's edges from your", "plan, carry the marks across, then fit the shapes."])
def fig2():
    start(); header("visible half constructed", "the whole volume")
    panel(0, lambda: (bf.horizon(0.5), bf.box_construction("faded"), half_tunnel()), FULL)
    panel(1, lambda: (bf.horizon(0.5), bf.box_construction("faded"), bf.tunnel_construction("new")), FULL)
    caps(330, ["Only the visible half of the tunnel is built, so the", "back of the opening has nothing to land on."])
    caps(1000, ["The whole tunnel: both squares, both ellipses, and", "the axis. Then ink only what survives."])
def fig3():
    start(); header("two arcs that meet in a point", "one half ellipse")
    panel(0, lambda: (bf.box_construction("faded"), cusp_arch()), ZOOM)
    panel(1, lambda: (bf.box_construction("faded"), constructed_arch(), tangent_dots()), ZOOM)
    caps(330, ["Each half is tangent to its side, but the halves are", "different curves, so they meet in a cusp."])
    caps(1000, ["One smooth half ellipse, tangent to both sides and to", "the top of the square at its center line."])
def fig4():
    start(); header("minor axis tilted", "minor axis toward the VP")
    panel(0, lambda: (bf.box_construction("faded"), tilted_ellipse()), ZOOM)
    panel(1, lambda: (bf.box_construction("faded"), aligned_ellipse()), ZOOM)
    caps(330, ["Right center and right degree, but tilted. Its minor", "axis no longer follows the tunnel."])
    caps(1000, ["Like a pencil's lead through the face, the minor axis", "runs along the tunnel back to its vanishing point."])
def fig5():
    start(); header("outline of the opening only", "the inner wall shows")
    panel(0, lambda: overlay(LINES_NODEPTH), ZOOM)
    panel(1, lambda: overlay(LINES_FULL), ZOOM)
    caps(330, ["Only the outline of the opening. It reads as a flat", "shape painted on the block, not a cut through it."])
    caps(1000, ["The inner wall and the floor line show through", "the opening, so the cut has depth."])
def fig6():
    start(); header("every edge heavy", "weight marks the silhouette")
    panel(0, lambda: overlay(LINES_FULL, True), FULL)
    panel(1, lambda: overlay(LINES_FULL), FULL)
    caps(330, ["Every edge is the same heavy weight, so nothing", "shows where you see past the object."])
    caps(1000, ["Object lines stay medium. The darkest weight is", "saved for edges where you see past the object."])
def fig7():
    start(); header("construction traced over", "construction stays light")
    panel(0, lambda: (construction_all(), overlay(LINES_FULL)), FULL, recolor=trace_dark)
    panel(1, lambda: (construction_all(), overlay(LINES_FULL)), FULL)
    caps(330, ["Construction traced as dark as the object, so the", "part disappears into its own scaffolding."])
    caps(1000, ["Construction stays light and visible under the", "object lines and cutting edges."])

FIGS = [("boolean_pitfall_1_eyeballing_openings", fig1), ("boolean_pitfall_2_half_built", fig2),
        ("boolean_pitfall_3_arch_cusp", fig3), ("boolean_pitfall_4_minor_axis_angle", fig4),
        ("boolean_pitfall_5_missing_depth", fig5), ("boolean_pitfall_6_everything_dark", fig6),
        ("boolean_pitfall_7_construction_traced", fig7)]

def no_depth_edges():
    keep = []
    for e in _orig_edges():
        a3, b3 = np.array(e[0]), np.array(e[-1])
        # drop the tunnel's floor edges and everything on the far face's arch
        if abs(a3[2]) < 1e-6 and abs(b3[2]) < 1e-6 and abs(a3[0] - b3[0]) < 1e-6 and abs(a3[0] - XL) < 1e-6 or \
           abs(a3[2]) < 1e-6 and abs(b3[2]) < 1e-6 and abs(a3[0] - b3[0]) < 1e-6 and abs(a3[0] - XR) < 1e-6:
            continue
        ys = np.array(e)[:, 1]
        xs = np.array(e)[:, 0]
        if np.allclose(ys, FY) and xs.min() >= XL - 1e-6 and xs.max() <= XR + 1e-6:
            continue
        keep.append(e)
    return keep

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    only = sys.argv[2:]
    LINES_FULL[:] = bf.build_lines()
    _orig_edges = bf.object_edges
    bf.object_edges = no_depth_edges
    LINES_NODEPTH[:] = bf.build_lines()
    bf.object_edges = _orig_edges
    for n, fn in FIGS:
        if only and n not in only: continue
        fn(); bf.CUR_W[0] = W; bf.save(os.path.join(out, n))
    print("done")

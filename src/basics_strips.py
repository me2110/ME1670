"""Build the seven Basic Features strips (1338 x 560): 1 planes and sketches, 2 orthographic, 3 isometric."""
import sys, math, os
import numpy as np
import cadquery as cq
from render import *
import parts as PT

def bbox(shape):
    b = shape.BoundingBox(); return (np.array([b.xmin, b.ymin, b.zmin]), np.array([b.xmax, b.ymax, b.zmax]))
def v3(x, y, z): return np.array([x, y, z], float)

# ---------------------------------------------------------------- shared panels
def panel_ortho(P, i, centers=(), callouts=None, reserve_left=0, close=1.2):
    sh = P["solid"]; bb = bbox(sh)
    tri, nrm, acc = tess(sh, P["accent"], tol=0.1, ang=0.3)
    x, y, w, h = panel_box(i)
    mp = Ortho(bb, (x + reserve_left, y, w - reserve_left, h))
    draw_ortho(sh, tri, mp, centers=centers, close=close)
    if callouts: callouts(mp)
    return mp

def panel_iso(P, i, shadow=True, tangents=False, scale_box=0.95, shape=None, accent=None):
    sh = shape or P["solid"]; acc_fn = accent or P["accent"]
    tri, nrm, acc = tess(sh, acc_fn)
    bb = bbox(sh); zg = bb[0][2]
    L = (-0.1, 0.7, 1.0)
    pts = [tri.reshape(-1, 3)]
    if shadow:
        Pp = tri.reshape(-1, 3); k = (Pp[:, 2] - zg) / L[2]; G = Pp - k[:, None] * np.array(L); G[:, 2] = zg; pts.append(G)
    x, y, w, h = panel_box(i)
    mp = Iso(np.concatenate(pts), (x, y, w, h * scale_box))
    if shadow: draw_shadow(tri, mp, zg, L=L)
    draw_body(tri, nrm, acc, mp)
    draw_iso_edges(sh, mp, tangents=tangents)
    return mp, (tri, nrm, acc)

# ---------------------------------------------------------------- sketch primitives
def plane_quad(mp, corners, label=None, lp=None, fill="#f6f2ef", fop=0.55):
    pts = [mp(c) for c in corners]
    path(pts, LGREY, 1.6, 0.9, close=True, fill=fill, fop=fop)
    if label: text(lp[0], lp[1], label, 15, GREY, "start")
def sk(mp, pts, close=True, c=BLUE, w=3.2, fill=None, fop=0.14, dash=None):
    p = [mp(q) for q in pts]
    path(p, c, w, 1.0, close=close, fill=fill or "none", fop=fop, dash=dash)
def arrow3(mp, p0, p1, c=DEEP, w=2.6, L=15):
    a0, a1 = mp(p0), mp(p1); seg(a0, a1, c, w); arrowhead(a1[0], a1[1], math.atan2(a1[1] - a0[1], a1[0] - a0[0]), c, L, 6)
def circle3(origin, u, v, r, n=72, t0=0, t1=2 * math.pi):
    o, u, v = np.array(origin, float), np.array(u, float), np.array(v, float)
    return [o + r * (math.cos(t) * u + math.sin(t) * v) for t in np.linspace(t0, t1, n)]
def ghost(fn, op=0.22):
    a(f'<g opacity="{op}">'); fn(); a("</g>")
def visible_runs(shape, pts, mapper_D=ISO_D):
    """Split sample points into runs hidden/visible from the iso viewer by marching toward the viewer inside the solid."""
    vis = []
    for p in pts:
        hit = False
        for t in np.arange(0.35, 90, 0.9):
            q = p + ISO_D * t
            if shape.isInside(cq.Vector(*q), 1e-4): hit = True; break
        vis.append(not hit)
    return vis
def edge_overlay(shape, mp, edges, c=CORAL_L, w=4.2):
    for e in edges:
        s, t = e.startPoint(), e.endPoint(); n = 24
        pts = [np.array([s.x, s.y, s.z]) * (1 - k) + np.array([t.x, t.y, t.z]) * k for k in np.linspace(0, 1, n)]
        vis = visible_runs(shape, pts); i = 0
        while i < n - 1:
            j = i
            while j + 1 < n and vis[j + 1] == vis[i]: j += 1
            if j > i or True:
                run = [mp(q) for q in pts[i:max(j, i + 1) + 1]]
                path(run, c, w if vis[i] else 2.6, 1.0 if vis[i] else 0.85, dash=None if vis[i] else "7 6")
            i = max(j, i + 1)

def leader(tip, elbow, txt, side=-1, size=22, c=INK, shoulder=16):
    seg(tip, elbow, c, 1.4); ang = math.atan2(tip[1] - elbow[1], tip[0] - elbow[0]); arrowhead(tip[0], tip[1], ang, c, 14, 4.5)
    e2 = (elbow[0] + side * shoulder, elbow[1]); seg(elbow, e2, c, 1.4)
    text(e2[0] + side * 6, e2[1] + 7, txt, size, c, "start" if side > 0 else "end")

# ---------------------------------------------------------------- 1 Extrude
def strip_extrude():
    P = PT.extrude_part(); strip_frame("Extrude Boss / Extrude Cut", "BASICS", "One profile, repeated normal to the plane to form a solid.")
    # 1 sketches
    x, y, w, h = panel_box(0); Lx = PT.L_EXT
    allp = [v3(sx*17, 0, sz*17) for sx in (-1,1) for sz in (-1,1)] + [v3(0, Lx + 6, 0), v3(10, Lx, 10), v3(-10, Lx, -10), v3(10, Lx, -10), v3(-10, Lx, 10)]
    mp = Iso(allp, (x, y, w, h * 0.95))
    def ghost_box():
        corners = [v3(sx*10, yy, sz*10) for yy in (0, Lx) for sx in (-1, 1) for sz in (-1, 1)]
        for yy in (0, Lx):
            sk(mp, [v3(-10, yy, -10), v3(10, yy, -10), v3(10, yy, 10), v3(-10, yy, 10)], True, DEEP, 1.6, fill=None)
        for sx in (-1, 1):
            for sz in (-1, 1): seg(mp(v3(sx*10, 0, sz*10)), mp(v3(sx*10, Lx, sz*10)), DEEP, 1.6)
    ghost(ghost_box, 0.35)
    plane_quad(mp, [v3(-17, 0, -17), v3(17, 0, -17), v3(17, 0, 17), v3(-17, 0, 17)], "Front Plane", (mp(v3(-17, 0, 17))[0] + 8, mp(v3(-17, 0, 17))[1] + 22))
    sk(mp, [v3(-10, 0, -10), v3(10, 0, -10), v3(10, 0, 10), v3(-10, 0, 10)], True, BLUE, 3.4, fill=BLUE, fop=0.16)
    sk(mp, circle3((0, 0, 0), (1, 0, 0), (0, 0, 1), 2.1), True, CORAL_L, 2.6, fill=CORAL_L, fop=0.3)
    for p in PT.slot_cut_profiles(): sk(mp, [v3(px, 0, pz) for px, pz in p], True, CORAL_L, 2.6, fill=CORAL_L, fop=0.3)
    arrow3(mp, v3(0, 0, 0), v3(0, Lx + 6, 0))
    # 2 ortho + 3 iso
    panel_ortho(P, 1, centers=[(c, d, r) for c, d, r in P["axes"]])
    panel_iso(P, 2)
    save("out/01_extrude")

# ---------------------------------------------------------------- 2 Revolve
def strip_revolve():
    P = PT.revolve_part(); strip_frame("Revolved Boss / Revolved Cut", "BASICS", "One profile that stays on one side of the axis, revolved around it.")
    x, y, w, h = panel_box(0); prof = P["profile"]
    arc = circle3((36, 0, 0), (0, 1, 0), (0, 0, 1), 13.5, 60, math.radians(25), math.radians(300))
    allp = [v3(sx, 0, sz) for sx in (-4, 46) for sz in (-11, 11)] + arc
    mp = Iso(allp, (x, y, w, h * 0.95))
    plane_quad(mp, [v3(-4, 0, -11), v3(46, 0, -11), v3(46, 0, 11), v3(-4, 0, 11)], "Front Plane", (mp(v3(-4, 0, 11))[0] + 8, mp(v3(-4, 0, 11))[1] + 22))
    sk(mp, [v3(px, 0, r) for px, r in prof], True, BLUE, 3.4, fill=BLUE, fop=0.16)
    seg(mp(v3(-4, 0, 0)), mp(v3(46, 0, 0)), INK, 1.8, dash="24 6 6 6")
    text(mp(v3(6, 0, 0))[0] - 10, mp(v3(6, 0, 0))[1] + 26, "Axis", 16, GREY, "end")
    pts = [mp(q) for q in arc]; path(pts, DEEP, 2.6); arrowhead(pts[-1][0], pts[-1][1], math.atan2(pts[-1][1] - pts[-3][1], pts[-1][0] - pts[-3][0]), DEEP, 15, 6)
    panel_ortho(P, 1, centers=P["axes"]); panel_iso(P, 2)
    save("out/02_revolve")

# ---------------------------------------------------------------- 3 Fillet and 4 Chamfer
def _edges_panel(P, i):
    mp, _ = panel_iso(P, i, shadow=False, shape=P["base"], accent=lambda f: False)
    edge_overlay(P["base"], mp, P["sel_edges"])
    return mp
def strip_fillet():
    P = PT.fillet_part(); strip_frame("Fillet", "MODIFIERS", "Rounds the selected edges. Called out as a radius on the drawing.")
    _edges_panel(P, 0)
    def callouts(mp):
        r = PT.R_FIL; cx, cz = -(PT.TW/2 + r), -(PT.BH/2 - PT.TF) + r      # arc center, lower-left root corner
        m = (cx + r*math.cos(math.radians(45)), cz - r*math.sin(math.radians(45)))   # point on the arc toward the corner
        tip = tuple(mp.uv("front", v3(m[0], 0, m[1]))); el = (tip[0] - 40, tip[1] - 46)
        leader(tip, el, "4X R4", -1)
    panel_ortho(P, 1, centers=[], callouts=callouts, reserve_left=88)
    panel_iso(P, 2, tangents=False)
    save("out/03_fillet")
def strip_chamfer():
    P = PT.chamfer_part(); strip_frame("Chamfer", "MODIFIERS", "Cuts an angled corner on the selected edges. Called out as distance by angle.")
    _edges_panel(P, 0)
    def callouts(mp):
        c = PT.C_CHA; m = (-(PT.BW/2) + c/2, PT.BH/2 - c/2)
        tip = tuple(mp.uv("front", v3(m[0], 0, m[1]))); el = (tip[0] - 46, tip[1] - 40)
        leader(tip, el, "4X 3 X 45°", -1)
    panel_ortho(P, 1, centers=[], callouts=callouts, reserve_left=118)
    panel_iso(P, 2)
    save("out/04_chamfer")

# ---------------------------------------------------------------- 5 Shell
def strip_shell():
    P = PT.shell_part(); strip_frame("Shell", "MODIFIERS", "Shelling against a face removes that face. Select only the faces you want open.")
    base = P["base"]
    mp, _ = panel_iso(P, 0, shadow=True, shape=base, accent=lambda f: f.geomType() == "PLANE" and f.normalAt().z > 0.99)
    panel_ortho(P, 1); panel_iso(P, 2)
    save("out/05_shell")

# ---------------------------------------------------------------- 6 Loft
def _ell(key, n=90):
    x, y, z, a, b = PT.LOFT[key]
    if key == "mid": return [v3(x, y + b * math.cos(t), z + a * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n)]
    return [v3(x + a * math.sin(t), y + b * math.cos(t), z) for t in np.linspace(0, 2 * math.pi, n)]
def strip_loft():
    P = PT.loft_part(); strip_frame("Loft", "SPECIAL PURPOSE", "Smoothly blends between profiles on two or more planes.")
    x, y, w, h = panel_box(0)
    planes = [("ear", [v3(-42-17, -26, 26), v3(-42+17, -26, 26), v3(-42+17, 26, 26), v3(-42-17, 26, 26)]),
              ("mid", [v3(0, -16, -13), v3(0, 16, -13), v3(0, 16, 13), v3(0, -16, 13)]),
              ("mouth", [v3(42-17, -22, 26), v3(42+17, -22, 26), v3(42+17, 22, 26), v3(42-17, 22, 26)])]
    allp = [c for _, q in planes for c in q]
    mp = Iso(allp, (x, y, w, h * 0.95))
    tri, nrm, acc = tess(P["solid"], P["accent"], tol=0.1, ang=0.2)
    ghost(lambda: draw_body(tri, nrm, acc, mp), 0.16)
    for n, (key, q) in enumerate(planes, 1):
        plane_quad(mp, q); sk(mp, _ell(key), True, BLUE, 3.4, fill=BLUE, fop=0.16)
        corner = mp(q[2])
        badge((corner[0] - 4, corner[1] + 2), n, 13)
    # path through the plane centers
    cp = [v3(t, 0, 26 * (t / 42.0) ** 2) for t in np.linspace(-42, 42, 40)]
    path([mp(c) for c in cp], DEEP, 1.8, 0.8, dash="8 6")
    panel_ortho(P, 1, centers=[]); panel_iso(P, 2)
    save("out/06_loft")

# ---------------------------------------------------------------- 7 Sweep
def strip_sweep():
    P = PT.sweep_part(); strip_frame("Sweep", "SPECIAL PURPOSE", "One profile carried along a path.")
    R, r, pitch, H = PT.SP_R, PT.SP_WIRE, PT.SP_PITCH, PT.SP_H
    x, y, w, h = panel_box(0)
    th = np.linspace(0, 2 * math.pi * H / pitch, 400); hx = [v3(R * math.cos(t), R * math.sin(t), pitch * t / (2 * math.pi)) for t in th]
    pq = [v3(R - 9, 0, -9), v3(R + 9, 0, -9), v3(R + 9, 0, 9), v3(R - 9, 0, 9)]
    mp = Iso(hx + pq, (x, y, w, h * 0.95))
    tri, nrm, acc = tess(P["solid"], P["accent"], tol=0.1, ang=0.3)
    ghost(lambda: draw_body(tri, nrm, acc, mp), 0.14)
    path([mp(q) for q in hx], BLUE, 3.4)
    plane_quad(mp, pq, "Front Plane", (mp(pq[0])[0] + 4, mp(pq[0])[1] + 22))
    sk(mp, circle3((R, 0, 0), (1, 0, 0), (0, 0, 1), r), True, BLUE, 3.0, fill=BLUE, fop=0.25)
    panel_ortho(P, 1, centers=P["axes"], close=4.0); panel_iso(P, 2)
    save("out/07_sweep")

STRIPS = dict(extrude=strip_extrude, revolve=strip_revolve, fillet=strip_fillet, chamfer=strip_chamfer, shell=strip_shell, loft=strip_loft, sweep=strip_sweep)
if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    for k in (sys.argv[1:] or STRIPS): STRIPS[k](); print("done", k)

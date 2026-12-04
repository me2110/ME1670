"""Fully defining a spline (Part Modeling Dos and Don'ts, item 6 'Keep sketches stupid simple').
Run: python3 figs_spline.py            -> pm_spline_define, pm_spline_handles
     python3 figs_spline.py fig_spline_handles   (one figure)"""
import os, sys
os.environ.setdefault("FONTCONFIG_FILE", os.path.expanduser("~/fonts.conf"))
from sklib import *


S = 4.6           # px per mm
GH = "#b9c7de"    # faded alternate shape

def P(ox, oy, x, y):
    return ox + x*S, oy - y*S

def bez(p0, c1, c2, p3, c=INK, w=2.6, op=None, dash=None):
    o = f' stroke-opacity="{op}"' if op else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    a(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" '
      f'fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{o}{d}/>')

def through(pts, c=INK, w=2.6, op=None):
    """Smooth curve through points (Catmull-Rom as cubic Beziers)."""
    for i in range(len(pts)-1):
        p0 = pts[i-1] if i > 0 else pts[i]
        p1, p2 = pts[i], pts[i+1]
        p3 = pts[i+2] if i+2 < len(pts) else pts[i+1]
        c1 = (p1[0]+(p2[0]-p0[0])/6, p1[1]+(p2[1]-p0[1])/6)
        c2 = (p2[0]-(p3[0]-p1[0])/6, p2[1]-(p3[1]-p1[1])/6)
        bez(p1, c1, c2, p2, c, w, op)

def handle(x, y, dx, dy, c=INK):
    """SolidWorks spline tangency handle: thin line, small arrow tip and a round end."""
    line(x, y, x+dx, y+dy, c, 1.6)
    a(f'<circle cx="{x+dx:.1f}" cy="{y+dy:.1f}" r="4.5" fill="white" stroke="{c}" stroke-width="1.6"/>')

def frame(ox, oy, c_spline_side):
    """Straight lines of the profile, black. Returns key points in px."""
    pts = [(0, 0), (90, 0), (90, 10), (70, 10)]
    q = [P(ox, oy, *p) for p in pts]
    spoly(q, closed=False)
    top = [P(ox, oy, 20, 30), P(ox, oy, 0, 30), P(ox, oy, 0, 0)]
    spoly(top, closed=False)
    origin(ox, oy, s=22)
    return P(ox, oy, 70, 10), P(ox, oy, 20, 30)

def dims(ox, oy):
    x0, y0 = P(ox, oy, 0, 0); x9, _ = P(ox, oy, 90, 0)
    _, y30 = P(ox, oy, 0, 30); _, y10 = P(ox, oy, 0, 10)
    x20, _ = P(ox, oy, 20, 0); x70, _ = P(ox, oy, 70, 0)
    hdim(x0, x9, y0+46, y0, y0, "90", size=22)
    vdim(y30, y0, x0-46, x0, x0, "30", size=22)
    vdim(y10, y0, x9+46, x9, x9, "10", size=22)
    hdim(x0, x20, y30-40, y30, y30, "20", size=22)
    hdim(x70, x9, y10-40, y10, y10, "20", size=22)

def fig_spline_define():
    start(560)
    header("points traced by eye", "two points on existing geometry")
    # ---------------- AVOID ----------------
    ox, oy = 130, 340
    e1, e2 = frame(ox, oy, BLUE)
    dims(ox, oy)
    mm_ = [(70, 10), (61, 10.6), (52, 14.5), (44, 19.8), (36, 25.2), (27, 29.3), (20, 30)]
    alt = [(70, 10), (61, 8.6), (52, 17.8), (44, 17.2), (36, 28.6), (27, 27.6), (20, 30)]
    through([P(ox, oy, *p) for p in alt], GH, 2.2)
    through([P(ox, oy, *p) for p in mm_], BLUE)
    for i, p in enumerate(mm_):
        x, y = P(ox, oy, *p)
        dot(x, y, INK if i in (0, len(mm_)-1) else BLUE, 4.2)
    for p in mm_[1:-1]:
        x, y = P(ox, oy, *p)
        redring(x, y, 10, 2)
    label(430, 186, "5 free points", 18, RED, anchor="start", weight="bold")
    label(430, 208, "10 numbers to place", 17, RED, anchor="start")
    status(330, 440, "Under Defined")
    caps(330, 488, ["Every interior point needs an X and a Y. Dimension them",
                    "all and you still have a curve nobody designed."])
    # ---------------- PREFERRED ----------------
    ox, oy = DIV+150, 340
    e1, e2 = frame(ox, oy, INK)
    dims(ox, oy)
    L = 15*S
    bez(e1, (e1[0]-L, e1[1]), (e2[0]+L, e2[1]), e2)
    dot(*e1, INK, 4.2); dot(*e2, INK, 4.2)
    handle(e1[0], e1[1], -46, 0); handle(e2[0], e2[1], 46, 0)
    rel(e1[0]+4, e1[1]+30, "TAN"); rel(e2[0]+14, e2[1]+32, "TAN")
    mx, my = P(ox, oy, 45, 20)
    label(mx+70, my-58, "Tangent at both ends", 18, GRN, anchor="start", weight="bold")
    label(mx+70, my-36, "endpoints on the line ends", 17, GREY, anchor="start")
    status(DIV+330, 440, "Fully Defined")
    caps(DIV+330, 488, ["The flats drive the curve. Change 20 or 30 and the",
                        "spline follows, with no new numbers to manage."])
    save("pm_spline_define")

HC = PURP   # handle dimensions and relations

def aldim(p, q, off, label, c=INK, size=20, lab=None):
    """Aligned dimension from p to q, offset perpendicular by off (screen px, + is left of p->q)."""
    dx, dy = q[0]-p[0], q[1]-p[1]; L_ = math.hypot(dx, dy); ux, uy = dx/L_, dy/L_; nx, ny = uy, -ux
    a1 = (p[0]+nx*off, p[1]+ny*off); b1 = (q[0]+nx*off, q[1]+ny*off)
    s_ = 1 if off > 0 else -1
    line(p[0]+nx*6*s_, p[1]+ny*6*s_, a1[0]+nx*8*s_, a1[1]+ny*8*s_, c, 1)
    line(q[0]+nx*6*s_, q[1]+ny*6*s_, b1[0]+nx*8*s_, b1[1]+ny*8*s_, c, 1)
    line(*a1, *b1, c, 1.2); ang = math.atan2(uy, ux)
    arrow(*a1, ang+math.pi, c, L=12, hw=4); arrow(*b1, ang, c, L=12, hw=4)
    mx, my = (a1[0]+b1[0])/2, (a1[1]+b1[1])/2
    if lab: mx, my = mx+lab[0], my+lab[1]
    text(mx, my+size/3, label, size, c, bg="white")

def angdim(cx, cy, d0, d1, r, label, c=INK, size=20, lab_r=None):
    a0 = math.atan2(d0[1], d0[0]); a1 = math.atan2(d1[1], d1[0])
    p0 = (cx+r*math.cos(a0), cy+r*math.sin(a0)); p1 = (cx+r*math.cos(a1), cy+r*math.sin(a1))
    sweep = 1 if ((a1-a0) % (2*math.pi)) < math.pi else 0
    a(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 0 {sweep} {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{c}" stroke-width="1.2"/>')
    t0 = a0+(math.pi/2 if sweep else -math.pi/2); t1 = a1-(math.pi/2 if sweep else -math.pi/2)
    arrow(*p0, t0+math.pi, c, L=12, hw=4); arrow(*p1, t1+math.pi, c, L=12, hw=4)
    am = a0+((a1-a0) % (2*math.pi))/2 if sweep else a0-((a0-a1) % (2*math.pi))/2
    rr = lab_r or r+26
    text(cx+rr*math.cos(am), cy+rr*math.sin(am)+size/3, label, size, c, bg="white")

def arm(p, ang_deg, Lmm, s, c=INK):
    """Active handle arm from point p, screen angle measured CCW from +X in model space."""
    t = math.radians(ang_deg); q = (p[0]+Lmm*s*math.cos(t), p[1]-Lmm*s*math.sin(t))
    line(*p, *q, c, 1.8)
    a(f'<polygon points="{q[0]:.1f},{q[1]-6:.1f} {q[0]+6:.1f},{q[1]:.1f} {q[0]:.1f},{q[1]+6:.1f} {q[0]-6:.1f},{q[1]:.1f}" fill="white" stroke="{c}" stroke-width="1.6"/>')
    return q

def fig_spline_handles():
    start(680, div=False)
    title("Fully defining a spline", "every point placed, every active handle set")
    s = 6.0; ox, oy = 110, 470
    Pm = lambda x, y: (ox+x*s, oy-y*s)
    P0, P1, P2 = Pm(0, 0), Pm(45, 25), Pm(100, 10)
    h0 = (20, 22); h1 = (0, 16, 20); h2 = (25, 18)
    def v(ang, L_): t = math.radians(ang); return (L_*s*math.cos(t), -L_*s*math.sin(t))
    d0 = v(*h0); dL = v(180, h1[1]); dR = v(0, h1[2]); d2 = v(h2[0], h2[1])
    k = 1.0
    bez(P0, (P0[0]+d0[0]*k, P0[1]+d0[1]*k), (P1[0]+dL[0]*k, P1[1]+dL[1]*k), P1, INK, 3)
    bez(P1, (P1[0]+dR[0]*k, P1[1]+dR[1]*k), (P2[0]-d2[0]*k, P2[1]-d2[1]*k), P2, INK, 3)
    # handles
    q0 = arm(P0, h0[0], h0[1], s); qL = arm(P1, 180, h1[1], s); qR = arm(P1, 0, h1[2], s); q2 = arm(P2, h2[0], h2[1], s)
    origin(*P0, s=22)
    for p in (P0, P1, P2): dot(*p, INK, 5)
    # point locations (black)
    hdim(P0[0], P1[0], oy+52, oy+8, P1[1]+8, "45", size=22)
    hdim(P0[0], P2[0], oy+100, oy+8, P2[1]+8, "100", size=22)
    vdim(P1[1], P0[1], P1[0], P1[0], P1[0], "25", size=22)
    vdim(P2[1], P0[1], P2[0]+140, P2[0]+124, P2[0]+124, "10", size=22)
    # handle direction (purple)
    cline(P0[0]+30, P0[1], P2[0]+130, P0[1], c="#9aa0a6")
    angdim(P0[0], P0[1], (1, 0), (math.cos(math.radians(20)), -math.sin(math.radians(20))), 165, "20°", HC, lab_r=196)
    cline(P2[0], P2[1], P2[0]+130, P2[1], c="#9aa0a6")
    angdim(P2[0], P2[1], (1, 0), (math.cos(math.radians(25)), -math.sin(math.radians(25))), 92, "25°", HC, lab_r=118)
    rel(P1[0], P1[1]-28, "H")
    # handle magnitude (purple)
    aldim(P0, q0, -34, "22", HC)
    t_ = math.radians(20); line(q0[0]+8*math.cos(t_), q0[1]-8*math.sin(t_), P0[0]+172*math.cos(t_), P0[1]-172*math.sin(t_), HC, 1)
    aldim(qL, P1, 60, "16", HC)
    aldim(P1, qR, 60, "20", HC)
    aldim(P2, q2, 30, "18", HC)
    status(470, 640, "Fully Defined")
    # legend
    lx = 900
    def head(y, t): text(lx, y, t, 21, INK, anchor="start", weight="bold")
    head(150, "Every point")
    dot(lx+12, 182, INK, 5); text(lx+32, 188, "Location: X and Y, or a relation", 18, INK, anchor="start")
    text(lx+32, 212, "to existing geometry (on the origin)", 18, GREY, anchor="start")
    head(272, "Every handle you dragged")
    line(lx+2, 304, lx+26, 290, HC, 2); text(lx+32, 306, "Direction: an angle, or a relation", 18, INK, anchor="start")
    text(lx+32, 330, "such as Horizontal or Tangent", 18, GREY, anchor="start")
    line(lx+2, 364, lx+26, 364, HC, 2); arrow(lx+2, 364, math.pi, HC, L=8, hw=3); arrow(lx+26, 364, 0, HC, L=8, hw=3)
    text(lx+32, 370, "Magnitude: a length on each arm", 18, INK, anchor="start")
    a(f'<rect x="{lx-14}" y="408" width="420" height="120" rx="6" fill="#f3f5f7" stroke="#c4c9d0" stroke-width="1"/>')
    text(lx, 440, "This spline", 18, INK, anchor="start", weight="bold")
    text(lx, 468, "3 points: 4 dimensions + on the origin", 18, INK, anchor="start")
    text(lx, 496, "3 handles: 2 angles + Horizontal + 4 lengths", 18, HC, anchor="start")
    text(lx, 568, "A handle you never drag stays inactive and needs", 17, GREY, anchor="start", style="italic")
    text(lx, 592, "nothing. Drag one, and it needs both.", 17, GREY, anchor="start", style="italic")
    save("pm_spline_handles")

if __name__ == "__main__":
    fns = [fig_spline_define, fig_spline_handles]
    if len(sys.argv) > 1: fns = [globals()[n] for n in sys.argv[1:]]
    for f in fns: f()

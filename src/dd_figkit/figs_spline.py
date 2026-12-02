"""Fully defining a spline (Part Modeling Dos and Don'ts, item 5 'Keep sketches stupid simple').
Run: python3 figs_spline.py   -> pm_spline_define.svg/.png"""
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

if __name__ == "__main__":
    fig_spline_define()

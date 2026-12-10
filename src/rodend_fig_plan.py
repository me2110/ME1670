"""Rod end build plan, Dec 10 2026: the six stages after Marty's rework (three revolves, flats from a rectangle and a
62 degree line). Replaces rodend_stages_overview for the click-through. Writes rodend_plan1 (stages 1 to 3) and
rodend_plan2 (stages 4 to 6), and rodend_stage_1..6, one panel each.
Run: python3 rodend_fig_plan.py <out dir>   (needs dd_figkit/setup_fonts.sh: cadquery, cairosvg, static Roboto)."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, 'dd_figkit'), HERE]
os.environ.setdefault("FONTCONFIG_FILE", os.path.expanduser("~/fonts.conf"))
import numpy as np, cadquery as cq
from render import Fig, P, VIEW, LIGHT, depth
from rodend_model import *

s1, s2, s3, s4, s5, s6 = stages()
RED = "#b3261e"; GRN = "#03893d"; INK = "#1a1a1a"; GREY = "#555"; BLUE = "#1f5fbf"
PW, PH, SC = 446, 440, 4.6

def poly3(F, pts, col, w, dash=None):
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in (F.T(P(p)) for p in pts))
    da = f' stroke-dasharray="{dash}"' if dash else ''
    F.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}"{da} stroke-linecap="round" stroke-linejoin="round"/>')

def clipbox(): return cq.Workplane("XY").box(60, 57, 44, centered=(True, False, True))

def p1(F):
    # the three closed profiles on the Front Plane, each spun about the vertical axis
    F.lines(s1, "#c9ced4", 1.0, ("V", "O"))
    half = [(R_BALL * math.cos(t), CY + R_BALL * math.sin(t), 0) for t in np.linspace(-math.pi / 2, math.pi / 2, 60)]
    poly3(F, [(0, CY - R_BALL, 0)] + half + [(0, CY - R_BALL, 0)], BLUE, 3)
    poly3(F, [(0, 0, 0), (R_SH, 0, 0), (R_SH, CY, 0), (0, CY, 0), (0, 0, 0)], BLUE, 3)
    poly3(F, [(0, 0, 0), (R_FL, 0, 0), (R_FL, T_FL, 0), (0, T_FL, 0)], BLUE, 3)
    poly3(F, [(0, -6, 0), (0, H + 6, 0)], INK, 1.0, "14 4 4 4")
def p2(F): F.solid(s1); F.lines(s1, INK, 1.3, ("V", "O"), 2.0)
def p3(F):
    p2(F)
    for sg in (1, -1): F.ghost(flat_tool(sg).intersect(clipbox()).val())
def p4(F):
    F.solid(s2); F.lines(s2, INK, 1.3, ("V", "O"), 2.0)
    F.ghost(bore_tool().intersect(cq.Workplane("YZ").workplane(offset=-14).center(CY, 0).circle(13).extrude(28)).val())
def solid_hl(F, shape, hl, base=(243, 245, 247), dark=(128, 136, 148), hb=(200, 235, 210), hd=(60, 120, 80)):
    # like Fig.solid, with the faces that hl() picks shaded green (the fillets)
    res = []
    for f in shape.val().Faces():
        g = hl(f); vs, ts = f.tessellate(0.015, 0.08); V = np.array([v.toTuple() for v in vs])
        for t in ts:
            a, b_, c = V[list(t)]; n = np.cross(b_ - a, c - a); ln = np.linalg.norm(n)
            if ln < 1e-12: continue
            n /= ln
            if n @ VIEW < 0: continue
            res.append(([P(a), P(b_), P(c)], depth((a + b_ + c) / 3), max(0, n @ LIGHT), g))
    res.sort(key=lambda r: r[1]); out = []
    for tri, _, lam, g in res:
        k = 0.15 + 0.85 * lam ** 0.8; B0, D0 = (hb, hd) if g else (base, dark)
        col = tuple(int(D0[i] + (B0[i] - D0[i]) * k) for i in range(3))
        pts = " ".join(f"{x:.2f},{y:.2f}" for x, y in map(F.T, tri))
        out.append(f'<polygon points="{pts}" fill="rgb{col}" stroke="rgb{col}" stroke-width="0.6" stroke-linejoin="round"/>')
    F.raw("<g>" + "".join(out) + "</g>")
def p5(F):
    solid_hl(F, s4, lambda f: f.geomType() == "TORUS"); F.lines(s4, INK, 1.3, ("V", "O"), 2.0)
def p6(F):
    F.solid(s6); F.lines(s6, INK, 1.3, ("V", "O"), 2.0)
    F.lines(rod_tool(), INK, 1.1, ("V", "O", "H"), dash="7 4")

PANELS = [
    (p1, "1", None, INK, "Sketch three profiles", "A half circle and two half rectangles."),
    (p2, "2", "+", GRN, "Revolve each one 360°", "Ø36 ball, Ø31 neck, Ø43 flange."),
    (p3, "3", "−", RED, "Cut the flats", "Rectangle and 62° line. Cut one, mirror it."),
    (p4, "4", "−", RED, "Cut the bore", "A Ø26 through hole across both flats."),
    (p5, "5", "+", GRN, "Fillet the inside corners", "Fillets on inside corners add material."),
    (p6, "6", "−", RED, "Cut the grooves and rod hole", "Dashed lines show the hidden rod hole."),
]
def draw_panel(F, x0, y0, spec):
    fn, num, sym, sc_, t1, t2 = spec
    F.text(x0 + 30, y0 + 44, num, 26, INK, "bold", "start"); tx = x0 + 64
    if sym: F.text(tx, y0 + 44, sym, 26, sc_, "bold", "start"); tx += 24
    F.text(tx, y0 + 44, t1, 22, INK, "bold", "start"); F.text(x0 + 64, y0 + 70, t2, 17, GREY, "normal", "start")
    F.panel(x0 + PW / 2 + 20, y0 + PH - 55, SC); fn(F)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    for k in (0, 1):
        F = Fig(3 * PW, PH)
        for c in (1, 2): F.raw(f'<line x1="{c*PW}" y1="30" x2="{c*PW}" y2="{PH-10}" stroke="#cfcfcf" stroke-width="1.5"/>')
        for c in range(3): draw_panel(F, c * PW, 0, PANELS[3 * k + c])
        F.save(os.path.join(out, f"rodend_plan{k+1}"))
    for i, sp in enumerate(PANELS):   # one panel per stage, for the one-stage-per-sub-step plan (Marty, Dec 10)
        G = Fig(PW, PH); draw_panel(G, 0, 0, sp); G.save(os.path.join(out, f"rodend_stage_{i+1}"))

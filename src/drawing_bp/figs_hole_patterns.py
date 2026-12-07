"""Hole pattern figures for Engineering Drawing Best Practices (Dec 7, 2026).

rectangular_hole_pattern: a 2 x 2 pattern tied together by four centerlines that cross on the hole centers,
    located from the edges once, then hole to hole spacing.
bolt_circle_pattern: six holes on a bolt circle drawn as a centerline circle with radial centerlines,
    one diameter for the bolt circle and EQSP in the callout.

Usage: python3 figs_hole_patterns.py <out dir>   (writes .svg and 2x .png)
Fonts: run ../dd_figkit/setup_fonts.sh once. Style: ../ME1670_figure_style_guide.md."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figlib import *

CL = "18 5 5 5"


def cross(cx, cy, ang=0.0, c=INK):
    """Short solid dash pair at a center, aligned to ang (the radial direction for a bolt circle)."""
    for t in (ang, ang + math.pi / 2):
        dx, dy = math.cos(t), math.sin(t)
        line(cx - 5 * dx, cy - 5 * dy, cx + 5 * dx, cy + 5 * dy, c, 1)


def cl_run(pts, over, c=INK):
    """Centerline through the hole centers pts (in order along one line). Crosses at each center,
    dashed runs between them, and `over` px past the outer holes."""
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        line(ax + 9 * ux, ay + 9 * uy, bx - 9 * ux, by - 9 * uy, c, 1, CL)
    line(x0 - 9 * ux, y0 - 9 * uy, x0 - over * ux, y0 - over * uy, c, 1)
    line(x1 + 9 * ux, y1 + 9 * uy, x1 + over * ux, y1 + over * uy, c, 1)


def bare_hole(cx, cy, r):
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="white" stroke="{INK}" stroke-width="2.6"/>')


# ---------------------------------------------------------------------------------------------
def fig_rect(out):
    """70 x 50 plate, 4X diameter 3.4 at 15/55 across and 10/40 up, 4 px per mm."""
    s = 4; pw, ph = 70 * s, 50 * s; r = 1.7 * s
    start(660)
    header("each hole on its own", "one pattern, four centerlines")
    y = 262
    for side, x in (("a", 205), ("p", DIV + 205)):
        part(x, y, pw, ph)
        xs = [x + 15 * s, x + 55 * s]; ys = [y + ph - 40 * s, y + ph - 10 * s]   # top row, bottom row
        for hy in ys:
            for hx in xs: bare_hole(hx, hy, r)
        bot = y + ph
        if side == "a":
            for hy in ys:
                for hx in xs: cmark(hx, hy, r, e=4); redring(hx, hy, r + 7)
            # every hole located from the edges, spacing never stated
            hdim(x, xs[0], y - 55, y, ys[0] - r - 4, "15")
            hdim(x, xs[1], y - 105, y, ys[0] - r - 4, "55", c=RED)
            hdim(x, x + pw, y - 155, y, y, "70")
            vdim(ys[1], bot, x - 55, xs[0] - r - 4, x, "10", small=True)
            vdim(ys[0], bot, x - 105, xs[0] - r - 4, x, "40", c=RED)
            vdim(y, bot, x - 155, x, x, "50")
            caps(x + pw / 2 - 45, 590, ["Four separate holes. The reader can't tell they are",
                                        "a pattern, or that 40 and 30 are what has to match."])
        else:
            for hy in ys: cl_run([(xs[0], hy), (xs[1], hy)], r + 14)
            for hx in xs: cl_run([(hx, ys[0]), (hx, ys[1])], r + 14)
            hdim(x, xs[0], y - 55, y, ys[0] - r - 14, "15")
            hdim(xs[0], xs[1], y - 55, ys[0] - r - 14, ys[0] - r - 14, "40")
            hdim(x, x + pw, y - 105, y, y, "70")
            vdim(ys[1], bot, x - 55, xs[0] - r - 14, x, "10", small=True)
            vdim(ys[0], ys[1], x - 55, xs[0] - r - 14, xs[0] - r - 14, "30")
            vdim(y, bot, x - 105, x, x, "50")
            caps(x + pw / 2 - 45, 590, ["Centerlines tie the holes into one pattern. Locate it",
                                        "once, then give the 40 and 30 the mating part needs."])
        tx, ty = circ_tip(xs[0], ys[1], r, xs[0] + 40, bot + 48)
        leader(tx, ty, xs[0] + 40, bot + 48, [["4X Ø3.4 THRU"]])
    save(os.path.join(out, "rectangular_hole_pattern"))


# ---------------------------------------------------------------------------------------------
def fig_bolt(out):
    """60 x 60 plate, diameter 16 bore at the center, 6X diameter 3.4 on a diameter 40 bolt circle, 4.5 px per mm."""
    s = 4.5; pw = 60 * s; r = 1.7 * s; R = 20 * s; rb = 8 * s
    start(730)
    header("radius and angle, no bolt circle", "bolt circle and EQSP")
    y = 200
    for side, x in (("a", 165), ("p", DIV + 165)):
        part(x, y, pw, pw)
        cx, cy = x + pw / 2, y + pw / 2
        holes = [(cx + R * math.cos(math.radians(-k * 60)), cy + R * math.sin(math.radians(-k * 60)), math.radians(-k * 60))
                 for k in range(6)]
        hole(cx, cy, rb, mark=False)
        for hx, hy, t in holes: bare_hole(hx, hy, r)
        bot, right = y + pw, x + pw
        # pattern center: center lines of the bore, carried out past the part for the location dimensions
        cross(cx, cy)
        line(cx - 9, cy, x - 61, cy, INK, 1, CL); line(cx, cy + 9, cx, bot + 61, INK, 1, CL)
        line(cx + 9, cy, cx + rb + 10, cy, INK, 1); line(cx, cy - 9, cx, cy - rb - 10, INK, 1)
        hdim(x, cx, bot + 55, bot, bot + 46, "30")      # extension from the vertical center line is the line itself
        hdim(x, right, bot + 105, bot, bot, "60")
        vdim(cy, bot, x - 55, x - 52, x, "30")
        vdim(y, bot, x - 105, x, x, "60")
        if side == "a":
            for hx, hy, t in holes: cmark(hx, hy, r, e=4, ) if False else cross(hx, hy);
            for hx, hy, t in holes:
                line(hx + 9, hy, hx + r + 4, hy, INK, 1); line(hx - 9, hy, hx - r - 4, hy, INK, 1)
                line(hx, hy + 9, hx, hy + r + 4, INK, 1); line(hx, hy - 9, hx, hy - r - 4, INK, 1)
            # R20 from the center to one hole, and a 60 degree angle between two holes
            hx, hy, t = holes[1]
            line(cx + rb * math.cos(t), cy + rb * math.sin(t), hx, hy, RED, 1.2); arrow(hx, hy, t, RED)
            mx, my = (cx + hx) / 2, (cy + hy) / 2
            text(mx - 34, my - 2, "R20", 24, RED, bg="white")
            ra = R + 34
            a(f'<path d="M{cx + ra:.1f},{cy:.1f} A{ra:.1f},{ra:.1f} 0 0 0 {cx + ra * math.cos(t):.1f},{cy + ra * math.sin(t):.1f}" fill="none" stroke="{RED}" stroke-width="1.2"/>')
            line(holes[0][0] + r + 4, cy, cx + ra + 9, cy, RED, 1.2)
            line(hx + (r + 4) * math.cos(t), hy + (r + 4) * math.sin(t), cx + (ra + 9) * math.cos(t), cy + (ra + 9) * math.sin(t), RED, 1.2)
            arrow(cx + ra, cy, math.pi / 2, RED); arrow(cx + ra * math.cos(t), cy + ra * math.sin(t), math.atan2(-math.cos(t), math.sin(t)), RED)
            am = t / 2
            text(cx + (ra + 30) * math.cos(am) + 14, cy + (ra + 30) * math.sin(am) + 8, "60°", 24, RED, bg="white")
            callout = [["6X Ø3.4 THRU"]]
            caps(cx, 665, ["No circle ties the holes together. The reader has to",
                           "rebuild the pattern from R20 and one 60° angle."])
        else:
            a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" fill="none" stroke="{INK}" stroke-width="1" stroke-dasharray="{CL}"/>')
            for hx, hy, t in holes:
                cross(hx, hy, t)
                ux, uy = math.cos(t), math.sin(t)
                line(hx - 9 * ux, hy - 9 * uy, hx - (r + 12) * ux, hy - (r + 12) * uy, INK, 1)
                line(hx + 9 * ux, hy + 9 * uy, hx + (r + 12) * ux, hy + (r + 12) * uy, INK, 1)
            t = math.radians(-30)
            tx, ty = cx + R * math.cos(t), cy + R * math.sin(t)
            line(tx, ty, right + 30, y - 30, INK, 1.2); arrow(tx, ty, math.atan2(ty - (y - 30), tx - (right + 30)))
            line(right + 30, y - 30, right + 46, y - 30, INK, 1.2); rich(right + 52, y - 22, ["Ø40"])
            callout = [["6X Ø3.4 THRU"], ["EQSP"]]
            caps(cx, 665, ["The centerline circle shows the pattern at a glance.",
                           "One Ø40, and EQSP replaces every angle."])
        hx, hy, t = holes[0]
        ex, ey = right + 30, cy + 62
        tx, ty = circ_tip(hx, hy, r, ex, ey)
        leader(tx, ty, ex, ey, callout)
        note(x, bot + 142)
    save(os.path.join(out, "bolt_circle_pattern"))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    fig_rect(out); fig_bolt(out)
    print("wrote rectangular_hole_pattern and bolt_circle_pattern to", out)

"""Dec 6, 2026: pm_one_region, the partner for pm_overlap_combos (item 8, One enclosed region per sketch).
Three panels after Marty's review: Avoid, regions picked by number from overlapping shapes. Acceptable, the
overlap trimmed to one outline. Preferred, the square and the circle split into separate features."""
from sklib import *
import me1670_figlib as L
from me1670_figlib import _id

BLU = "#9bb6de"; AMB = "#9a6400"
C1, C2 = 447, 893
k = 1.05

def geo(cx, cy):
    sx, sy, sw = cx - 60*k, cy - 50*k, 100*k; ccx, ccr = cx + 40*k, 42*k
    yi = (ccr**2 - (sx + sw - ccx)**2) ** .5
    return sx, sy, sw, ccx, ccr, yi
def paths(cx, cy):
    sx, sy, sw, ccx, ccr, yi = geo(cx, cy)
    circ = f"M{ccx+ccr:.1f},{cy:.1f} A{ccr:.1f},{ccr:.1f} 0 1 0 {ccx-ccr:.1f},{cy:.1f} A{ccr:.1f},{ccr:.1f} 0 1 0 {ccx+ccr:.1f},{cy:.1f} Z"
    sq = f"M{sx:.1f},{sy:.1f} h{sw:.1f} v{sw:.1f} h{-sw:.1f} Z"
    return sq, circ
def head(x, kind, sub):
    col = {"AVOID": RED, "ACCEPTABLE": AMB, "PREFERRED": GRN}[kind]
    if kind == "AVOID": line(x, 38, x + 22, 60, RED, 5); line(x + 22, 38, x, 60, RED, 5); tx = x + 36
    elif kind == "PREFERRED": a(f'<polyline points="{x},48 {x+10},60 {x+28},36" fill="none" stroke="{GRN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'); tx = x + 40
    else: a(f'<circle cx="{x+12}" cy="{49}" r="12" fill="none" stroke="{AMB}" stroke-width="4"/>'); line(x + 5, 49, x + 19, 49, AMB, 4); tx = x + 36
    text(tx, 58, kind, 24, col, anchor="start", weight="bold")
    text(x, 90, sub, 18, GREY, anchor="start")
def contours(x, y, rows, w=210):
    h = 40 + 30*max(1, len(rows))
    a(f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" rx="4" fill="#f3f5f7" stroke="#c4c9d0" stroke-width="1.2"/>')
    text(x - w/2 + 12, y + 24, "Selected Contours", 15, INK, anchor="start", weight="bold")
    if not rows: text(x, y + 54, "empty, nothing to pick", 15, GRN, style="italic"); return
    for j, t in enumerate(rows):
        a(f'<rect x="{x-w/2+10}" y="{y+36+j*30}" width="{w-20}" height="26" fill="white" stroke="#d0d4da" stroke-width="1"/>')
        text(x - w/2 + 18, y + 54 + j*30, t, 14, INK, anchor="start")

def fig_one_region():
    start(660, div=False)
    for x in (C1, C2): line(x, 30, x, 630, "#cfcfcf", 1.5)
    # ---------------- avoid
    head(40, "AVOID", "regions picked from overlapping shapes")
    cx, cy = 210, 235; sq, circ = paths(cx, cy)
    _id[0] += 1; i = _id[0]
    a(f'<defs><clipPath id="rsq{i}"><path d="{sq}"/></clipPath></defs>')
    a(f'<path d="{sq} {circ}" fill="{BLU}" fill-rule="evenodd" clip-path="url(#rsq{i})"/>')
    a(f'<path d="{circ}" fill="{BLU}" clip-path="url(#rsq{i})"/>')
    a(f'<path d="{sq}" fill="none" stroke="{INK}" stroke-width="2.6"/>'); a(f'<path d="{circ}" fill="none" stroke="{INK}" stroke-width="2.6"/>')
    for t, dx in (("A", -32), ("B", 19), ("C", 62)): text(cx + dx*k, cy + 8, t, 22, GREY, weight="bold")
    contours(cx + 10, 355, ["Sketch1-Region&lt;1&gt;", "Sketch1-Region&lt;2&gt;"])
    text(cx + 10, 480, "picked by number", 16, RED, style="italic")
    caps(C1/2, 545, ["The feature remembers region numbers,", "not the shape. An edit renumbers them,", "so it builds the wrong area or fails."], 17)
    # ---------------- acceptable
    head(C1 + 30, "ACCEPTABLE", "one trimmed outline")
    cx, cy = C1 + 210, 235; sx, sy, sw, ccx, ccr, yi = geo(cx, cy); xr = sx + sw; ya, yb = cy - yi, cy + yi
    outline = (f"M{sx:.1f},{sy:.1f} L{xr:.1f},{sy:.1f} L{xr:.1f},{ya:.1f} A{ccr:.1f},{ccr:.1f} 0 1 1 {xr:.1f},{yb:.1f} "
               f"L{xr:.1f},{sy+sw:.1f} L{sx:.1f},{sy+sw:.1f} Z")
    a(f'<path d="{outline}" fill="{BLU}" stroke="none"/>')
    a(f'<path d="M{xr:.1f},{ya:.1f} L{xr:.1f},{yb:.1f}" fill="none" stroke="{CONS}" stroke-width="1.6" stroke-dasharray="16 5 4 5"/>')
    a(f'<path d="M{xr:.1f},{ya:.1f} A{ccr:.1f},{ccr:.1f} 0 0 0 {xr:.1f},{yb:.1f}" fill="none" stroke="{CONS}" stroke-width="1.6" stroke-dasharray="16 5 4 5"/>')
    a(f'<path d="{outline}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
    for p in ((xr, ya), (xr, yb)): dot(*p)
    text(cx - 12*k, cy + 7, "1 region", 19, INK, weight="bold")
    text(cx, cy + 50*k + 30, "overlap trimmed to construction", 15, CONS, style="italic")
    contours(cx, 355, [])
    caps(C1 + C1/2 + 2, 545, ["Builds the same shape after every edit,", "but square and circle still live in one", "sketch, with trims tying them together."], 17)
    # ---------------- preferred
    head(C2 + 30, "PREFERRED", "split into separate features")
    cx, cy = C2 + 150, 235; sx, sy, sw, ccx, ccr, yi = geo(cx, cy); sq, circ = paths(cx, cy)
    a(f'<path d="{sq}" fill="{BLU}" stroke="{INK}" stroke-width="2.6"/>')
    a(f'<path d="{circ}" fill="#bfe0c9" fill-opacity="0.85" stroke="{GRN}" stroke-width="2.6"/>')
    text(sx + 30*k, cy + 7, "1", 20, INK, weight="bold"); text(ccx + 12*k, cy + 7, "2", 20, GRN, weight="bold")
    tree(C2 + 80, 380, [(0, "boss", "Boss-Extrude1"), (1, "sketch", "Sketch1, square"), (0, "boss", "Boss-Extrude2", None, "green"), (1, "sketch", "Sketch2, circle")], w=290, rh=30, size=16)
    caps(C2 + C1/2 + 2, 545, ["One simple sketch per feature. The circle", "overshoots into the block and merges.", "Edit either one without touching the other."], 17)
    L.save("pm_one_region")

if __name__ == "__main__":
    fig_one_region()

"""Dec 6, 2026: pm_one_region, the avoid/preferred partner for pm_overlap_combos (item 8, One enclosed region per sketch).
Avoid: overlapping square and circle, two regions picked in Selected Contours. Preferred: the overlap trimmed to one outline."""
from sklib import *
import me1670_figlib as L
from me1670_figlib import _id

BLU = "#9bb6de"
k = 1.55
def geo(cx, cy):
    sx, sy, sw = cx - 60*k, cy - 50*k, 100*k; ccx, ccr = cx + 40*k, 42*k
    return sx, sy, sw, ccx, ccr

def fig_one_region():
    start(640); header("regions picked from overlapping shapes", "one trimmed outline")
    # ---------------- avoid
    cx, cy = 230, 300; sx, sy, sw, ccx, ccr = geo(cx, cy)
    circ = f"M{ccx+ccr:.1f},{cy:.1f} A{ccr:.1f},{ccr:.1f} 0 1 0 {ccx-ccr:.1f},{cy:.1f} A{ccr:.1f},{ccr:.1f} 0 1 0 {ccx+ccr:.1f},{cy:.1f} Z"
    sq = f"M{sx:.1f},{sy:.1f} h{sw:.1f} v{sw:.1f} h{-sw:.1f} Z"
    _id[0] += 1; i = _id[0]
    a(f'<defs><clipPath id="rsq{i}"><path d="{sq}"/></clipPath></defs>')
    a(f'<path d="{sq} {circ}" fill="{BLU}" fill-rule="evenodd" clip-path="url(#rsq{i})"/>')   # region A
    a(f'<path d="{circ}" fill="{BLU}" clip-path="url(#rsq{i})"/>')                           # region B
    a(f'<path d="{sq}" fill="none" stroke="{INK}" stroke-width="2.6"/>'); a(f'<path d="{circ}" fill="none" stroke="{INK}" stroke-width="2.6"/>')
    text(cx - 32*k, cy + 8, "A", 24, GREY, weight="bold"); text(cx + 19*k, cy + 8, "B", 24, GREY, weight="bold"); text(cx + 62*k, cy + 8, "C", 24, GREY, weight="bold")
    yi = (ccr**2 - (sx + sw - ccx)**2) ** .5
    text(cx, cy + 50*k + 40, "3 regions, A and B picked", 17, GREY)
    # Selected Contours box
    bx, by, bw = 445, 175, 190
    a(f'<rect x="{bx}" y="{by}" width="{bw}" height="120" rx="4" fill="#f3f5f7" stroke="#c4c9d0" stroke-width="1.2"/>')
    text(bx + 12, by + 26, "Selected Contours", 16, INK, anchor="start", weight="bold")
    for j, t in enumerate(("Sketch1-Region&lt;1&gt;", "Sketch1-Region&lt;2&gt;")):
        a(f'<rect x="{bx+10}" y="{by+42+j*34}" width="{bw-20}" height="28" fill="white" stroke="#d0d4da" stroke-width="1"/>')
        text(bx + 18, by + 62 + j*34, t, 15, INK, anchor="start")
    text(bx + bw/2, by + 150, "picked by number", 16, RED, style="italic")
    caps(330, 540, ["The feature remembers region numbers, not the shape.", "Edit the sketch and they renumber, so it builds the", "wrong area or loses its selection."])
    # ---------------- preferred
    cx, cy = L.DIV + 330, 300; sx, sy, sw, ccx, ccr = geo(cx, cy)
    xr = sx + sw; ya, yb = cy - yi, cy + yi
    outline = (f"M{sx:.1f},{sy:.1f} L{xr:.1f},{sy:.1f} L{xr:.1f},{ya:.1f} A{ccr:.1f},{ccr:.1f} 0 1 1 {xr:.1f},{yb:.1f} "
               f"L{xr:.1f},{sy+sw:.1f} L{sx:.1f},{sy+sw:.1f} Z")
    a(f'<path d="{outline}" fill="{BLU}" stroke="none"/>')
    # trimmed pieces kept as construction
    a(f'<path d="M{xr:.1f},{ya:.1f} L{xr:.1f},{yb:.1f}" fill="none" stroke="{CONS}" stroke-width="1.6" stroke-dasharray="16 5 4 5"/>')
    a(f'<path d="M{xr:.1f},{ya:.1f} A{ccr:.1f},{ccr:.1f} 0 0 0 {xr:.1f},{yb:.1f}" fill="none" stroke="{CONS}" stroke-width="1.6" stroke-dasharray="16 5 4 5"/>')
    a(f'<path d="{outline}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
    for p in ((xr, ya), (xr, yb)): dot(*p)
    text(cx - 10*k, cy + 8, "1 region", 22, INK, weight="bold")
    text(xr + 8, cy - ccr - 28, "overlap trimmed to construction", 16, CONS, style="italic")
    text(cx + 255, 250, "Selected Contours", 16, GREY, weight="bold")
    text(cx + 255, 276, "nothing to pick", 16, GRN, style="italic")
    caps(L.DIV + 330, 540, ["One closed outline. The feature takes the whole", "sketch, so it builds the same shape after every edit."])
    L.save("pm_one_region")

if __name__ == "__main__":
    fig_one_region()

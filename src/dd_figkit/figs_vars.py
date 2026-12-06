"""Dec 6, 2026: Variables and Configurations section of SolidWorks Part Modeling Dos and Don'ts.

fig_global_link: a value typed to match a global variable vs. the value linked to it with
=, the name in quotes, and the Σ that SolidWorks shows on a linked dimension. Also used
under step 1.7 (add the global variable) of the A1 Lesson 2 Yoke tutorial.

Run: python3 figs_vars.py   (writes pm_global_link.svg and .png at 2x)"""
import sys
from me1670_figlib import *
from sklib import PURP

def modify(x, y, val, linked):
    """SolidWorks Modify box, simplified: title bar, value field, Σ shown when the value is linked."""
    a(f'<rect x="{x}" y="{y}" width="330" height="96" rx="4" fill="#f4f5f7" stroke="#9aa1ab" stroke-width="1.4"/>')
    a(f'<rect x="{x}" y="{y}" width="330" height="26" rx="4" fill="#e3e6ea"/>')
    text(x + 12, y + 18, "Modify", 15, GREY, anchor="start")
    a(f'<rect x="{x + 16}" y="{y + 40}" width="298" height="38" fill="white" stroke="#7d8590" stroke-width="1.4"/>')
    if linked:
        text(x + 30, y + 67, val, 21, PURP, anchor="start", weight="bold")
    else:
        text(x + 30, y + 67, val, 21, INK, anchor="start")

def plate(x, y, thick_ring, thick_tab, lab_ring, lab_tab, c_ring, c_tab, bad=False):
    """Edge view of the yoke: the ring and the tab side by side, thickness up the page."""
    s = 7.0
    hr, ht = thick_ring * s, thick_tab * s
    base = y
    poly([(x, base), (x + 190, base), (x + 190, base - hr), (x, base - hr)])
    poly([(x + 190, base), (x + 260, base), (x + 260, base - ht), (x + 190, base - ht)], fill="#fbe3e1" if bad else FILL)
    text(x + 95, base + 26, "ring", 16, GREY); text(x + 225, base + 26, "tab", 16, GREY)
    vdim(base - hr, base, x - 36, x, x, lab_ring, c=c_ring, size=20)
    vdim(base - ht, base, x + 296, x + 260, x + 260, lab_tab, c=c_tab, size=20)
    if bad: redring(x + 225, base - ht - 2, 26, 3)

def fig_global_link():
    start(640)
    header("typed to match today", "linked: =, quotes, and Σ")
    for side, X in (("a", 52), ("p", DIV + 52)):
        lk = side == "p"
        modify(X + 40, 100, '="YokeThickness"' if lk else "20", lk)
        if lk:
            # call out the three things that make a real link
            for tx, lx, t in ((X + 76, X + 60, "= sign"), (X + 88, X + 150, '" " quotes'), (X + 266, X + 250, '" " quotes')):
                line(tx, 180, lx, 210, PURP, 1.2)
            text(X + 60, 228, "= sign", 16, PURP, weight="bold"); text(X + 200, 228, "name in quotes", 16, PURP, weight="bold")
        else:
            text(X + 205, 228, "a plain number that happens to match", 16, GREY, style="italic")
        text(X + 278, 288, "After YokeThickness changes from 20 to 25:", 18, INK, weight="bold")
        if lk:
            plate(X + 110, 520, 25, 25, "Σ 25", "Σ 25", PURP, PURP)
            line(X + 430, 410, X + 470, 372, PURP, 1.2); text(X + 474, 366, "Σ on the", 16, PURP, anchor="start", weight="bold"); text(X + 474, 386, "dimension", 16, PURP, anchor="start", weight="bold")
        else:
            plate(X + 110, 520, 25, 20, "Σ 25", "20", PURP, RED, bad=True)
    caps(330, 588, ["The typed 20 never hears about the change. The tab", "stays 20 while the ring grows, and nothing warns you."])
    caps(DIV + 330, 588, ["Every feature that shares the value carries the link.", "No Σ on the dimension means it is not linked."])
    save("pm_global_link")

if __name__ == "__main__":
    for n in (sys.argv[1:] or ["fig_global_link"]): globals()[n]()

"""Figures for the Individual Project pages (Dec 4, 2026).

Run: python3 figs.py <out dir>       -> <name>.svg and <name>.png (2x) for every figure in FIGS
     python3 figs.py <out dir> NAME  -> one figure
Needs cairosvg and static Roboto (dd_figkit/setup_fonts.sh). Outputs are binaries: they go to
Dropbox ME1670 Spring 2027/Canvas Build/individual-project/ and the build's figure dir, never the repo.

One example mechanism everywhere, a slider crank, so the color coding reads the same on every page.
Part colors are a muted suggested palette, listed in PART_COLORS, which the Start Here page also
prints. Students may choose their own; only the matching is required. Color never carries meaning alone: every colored part is named."""
import os, sys
os.environ.setdefault('FONTCONFIG_FILE', os.path.expanduser('~/fonts.conf'))

INK, GREY, LIGHT, RULE = '#1a1a1a', '#555555', '#f3f5f7', '#cfcfcf'
GOOD, BAD = '#03893d', '#b3261e'
# name, hex, RGB for SolidWorks appearances. Order = suggested order of assignment.
PART_COLORS = [('Steel blue', '#5B7FA6'), ('Clay', '#B9785A'), ('Sage', '#7E9F7A'),
               ('Plum', '#8E7CA3'), ('Sand', '#C4A55E')]
HARDWARE = ('Gray', '#A3A7AB')
BASE, CRANK, LINK, SLIDER = (c for _, c in PART_COLORS[:4])
HW = HARDWARE[1]

def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def tint(h, k=0.82):
    r, g, b = rgb(h); return '#%02x%02x%02x' % tuple(round(c + (255 - c) * k) for c in (r, g, b))

class SVG:
    def __init__(s, w, h): s.w, s.h, s.o = w, h, []
    def a(s, x): s.o.append(x)
    def text(s, x, y, t, size=18, fill=INK, w='normal', anchor='start', italic=False):
        st = ' font-style="italic"' if italic else ''
        s.a(f'<text x="{x}" y="{y}" font-family="Roboto" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}"{st}>{t}</text>')
    def lines(s, x, y, ts, size=18, lh=None, **k):
        lh = lh or round(size * 1.3)
        for i, t in enumerate(ts): s.text(x, y + i * lh, t, size, **k)
    def rect(s, x, y, w, h, fill='white', stroke=INK, sw=2, r=0, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        s.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def line(s, x1, y1, x2, y2, c=INK, sw=1.6, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        s.a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}"{d}/>')
    def path(s, d, fill='none', stroke=INK, sw=1.6):
        s.a(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')
    def circle(s, x, y, r, fill='white', stroke=INK, sw=2):
        s.a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def arrow(s, x1, y1, x2, y2, c=INK, sw=1.6):
        import math
        s.line(x1, y1, x2, y2, c, sw)
        a = math.atan2(y2 - y1, x2 - x1); L, W = 13, 6
        p = [(x2, y2), (x2 - L * math.cos(a) + W * math.sin(a), y2 - L * math.sin(a) - W * math.cos(a)),
             (x2 - L * math.cos(a) - W * math.sin(a), y2 - L * math.sin(a) + W * math.cos(a))]
        s.a(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{c}"/>')
    def pill(s, cx, y, t, color, size=16):
        w = len(t) * size * 0.56 + 28
        s.rect(cx - w / 2, y, w, size + 14, fill=tint(color, 0.35), stroke=color, sw=1.6, r=(size + 14) / 2)
        s.text(cx, y + size + 3, t, size, fill=INK, w='bold', anchor='middle')
    def svg(s):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}">'
                f'<rect width="{s.w}" height="{s.h}" fill="white"/>' + ''.join(s.o) + '</svg>')

def caption(s, y, ts): s.lines(s.w / 2, y, ts, 19, anchor='middle', fill=INK)


# ---------------------------------------------------------------- function tree
def function_tree_color_coded():
    s = SVG(1340, 556)
    s.rect(420, 24, 500, 62, fill=LIGHT, sw=2.4, r=8)
    s.text(670, 63, 'Convert rotation into straight-line motion', 21, w='bold', anchor='middle')
    subs = [(230, ['Accept rotary input']), (670, ['Transfer motion', 'to the slider']), (1110, ['Produce linear motion'])]
    leaves = [  # x, lines, part, color
        (120, ['Turn about a', 'fixed pivot'], 'Crank', CRANK),
        (340, ['Support the', 'crank pivot'], 'Base Plate', BASE),
        (560, ['Connect crank', 'to slider'], 'Connecting Link', LINK),
        (780, ['Allow rotation at', 'both joints'], 'Pivot Screw', HW),
        (1000, ['Slide along', 'one axis'], 'Slider', SLIDER),
        (1220, ['Constrain slider', 'to one axis'], 'Base Plate', BASE)]
    s.line(670, 86, 670, 122); s.line(230, 122, 1110, 122)
    for x, t in subs:
        s.line(x, 122, x, 150)
        s.rect(x - 150, 150, 300, 66, fill='white', sw=2, r=8)
        s.lines(x, 178 if len(t) == 2 else 190, t, 18, lh=24, anchor='middle')
    for i, (x, t, part, c) in enumerate(leaves):
        px = subs[i // 2][0]
        s.line(px, 216, px, 250); s.line(min(px, x), 250, max(px, x), 250); s.line(x, 250, x, 282)
        s.rect(x - 98, 282, 196, 74, fill=tint(c), stroke=c, sw=3, r=8)
        s.lines(x, 312, t, 17, lh=23, anchor='middle')
        s.pill(x, 370, part, c, 15)
    s.text(670, 448, 'Every node is a function. The colored tag names the part that performs it, in that part\'s color.', 17, fill=GREY, anchor='middle')
    caption(s, 500, ['Base Plate performs two functions, so both of its nodes share its color.',
                     'The same colors mark these parts in the sketches, the CAD assembly and every exploded view.'])
    return s, ('Function tree for a slider crank. The top function, convert rotation into straight-line motion, '
               'branches into accept rotary input, transfer motion to the slider, and produce linear motion. '
               'Six lowest-level functions are each tinted and tagged with the part that performs them: turn about a fixed pivot, Crank, clay; '
               'support the crank pivot, Base Plate, steel blue; connect crank to slider, Connecting Link, sage; '
               'allow rotation at both joints, Pivot Screw, gray hardware; slide along one axis, Slider, plum; '
               'constrain slider to one axis, Base Plate, steel blue.')


def function_tree_poor():
    s = SVG(1340, 510)
    # avoid header, course style
    s.line(42, 26, 62, 46, BAD, 4); s.line(62, 26, 42, 46, BAD, 4); s.text(72, 46, 'AVOID', 26, w='bold')
    s.text(170, 46, 'parts, nouns and lone verbs instead of functions', 20, fill=GREY)
    def node(x, y, w, h, ts, bad, size=18, bold=False):
        s.rect(x - w / 2, y, w, h, fill='white', stroke=BAD if bad else INK, sw=2.4 if bad else 2, r=8)
        y0 = y + h / 2 - (len(ts) - 1) * 12 + 6
        for i, t in enumerate(ts): s.text(x, y0 + i * 24, t, size, anchor='middle', w='bold' if bold else 'normal')
    def tag(x, y, t):
        s.text(x, y, t, 15, anchor='middle', fill=BAD, italic=True)
    node(670, 70, 360, 56, ['Slider Crank'], True, 21, True); tag(670, 146, 'names the product')
    s.line(670, 152, 670, 168); s.line(230, 168, 1110, 168)
    subs = [(230, 'Crank', 'a part'), (670, 'Moving parts', 'a noun, no verb'), (1110, 'Linear motion', 'a noun, no verb')]
    for x, t, why in subs:
        s.line(x, 168, x, 186); node(x, 186, 260, 52, [t], True); tag(x, 260, why)
    leaves = [(120, 'Screw', 'a part'), (340, 'Rotates', 'a verb, no object'), (560, 'Link', 'a part'),
              (780, 'Plastic piece', 'a material'), (1000, 'Smooth', 'an adjective'), (1220, 'Base', 'a part')]
    for i, (x, t, why) in enumerate(leaves):
        px = subs[i // 2][0]
        s.line(px, 266, px, 290); s.line(min(px, x), 290, max(px, x), 290); s.line(x, 290, x, 314)
        node(x, 314, 196, 52, [t], True, 17); tag(x, 388, why)
    caption(s, 456, ['A reader learns what the parts are called, not what the mechanism has to do.',
                     'Write every node as a verb and a noun, such as "constrain slider to one axis," then name the part beside it.'])
    return s, ('A poor function tree for the same slider crank, marked avoid, with every node outlined in red and labeled with its problem. '
               'The top node, Slider Crank, names the product. Sub-functions are Crank, a part, and Moving parts and Linear motion, nouns with no verb. '
               'Lowest-level nodes are Screw, a part; Rotates, a verb with no object; Link, a part; Plastic piece, a material; Smooth, an adjective; and Base, a part. '
               'The caption says to write every node as a verb and a noun, such as constrain slider to one axis, then name the part beside it.')


def _hdr(s, ox, good, title, sub):
    x = ox + 40
    if good:
        s.path(f'M{x},{36} L{x+8},{46} L{x+22},{26}', stroke=GOOD, sw=4)
    else:
        s.line(x, 26, x + 20, 46, BAD, 4); s.line(x + 20, 26, x, 46, BAD, 4)
    s.text(x + 32, 46, title, 26, w='bold')
    s.text(x + 32 + (88 if not good else 158), 46, sub, 20, fill=GREY)

def _sdim(s, x1, x2, y, t, c=INK, vertical=False):
    """short dimension: arrows outside pointing in, value beside. Horizontal: x1..x2 at height y."""
    if not vertical:
        for x in (x1, x2): s.line(x, y - 40 if y < 0 else y + 6, x, y - 6, c, 1.2) if False else None
        s.arrow(x1 - 28, y, x1, y, c, 1.2); s.arrow(x2 + 28, y, x2, y, c, 1.2); s.line(x1, y, x2, y, c, 1.2)
        s.text(x2 + 34, y + 8, t, 22, fill=c)
    else:
        s.arrow(y - 0, x1 - 28, y, x1, c, 1.2) if False else None

def manufacturing_rule_figure():
    s = SVG(1340, 600)
    s.a('<defs><pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        '<line x1="0" y1="0" x2="0" y2="10" stroke="#1a1a1a" stroke-width="0.9"/></pattern></defs>')
    s.line(670, 30, 670, 570, RULE, 1.5)
    _hdr(s, 0, False, 'AVOID', 'a rule with no number'); _hdr(s, 670, True, 'PREFERRED', 'a number, a reason, a source')
    S = 4.0   # px per mm
    def U(ox, tl, tb, tr, boss=None, bad=False):
        x0, yb, W, H = ox + 180, 420, 75 * S, 45 * S
        pts = [(x0, yb - H)]
        if boss:
            bw, bh = boss
            pts += [(x0 + bw, yb - H), (x0 + bw, yb - H + bh), (x0 + tl, yb - H + bh + (bw - tl))]
        else:
            pts += [(x0 + tl, yb - H)]
        pts += [(x0 + tl, yb - tb), (x0 + W - tr, yb - tb), (x0 + W - tr, yb - H), (x0 + W, yb - H), (x0 + W, yb), (x0, yb)]
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' Z'
        s.path(d, fill=LIGHT, stroke='none'); s.path(d, fill='url(#hatch)', stroke=INK, sw=3.2)
        return x0, yb, W, H
    # rule boxes
    for ox, txt, bad in ((0, ['Rule 1: "Walls must be thin."'], True),
                         (670, ['Rule 1: Walls are 3 mm thick, up to 10 mm at heat-set', 'inserts, for stiffness without wasting powder [2].'], False)):
        s.rect(ox + 40, 72, 590, 70, fill='white', stroke=BAD if bad else INK, sw=2 if bad else 1.6, r=6)
        s.lines(ox + 60, 102 if len(txt) == 2 else 114, txt, 19, lh=25)
    # avoid: 1.5 mm left wall, 8 mm base, 5 mm right wall, no boss
    x0, yb, W, H = U(0, 1.5 * S, 8 * S, 5 * S)
    s.line(x0 + 1.5 * S, yb - H - 10, x0 + 1.5 * S, yb - H - 40, INK, 1.2); s.line(x0, yb - H - 10, x0, yb - H - 40, INK, 1.2)
    _sdim(s, x0, x0 + 1.5 * S, yb - H - 30, '1.5')
    s.line(x0 + W - 5 * S, yb - H - 10, x0 + W - 5 * S, yb - H - 40, INK, 1.2); s.line(x0 + W, yb - H - 10, x0 + W, yb - H - 40, INK, 1.2)
    _sdim(s, x0 + W - 5 * S, x0 + W, yb - H - 30, '5')
    s.line(x0 + W + 10, yb - 8 * S, x0 + W + 60, yb - 8 * S, INK, 1.2); s.line(x0 + W + 10, yb, x0 + W + 60, yb, INK, 1.2)
    s.arrow(x0 + W + 46, yb - 8 * S - 28, x0 + W + 46, yb - 8 * S, INK, 1.2); s.arrow(x0 + W + 46, yb + 28, x0 + W + 46, yb, INK, 1.2)
    s.line(x0 + W + 46, yb - 8 * S, x0 + W + 46, yb, INK, 1.2); s.text(x0 + W + 56, yb - 10, '8', 22)
    s.text(x0 + W / 2, yb + 36, 'SECTION A-A', 18, anchor='middle', fill=GREY)
    # preferred: 3 mm walls, 10 mm boss with insert hole
    x0, yb, W, H = U(670, 3 * S, 3 * S, 3 * S, boss=(10 * S, 14 * S))
    s.rect(x0 + 20 - 8, yb - H, 16, 36, fill='white', stroke=INK, sw=2.6)
    s.line(x0 + 20, yb - H - 6, x0 + 20, yb - H + 44, INK, 1.0)
    for x in (x0, x0 + 10 * S): s.line(x, yb - H - 10, x, yb - H - 36, INK, 1.2)
    s.line(x0, yb - H - 30, x0 + 10 * S, yb - H - 30, INK, 1.2)
    s.arrow(x0 + 20, yb - H - 30, x0, yb - H - 30, INK, 1.2); s.arrow(x0 + 20, yb - H - 30, x0 + 10 * S, yb - H - 30, INK, 1.2)
    s.text(x0 + 20, yb - H - 44, '10', 22, anchor='middle')
    for x in (x0 + W - 3 * S, x0 + W): s.line(x, yb - H - 10, x, yb - H - 40, INK, 1.2)
    _sdim(s, x0 + W - 3 * S, x0 + W, yb - H - 30, '3')
    s.line(x0 + W + 10, yb - 3 * S, x0 + W + 60, yb - 3 * S, INK, 1.2); s.line(x0 + W + 10, yb, x0 + W + 60, yb, INK, 1.2)
    s.arrow(x0 + W + 46, yb - 3 * S - 28, x0 + W + 46, yb - 3 * S, INK, 1.2); s.arrow(x0 + W + 46, yb + 28, x0 + W + 46, yb, INK, 1.2)
    s.line(x0 + W + 46, yb - 3 * S, x0 + W + 46, yb, INK, 1.2); s.text(x0 + W + 66, yb + 2, '3', 22)
    s.line(x0 + 28, yb - H + 18, x0 + 84, yb - H + 18, INK, 1.2); s.circle(x0 + 28, yb - H + 18, 3, INK, INK, 1)
    s.text(x0 + 92, yb - H + 24, 'hole for heat-set insert', 16, fill=GREY)
    s.text(x0 + W / 2, yb + 36, 'SECTION A-A', 18, anchor='middle', fill=GREY)
    s.lines(330, 500, ['The rule gives no number, so the model has none either.', 'Different reviewers could call 1.5, 5 or 8 mm "thin."'], 19, lh=25, anchor='middle')
    s.lines(1000, 500, ['The figure shows the rule as a feature in CAD.', 'Every wall is 3 mm, and a 10 mm boss holds the insert.'], 19, lh=25, anchor='middle')
    return s, ('Avoid and preferred, each a manufacturing rule with a section view of the same U-shaped printed housing. '
               'Avoid: the rule reads walls must be thin, and the section has a 1.5 left wall, an 8 base and a 5 right wall. The caption notes that different reviewers could call any of these thin. '
               'Preferred: the rule reads walls are 3 mm thick, up to 10 mm at heat-set inserts, for stiffness without wasting powder, with a source, '
               'and the section shows 3 mm walls and base with a 10 mm boss at the top of the left wall holding a hole for the insert.')


# ---------------------------------------------------------------- exploded views
def _exploded(s, ox, labels):
    """Slider crank exploded upward along the screw axes, drawn in panel at x offset ox.
    labels: list of (y of the part, text lines, color) placed right of the parts with a leader."""
    X1, X2, X3 = ox + 110, ox + 190, ox + 330          # crank pivot, crank pin, slider pin
    # explode lines (dashed, behind)
    for x, y1, y2 in ((X1, 128, 452), (X2, 128, 248), (X3, 128, 336)):
        s.line(x, y1, x, y2, GREY, 1.2, '8 5')
    # screws
    for x in (X1, X2, X3):
        s.rect(x - 15, 98, 30, 12, fill=HW, stroke=INK, sw=1.6, r=2)
        s.rect(x - 5, 110, 10, 30, fill=HW, stroke=INK, sw=1.6)
    # crank
    s.rect(X1 - 26, 172, X2 - X1 + 52, 26, fill=CRANK, stroke=INK, sw=2, r=13)
    for x in (X1, X2): s.circle(x, 185, 6, 'white', INK, 1.6)
    # link
    s.rect(X2 - 22, 252, X3 - X2 + 44, 22, fill=LINK, stroke=INK, sw=2, r=11)
    for x in (X2, X3): s.circle(x, 263, 5, 'white', INK, 1.6)
    # slider
    s.rect(X3 - 50, 336, 100, 44, fill=SLIDER, stroke=INK, sw=2, r=3)
    s.circle(X3, 358, 6, 'white', INK, 1.6)
    # base plate with guide rails
    s.rect(ox + 50, 452, 390, 34, fill=BASE, stroke=INK, sw=2, r=3)
    s.rect(ox + 250, 436, 16, 16, fill=BASE, stroke=INK, sw=2); s.rect(ox + 394, 436, 16, 16, fill=BASE, stroke=INK, sw=2)
    s.circle(X1, 469, 6, 'white', INK, 1.6)
    # labels
    tx = ox + 468
    for (py, px, ts, c) in labels:
        ty = py
        s.line(px, py, tx - 10, ty, INK, 1.2)
        s.circle(px, py, 3.5, INK, INK, 1)
        s.rect(tx, ty - 9, 14, 14, fill=c, stroke=INK, sw=1, r=2)
        s.lines(tx + 22, ty + 4, ts, 16, lh=20)

def exploded_views_two_labels():
    """CadQuery isometrics, rendered by figs_cq (raster only, see RASTER)."""
    return None, ('Two isometric exploded views of the same slider crank, side by side, with parts pulled straight up along dashed lines through three pivot screws. '
               'Parts are colored the same in both: Pivot Screws gray, Crank clay, Connecting Link sage, Slider plum, Base Plate steel blue. '
               'The left view, for the Introduction, labels each part by name. The right view, for Design Embodiment, labels each part with its functions: '
               'allow rotation at both joints, turn about a fixed pivot, connect crank to slider, slide along one axis, and support the crank pivot and constrain the slider.')


# ---------------------------------------------------------------- acceptable range
def _range_row(s, y, title, lo, hi, nominal, band, marks, unit_fmt='{:.1f}', step=0.1):
    s.text(60, y - 118, title, 20, w='bold')
    X0, X1 = 120, 1220
    def X(v): return X0 + (v - lo) / (hi - lo) * (X1 - X0)
    s.rect(X(band[0]), y - 28, X(band[1]) - X(band[0]), 42, fill=tint(GOOD, 0.85), stroke=GOOD, sw=1.6, r=4)
    s.line(X0, y, X1, y, INK, 2)
    v = lo; i = 0
    while v <= hi + 1e-9:
        s.line(X(v), y - 8, X(v), y + 8, INK, 1.4)
        s.text(X(v), y + 38, unit_fmt.format(v), 17, anchor='middle', fill=GREY)
        v = round(v + step, 4)
    s.line(X(nominal), y - 30, X(nominal), y + 14, INK, 2.4)
    s.line(X(nominal), y - 30, X(nominal), y - 70, INK, 1.2)
    s.text(X(nominal), y - 76, f'nominal {unit_fmt.format(nominal)}', 16, anchor='middle')
    s.text((X(band[0]) + X(band[1])) / 2, y + 68, f'acceptable range {unit_fmt.format(band[0])} to {unit_fmt.format(band[1])}', 17, anchor='middle', fill=GOOD, w='bold')
    for val, label, ok in marks:
        c = GOOD if ok else BAD
        s.circle(X(val), y, 9, c, 'white', 2.5)
        s.text(X(val), y - 40, label, 17, anchor='middle', fill=c, w='bold')

def acceptable_range():
    s = SVG(1340, 580)
    _range_row(s, 160, 'Printed feature: Crank pivot hole, Ø3.3, our printers hold ±0.1', 3.0, 3.6, 3.3, (3.2, 3.4),
               [(3.27, '3.27 Pass', True), (3.18, '3.18 Fail', False)])
    _range_row(s, 400, 'Clearance: Crank pivot hole on an M3 screw, 0.3 nominal, ±0.1 from the one printed feature', 0.0, 0.6, 0.3, (0.2, 0.4),
               [(0.21, '0.21 Pass', True)], step=0.1)
    caption(s, 516, ['Set each range before you print. The range is what you asked our printers for,',
                     'so a measured value outside it shows the print moved, not your design.'])
    return s, ('Two number lines. The first, for the printed Crank pivot hole with nominal diameter 3.3, shades the acceptable range 3.2 to 3.4 in green. '
               'A measured 3.27 falls inside and is marked Pass. A measured 3.18 falls outside and is marked Fail. '
               'The second, for the clearance between that hole and an M3 screw, shades 0.2 to 0.4 around a 0.3 nominal, '
               'and a calculated 0.21 falls inside and is marked Pass.')


# ---------------------------------------------------------------- print or design
def print_or_design():
    s = SVG(1340, 560)
    def box(x, y, w, h, ts, fill='white', stroke=INK, bold_first=False, size=19):
        s.rect(x, y, w, h, fill=fill, stroke=stroke, sw=2.2, r=10)
        n = len(ts); y0 = y + h / 2 - (n - 1) * 13 + 7
        for i, t in enumerate(ts):
            s.text(x + w / 2, y0 + i * 26, t, size, anchor='middle', w='bold' if (bold_first and i == 0) else 'normal')
    box(470, 30, 400, 76, ['A function did not work', 'as intended'], fill=LIGHT)
    s.arrow(670, 106, 670, 150)
    box(420, 150, 500, 90, ['Did every dimension that function', 'depends on pass in Table 1?'])
    s.arrow(560, 240, 300, 320, BAD); s.text(400, 272, 'No', 20, w='bold', fill=BAD, anchor='end')
    s.arrow(780, 240, 1040, 320, GOOD); s.text(940, 272, 'Yes', 20, w='bold', fill=GOOD)
    box(80, 320, 460, 120, ['The print is the likely cause', 'Name the failed dimension, how far', 'it missed, and in which direction.'],
        fill=tint(BAD, 0.9), stroke=BAD, bold_first=True)
    box(800, 320, 460, 120, ['The parts were made as modeled', 'The cause is in the design. Say what', 'you would change, with numbers.'],
        fill=tint(GOOD, 0.88), stroke=GOOD, bold_first=True)
    caption(s, 492, ['A function that worked even though a dimension failed is evidence too.',
                     'Explain the margin in the design that absorbed it.'])
    return s, ('Flow chart. Start: a function did not work as intended. Question: did every dimension that function depends on pass in Table 1? '
               'No leads to a red box: the print is the likely cause, so name the failed dimension, how far it missed, and in which direction. '
               'Yes leads to a green box: the parts were made as modeled, so the cause is in the design, and say what you would change, with numbers. '
               'A note says a function that worked despite a failed dimension is evidence too, and the margin that absorbed it should be explained.')


# ---------------------------------------------------------------- milestone map
def milestone_map():
    s = SVG(1340, 590)
    s.text(150, 46, 'Milestones', 22, w='bold', anchor='middle'); s.text(1090, 46, 'Final report sections', 22, w='bold', anchor='middle')
    ms = ['1  Proposal', '2  Concept Sketches', '3  CAD and Embodiment', '4a  Drawings (Peer Review)', '4b  Drawing Package (Final)', '5  Report']
    rs = ['1  Introduction', '2  Function Tree', '3  Manufacturing Rules', '4  Design Embodiment', '5  3D Prints and Dimensional Analysis',
          '6  Conclusions', '7  Engineering Drawings']
    MY = [80 + i * 77 for i in range(6)]; RY = [80 + i * 66 for i in range(7)]
    for i, t in enumerate(ms):
        s.rect(20, MY[i], 300, 48, fill=LIGHT, sw=2, r=8)
        s.text(38, MY[i] + 31, t, 18, w='bold')
    for i, t in enumerate(rs):
        s.rect(900, RY[i], 420, 48, fill='white', sw=2, r=8)
        s.text(918, RY[i] + 31, t, 18)
    # Print and measure sits beside CAD, on the same row
    PX, PY = 380, MY[2] + 6
    s.rect(PX, PY, 200, 36, fill='white', sw=2, r=8, dash='7 5')
    s.text(PX + 100, PY + 24, 'Print and measure', 17, anchor='middle')
    s.arrow(320, PY + 18, PX - 2, PY + 18)
    def link(x1, y1, y2, x0=None):
        mid = (x1 + 896) / 2
        pre = f'M{x0},{y1} L{x1},{y1} ' if x0 else f'M{x1},{y1} '
        s.path(pre + f'C{mid},{y1} {mid},{y2} 896,{y2}', stroke=INK, sw=1.6)
        s.circle(896, y2, 3.5, INK, INK, 1)
    for m, r in [(0, 0), (0, 1), (0, 2), (1, 0), (4, 6), (5, 5)]:
        link(320, MY[m] + 24, RY[r] + 24)
    link(600, MY[2] + 44, RY[3] + 24, x0=320)          # CAD to Design Embodiment, under the print box
    link(600, MY[2] + 44, RY[4] + 24, x0=320)          # CAD to section 5: the rows of Table 1
    link(PX + 200, PY + 18, RY[4] + 24)                 # measurements to section 5
    s.arrow(170, MY[3] + 48, 170, MY[4] - 2)
    s.text(184, MY[3] + 64, 'review feeds the final', 15, fill=GREY)
    caption(s, 566, ['Each milestone is a draft of a report section. Work done well early is revised in the report, not rewritten.'])
    return s, ('Map from milestones on the left to final report sections on the right. Proposal feeds sections 1 Introduction, 2 Function Tree and 3 Manufacturing Rules. '
               'Concept Sketches feed 1 Introduction. CAD and Embodiment feeds 4 Design Embodiment and the rows of 5 3D Prints and Dimensional Analysis, '
               'and leads to Print and measure, shown beside it on the same row, which also feeds section 5. '
               'Drawings Peer Review feeds the Drawing Package Final, which becomes 7 Engineering Drawings. The Report milestone adds 6 Conclusions.')


# ---------------------------------------------------------------- drawing package order
def _sheet(s, x, y, w, h, title):
    s.rect(x, y, w, h, fill='white', sw=2)
    s.rect(x + w - 166, y + h - 34, 160, 28, fill='white', sw=1.2)
    s.text(x + w - 86, y + h - 15, title, 12, anchor='middle')

def drawing_package_order():
    s = SVG(1340, 470)
    W, H = 300, 210
    # part sheets, stacked
    for k in (2, 1, 0):
        _sheet(s, 40 + k * 14, 60 + k * 14, W, H, 'Mechanism - Part')
    x0, y0 = 40, 60
    s.rect(x0 + 50, y0 + 40, 110, 60, fill='white', sw=2.4); s.rect(x0 + 50, y0 + 120, 110, 24, fill='white', sw=2.4)
    s.rect(x0 + 190, y0 + 40, 24, 60, fill='white', sw=2.4)
    s.circle(x0 + 105, y0 + 70, 10)
    s.line(x0 + 50, y0 + 26, x0 + 160, y0 + 26, INK, 1); s.text(x0 + 105, y0 + 22, '60', 12, anchor='middle')
    # assembly sheet
    ax = 500
    _sheet(s, ax, 60, W, H, 'Mechanism - Assembly')
    s.rect(ax + 50, 170, 190, 22, fill='white', sw=2.4); s.rect(ax + 150, 146, 50, 24, fill='white', sw=2.4)
    s.rect(ax + 70, 138, 90, 14, fill='white', sw=2.4, r=7); s.rect(ax + 110, 150, 70, 12, fill='white', sw=2.4, r=6)
    s.line(ax + 50, 112, ax + 240, 112, INK, 1); s.text(ax + 145, 106, '(120)', 12, anchor='middle')
    # exploded view sheet with balloons and BOM
    ex = 960
    _sheet(s, ex, 60, W + 40, H, 'Mechanism - Exploded View')
    parts = [(ex + 50, 104, 60, 12), (ex + 70, 132, 80, 10), (ex + 100, 160, 40, 18), (ex + 40, 196, 120, 16)]
    for i, (x, y, w, h) in enumerate(parts):
        s.rect(x, y, w, h, fill='white', sw=2)
        bx, by = ex + 196, y + h / 2
        s.line(x + w, y + h / 2, bx - 11, by, INK, 1); s.circle(bx, by, 11, 'white', INK, 1.4)
        s.text(bx, by + 4, str(i + 1), 12, anchor='middle')
    s.line(ex + 70, 100, ex + 70, 226, GREY, 1, '5 4')
    tx, ty = ex + 228, 78
    for r in range(5):
        s.rect(tx, ty + r * 16, 100, 16, fill=LIGHT if r == 0 else 'white', sw=1)
    s.text(tx + 50, ty + 12, 'BOM', 11, anchor='middle', w='bold')
    # labels and arrows
    for x, t1, t2 in ((60, '1. One sheet per printed part', 'revised after peer review'),
                      (520, '2. Assembly sheet', 'how it works, overall sizes only'),
                      (980, '3. Exploded view sheet', 'balloons on every part and a BOM')):
        s.text(x, 330, t1, 18, w='bold'); s.text(x, 355, t2, 18)
    s.arrow(372, 165, 486, 165); s.arrow(812, 165, 946, 165)
    caption(s, 410, ['One PDF from one .SLDDRW file, in this order. The vendor reads the parts first, then how they go together.'])
    return s, ('Three drawing sheets in order. First, a stack of part sheets, one per printed part, each with a title block reading Mechanism - Part. '
               'Second, an assembly sheet showing the assembled mechanism with only an overall reference size, 120 in parentheses. '
               'Third, an exploded view sheet with the parts pulled apart, numbered balloons 1 to 4 on every part, and a bill of materials table.')


FIGS = {f.__name__: f for f in (function_tree_color_coded, function_tree_poor, manufacturing_rule_figure, exploded_views_two_labels, acceptable_range,
                                print_or_design, milestone_map, drawing_package_order)}

# Figures not drawn here: cropped from past student work, used with permission (Dec 4). The PNGs live
# only in Dropbox Canvas Build/individual-project/ and the build's figure dir, never in this repo.
EXTERNAL = {
    'example_concept_generation': ('Three pencil concept sketches, drawn in light blue, of the same mechanism: a crank turns a grooved cylinder that drives a path follower. '
                                   'One concept stands the cylinder upright on a base, one lays it horizontally between two triangular supports, and one is a smaller horizontal variant. '
                                   'Each concept labels the crank, the grooved cylinder and the path follower.'),
    'example_final_concept': ('Final concept sketch in isometric: a base plate with two triangular supports carrying a horizontal shaft with a grooved cylinder, '
                              'a crank handle on the right end, and a path follower riding on two guide rods below. Light construction lines remain visible behind '
                              'clear object lines, and labels point to the grooved cylinder, the crank and the path follower.'),
}

# Display width in Canvas, px. Default 900. The scanned examples are low resolution, so they show smaller.
WIDTH = {'example_concept_generation': 600, 'example_final_concept': 560}
def width(name): return WIDTH.get(name, 900)

def alt(name):
    if name in EXTERNAL: return EXTERNAL[name]
    if name == 'joints_and_dof':
        import ast, os
        src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs_joints.py')).read()
        return ast.literal_eval(src[src.index('ALT = (') + 6:].split('\n\n')[0].strip())
    return FIGS[name]()[1]

def _cq_exploded():
    import figs_cq
    return figs_cq.exploded_views_two_labels(dict(base=BASE, crank=CRANK, link=LINK, slider=SLIDER, screws=HW))

def _cq_joints():
    import figs_joints
    return figs_joints.joints_and_dof()

RASTER = {'exploded_views_two_labels': _cq_exploded, 'joints_and_dof': _cq_joints}   # PNG only, no SVG

if __name__ == '__main__':
    import cairosvg
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name in (sys.argv[2:] or FIGS):
        if name in RASTER:
            RASTER[name]().save(os.path.join(out, name + '.png')); print('wrote', name); continue
        s, _ = FIGS[name]()
        svg = s.svg()
        open(os.path.join(out, name + '.svg'), 'w').write(svg)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(out, name + '.png'), output_width=s.w * 2)
        print('wrote', name)

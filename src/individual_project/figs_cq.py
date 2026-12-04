"""CadQuery isometric exploded views of the example slider crank (Dec 4, 2026).

Used by figs.py for exploded_views_two_labels. Rendered with crender.py, the coilover figures'
renderer, so shading and ink edges match the rest of the course. Units are millimeters.
Needs cadquery, numba, pillow and static Roboto (dd_figkit/setup_fonts.sh)."""
import os, numpy as np, cadquery as cq
from PIL import Image, ImageDraw, ImageFont
from crender import Scene, camera

def hexrgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
FONT = os.path.expanduser('~/.fonts/roboto/Roboto-{}.ttf')
def font(sz, bold=False): return ImageFont.truetype(FONT.format('Bold' if bold else 'Regular'), sz)

# ---- geometry (mm). Crank pivot at (20, 25), crank pin at (35, 25), slider pin at (75, 25).
P1, P2, P3 = (20, 25), (35, 25), (75, 25)
HOLE = 3.3

def bar(c1, c2, width, thick, z0):
    L = c2[0] - c1[0]
    b = (cq.Workplane('XY').workplane(offset=z0).center((c1[0] + c2[0]) / 2, c1[1])
         .slot2D(L + width, width).extrude(thick))
    for c in (c1, c2):
        b = b.cut(cq.Workplane('XY').workplane(offset=z0 - 1).center(*c).circle(HOLE / 2).extrude(thick + 2))
    return b.val()

def parts():
    base = cq.Workplane('XY').box(100, 50, 6, centered=(False, False, False))
    for y in (25 - 10.2 - 4, 25 + 10.2):                   # guide rails, 20.4 apart, 4 wide, 4 tall
        base = base.union(cq.Workplane('XY').workplane(offset=6).center(70, y + 2).rect(50, 4).extrude(4))
    base = base.cut(cq.Workplane('XY').workplane(offset=-1).center(*P1).circle(1.25).extrude(8))
    slider = (cq.Workplane('XY').workplane(offset=6).center(*P3).rect(20, 20).extrude(4)
              .cut(cq.Workplane('XY').workplane(offset=5).center(*P3).circle(1.25).extrude(6))).val()
    crank = bar(P1, P2, 10, 4, 6)
    link = bar(P2, P3, 8, 4, 10)
    def screw(c, ztop):
        head = cq.Workplane('XY').workplane(offset=ztop - 3).center(*c).circle(2.75).extrude(3)
        head = head.cut(cq.Workplane('XY').workplane(offset=ztop - 1.5).center(*c).polygon(6, 2.9).extrude(2))
        return head.union(cq.Workplane('XY').workplane(offset=ztop - 3 - 10).center(*c).circle(1.5).extrude(10)).val()
    screws = [screw(P1, 13), screw(P2, 17), screw(P3, 17)]
    return dict(base=base.val(), slider=slider, crank=crank, link=link, screws=screws)

# exploded offsets in z (mm)
EXPLODE = dict(base=0, slider=14, crank=24, link=40, screws=62)
VDIR = (1.0, -1.15, 0.95)

def render_panel(colors, W, H):
    """colors: dict part -> hex. Returns (PIL image, anchor pixel positions per part, axis lines)."""
    P = parts()
    s = Scene(); s.R, s.U, s.V = camera(VDIR, up0=(0, 0, 1))
    for k in ('base', 'slider', 'crank', 'link'):
        s.add(P[k], hexrgb(colors[k]), t=(0, 0, EXPLODE[k]), tol=0.03)
    for sc in P['screws']:
        s.add(sc, hexrgb(colors['screws']), t=(0, 0, EXPLODE['screws']), tol=0.02)
    lo, hi = s.extent(); cen = (lo + hi) / 2
    scale = min(W * 0.94 / (hi[0] - lo[0]), H * 0.94 / (hi[1] - lo[1]))
    img, _ = s.render(W, H, scale, cen)
    def px(p):
        p = np.array(p, float); q = s.project(p)
        return ((q[0] - cen[0]) * scale + W / 2, H / 2 - (q[1] - cen[1]) * scale)
    anchors = dict(screws=px((P3[0] + 2.2, P3[1] - 1.5, 17 + EXPLODE['screws'] - 1.5)),
                   link=px((P3[0] + 4, P3[1] - 4, 14 + EXPLODE['link'])),
                   crank=px((P2[0] + 5, P2[1] - 5, 10 + EXPLODE['crank'])),
                   slider=px((P3[0] + 10, P3[1] - 10, 10 + EXPLODE['slider'] - 1)),
                   base=px((100, 0, 6)))
    axes = []
    for (x, y), z0, z1 in ((P1, 6, 13 + EXPLODE['screws'] - 3), (P2, 10 + EXPLODE['crank'], 17 + EXPLODE['screws'] - 3),
                           (P3, 10 + EXPLODE['slider'], 17 + EXPLODE['screws'] - 3)):
        axes.append((px((x, y, z0)), px((x, y, z1))))
    return img, anchors, axes

def dashed(d, a, b, col, w, dash=14, gap=9):
    a, b = np.array(a), np.array(b); L = np.linalg.norm(b - a); u = (b - a) / L; t = 0
    while t < L:
        d.line([tuple(a + u * t), tuple(a + u * min(t + dash, L))], fill=col, width=w); t += dash + gap

def exploded_views_two_labels(colors, S=2):
    """Final figure at S x 1340 px wide. colors: part -> hex. Returns a PIL image."""
    W, H = 1340 * S, 660 * S
    out = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(out)
    INK, GREY, RULE = (26, 26, 26), (85, 85, 85), (207, 207, 207)
    d.line([(670 * S, 30 * S), (670 * S, 580 * S)], fill=RULE, width=int(1.5 * S))
    for ox, t1, t2 in ((40, 'Introduction', 'parts named'), (700, 'Design Embodiment', 'functions mapped')):
        d.text((ox * S, 30 * S), t1, font=font(24 * S, True), fill=INK)
        d.text(((ox + d.textlength(t1, font=font(24 * S, True)) / S + 14) * S, 34 * S), t2, font=font(20 * S), fill=GREY)
    PW, PH = 430 * S, 500 * S
    img, anchors, axes = render_panel(colors, PW, PH)
    labels = [
        ('screws', ['Pivot Screw (3)'], ['Allow rotation at', 'both joints']),
        ('link', ['Connecting Link'], ['Connect crank', 'to slider']),
        ('crank', ['Crank'], ['Turn about a', 'fixed pivot']),
        ('slider', ['Slider'], ['Slide along', 'one axis']),
        ('base', ['Base Plate'], ['Support crank pivot,', 'guide slider'])]
    order = sorted(labels, key=lambda l: anchors[l[0]][1])
    for ox, which in ((20, 1), (690, 2)):
        X0, Y0 = ox * S, 70 * S
        # explode lines behind the parts: draw on a copy, then paste only where the render is white
        layer = Image.new('RGB', (PW, PH), 'white'); ld = ImageDraw.Draw(layer)
        for a, b in axes: dashed(ld, a, b, (150, 158, 168), int(1.4 * S))
        arr = np.array(img); lay = np.array(layer); white = (arr > 245).all(-1)
        arr[white] = lay[white]
        out.paste(Image.fromarray(arr), (X0, Y0))
        tx = X0 + PW + 24 * S
        n = len(order); ys = [Y0 + PH * (0.10 + 0.82 * i / (n - 1)) for i in range(n)]
        for (key, names, funcs), ty in zip(order, ys):
            ax, ay = anchors[key]; ax += X0; ay += Y0
            d.line([(ax, ay), (tx - 10 * S, ty)], fill=INK, width=int(1.2 * S))
            r = 3.5 * S; d.ellipse([ax - r, ay - r, ax + r, ay + r], fill=INK)
            col = hexrgb(colors[key])
            d.rectangle([tx, ty - 8 * S, tx + 14 * S, ty + 6 * S], fill=col, outline=INK, width=S)
            ts = names if which == 1 else funcs
            for i, t in enumerate(ts):
                d.text((tx + 22 * S, ty - 11 * S + i * 21 * S), t, font=font(17 * S), fill=INK)
    for i, t in enumerate(['Same parts, same colors, two jobs. The Introduction view sets the names every other section uses.',
                           'The Design Embodiment view shows which function each part performs, matching the function tree.']):
        f = font(19 * S); w = d.textlength(t, font=f)
        d.text(((W - w) / 2, (596 + i * 25) * S), t, font=f, fill=INK)
    return out

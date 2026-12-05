"""V-Block multiview drawing (Dec 5, 2026). Master copy for VBlock_Multiview.pdf.

Usage: python3 vblock_drawing.py <out dir>
Writes VBlock_Multiview.svg, .pdf and .png. Needs CadQuery (isometric), cairosvg, and static
Roboto via FONTCONFIG_FILE=~/fonts.conf.

Geometry is the block from the CSWA V-Block and Yoke sample (Vblock-1_accessible.pdf), drawn by
itself: 60 x 60 section, 100 long, identical V-grooves top and bottom (40 wide at the face, 50
degree flanks, flats 20 apart), side slots 6 deep and 12 tall centered on mid-height, origin at the
center of the part.

Drawing conventions (ASME Y14.5-2018 dimensioning, Y14.3 views, Y14.2 lines and lettering):
third-angle projection; front, top and right side views at 1:1 on ANSI B; thick 0.6 visible lines,
thin 0.3 hidden, center, dimension and extension lines; unidirectional 3.5 mm lettering; millimeter
values without trailing zeros; each dimension stated once, in the view that shows the feature's true
shape; no dimension to a hidden line. Centerlines in all three directions show the part is symmetric
and locate the origin, so symmetric features carry no location dimensions.
"""
import os, sys, math, base64, io
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'individual_project'))

# ---------- geometry (part coordinates, mm, origin at the center) ----------
W = H = 60.0; L = 100.0
VO = 20.0                      # half opening of each V at the face (40 wide)
ANG = 50.0                     # flank angle to the face
WEB = 20.0                     # distance between the two V flats
VD = H / 2 - WEB / 2           # V depth, 20
VF = VO - VD / math.tan(math.radians(ANG))   # half width of the V flat, 3.218
SD, SH = 6.0, 12.0             # side slot depth and height
X1 = W / 2 - SD                # slot floor, 24
PROFILE = [(-30, -30), (-VO, -30), (-VF, -10), (VF, -10), (VO, -30), (30, -30), (30, -6), (X1, -6), (X1, 6),
           (30, 6), (30, 30), (VO, 30), (VF, 10), (-VF, 10), (-VO, 30), (-30, 30), (-30, 6), (-X1, 6),
           (-X1, -6), (-30, -6)]

# ---------- sheet: ANSI B landscape, 1:1 ----------
SW, SH_ = 431.8, 279.4
F = (120.0, 180.0)             # front view center
T = (120.0, 70.0)              # top view center (third angle: above the front view)
R = (245.0, 180.0)             # right side view center (right of the front view)
THICK, THIN = 0.6, 0.3
TXT = 3.5
CENTER = '14 2 3 2'
HIDDEN = '3 1.5'
GAP, OVER = 1.5, 3.0           # extension line gap from the part, overrun past the dimension line

svg = []
def ln(a, b, w=THIN, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    svg.append(f'<line x1="{a[0]:.3f}" y1="{a[1]:.3f}" x2="{b[0]:.3f}" y2="{b[1]:.3f}" stroke="#000" stroke-width="{w}"{d} stroke-linecap="butt"/>')
def poly(pts, w=THICK):
    p = ' '.join(f'{x:.3f},{y:.3f}' for x, y in pts)
    svg.append(f'<polygon points="{p}" fill="none" stroke="#000" stroke-width="{w}" stroke-linejoin="miter"/>')
def text(x, y, s, size=TXT, anchor='middle', weight='normal', bg=False):
    if bg:
        wdt = 0.6 * size * len(s) + 1.2
        x0 = x - wdt / 2 if anchor == 'middle' else (x - wdt if anchor == 'end' else x - 0.6)
        svg.append(f'<rect x="{x0:.2f}" y="{y - size - 0.4:.2f}" width="{wdt:.2f}" height="{size + 1.2:.2f}" fill="#fff"/>')
    svg.append(f'<text x="{x:.3f}" y="{y:.3f}" font-family="Roboto" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="#000">{s}</text>')
def arrow(tip, frm, L_=3.0, Wd=1.0):
    ux, uy = tip[0] - frm[0], tip[1] - frm[1]; n = math.hypot(ux, uy); ux, uy = ux / n, uy / n
    bx, by = tip[0] - ux * L_, tip[1] - uy * L_
    px, py = -uy * Wd / 2, ux * Wd / 2
    svg.append(f'<polygon points="{tip[0]:.3f},{tip[1]:.3f} {bx + px:.3f},{by + py:.3f} {bx - px:.3f},{by - py:.3f}" fill="#000"/>')

def fv(x, y): return (F[0] + x, F[1] - y)          # front view: X right, Y up
def tv(x, z): return (T[0] + x, T[1] + z)          # top view: X right, +Z (front) toward the front view
def rv(z, y): return (R[0] - z, R[1] - y)          # right view: +Z (front) toward the front view

def hdim(p1, p2, y, label, side=-1):
    """Horizontal dimension between object points p1, p2, dimension line at sheet y."""
    for p in (p1, p2):
        s = 1 if y > p[1] else -1
        ln((p[0], p[1] + s * GAP), (p[0], y + s * OVER))
    ln((p1[0], y), (p2[0], y))
    arrow((p1[0], y), (p2[0], y)); arrow((p2[0], y), (p1[0], y))
    text((p1[0] + p2[0]) / 2, y - 1.2, label)
def vdim(p1, p2, x, label):
    """Vertical dimension, unidirectional text set in a break of the dimension line."""
    for p in (p1, p2):
        s = 1 if x > p[0] else -1
        ln((p[0] + s * GAP, p[1]), (x + s * OVER, p[1]))
    ln((x, p1[1]), (x, p2[1]))
    arrow((x, p1[1]), (x, p2[1])); arrow((x, p2[1]), (x, p1[1]))
    text(x, (p1[1] + p2[1]) / 2 + TXT / 2 - 0.3, label, bg=True)

# ---------- front view ----------
poly([fv(*p) for p in PROFILE])
ln(fv(0, H / 2 + 4), fv(0, -H / 2 - 4), dash=CENTER)          # vertical centerline (X = 0)
ln(fv(-W / 2 - 4, 0), fv(W / 2 + 4, 0), dash=CENTER)          # horizontal centerline (Y = 0)

# ---------- top view ----------
poly([tv(-W / 2, -L / 2), tv(W / 2, -L / 2), tv(W / 2, L / 2), tv(-W / 2, L / 2)])
for x in (-VO, -VF, VF, VO):                                   # top V: visible edges along the length
    ln(tv(x, -L / 2), tv(x, L / 2), THICK)
for x in (-X1, X1):                                            # slot floors: hidden
    ln(tv(x, -L / 2), tv(x, L / 2), THIN, HIDDEN)
ln(tv(0, -L / 2 - 4), tv(0, L / 2 + 4), dash=CENTER)          # X = 0
ln(tv(-W / 2 - 4, 0), tv(W / 2 + 4, 0), dash=CENTER)          # Z = 0

# ---------- right side view ----------
poly([rv(-L / 2, -H / 2), rv(L / 2, -H / 2), rv(L / 2, H / 2), rv(-L / 2, H / 2)])
for y in (-SH / 2, SH / 2):                                    # slot edges: visible
    ln(rv(L / 2, y), rv(-L / 2, y), THICK)
for y in (-WEB / 2, WEB / 2):                                  # V flats: hidden
    ln(rv(L / 2, y), rv(-L / 2, y), THIN, HIDDEN)
ln(rv(0, H / 2 + 4), rv(0, -H / 2 - 4), dash=CENTER)          # Z = 0
ln(rv(L / 2 + 4, 0), rv(-L / 2 - 4, 0), dash=CENTER)          # Y = 0

# ---------- dimensions ----------
hdim(fv(-W / 2, -H / 2), fv(W / 2, -H / 2), F[1] + H / 2 + 12, '60')                  # width
vdim(fv(-W / 2, H / 2), fv(-W / 2, -H / 2), F[0] - W / 2 - 14, '60')                  # height
hdim(fv(-VO, H / 2), fv(VO, H / 2), F[1] - H / 2 - 11, '2X 40')                       # V opening
hdim(rv(L / 2, -H / 2), rv(-L / 2, -H / 2), R[1] + H / 2 + 12, '100')                 # length

# web between the V flats, on the face of the part
xw = F[0] - VF - 6.5
for y in (WEB / 2, -WEB / 2):
    a = fv(-VF, y); ln((a[0] - 0.8, a[1]), (xw - 2, a[1]))
ln((xw, fv(0, WEB / 2)[1]), (xw, fv(0, -WEB / 2)[1]))
arrow((xw, fv(0, WEB / 2)[1]), (xw, F[1])); arrow((xw, fv(0, -WEB / 2)[1]), (xw, F[1]))
text(xw - 1.6, F[1] + TXT / 2 - 0.3 - 4.5, '20', anchor='end')

# flank angle at the top right corner of the upper V, shown as the equal opposite angle above the
# corner: between the top face and the flank extended upward, so the arc and text sit in open space
c = fv(VO, H / 2); r = 9.0
u = (math.cos(math.radians(ANG)), -math.sin(math.radians(ANG)))                    # flank direction, up and right
ln((c[0] + GAP * u[0], c[1] + GAP * u[1]), (c[0] + (r + 3) * u[0], c[1] + (r + 3) * u[1]))
p0 = (c[0] + r, c[1]); p1 = (c[0] + r * u[0], c[1] + r * u[1])
svg.append(f'<path d="M {p0[0]:.3f} {p0[1]:.3f} A {r} {r} 0 0 0 {p1[0]:.3f} {p1[1]:.3f}" fill="none" stroke="#000" stroke-width="{THIN}"/>')
arrow(p0, (p0[0] + 0.3, p0[1] - 3)); arrow(p1, (p1[0] + 3 * math.sin(math.radians(ANG)), p1[1] + 3 * math.cos(math.radians(ANG))))
text(c[0] + r + 1.8, c[1] - 3.4, '2X 50°', anchor='start')

# side slots: height outside the right face, depth across the slot mouth
vdim(fv(W / 2, SH / 2), fv(W / 2, -SH / 2), F[0] + W / 2 + 27, '2X 12')
ys = fv(0, SH / 2 - 3.2)[1]
ln((fv(X1, 0)[0] - 5, ys), (fv(W / 2, 0)[0] + 5, ys))
arrow((fv(X1, 0)[0], ys), (fv(X1, 0)[0] - 5, ys)); arrow((fv(W / 2, 0)[0], ys), (fv(W / 2, 0)[0] + 5, ys))
text(fv(W / 2, 0)[0] + 5.8, ys + TXT / 2 - 0.4, '2X 6', anchor='start')

# ---------- isometric (shaded, for orientation; not dimensioned) ----------
def iso_png():
    import cadquery as cq
    from crender import Scene, camera
    solid = cq.Workplane('XY').polyline(PROFILE).close().extrude(L).translate((0, 0, -L / 2)).val()
    s = Scene(); s.R, s.U, s.V = camera((1.0, 0.82, 1.0), up0=(0, 1, 0))
    s.add(solid, (91, 127, 166), tol=0.03)          # course steel blue #5B7FA6
    lo, hi = s.extent(); cen = (lo + hi) / 2; ext = hi - lo
    Wp, Hp = 1100, 1000; sc = min(Wp / ext[0], Hp / ext[1]) * 0.9
    img, _ = s.render(Wp, Hp, sc, cen)
    b = io.BytesIO(); img.save(b, 'PNG'); return base64.b64encode(b.getvalue()).decode()
svg.append(f'<image x="318" y="22" width="99" height="90" href="data:image/png;base64,{iso_png()}"/>')

# ---------- notes ----------
NOTES = ['NOTES:',
         '1. DIMENSIONS ARE IN MILLIMETERS.',
         '2. INTERPRET PER ASME Y14.5-2018.',
         '3. PART IS SYMMETRIC ABOUT ALL THREE',
         '    CENTERLINES. FEATURES DRAWN SYMMETRIC',
         '    ABOUT A CENTERLINE ARE CENTERED ON IT.',
         '4. PART ORIGIN IS AT THE INTERSECTION OF',
         '    THE CENTERLINES, THE CENTER OF THE PART.',
         '5. BOTH V-GROOVES AND BOTH SLOTS RUN THE',
         '    FULL LENGTH OF THE PART.']
for i, s in enumerate(NOTES):
    text(312, 146 + i * 6.2, s, size=3.2, anchor='start', weight='bold' if i == 0 else 'normal')

# ---------- border and title block ----------
svg.append(f'<rect x="10" y="10" width="{SW - 20}" height="{SH_ - 20}" fill="none" stroke="#000" stroke-width="{THICK}"/>')
tbx, tby, tbw, tbh = SW - 10 - 150, SH_ - 10 - 40, 150, 40
svg.append(f'<rect x="{tbx}" y="{tby}" width="{tbw}" height="{tbh}" fill="none" stroke="#000" stroke-width="{THICK}"/>')
for y in (tby + 16, tby + 28): ln((tbx, y), (tbx + tbw, y), THIN)
for x in (tbx + 50, tbx + 100): ln((x, tby + 16), (x, tby + tbh), THIN)
def cell(x, y, lab, val, vs=3.5):
    text(x + 1.5, y + 3.2, lab, size=2.2, anchor='start'); text(x + 1.5, y + 9.4, val, size=vs, anchor='start')
cell(tbx, tby, 'TITLE', '')
text(tbx + 4, tby + 12.5, 'V-BLOCK', size=7, anchor='start', weight='bold')
text(tbx + tbw - 2, tby + 12.5, 'ME1670 A1', size=3.5, anchor='end')
cell(tbx, tby + 16, 'UNITS', 'MILLIMETERS')
cell(tbx + 50, tby + 16, 'SCALE', '1:1')
cell(tbx + 100, tby + 16, 'SIZE / SHEET', 'B   1 OF 1')
cell(tbx, tby + 28, 'UNLESS OTHERWISE SPECIFIED', '±0.1   ANGLES ±0.5°', vs=3.0)
cell(tbx + 50, tby + 28, 'DRAWN', 'DEC 2026', vs=3.0)
text(tbx + 101.5, tby + 31.2, 'PROJECTION', size=2.2, anchor='start')
# third-angle symbol: frustum with its large end left, end view (two circles) on its small-end side
px, py = tbx + 112, tby + 34
svg.append(f'<polygon points="{px - 6},{py - 3.2} {px + 1},{py - 1.6} {px + 1},{py + 1.6} {px - 6},{py + 3.2}" fill="none" stroke="#000" stroke-width="{THIN}"/>')
ln((px - 7.5, py), (px + 2.5, py), THIN, '2 0.8 0.6 0.8')
cx = px + 11
for rr in (3.2, 1.6):
    svg.append(f'<circle cx="{cx}" cy="{py}" r="{rr}" fill="none" stroke="#000" stroke-width="{THIN}"/>')
ln((cx - 4.5, py), (cx + 4.5, py), THIN, '2 0.8 0.6 0.8'); ln((cx, py - 4), (cx, py + 4), THIN, '2 0.8 0.6 0.8')
text(tbx + tbw - 2, tby + 39, 'THIRD ANGLE', size=2.2, anchor='end')

doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{SW}mm" height="{SH_}mm" viewBox="0 0 {SW} {SH_}">'
       f'<title>V-Block multiview drawing</title><rect width="100%" height="100%" fill="#fff"/>' + ''.join(svg) + '</svg>')
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'VBlock_Multiview.svg'), 'w').write(doc)
import cairosvg
cairosvg.svg2pdf(bytestring=doc.encode(), write_to=os.path.join(OUT, 'VBlock_Multiview.pdf'))
cairosvg.svg2png(bytestring=doc.encode(), write_to=os.path.join(OUT, 'VBlock_Multiview.png'), output_width=3400)
print('VBlock_Multiview: svg, pdf, png ->', OUT)

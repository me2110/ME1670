"""V-Block multiview drawing. Master copy for VBlock_Multiview.pdf (approved by Marty Dec 5, 2026).

Usage: FONTCONFIG_FILE=~/fonts.conf python3 vblock_drawing.py <out dir>
Built on src/drawings/drawkit.py; process and rulings in src/drawings/README.md.

Geometry is the block from the CSWA V-Block and Yoke sample (Vblock-1_accessible.pdf), drawn by itself:
60 x 60 section, 100 long, identical V-grooves top and bottom (40 wide at the face, 80 degrees between
the flanks, 20 deep), side slots 6 deep and 12 tall centered on mid-height, origin at the center of the
part. If Marty's redesign changes the block, edit the constants below and rerun.

Dimensioning choices: each V by what matters functionally (the 80 degree included angle, the 20 depth
into the groove, the 40 opening centered on the vertical centerline). The centerlines are tied to the
edges (30, 30, 50), so the origin is located in all three directions. The slots are located from the
bottom face (24) in line with their height.
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'drawings'))
from drawkit import Sheet, TXT

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'

# ---------- geometry (part coordinates, mm, origin at the center) ----------
W = H = 60.0; L = 100.0
VO = 20.0                      # half opening of each V at the face (40 wide)
ANG = 50.0                     # flank angle to the face (80 degrees included)
VD = 20.0                      # V depth from the face
VF = VO - VD / math.tan(math.radians(ANG))   # half width of the V flat, 3.218
WEB = H - 2 * VD               # distance between the flats, 20
SD, SH = 6.0, 12.0             # side slot depth and height
X1 = W / 2 - SD                # slot floor, 24
PROFILE = [(-30, -30), (-VO, -30), (-VF, -10), (VF, -10), (VO, -30), (30, -30), (30, -6), (X1, -6), (X1, 6),
           (30, 6), (30, 30), (VO, 30), (VF, 10), (-VF, 10), (-VO, 30), (-30, 30), (-30, 6), (-X1, 6),
           (-X1, -6), (-30, -6)]

# ---------- sheet: ANSI B, 1:1, third angle ----------
from drawkit import lettering
f = lettering(6.5)             # tutorial lettering, about double the 3.5 default, so cropped views read on a page
s = Sheet('B')
F, T, R = (115.0, 187.0), (115.0, 68.0), (275.0, 187.0)
fv, tv, rv = Sheet.front(*F), Sheet.top(*T), Sheet.right(*R)

# front view
s.outline([fv(*p) for p in PROFILE])
s.centerline(fv(0, H / 2 + 4), fv(0, -H / 2 - 4))
s.centerline(fv(-W / 2 - 4, 0), fv(W / 2 + 4, 0))

# top view
s.outline([tv(-W / 2, -L / 2), tv(W / 2, -L / 2), tv(W / 2, L / 2), tv(-W / 2, L / 2)])
for x in (-VO, -VF, VF, VO): s.visible(tv(x, -L / 2), tv(x, L / 2))          # top V edges
for x in (-X1, X1): s.hidden(tv(x, -L / 2), tv(x, L / 2))                   # slot floors
s.centerline(tv(0, -L / 2 - 4), tv(0, L / 2 + 4))
s.centerline(tv(-W / 2 - 4, 0), tv(W / 2 + 4, 0))

# right side view
s.outline([rv(-L / 2, -H / 2), rv(L / 2, -H / 2), rv(L / 2, H / 2), rv(-L / 2, H / 2)])
for y in (-SH / 2, SH / 2): s.visible(rv(L / 2, y), rv(-L / 2, y))          # slot edges
for y in (-WEB / 2, WEB / 2): s.hidden(rv(L / 2, y), rv(-L / 2, y))         # V flats
s.centerline(rv(0, H / 2 + 4), rv(0, -H / 2 - 4))
s.centerline(rv(L / 2 + 4, 0), rv(-L / 2 - 4, 0))

# ---------- dimensions ----------
s.hdim(fv(-VO, -H / 2), fv(VO, -H / 2), F[1] + H / 2 + 10 * f, '2X 40')           # V opening
s.hdim(fv(-W / 2, -H / 2), fv(W / 2, -H / 2), F[1] + H / 2 + 20 * f, '60')        # width
s.vdim(fv(-W / 2, H / 2), fv(-W / 2, -H / 2), F[0] - W / 2 - 18 * f, '60')        # height
# length above the right view, with the 50 inside it: the space below the right view belongs to the title block
s.hdim(rv(L / 2, H / 2), rv(-L / 2, H / 2), R[1] - H / 2 - 20 * f, '100')

# centerlines tied to the edges: the origin is located in all three directions
s.to_centerline('h', fv(-W / 2, H / 2), fv(0, H / 2 + 4), F[1] - H / 2 - 9 * f, '30')
s.to_centerline('v', fv(-W / 2, -H / 2), fv(-W / 2 - 4, 0), F[0] - W / 2 - 8 * f, '30')
s.to_centerline('h', rv(L / 2, H / 2), rv(0, H / 2 + 4), R[1] - H / 2 - 10 * f, '50')

# V depth, 20 down from the face to the flat. The extension line from the flat crosses the block, which
# is allowed; it crosses no other extension line. In line with the 30 below it. The top face's extension
# line is the one the 60 already draws.
s.vdim(fv(-W / 2, H / 2), fv(-VF, H / 2 - VD), F[0] - W / 2 - 8 * f, '2X 20', ext=(False, True))

# 80 degrees between the flanks, in the lower groove, arc centered where the flanks meet when extended
apex = fv(0, -(H / 2 - VO * math.tan(math.radians(ANG))))
s.angle(apex, 12.0, 90 + (90 - ANG), 90 - (90 - ANG), '2X 80°', (F[0], F[1] + H / 2 - 4.4))   # text inside the groove mouth, below the arc

# side slots: height and location in line outside the right face, depth across the slot mouth
s.vdim(fv(W / 2, SH / 2), fv(W / 2, -SH / 2), F[0] + W / 2 + 22 * f, '2X 12', side='right')   # 12 is too short for arrows and text
s.vdim(fv(W / 2, -SH / 2), fv(W / 2, -H / 2), F[0] + W / 2 + 22 * f, '24')
s.hdim_small(fv(X1, 0)[0], fv(W / 2, 0)[0], fv(0, SH / 2 + 7)[1], '2X 6')

# ---------- isometric, notes, title block ----------
import cadquery as cq
s.iso(cq.Workplane('XY').polyline(PROFILE).close().extrude(L).translate((0, 0, -L / 2)).val(), (330, 14, 90, 80))
s.notes(250, 30, ['1. INTERPRET PER ASME Y14.5-2018.',
                  '2. PART IS SYMMETRIC ABOUT ALL',
                  '    THREE CENTERLINES.',
                  '3. PART ORIGIN IS AT THE CENTER',
                  '    OF THE PART, WHERE THE',
                  '    CENTERLINES INTERSECT.',
                  '4. BOTH V-GROOVES AND BOTH SLOTS',
                  '    RUN THE FULL LENGTH.'], size=4.6)
s.title_block('V-BLOCK', 'ME1670 A1', 'M. JACOBSON  DEC 2026')
s.save(OUT, 'VBlock_Multiview', 'V-Block multiview drawing')

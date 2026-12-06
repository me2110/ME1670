"""Yoke multiview drawing (Dec 5, 2026). Master copy for Yoke_Multiview.pdf.

Usage: FONTCONFIG_FILE=~/fonts.conf python3 yoke_drawing.py <out dir>
Built on src/drawings/drawkit.py; process and rulings in src/drawings/README.md.

Geometry is the yoke from the CSWA V-Block and Yoke sample (Vblock-1_accessible.pdf), measured at 400 dpi
and checked against every printed value, with Marty's Dec 5 change: a centered M10 X 1.25 - 6H tapped hole
through the boss from the top, with an 11 X 90 degree near side countersink, for the thumbscrew.
- Arches R36 outside and R24 inside, both centered on the origin (the sample's diameters become radii,
  register D22, since each arc is 180 degrees or less).
- Boss 24 wide, top 44 above the origin; overall 80 wide, 80 tall, 20 deep.
- Legs 10 thick with inner faces 60 apart (they straddle the 60 V-block); feet 6 deep and 12 tall hook
  into the block's slots, so the foot tips are 48 apart.
- 4X R4 at the boss-to-arch and arch-to-shoulder corners.
Origin: the center of R24 and R36 (the yoke's seat on the block), on the midplane of the 20 depth.
Marty models the yoke from this origin (confirmed Dec 5).

Dimensioning choices: the functional widths are the 60 between the legs (fits over the block) and the 48
between the foot tips (fits the slot floors), so the 6 foot depth and 10 leg thickness are left off. The
centerlines are tied to the edges (30 from the inner face of a leg, since the inner faces seat the yoke
on the block and the hole has to sit centered between them; 36 from the bottom; 10 from the front face),
which locates the origin, the arch centers and the hole. Scale 1:1 with 6.5 lettering for page crops (Marty, Dec 5).
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'drawings'))
from drawkit import Sheet, TXT

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'

# ---------- geometry (part coordinates, mm; origin at the arch center, on the midplane) ----------
RO, RI = 36.0, 24.0            # outer and inner arch radii
BW, BT = 24.0, 44.0            # boss width, boss top above the origin
XO, XI, XF = 40.0, 30.0, 24.0  # leg outer face, leg inner face, foot tip (half widths)
YB, YF = -36.0, -24.0          # bottom of the legs, top of the feet
D = 20.0                       # depth
RF = 4.0                       # fillets
TAP = 'M10 X 1.25 - 6H'        # thread class per Y14.6 (Marty, Dec 5)
MINOR = 8.647; MAJOR = 10.0; CSK = 11.0

# fillet between the boss side (x = BW/2) and the outer arch: center 4 off the side, 40 from the origin
c1 = (BW / 2 + RF, math.sqrt((RO + RF) ** 2 - (BW / 2 + RF) ** 2))
# fillet between the outer arch and the shoulder (y = 0): center 4 above the shoulder, 40 from the origin
c2 = (math.sqrt((RO + RF) ** 2 - RF ** 2), RF)
def ang(c, p): return math.degrees(math.atan2(p[1] - c[1], p[0] - c[0]))
def short(c, p0, p1):                                                             # fillet arc the short way round
    a0, a1 = ang(c, p0), ang(c, p1)
    while a1 - a0 > 180: a1 -= 360
    while a1 - a0 < -180: a1 += 360
    return a0, a1
t1a = (BW / 2, c1[1]); t1b = (c1[0] * RO / (RO + RF), c1[1] * RO / (RO + RF))     # tangent points, fillet 1
t2a = (c2[0] * RO / (RO + RF), c2[1] * RO / (RO + RF)); t2b = (c2[0], 0.0)         # tangent points, fillet 2

right = [(0, BT), (BW / 2, BT), t1a]
right += Sheet.arc_pts(c1, RF, *short(c1, t1a, t1b), 12)
right += Sheet.arc_pts((0, 0), RO, ang((0, 0), t1b), ang((0, 0), t2a), 60)
right += Sheet.arc_pts(c2, RF, *short(c2, t2a, t2b), 12)
right += [(XO, 0), (XO, YB), (XF, YB), (XF, YF), (XI, YF), (XI, 0), (RI, 0)]
inner = Sheet.arc_pts((0, 0), RI, 0, 180, 90)
PROFILE = []
for p in right + inner[1:] + [(-x, y) for x, y in reversed(right)][:-1]:       # drop repeated points where arcs meet lines
    if not PROFILE or math.dist(p, PROFILE[-1]) > 1e-6: PROFILE.append(p)
if math.dist(PROFILE[0], PROFILE[-1]) < 1e-6: PROFILE.pop()

# ---------- sheet: ANSI B, 1:1, third angle ----------
# 1:1 with tutorial lettering (6.5): text reads at about the same size as the V-block's when a view is
# cropped onto a page (Marty, Dec 5). At 1.5:1 the lettering had to stay small to fit.
from drawkit import lettering
f = lettering(6.5)
K = 1.0
s = Sheet('B')
F, T = (130.0, 170.0), (130.0, 62.0)
fv, tv = Sheet.front(*F, K), Sheet.top(*T, K)

# front view
s.outline([fv(*p) for p in PROFILE])
for x in (-MINOR / 2, MINOR / 2): s.hidden(fv(x, BT), fv(x, RI))            # tapped hole, through to the arch
s.centerline(fv(0, BT + 4), fv(0, YB - 2))
s.centerline(fv(-XO - 4, 0), fv(XO + 4, 0))

# top view
s.outline([tv(-XO, -D / 2), tv(XO, -D / 2), tv(XO, D / 2), tv(-XO, D / 2)])
for x in (-BW / 2, BW / 2): s.visible(tv(x, -D / 2), tv(x, D / 2))          # boss top face edges
s.circle(tv(0, 0), K * CSK / 2); s.circle(tv(0, 0), K * MINOR / 2); s.circle(tv(0, 0), K * MAJOR / 2, 'hidden')
s.centerline(tv(0, -D / 2 - 3), tv(0, D / 2 + 3))
s.centerline(tv(-XO - 4, 0), tv(XO + 4, 0))

# ---------- dimensions: front view ----------
bot = F[1] - K * YB
s.hdim(fv(-XF, YB), fv(XF, YB), bot + 9 * f, '48')                                   # foot tips: fit the slot floors
s.hdim(fv(-XI, YF), fv(XI, YF), bot + 18 * f, '60')                                  # between the legs: fits the block
s.hdim(fv(-XO, YB), fv(XO, YB), bot + 27 * f, '80')                                  # overall width
s.vdim(fv(BW / 2, BT), fv(XO, YB), F[0] + K * XO + 30 * f, '80')                      # overall height
s.vdim(fv(XI, YF), fv(XO, YB), F[0] + K * XO + 10 * f, '2X 12', ext=(True, False), side='right')   # feet; bottom line is the 80's
s.to_centerline('h', fv(-XI, 0), fv(0, BT + 4), F[1] - K * BT - 9 * f, '30')         # hole axis from the leg's inner face, which seats on the block
s.to_centerline('v', fv(-XO, YB), fv(-XO - 4, 0), F[0] - K * XO - 11 * f, '36')       # horizontal centerline from the bottom
# R36 above R24, together outside on the right: radial leaders (pointing at the shared center), so they
# read as one story and never cross. R24's leader crosses the arch wall, which a leader may do.
def radial(r, deg, xk):                                                          # tip on the arc, knee at x = xk
    a = math.radians(deg); rk = xk / math.cos(a)
    return fv(r * math.cos(a), r * math.sin(a)), fv(rk * math.cos(a), rk * math.sin(a))
s.leader(*radial(RO, 40, XO + 6), ['R36'])
s.leader(*radial(RI, 30, XO + 6), ['R24'])
f2 = (c2[0] - RF * math.cos(math.radians(45)), c2[1] - RF * math.sin(math.radians(45)))
s.leader(fv(*f2), (F[0] + K * XO + 4, F[1] - K * 10), ['4X R4'])

# ---------- dimensions: top view ----------
s.hdim(tv(-BW / 2, D / 2), tv(BW / 2, D / 2), T[1] + K * D / 2 + 9 * f, '24')          # boss width
s.vdim(tv(XO, -D / 2), tv(XO, D / 2), T[0] + K * XO + 17 * f, '20')                   # depth
s.to_centerline('v', tv(XO, D / 2), tv(XO + 4, 0), T[0] + K * XO + 9 * f, '10', side='left')   # 10 is too short for arrows and text        # midplane from the front face
a = math.radians(115); s.leader((T[0] + K * CSK / 2 * math.cos(a), T[1] - K * CSK / 2 * math.sin(a)),
                                (T[0] - 14, T[1] - K * D / 2 - 11 * f), [f'{TAP} THRU', f'CSK Ø{CSK:g} X 90°'], side='left')

# ---------- isometric, notes, title block ----------
import cadquery as cq
body = cq.Workplane('XY').polyline(PROFILE).close().extrude(D).translate((0, 0, -D / 2))
body = body.cut(cq.Workplane('XZ').workplane(offset=-BT).circle(MINOR / 2).extrude(-(BT - RI + 1)))
body = body.cut(cq.Solid.makeCone(CSK / 2, 0, CSK / 2, cq.Vector(0, BT, 0), cq.Vector(0, -1, 0)))
s.iso(body.val(), (330, 14, 90, 84))
s.notes(262, 110, ['1. INTERPRET PER ASME Y14.5-2018.',
                   '2. PART IS SYMMETRIC ABOUT THE',
                   '    VERTICAL CENTERLINE AND ITS',
                   '    MIDPLANE.',
                   '3. PART ORIGIN IS AT THE CENTER',
                   '    OF R24 AND R36, ON THE',
                   '    MIDPLANE.'], size=4.6)
s.title_block('YOKE', 'ME1670 A1', 'M. JACOBSON  DEC 2026', scale='1:1')
s.save(OUT, 'Yoke_Multiview', 'Yoke multiview drawing')

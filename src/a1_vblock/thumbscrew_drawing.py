"""Thumbscrew multiview drawing (Dec 5, 2026). Master copy for Thumbscrew_Multiview.pdf.

Usage: FONTCONFIG_FILE=~/fonts.conf python3 thumbscrew_drawing.py <out dir>
Built on src/drawings/drawkit.py; process and rulings in src/drawings/README.md.

Geometry read from Marty's model, A1/V-Block/2027 V-Block Screw.SLDPRT (Dec 5): its features, dimensions,
faces and edges.
- Shank Ø10, 100 long, origin on the axis at its midpoint (the model's mid-plane extrude). 1 X 45 tip chamfer.
- M10 X 1.25 thread from the tip. The model's thread is 80 with a 5 start offset and ends 76.5 from the tip;
  the design value drawn is 75.
- Head: an ellipse 35 (across) by 25 (along the axis), centered on the end of the shank, cut to 5 thick by
  two flats, with 2 X 45 chamfers on both rims (a 1 land remains).
- Neck: 2X R10 scallops, centered 37.5 up the axis (the head's lower edge) and tangent to the flats.
Views: the axis runs horizontally, tip left. Front view looks at the ellipse face; the top view shows the
thickness, scallops and rim chamfers. 2:1 on ANSI B. Thread in ASME simplified form, external class 6g to
match the yoke's 6H.
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'drawings'))
from drawkit import Sheet, TXT, GAP, OVER

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'

# ---------- geometry (part coordinates, mm): u along the axis (origin at the shank midpoint, + toward the
# head), v across the ellipse's 35, w through the head's thickness ----------
TIP, SHANK_END = -50.0, 50.0
R = 5.0; MINOR_R = 4.32                       # Ø10, thread minor diameter about 8.65 (drawn as hidden lines)
CH_TIP = 1.0
THREAD_END = TIP + 75.0
EA, EB = 17.5, 12.5                           # ellipse semi-axes: across (v), along the axis (u)
EU = SHANK_END                                # ellipse center on the axis
T = 2.5                                       # half head thickness (5)
CH_RIM = 2.0                                  # rim chamfers, 2 X 45, both faces
RS, US = 10.0, EU - EB                        # scallop radius and its axial center (37.5)
WS = T + RS                                   # scallop center off the axis (12.5), tangent to the flat

def ellipse(cu, a_u, a_v, n=180):
    return [(cu + a_u * math.cos(2 * math.pi * i / n), a_v * math.sin(2 * math.pi * i / n)) for i in range(n)]

# ---------- sheet: ANSI B, 2:1, third angle ----------
K = 2.0
s = Sheet('B')
FV, TV = (150.0, 150.0), (150.0, 62.0)
fv, tv = Sheet.front(*FV, K), Sheet.top(*TV, K)                 # front: (u, v); top: (u, w) with +w drawn up
tvw = lambda u, w: tv(u, -w)

# ---------- front view: the ellipse face ----------
u_join = EU - EB * math.sqrt(1 - (R / EA) ** 2)                 # where the shank meets the ellipse rim
s.outline([fv(u, v) for u, v in ellipse(EU, EB, EA)])
s.outline([fv(u, v) for u, v in ellipse(EU, EB - CH_RIM, EA - CH_RIM)], w=0.6)      # chamfer edge on the face
for v in (-R, R): s.visible(fv(TIP + CH_TIP, v), fv(u_join, v))
s.visible(fv(TIP, -(R - CH_TIP)), fv(TIP, R - CH_TIP))
for k in (-1, 1): s.visible(fv(TIP, k * (R - CH_TIP)), fv(TIP + CH_TIP, k * R))
s.visible(fv(THREAD_END, -R), fv(THREAD_END, R))                 # thread end line
for v in (-MINOR_R, MINOR_R): s.hidden(fv(TIP + CH_TIP, v), fv(THREAD_END, v))
# neck: the scallops meet the shank in a U, seen face on
vw = math.sqrt(R ** 2 - T ** 2)                                   # 4.33, where the flats meet the shank
curve = []
for i in range(41):
    v = -vw + 2 * vw * i / 40; w = math.sqrt(max(R ** 2 - v ** 2, 0))
    curve.append(fv(US - math.sqrt(max(RS ** 2 - (WS - w) ** 2, 0)), v))
s.svg.append('<polyline points="' + ' '.join(f'{x:.3f},{y:.3f}' for x, y in curve) + '" fill="none" stroke="#000" stroke-width="0.6"/>')
s.centerline(fv(TIP - 4, 0), fv(EU + EB + 4, 0))                 # axis
s.centerline(fv(EU, EA + 4), fv(EU, -EA - 4))                    # ellipse center
s.centerline(fv(0, R + 4), fv(0, -R - 4))                        # origin

# ---------- top view: thickness, scallops, rim chamfers ----------
for k in (-1, 1):
    s.visible(tvw(TIP + CH_TIP, k * R), tvw(US - math.sqrt(RS ** 2 - (WS - R) ** 2), k * R))
    s.visible(tvw(TIP, k * (R - CH_TIP)), tvw(TIP + CH_TIP, k * R))
    arc = [tvw(US - RS * math.cos(t), k * (WS - RS * math.sin(t))) for t in
           [math.asin((WS - R) / RS) + (math.pi / 2 - math.asin((WS - R) / RS)) * i / 30 for i in range(31)]]
    s.svg.append('<polyline points="' + ' '.join(f'{x:.3f},{y:.3f}' for x, y in arc) + '" fill="none" stroke="#000" stroke-width="0.6"/>')
    s.visible(tvw(US, k * T), tvw(EU + EB - CH_RIM, k * T))                     # head flat
    s.visible(tvw(EU + EB - CH_RIM, k * T), tvw(EU + EB, k * (T - CH_RIM)))     # rim chamfer
    s.visible(tvw(u_join, k * (T - CH_RIM)), tvw(EU + EB, k * (T - CH_RIM)))    # land edge
    s.centerline(tvw(US - 3, k * WS), tvw(US + 3, k * WS)); s.centerline(tvw(US, k * WS - 3), tvw(US, k * WS + 3))
s.visible(tvw(TIP, -(R - CH_TIP)), tvw(TIP, R - CH_TIP))
s.visible(tvw(EU + EB, -(T - CH_RIM)), tvw(EU + EB, T - CH_RIM))
s.visible(tvw(THREAD_END, -R), tvw(THREAD_END, R))
for w in (-MINOR_R, MINOR_R): s.hidden(tvw(TIP + CH_TIP, w), tvw(THREAD_END, w))
s.centerline(tvw(TIP - 4, 0), tvw(EU + EB + 4, 0))
s.centerline(tvw(0, R + 4), tvw(0, -R - 4))
s.centerline(tvw(EU, T + 4), tvw(EU, -T - 4))

# ---------- dimensions ----------
yb = FV[1] + K * EA                                              # below the ellipse
tip = fv(TIP, -(R - CH_TIP))
s.to_centerline('h', tip, fv(0, -R - 4), yb + 8, '50')                                    # origin from the tip
s.hdim(tip, fv(THREAD_END, -R), yb + 16, '75', ext=(False, True))                         # thread length
s.to_centerline('h', tip, fv(EU, -EA - 4), yb + 24, '100')                                # head center
s.hdim(tip, fv(EU + EB, 0), yb + 32, '(112.5)', ext=(True, True))                        # overall, reference
s.hdim(fv(EU - EB, 0), fv(EU + EB, 0), FV[1] - K * EA - 8, '25')                         # ellipse along the axis
s.vdim(fv(EU, EA), fv(EU, -EA), FV[0] + K * (EU + EB) + 10, '35')                         # ellipse across
s.leader(fv(-20, R), (FV[0] + K * -24, FV[1] - K * R - 14), ['M10 X 1.25 - 6g'], side='left')
s.leader(fv(TIP + CH_TIP / 2, R - CH_TIP / 2), (FV[0] + K * TIP - 6, FV[1] - K * R - 14), ['1 X 45°'], side='left')
s.leader(fv(30, R), (FV[0] + K * 30 - 4, FV[1] - K * R - 14), ['Ø10'], side='left')
# top view
s.hdim(tvw(TIP, R - CH_TIP), tvw(US, WS), TV[1] - K * WS - 8, '87.5')                    # scallop centers from the tip
s.vdim(tvw(EU + EB - CH_RIM, T), tvw(EU + EB - CH_RIM, -T), TV[0] + K * (EU + EB) + 10, '5')
s.leader(tvw(EU + EB - CH_RIM / 2, T - CH_RIM / 2), (TV[0] + K * (EU + EB) - 12, TV[1] - K * T - 12), ['2X 2 X 45°'], side='left')
# 2X R10: leader on the lower scallop, running radially through its center mark from below
t = math.radians(65)
tip_p = (US - RS * math.cos(t), -(WS - RS * math.sin(t)))                    # on the scallop arc
ctr = (US, -WS); d = (ctr[0] - tip_p[0], ctr[1] - tip_p[1]); n = math.hypot(*d)
knee_p = (ctr[0] + d[0] / n * 3.5, ctr[1] + d[1] / n * 3.5)
s.leader(tvw(*tip_p), tvw(*knee_p), ['2X R10'], side='right')

# ---------- isometric, notes, title block ----------
import cadquery as cq
shank = cq.Workplane('XZ').circle(R).extrude(-(SHANK_END - TIP)).translate((0, TIP, 0)).faces('<Y').chamfer(CH_TIP)
head = (cq.Workplane('XY').ellipse(EA, EB).extrude(2 * T).translate((0, EU, -T))
        .edges('not |Z').chamfer(CH_RIM - 0.01))
neck = cq.Workplane('XZ').circle(R).extrude(-(EU - US)).translate((0, US, 0))
body = shank.union(head).union(neck)
for k in (-1, 1):
    cut = cq.Workplane('YZ').center(US, k * WS).circle(RS).extrude(20, both=True)
    box = cq.Workplane('XY').box(40, 40, 20).translate((0, US + 20, k * (T + 10)))
    body = body.cut(cut).cut(box)
s.iso(body.val(), (318, 14, 99, 100), vdir=(1.0, 0.7, 1.0))
s.notes(312, 146, ['1. INTERPRET PER ASME Y14.5-2018.',
                   '2. THREAD PER ASME B1.13M.',
                   '3. PART IS SYMMETRIC ABOUT ITS AXIS. THE HEAD',
                   '    IS SYMMETRIC ABOUT ITS MIDPLANE.',
                   '4. PART ORIGIN IS ON THE AXIS, AT THE MIDPOINT',
                   '    OF THE Ø10 SHANK.',
                   '5. RIM CHAMFERS RUN AROUND THE FULL ELLIPSE',
                   '    ON BOTH FACES.'])
s.title_block('THUMBSCREW', 'ME1670 A1', 'M. JACOBSON  DEC 2026', scale='2:1')
s.save(OUT, 'Thumbscrew_Multiview', 'Thumbscrew multiview drawing')

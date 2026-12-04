"""Common joints and their degrees of freedom: CadQuery isometrics with motion arrows (Dec 4, 2026).

One figure, joints_and_dof.png, a grid of eight joints. Each cell: the joint rendered with crender (the
coilover figures' renderer), purple arrows for each degree of freedom, the engineering name, the DOF
count and an example from a student mechanism. Fixed part steel blue, moving part clay, second moving
part sage, hardware gray. Units are millimeters. PNG only."""
import math, numpy as np, cadquery as cq
from PIL import Image, ImageDraw
from crender import Scene, camera
from figs_cq import font, hexrgb

BLUE, CLAY, SAGE, GRAYHW = '#5B7FA6', '#B9785A', '#7E9F7A', '#A3A7AB'
ARROW = (123, 63, 191)        # course purple: function words
MOTION = (239, 138, 0)        # course orange: DOF arrows (purple lacked contrast on blue and clay)
INK, GREY = (26, 26, 26), (85, 85, 85)
VDIR = (1.0, -1.2, 0.9)
W = cq.Workplane

def box(x, y, z, c=(0, 0, 0)): return W('XY').box(x, y, z).translate(c)
def cyl(r, h, c=(0, 0, 0), axis='Z'):
    wp = {'Z': W('XY'), 'X': W('YZ'), 'Y': W('XZ')}[axis]
    s = wp.circle(r).extrude(h, both=True)
    return s.translate(c)

# ---- each joint: (parts [(shape, color)], arrows [...], name, dof, motion text, example)
# arrows: ('rot', center, axis, radius, start_deg, sweep_deg) or ('lin', p0, p1) or ('both', ...)

def revolute():
    base = box(40, 24, 6, (0, 0, 3)).union(box(10, 24, 22, (-15, 0, 14)))
    base = base.cut(cyl(2.2, 30, (-15, 0, 18), 'Y'))
    link = W('XZ').center(-15, 18).slot2D(44, 10, angle=-20).extrude(3, both=True).translate((0, 15, 0))
    link = link.cut(cyl(2.2, 10, (-15, 15, 18), 'Y'))
    pin = cyl(2, 20, (-15, 8, 18), 'Y')
    return ([(base.val(), BLUE), (link.val(), CLAY), (pin.val(), GRAYHW)],
            [('rot', (-15, 26, 18), (0, 1, 0), 12, 20, 260)],
            'Turn / Rotate / Pivot', 'Revolute joint (pin)', '1 DOF', '')

def prismatic():
    base = box(60, 26, 6, (0, 0, 3)).union(box(60, 4, 6, (0, -9, 9))).union(box(60, 4, 6, (0, 9, 9)))
    slider = box(16, 13.6, 8, (4, 0, 10))
    return ([(base.val(), BLUE), (slider.val(), CLAY)],
            [('lin', (-14, 0, 19), (26, 0, 19))],
            'Slide / Constrain to one axis / Translate', 'Prismatic joint (slider)', '1 DOF', '')

def cylindrical():
    sleeve = cyl(8, 9, (0, 0, 0), 'X').cut(cyl(4.3, 20, (0, 0, 0), 'X')).union(box(18, 16, 4, (0, 0, -9)))
    shaft = cyl(4, 26, (4, 0, 0), 'X')
    return ([(sleeve.val(), BLUE), (shaft.val(), CLAY)],
            [('rot', (26, 0, 0), (1, 0, 0), 8, 30, 260), ('lin', (-10, 0, 12), (22, 0, 12))],
            'Permit axial and rotational motion / Support', 'Cylindrical joint', '2 DOF', '')

def screw():
    rod = cyl(4, 28, (0, 0, 0), 'X')
    th = rod
    for i in range(-12, 13, 2):                         # thread crests as thin rings
        th = th.union(cyl(4.8, 0.45, (i, 0, 0), 'X'))
    nut = W('YZ').polygon(6, 16).extrude(4, both=True).cut(cyl(4.9, 10, (0, 0, 0), 'X')).translate((6, 0, 0))
    base = box(10, 14, 22, (-26, 0, -2)).cut(cyl(4.2, 20, (-26, 0, 0), 'X'))
    return ([(base.val(), BLUE), (th.val(), GRAYHW), (nut.val(), CLAY)],
            [('rot', (6, 0, 0), (1, 0, 0), 12, 200, 250), ('lin', (-6, 0, 20), (24, 0, 20))],
            'Convert rotation to translation / Advance / Drive', 'Screw joint (helical)', '1 DOF', '')

def spherical():
    cup = cyl(10, 5, (0, 0, -6)).cut(W('XY').sphere(7.4).translate((0, 0, 0))).union(box(22, 22, 4, (0, 0, -12)))
    ball = W('XY').sphere(7).union(cyl(2.5, 10, (0, 0, 12)))
    # three rotation rings about x, y and z, like a 3D rotate widget, each in its own axis color
    return ([(cup.val(), BLUE), (ball.val(), CLAY)],
            [('ring', (0, 0, 0), (0, 0, 1), 15, (26, 158, 58)), ('ring', (0, 0, 0), (1, 0, 0), 15, (31, 111, 214)),
             ('ring', (0, 0, 0), (0, 1, 0), 15, (239, 138, 0))],
            'Swivel / Tilt / Orient in any direction', 'Spherical joint (ball)', '3 DOF', '')

def fixed():
    plate = box(40, 24, 5, (0, 0, 2.5))
    bracket = box(14, 24, 4, (-6, 0, 7)).union(box(4, 24, 20, (-11, 0, 17)))
    screws = cyl(2.8, 1.5, (-6, -6, 10.5)).union(cyl(2.8, 1.5, (-6, 6, 10.5)))
    return ([(plate.val(), BLUE), (bracket.val(), CLAY), (screws.val(), GRAYHW)], [],
            'Fasten / Hold / Locate', 'Fixed joint', '0 DOF', '')

def gear_shape(r, n, t, h, c):
    g = W('XY').circle(r - 1.4).extrude(h)
    tooth = W('XY').polyline([(r - 1.6, -1.1), (r + 1.4, -0.6), (r + 1.4, 0.6), (r - 1.6, 1.1)]).close().extrude(h)
    for k in range(n):
        g = g.union(tooth.rotate((0, 0, 0), (0, 0, 1), k * 360 / n + t))
    return g.cut(W('XY').circle(1.8).extrude(h)).translate(c)

def gear_pair():
    a = gear_shape(10, 14, 0, 4, (0, 0, 0)); b = gear_shape(6.5, 9, 20, 4, (17.6, 0, 0))
    plate = box(46, 26, 3, (7, 0, -1.5))
    return ([(plate.val(), BLUE), (a.val(), CLAY), (b.val(), SAGE)],
            [('rot', (0, 0, 7), (0, 0, 1), 14, 110, 120), ('rot', (17.6, 0, 7), (0, 0, 1), 10, 300, -120)],
            'Transmit rotation / Change speed or torque / Reverse direction', 'Gear pair', '1 DOF', '')

def cam_follower():
    # plate in the XZ plane behind the parts; the cam turns on a shaft normal to the plate (y axis)
    plate = W('XZ').rect(44, 58).extrude(2).translate((0, 9, 14))
    cam = W('XZ').ellipse(14, 10).extrude(2.5, both=True)
    cam = cam.cut(W('XZ').center(-3, 0).circle(1.8).extrude(5, both=True))
    shaft = cyl(1.7, 6, (-3, 4.5, 0), 'Y')
    guide = box(10, 6, 8, (0, 5, 32)).cut(cyl(2.3, 20, (0, 5, 32)))
    follower = cyl(2, 14, (0, 5, 24)).union(cyl(4, 0.6, (0, 5, 10.6)))
    return ([(plate.val(), BLUE), (guide.val(), BLUE), (shaft.val(), GRAYHW), (cam.val(), CLAY), (follower.val(), SAGE)],
            [('rot', (-3, -4, 0), (0, 1, 0), 18, 190, 150), ('lin', (10, 2, 20), (10, 2, 38))],
            'Convert rotation to reciprocation / Lift / Time a motion', 'Cam and follower', '1 DOF', '')

JOINTS = [revolute, prismatic, cylindrical, screw, spherical, gear_pair, cam_follower, fixed]

def _cell(fn, CW, CH, S):
    parts, arrows, name, dof_name, dof, _x = fn()
    s = Scene(); s.R, s.U, s.V = camera(VDIR, up0=(0, 0, 1))
    for shp, col in parts: s.add(shp, hexrgb(col), tol=0.02)
    lo, hi = s.extent()
    # include arrow geometry in the fit
    pts = []
    for a in arrows:
        pts += _arrow_pts(a)
    if pts:
        P = np.array([s.project(np.array(p)) for p in pts]); lo = np.minimum(lo, P.min(0)); hi = np.maximum(hi, P.max(0))
    cen = (lo + hi) / 2; RW, RH = CW * S, int(CH * 0.62) * S
    scale = min(RW * 0.82 / (hi[0] - lo[0]), RH * 0.86 / (hi[1] - lo[1]))
    img, _ = s.render(RW, RH, scale, cen)
    d = ImageDraw.Draw(img)
    def px(p):
        q = s.project(np.array(p, float)); return ((q[0] - cen[0]) * scale + RW / 2, RH / 2 - (q[1] - cen[1]) * scale)
    for a in arrows:
        _draw_arrow(d, a, px, S)
    return img, (name, dof_name, dof, None)

def _arrow_pts(a):
    if a[0] == 'lin': return [a[1], a[2]]
    if a[0] == 'ring': return _arc(a[1], a[2], a[3], 0, 360)
    _, c, ax, r, a0, sw = a
    return _arc(c, ax, r, a0, sw)

def _arc(c, ax, r, a0, sw, n=40):
    ax = np.array(ax, float); ax /= np.linalg.norm(ax)
    u = np.cross(ax, (0, 0, 1) if abs(ax[2]) < 0.9 else (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(ax, u)
    return [tuple(np.array(c) + r * (math.cos(math.radians(a0 + sw * k / n)) * u + math.sin(math.radians(a0 + sw * k / n)) * v)) for k in range(n + 1)]

def _head(d, p, q, S, col=MOTION):
    p, q = np.array(p), np.array(q); v = q - p; L = np.linalg.norm(v)
    if L == 0: return
    v /= L; n = np.array([-v[1], v[0]]); hl, hw = 16 * S, 7 * S
    d.polygon([tuple(q), tuple(q - v * hl + n * hw), tuple(q - v * hl - n * hw)], fill=col)

def _draw_arrow(d, a, px, S):
    w = int(3 * S)
    if a[0] == 'lin':
        p, q = px(a[1]), px(a[2])
        v = np.array(q) - np.array(p); v /= np.linalg.norm(v)
        d.line([tuple(np.array(p) + v * 12 * S), tuple(np.array(q) - v * 12 * S)], fill=MOTION, width=w)
        _head(d, np.array(p) + v * 10 * S, q, S); _head(d, np.array(q) - v * 10 * S, p, S)
    elif a[0] == 'ring':
        _, c, ax, r, col = a
        pts = [px(p) for p in _arc(c, ax, r, 0, 360, 80)]
        d.line(pts, fill=col, width=w, joint='curve')
        _head(d, pts[18], pts[24], S, col)
    else:
        pts = [px(p) for p in _arc(*a[1:])]
        d.line(pts[:-3], fill=MOTION, width=w, joint='curve')
        _head(d, pts[-6], pts[-1], S)

def joints_and_dof(S=2):
    cols, CW, CH = 4, 335, 380
    rows = math.ceil(len(JOINTS) / cols)
    out = Image.new('RGB', (cols * CW * S, (rows * CH + 50) * S), 'white'); d = ImageDraw.Draw(out)
    for i, fn in enumerate(JOINTS):
        cx, cy = (i % cols) * CW * S, (i // cols) * CH * S
        img, (name, dof_name, dof, _) = _cell(fn, CW, CH, S)
        out.paste(img, (cx, cy + 6 * S))
        ty = cy + int(CH * 0.62) * S + 10 * S
        f1, f2 = font(19 * S, True), font(16 * S)
        # function words first (what to write in a function tree), then the joint's engineering name
        words, line, lines = name.split(' / '), '', []
        for k, w_ in enumerate(words):
            cand = w_ if not line else line + ' / ' + w_
            if d.textlength(cand, font=f1) > (CW - 36) * S and line: lines.append(line + ' /'); line = w_
            else: line = cand
        lines.append(line)
        for k, l_ in enumerate(lines):
            d.text((cx + 20 * S, ty + k * 25 * S), l_, font=f1, fill=ARROW)
        d.text((cx + 20 * S, ty + (len(lines) * 25 + 6) * S), f'{dof_name}, {dof}', font=f2, fill=GREY)
    t = 'Purple: words to use in a function tree. Gray: the joint\'s engineering name. Orange arrows: each degree of freedom.'
    f = font(18 * S); d.text(((out.width - d.textlength(t, font=f)) / 2, (rows * CH + 10) * S), t, font=f, fill=INK)
    return out

ALT = ('Eight common joints rendered as small 3D models, each with orange arrows for the motion it allows, labeled first with words to use in a function tree and then with the joint name. '
       'Turn, rotate or pivot: a revolute joint, or pin, 1 degree of freedom. '
       'Slide, constrain to one axis or translate: a prismatic joint, or slider, 1 degree of freedom. '
       'Permit axial and rotational motion, or support: a cylindrical joint, a shaft that turns and slides in a sleeve, 2 degrees of freedom. '
       'Convert rotation to translation, advance or drive: a screw joint, or helical, a nut on a threaded rod, 1 degree of freedom. '
       'Swivel, tilt or orient in any direction: a spherical joint, or ball, shown with three rotation rings about three perpendicular axes, 3 degrees of freedom. '
       'Transmit rotation, change speed or torque, or reverse direction: a gear pair, 1 degree of freedom. '
       'Convert rotation to reciprocation, lift or time a motion: a cam turning on a shaft set into a vertical plate and a follower rod rising and falling in a guide, 1 degree of freedom. '
       'Fasten, hold or locate: a fixed joint, a bracket screwed to a plate, 0 degrees of freedom.')

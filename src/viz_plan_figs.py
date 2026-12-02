"""Planning figures for the Visualize page: four isometric explainers drawn as SVG, exported as PNG at 2x.
Subject: a generic handheld product (rounded block with a parting line, charging port, label, button).
Run with FONTCONFIG_FILE=fc/fonts.conf so cairosvg picks the static Roboto files."""
import math, os
import cairosvg
os.makedirs('fig', exist_ok=True)
INK = '#1a1a1a'; GRAY = '#6b7280'; RED = '#b3261e'; GRN = '#03893d'; BLUE = '#1f5fbf'; PUR = '#6A3D9A'
C30, S30 = math.cos(math.radians(30)), 0.5
LIGHT = (-0.35, 0.55, 0.76)   # light from upper left, in model xyz (x right-down, y left-down, z up)

def iso(p, o, s):
    x, y, z = p
    return (o[0] + (x - y) * C30 * s, o[1] + ((x + y) * S30 - z) * s)

def pts(ps):
    return ' '.join(f'{a:.1f},{b:.1f}' for a, b in ps)

def shade(base, n, amb=0.42):
    l = math.sqrt(sum(c * c for c in LIGHT)); d = max(0, sum(a * b for a, b in zip(n, LIGHT)) / l)
    k = amb + (1 - amb) * d
    r, g, b = (int(base[i:i+2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(min(255, int(c * k)) for c in (r, g, b))

def plan(L, D, r, n=10):
    """rounded rectangle in the xy plane, counterclockwise, with outward normals"""
    out = []
    if r <= 0:
        corners = [((L, 0), (1, 0)), ((L, D), (0, 1)), ((0, D), (-1, 0)), ((0, 0), (0, -1))]
        return [(0, 0, (0, -1)), (L, 0, (1, 0)), (L, D, (0, 1)), (0, D, (-1, 0))]
    for cx, cy, a0 in [(L - r, r, -90), (L - r, D - r, 0), (r, D - r, 90), (r, r, 180)]:
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append((cx + r * math.cos(a), cy + r * math.sin(a), (math.cos(a), math.sin(a))))
    return out

def block(o, s, L, D, H, r, base='#c9ced6', top=None, z0=0, edge=INK, lw=1.3, amb=0.42):
    """extruded rounded rectangle from z0 to z0+H. Returns svg."""
    P = plan(L, D, r); n = len(P); g = []
    walls = []
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        nx, ny = (a[2][0] + b[2][0]) / 2, (a[2][1] + b[2][1]) / 2
        if r <= 0: nx, ny = b[2] if False else ((0, -1), (1, 0), (0, 1), (-1, 0))[i]
        if nx + ny <= 0.001: continue          # faces away (viewer at +x +y +z)
        q = [iso((a[0], a[1], z0), o, s), iso((b[0], b[1], z0), o, s), iso((b[0], b[1], z0 + H), o, s), iso((a[0], a[1], z0 + H), o, s)]
        walls.append((nx, ny, q))
    for nx, ny, q in walls:
        c = shade(base, (nx, ny, 0), amb)
        g.append(f'<polygon points="{pts(q)}" fill="{c}" stroke="{c}" stroke-width="0.6"/>')
    tp = [iso((p[0], p[1], z0 + H), o, s) for p in P]
    g.append(f'<polygon points="{pts(tp)}" fill="{top or shade(base, (0, 0, 1), amb)}"/>')
    # silhouette and top edge
    sil = [iso((p[0], p[1], z0), o, s) for p in P if p[2][0] + p[2][1] > -0.001]
    g.append(f'<polygon points="{pts(tp)}" fill="none" stroke="{edge}" stroke-width="{lw}" stroke-linejoin="round"/>')
    vis = [p for p in P if p[2][0] + p[2][1] > 0.001]
    if r <= 0:
        for (x, y) in [(L, 0), (L, D), (0, D)]:
            a, b = iso((x, y, z0), o, s), iso((x, y, z0 + H), o, s)
            g.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{edge}" stroke-width="{lw}"/>')
        bot = [iso(p, o, s) for p in [(L, 0, z0), (L, D, z0), (0, D, z0)]]
        g.append(f'<polyline points="{pts(bot)}" fill="none" stroke="{edge}" stroke-width="{lw}"/>')
    else:
        # bottom edge along the visible walls, and the two silhouette verticals
        seq = [p for p in P if p[2][0] + p[2][1] > -0.0001]
        bot = [iso((p[0], p[1], z0), o, s) for p in seq]
        g.append(f'<polyline points="{pts(bot)}" fill="none" stroke="{edge}" stroke-width="{lw}" stroke-linejoin="round"/>')
        for p in (seq[0], seq[-1]):
            a, b = iso((p[0], p[1], z0), o, s), iso((p[0], p[1], z0 + H), o, s)
            g.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{edge}" stroke-width="{lw}"/>')
    return '\n'.join(g)

def ring(o, s, L, D, r, z, col, w):
    """line around the visible walls at height z (parting line, seams)"""
    P = [p for p in plan(L, D, r) if p[2][0] + p[2][1] > -0.0001]
    return f'<polyline points="{pts([iso((p[0], p[1], z), o, s) for p in P])}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>'

def face_rect(o, s, face, u0, v0, u1, v1, fill, stroke=INK, w=1.0, rad=0):
    """rectangle on a flat face. face 'x=L' uses (y,z), face 'y=D' uses (x,z), face 'top' uses (x,y)"""
    kind, val = face
    def P(u, v):
        return iso({'x': (val, u, v), 'y': (u, val, v), 'z': (u, v, val)}[kind], o, s)
    if rad:
        q = []
        for cu, cv, a0 in [(u1 - rad, v0 + rad, -90), (u1 - rad, v1 - rad, 0), (u0 + rad, v1 - rad, 90), (u0 + rad, v0 + rad, 180)]:
            for i in range(7):
                a = math.radians(a0 + 15 * i); q.append(P(cu + rad * math.cos(a), cv + rad * math.sin(a)))
    else:
        q = [P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)]
    return f'<polygon points="{pts(q)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"/>'

def face_circle(o, s, face, cu, cv, rad, fill, stroke=INK, w=1.0):
    kind, val = face
    q = []
    for i in range(36):
        a = 2 * math.pi * i / 36; u, v = cu + rad * math.cos(a), cv + rad * math.sin(a)
        q.append(iso({'x': (val, u, v), 'y': (u, val, v), 'z': (u, v, val)}[kind], o, s))
    return f'<polygon points="{pts(q)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'

def text(x, y, t, size=15, w=400, col=INK, anchor='start'):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="Roboto" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}">{t}</text>'

def lead(x0, y0, x1, y1, t, side='r', col=GRAY):
    """leader from a feature point (x0,y0) to a label at (x1,y1)"""
    tx = x1 + (6 if side == 'r' else -6)
    return (f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="3.2" fill="{col}"/><polyline points="{x0:.1f},{y0:.1f} {x1:.1f},{y1:.1f}" fill="none" stroke="{col}" stroke-width="1.2"/>'
            + text(tx, y1 + 5, t, 14, 400, INK, 'start' if side == 'r' else 'end'))

def tag(x, y, ok, t):
    col = GRN if ok else RED; mark = '+' if ok else '−'
    return (f'<circle cx="{x+14}" cy="{y}" r="14" fill="{col}"/>' + text(x + 14, y + 6, mark, 20, 700, '#fff', 'middle')
            + text(x + 36, y + 6, t, 18, 700, INK))

def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>'

def save(name, w, h, body):
    s = svg(w, h, body)
    open(f'fig/{name}.svg', 'w').write(s)
    cairosvg.svg2png(bytestring=s.encode(), write_to=f'fig/{name}.png', output_width=w * 2, output_height=h * 2)

L, D, H, R = 150, 66, 40, 14     # product: 150 long, 66 deep, 40 tall, R14 plan corners
S = 1.55
DIV = '<line x1="470" y1="70" x2="470" y2="395" stroke="#e3e6ea" stroke-width="2"/>'

def product(o, s, detailed, upper='#c9ced6', lower='#c9ced6', window=False, gloss=False, feet=False, amb=0.42):
    g = []
    if not detailed:
        g.append(block(o, s, L, D, H, 0, '#c9ced6'))
        g.append(block(o, s, 104, 25, 4, 0, '#c9ced6', z0=H, lw=1.1) if False else '')
        # a plain square button block on top: massing only, no real detail
        g.append(block((o[0] + (104 - 25) * C30 * s, o[1] + ((104 + 25) * S30 - H) * s), s, 16, 16, 4, 0, '#c9ced6', lw=1.1))
        return '\n'.join(g)
    zp = 0.42 * H
    g.append(block(o, s, L, D, zp - 0.6, R, lower, amb=amb))
    g.append(block(o, s, L, D, H - zp - 0.6, R, upper, z0=zp + 0.6, amb=amb))
    g.append(ring(o, s, L, D, R, zp, '#2a2d33', 2.6))                  # parting line gap
    if gloss:   # soft specular streak on the top face and a bright line along the front top edge
        a, b = iso((10, 10, H), o, s), iso((140, 10, H), o, s); c, d = iso((140, 30, H), o, s), iso((10, 30, H), o, s)
        g.append('<defs><linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
                 '<stop offset="0.5" stop-color="#fff" stop-opacity="0.55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>')
        g.append(f'<polygon points="{pts([a, b, c, d])}" fill="url(#gl)"/>')
        e = [iso((p[0], p[1], H), o, s) for p in plan(L, D, R) if p[2][1] > 0.2 and p[2][0] < 0.9]
        g.append(f'<polyline points="{pts(e)}" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-opacity="0.85" stroke-linecap="round"/>')
    # button and grille on top
    g.append(face_circle(o, s, ('z', H), 112, 33, 9, '#e4e7ec' if not gloss else '#2b2f36', INK, 1.1))
    for i in range(5):
        for j in range(3):
            g.append(face_circle(o, s, ('z', H), 26 + i * 9, 21 + j * 12, 2.2, '#3a3f47', 'none', 0))
    # charging port on the right end face (x = L)
    g.append(face_rect(o, s, ('x', L), 23, 9, 43, 16, '#1d2026', INK, 1.0, rad=3.2))
    # warning label on the long face (y = D)
    g.append(face_rect(o, s, ('y', D), 82, 4, 128, 14.5, '#f4d03f' if True else '#fff', INK, 1.0))
    tri = [iso((86, D, 6), o, s), iso((94, D, 6), o, s), iso((90, D, 12.5), o, s)]
    g.append(f'<polygon points="{pts(tri)}" fill="none" stroke="{INK}" stroke-width="1.1"/>')
    for k in range(3):
        a, b = iso((98, D, 7 + k * 2.4), o, s), iso((124, D, 7 + k * 2.4), o, s)
        g.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{INK}" stroke-width="0.9"/>')
    if window:  # translucent light pipe window on the long face, with the LED behind it
        g.append(face_rect(o, s, ('y', D), 22, zp + 7, 70, zp + 13, '#9fd3ff', '#2a6fb0', 1.0, rad=2.5))
        g.append(face_rect(o, s, ('y', D), 26, zp + 8.6, 66, zp + 11.4, '#e8f6ff', 'none', 0, rad=1.2))
    if feet:
        for x in (14, 136):
            g.append(face_rect(o, s, ('y', D), x - 6, -2.5, x + 6, 0, '#26292e', INK, 0.8))
    return '\n'.join(g)

# ---------------------------------------------------------------- 1. model
RO = (585, 150)      # right panel product origin
LO = (130, 150)      # left panel product origin

def fig1():
    b = []
    b.append(tag(40, 40, False, '\u201cSolidWorks cake\u201d'))
    b.append(text(40, 70, 'General massing only. Sharp edges, no gaps, nothing to plug in.', 13, 400, GRAY))
    b.append(product(LO, S, False))
    b.append(DIV)
    b.append(tag(500, 40, True, 'Real-world detail'))
    b.append(text(500, 70, 'What the made part will have, and what the user will touch.', 13, 400, GRAY))
    o = RO
    b.append(product(o, S, True))
    tx, ty = iso((112, 33, H), o, S); b.append(lead(tx, ty, 790, 112, 'Button, grille'))
    fx, fy = iso((L - 4, D - 4, H * 0.75), o, S); b.append(lead(fx, fy, 800, 168, 'Fillets'))
    px, py = iso((L, 20, 0.42 * H), o, S); b.append(lead(px, py, 800, 222, 'Parting line gap'))
    cx, cy = iso((L, 33, 12.5), o, S); b.append(lead(cx, cy, 800, 278, 'Charging port'))
    wx, wy = iso((105, D, 9), o, S); b.append(lead(wx, wy, 690, 360, 'Warning label', 'l'))
    save('viz_plan_1_model', 940, 390, '\n'.join(b))

# ---------------------------------------------------------------- 2. appearances
def fig2():
    b = []
    b.append(tag(40, 40, False, 'One default gray'))
    b.append(text(40, 70, 'Every surface reads the same, so the parts blur together.', 13, 400, GRAY))
    b.append(product(LO, S, True))
    b.append(DIV)
    b.append(tag(500, 40, True, 'Appearances that explain it'))
    b.append(text(500, 70, 'Each surface says how it was made and how it is used.', 13, 400, GRAY))
    o = RO
    b.append(product(o, S, True, '#3b4250', '#d7dbe1', window=True, gloss=True, feet=True))
    gx, gy = iso((70, 20, H), o, S); b.append(lead(gx, gy, 760, 112, 'Gloss shell: crisp highlights'))
    mx, my = iso((L, 12, 8), o, S); b.append(lead(mx, my, 790, 300, 'Matte base: grip'))
    wx, wy = iso((46, D, 0.42 * H + 10), o, S); b.append(lead(wx, wy, 600, 335, 'Clear window: light pipe', 'l'))
    fx, fy = iso((136, D, -1.5), o, S); b.append(lead(fx, fy, 740, 365, 'Rubber feet'))
    save('viz_plan_2_appearance', 940, 390, '\n'.join(b))

# ---------------------------------------------------------------- 3. scene
def softbox(cx, cy, w, h):
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="4" fill="#fff7d6" stroke="#c9a227" stroke-width="1.5"/>'
            + f'<rect x="{cx-w/2+5}" y="{cy-h/2+5}" width="{w-10}" height="{h-10}" rx="2" fill="#fffdf2"/>')

def fig3():
    b = []
    b.append('<defs><radialGradient id="cs"><stop offset="0" stop-color="#000" stop-opacity="0.38"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>')
    b.append(tag(40, 40, False, 'Flat, even light'))
    b.append(text(40, 70, 'No highlights and no shadow, so the shape goes flat.', 13, 400, GRAY))
    b.append(product((130, 170), S, True, '#3b4250', '#d7dbe1', window=True, feet=True, amb=0.86))
    b.append(DIV)
    b.append(tag(500, 40, True, 'Studio scene'))
    b.append(text(500, 70, 'Large soft lights write long highlights and core lines.', 13, 400, GRAY))
    o = (585, 185)
    cx, cy = iso((L / 2 + 10, D / 2 + 10, 0), o, S)
    b.append(f'<ellipse cx="{cx:.1f}" cy="{cy+14:.1f}" rx="190" ry="58" fill="url(#cs)"/>')
    b.append(softbox(560, 118, 74, 34)); b.append(text(560, 92, 'Softbox', 13, 700, '#8a6d0b', 'middle'))
    b.append(product(o, S, True, '#3b4250', '#d7dbe1', window=True, gloss=True, feet=True, amb=0.22))
    # core line: dark band on the rounded front corner where the surface turns away from the light
    P = plan(L, D, R)
    for z0, z1 in [(0, 0.42 * H - 0.6), (0.42 * H + 0.6, H)]:
        band = [p for p in P if 0.35 < p[2][0] < 0.8 and p[2][1] > 0]
        q = [iso((p[0], p[1], z0), o, S) for p in band] + [iso((p[0], p[1], z1), o, S) for p in band[::-1]]
        b.append(f'<polygon points="{pts(q)}" fill="#05070a" opacity="0.7"/>')
    hx, hy = iso((40, 18, H), o, S)
    b.append(f'<line x1="566" y1="135" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#c9a227" stroke-width="1.3" stroke-dasharray="5 4"/>')
    gx, gy = iso((95, 20, H), o, S); b.append(lead(gx, gy, 780, 110, 'Highlight'))
    kx, ky = iso((L - 3, D - 9, H * 0.7), o, S); b.append(lead(kx, ky, 815, 215, 'Core line'))
    sx, sy = iso((L * 0.55, D + 14, 0), o, S); b.append(lead(sx, sy, 790, 380, 'Contact shadow'))
    save('viz_plan_3_scene', 940, 410, '\n'.join(b))

# ---------------------------------------------------------------- 4. camera
def camera(x, y, ang, col):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    def R_(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    body = [R_(-16, -10), R_(10, -10), R_(10, 10), R_(-16, 10)]
    lens = [R_(10, -6), R_(22, -11), R_(22, 11), R_(10, 6)]
    return f'<polygon points="{pts(body)}" fill="{col}"/><polygon points="{pts(lens)}" fill="{col}"/>'

def fig4():
    b = []
    o = (170, 150)
    b.append(text(40, 40, 'Every camera position is a choice', 18, 700))
    b.append(text(40, 66, 'It sets how light falls on the product, where the viewer stands, and what they see first.', 13, 400, GRAY))
    tgt = iso((L / 2, D / 2, H / 2), o, S)
    cams = [((600, 125), BLUE, 'High: overview', 'Layout of controls, a technical read'),
            ((640, 245), GRN, 'Eye level: in use', 'How a user meets the product'),
            ((600, 365), RED, 'Low: heroic', 'The product feels big and important')]
    under = []; over = []
    for (cx, cy), col, t1, t2 in cams:
        ang = math.degrees(math.atan2(tgt[1] - cy, tgt[0] - cx))
        a = math.radians(ang); sp = math.radians(8); d = math.hypot(tgt[0] - cx, tgt[1] - cy) * 0.78
        p1 = (cx + d * math.cos(a - sp), cy + d * math.sin(a - sp)); p2 = (cx + d * math.cos(a + sp), cy + d * math.sin(a + sp))
        under.append(f'<polygon points="{pts([(cx, cy), p1, p2])}" fill="{col}" opacity="0.13"/>')
        under.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + (tgt[0]-cx)*0.78:.1f}" y2="{cy + (tgt[1]-cy)*0.78:.1f}" stroke="{col}" stroke-width="1.5" stroke-dasharray="6 4"/>')
        over.append(camera(cx, cy, ang, col))
        over.append(text(cx + 34, cy - 2, t1, 15, 700, col))
        over.append(text(cx + 34, cy + 17, t2, 13, 400, GRAY))
    b += under
    b.append(product(o, S, True, '#3b4250', '#d7dbe1', window=True, gloss=True, feet=True))
    b += over
    b.append(text(40, 400, 'Then lead the eye: frame tight on what matters, and use depth of field to soften the rest.', 13, 700, INK))
    save('viz_plan_4_camera', 940, 415, '\n'.join(b))

fig1(); fig2(); fig3(); fig4()
print('ok')

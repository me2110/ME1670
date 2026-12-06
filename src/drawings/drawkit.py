"""drawkit: ME1670 tutorial drawings to ASME Y14.5-2018 (dimensioning), Y14.3 (views) and Y14.2 (lines,
lettering). Process, conventions and Marty's rulings: src/drawings/README.md. First used for the V-Block
(src/a1_vblock/vblock_drawing.py, Dec 5, 2026).

A drawing script builds part geometry in part coordinates (mm, origin at the part origin), maps it onto
the sheet with the view helpers, adds dimensions with the dimension helpers, then calls title_block,
notes, iso and save. Sheet coordinates are mm with y down.

Run with static Roboto: FONTCONFIG_FILE=~/fonts.conf. The isometric needs CadQuery and
src/individual_project/crender.py.
"""
import os, sys, math, io, base64

THICK, THIN = 0.6, 0.3          # Y14.2: visible lines thick; hidden, center, dimension, extension thin
TXT = 3.5                       # lettering height, mm (lettering() changes it for a whole sheet)
CENTER = '14 2 3 2'             # long dash, gap, short dash, gap
HIDDEN = '3 1.5'
GAP, OVER = 1.5, 3.0            # extension line: gap from the part, overrun past the dimension line
ARROW_L, ARROW_W = 3.0, 1.0     # filled arrowheads, 3:1
def lettering(h):
    """Set the lettering height for every drawing call that follows, with the arrowheads kept in
    proportion (3:1, about 0.86 of the text height). Tutorial sheets use 6.5 so the text still reads
    when a view is cropped onto a page (Marty, Dec 5). Returns the factor over the 3.5 default, for
    scaling dimension offsets in the drawing script."""
    global TXT, ARROW_L, ARROW_W
    TXT = h; ARROW_L = 3.0 * h / 3.5; ARROW_W = ARROW_L / 3
    return h / 3.5
SHEETS = {'A': (279.4, 215.9), 'B': (431.8, 279.4), 'C': (558.8, 431.8)}   # ANSI, landscape


class Sheet:
    def __init__(s, size='B'):
        s.size = size; s.W, s.H = SHEETS[size]; s.svg = []

    # ---------- primitives ----------
    def line(s, a, b, w=THIN, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        s.svg.append(f'<line x1="{a[0]:.3f}" y1="{a[1]:.3f}" x2="{b[0]:.3f}" y2="{b[1]:.3f}" stroke="#000" '
                     f'stroke-width="{w}"{d} stroke-linecap="butt"/>')
    def visible(s, a, b): s.line(a, b, THICK)
    def hidden(s, a, b): s.line(a, b, THIN, HIDDEN)
    def centerline(s, a, b): s.line(a, b, THIN, CENTER)
    def outline(s, pts, w=THICK):
        p = ' '.join(f'{x:.3f},{y:.3f}' for x, y in pts)
        s.svg.append(f'<polygon points="{p}" fill="none" stroke="#000" stroke-width="{w}" stroke-linejoin="miter"/>')
    def text(s, x, y, t, size=None, anchor='middle', weight='normal', bg=False):
        """Unidirectional text, baseline at y. bg=True knocks out lines behind it (a break in a dimension
        line or centerline), so no line ever crosses dimension text."""
        size = TXT if size is None else size
        if bg:
            w = 0.6 * size * len(t) + 1.2
            x0 = x - w / 2 if anchor == 'middle' else (x - w if anchor == 'end' else x - 0.6)
            s.svg.append(f'<rect x="{x0:.2f}" y="{y - size - 0.4:.2f}" width="{w:.2f}" height="{size + 1.2:.2f}" fill="#fff"/>')
        s.svg.append(f'<text x="{x:.3f}" y="{y:.3f}" font-family="Roboto" font-size="{size}" font-weight="{weight}" '
                     f'text-anchor="{anchor}" fill="#000">{t}</text>')
    def arrow(s, tip, frm):
        ux, uy = tip[0] - frm[0], tip[1] - frm[1]; n = math.hypot(ux, uy); ux, uy = ux / n, uy / n
        bx, by = tip[0] - ux * ARROW_L, tip[1] - uy * ARROW_L; px, py = -uy * ARROW_W / 2, ux * ARROW_W / 2
        s.svg.append(f'<polygon points="{tip[0]:.3f},{tip[1]:.3f} {bx + px:.3f},{by + py:.3f} {bx - px:.3f},{by - py:.3f}" fill="#000"/>')

    # ---------- views (third angle) ----------
    # k is the view scale (1.5 for 1.5:1). Dimension offsets and text stay in sheet mm.
    @staticmethod
    def front(cx, cy, k=1.0): return lambda x, y: (cx + k * x, cy - k * y)        # X right, Y up
    @staticmethod
    def top(cx, cy, k=1.0): return lambda x, z: (cx + k * x, cy + k * z)          # above the front view; +Z toward it
    @staticmethod
    def right(cx, cy, k=1.0): return lambda z, y: (cx - k * z, cy - k * y)        # right of the front view; +Z toward it

    def circle(s, c, r, kind='visible'):
        w, d = {'visible': (THICK, None), 'hidden': (THIN, HIDDEN), 'thin': (THIN, None)}[kind]
        dd = f' stroke-dasharray="{d}"' if d else ''
        s.svg.append(f'<circle cx="{c[0]:.3f}" cy="{c[1]:.3f}" r="{r:.3f}" fill="none" stroke="#000" stroke-width="{w}"{dd}/>')
    @staticmethod
    def arc_pts(c, r, a0, a1, n=48):
        """Points on an arc in part coordinates (degrees, counterclockwise, y up), for outlines."""
        return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
                for i in range(n + 1)]

    # ---------- dimensions ----------
    def hdim(s, p1, p2, y, label, ext=(True, True), text_at=None):
        """Horizontal dimension between sheet points p1 and p2, dimension line at sheet y.
        text_at=(x, anchor) moves the text off center, for a gap too narrow to hold it."""
        for p, e in zip((p1, p2), ext):
            if e:
                k = 1 if y > p[1] else -1
                s.line((p[0], p[1] + k * GAP), (p[0], y + k * OVER))
        s.line((p1[0], y), (p2[0], y)); s.arrow((p1[0], y), (p2[0], y)); s.arrow((p2[0], y), (p1[0], y))
        if label:
            if text_at: s.text(text_at[0], y + TXT / 2 - 0.3, label, anchor=text_at[1])
            else: s.text((p1[0] + p2[0]) / 2, y - 1.2 * TXT / 3.5, label)
    def vdim(s, p1, p2, x, label, ext=(True, True), side=None):
        """Vertical dimension, dimension line at sheet x, text set in a break of the line.
        side='right' or 'left' sets the text beside the line instead, for a span too short to hold the
        arrows and the text together."""
        for p, e in zip((p1, p2), ext):
            if e:
                k = 1 if x > p[0] else -1
                s.line((p[0] + k * GAP, p[1]), (x + k * OVER, p[1]))
        s.line((x, p1[1]), (x, p2[1])); s.arrow((x, p1[1]), (x, p2[1])); s.arrow((x, p2[1]), (x, p1[1]))
        ym = (p1[1] + p2[1]) / 2 + TXT / 2 - 0.3
        if side == 'right': s.text(x + 1.5, ym, label, anchor='start')
        elif side == 'left': s.text(x - 1.5, ym, label, anchor='end')
        else: s.text(x, ym, label, bg=True)
    def hdim_small(s, x1, x2, y, label, tail=None):
        """Horizontal dimension across a gap too small for arrows and text inside: arrows point in from
        outside, text after the right arrow. Extension lines come from the feature's own edges."""
        tail = 5.0 * TXT / 3.5 if tail is None else tail
        s.line((x1 - tail, y), (x2 + tail, y)); s.arrow((x1, y), (x1 - tail, y)); s.arrow((x2, y), (x2 + tail, y))
        s.text(x2 + tail + 0.8, y + TXT / 2 - 0.4, label, anchor='start')
    def to_centerline(s, axis, edge, cl_end, at, label, side=None):
        """Locate a centerline from an edge. The centerline itself carries on to the dimension line as its
        extension line. axis 'h': horizontal dimension to a vertical centerline (cl_end is the centerline's
        end nearest the dimension); axis 'v': vertical dimension to a horizontal centerline."""
        if axis == 'h':
            s.centerline(cl_end, (cl_end[0], at - OVER))
            k = -1 if at < edge[1] else 1
            s.line((edge[0], edge[1] + k * GAP), (edge[0], at + k * OVER))
            s.line((edge[0], at), (cl_end[0], at)); s.arrow((edge[0], at), (cl_end[0], at)); s.arrow((cl_end[0], at), (edge[0], at))
            s.text((edge[0] + cl_end[0]) / 2, at - 1.2 * TXT / 3.5, label)
        else:
            s.centerline(cl_end, (at - OVER, cl_end[1]))
            s.line((edge[0] - GAP, edge[1]), (at - OVER, edge[1]))
            s.line((at, edge[1]), (at, cl_end[1])); s.arrow((at, edge[1]), (at, cl_end[1])); s.arrow((at, cl_end[1]), (at, edge[1]))
            ym = (edge[1] + cl_end[1]) / 2 + TXT / 2 - 0.3
            if side == 'right': s.text(at + 2.5, ym - 0.6, label, anchor='start')     # span too short for arrows and text
            elif side == 'left': s.text(at - 2.5, ym - 0.6, label, anchor='end')
            else: s.text(at, ym, label, bg=True)
    def angle(s, center, r, a_from, a_to, label, label_xy, sweep=0):
        """Angle dimension: arc of radius r about center (sheet), from direction a_from to a_to (degrees,
        sheet coordinates, y down). Arrow tips sit on the two lines; label_xy is the text center."""
        p = lambda a: (center[0] + r * math.cos(math.radians(a)), center[1] + r * math.sin(math.radians(a)))
        p0, p1 = p(a_from), p(a_to)
        s.svg.append(f'<path d="M {p0[0]:.3f} {p0[1]:.3f} A {r} {r} 0 0 {sweep} {p1[0]:.3f} {p1[1]:.3f}" fill="none" '
                     f'stroke="#000" stroke-width="{THIN}"/>')
        step = math.degrees(ARROW_L / r)
        d = 1 if ((a_to - a_from) % 360) < 180 else -1
        s.arrow(p0, p(a_from + d * step)); s.arrow(p1, p(a_to - d * step))
        s.text(label_xy[0], label_xy[1] + TXT / 2 - 0.3, label, bg=True)

    def leader(s, tip, knee, lines, side='right', size=None):
        """Leader from an arrow at tip to a knee, then a short horizontal shoulder and the note.
        lines: note text, one string per line; a line may start with 'CSK ' to draw the countersink
        symbol (Roboto has no glyph for it)."""
        size = TXT if size is None else size
        sh = 3.0 * TXT / 3.5 if side == 'right' else -3.0
        s.line(tip, knee); s.line(knee, (knee[0] + sh, knee[1])); s.arrow(tip, knee)
        x = knee[0] + sh + (1.0 if side == 'right' else -1.0); anchor = 'start' if side == 'right' else 'end'
        for i, t in enumerate(lines):
            y = knee[1] + size / 2 - 0.3 + i * (size + 1.8)
            if t.startswith('CSK '):
                t = t[4:]; wsym = 0.75 * size
                tw = 0.6 * size * len(t)
                x0 = x if anchor == 'start' else x - tw - wsym - 0.8
                s.line((x0, y - size * 0.75), (x0 + wsym / 2, y), THIN); s.line((x0 + wsym / 2, y), (x0 + wsym, y - size * 0.75), THIN)
                s.text(x0 + wsym + 0.8, y, t, size=size, anchor='start')
            else:
                s.text(x, y, t, size=size, anchor=anchor)

    # ---------- sheet furniture ----------
    def notes(s, x, y, lines, size=None, pitch=None):
        size = TXT * 3.2 / 3.5 if size is None else size; pitch = size * 1.9 if pitch is None else pitch
        for i, t in enumerate(['NOTES:'] + lines):
            s.text(x, y + i * pitch, t, size=size, anchor='start', weight='bold' if i == 0 else 'normal')
    def title_block(s, title, course, drawn, scale='1:1', units='MILLIMETERS', linear='±0.1', angular='±0.5°'):
        """Title block with the general note in the form the ANSI templates use: UNLESS OTHERWISE SPECIFIED,
        the units, then TOLERANCES with LINEAR and ANGULAR values labeled. Metric drawings state one linear
        tolerance, since metric decimal places do not state a tolerance (Y14.5 5.3.1)."""
        s.svg.append(f'<rect x="10" y="10" width="{s.W - 20}" height="{s.H - 20}" fill="none" stroke="#000" stroke-width="{THICK}"/>')
        x, y, w, h = s.W - 10 - 150, s.H - 10 - 40, 150, 40
        c2, c3 = x + 62, x + 106
        s.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#000" stroke-width="{THICK}"/>')
        s.line((x, y + 16), (x + w, y + 16)); s.line((c2, y + 28), (x + w, y + 28))
        for xx in (c2, c3): s.line((xx, y + 16), (xx, y + h))
        def cell(cx, cy, lab, val, vs=3.5):
            s.text(cx + 1.5, cy + 3.2, lab, size=2.2, anchor='start'); s.text(cx + 1.5, cy + 9.4, val, size=vs, anchor='start')
        s.text(x + 1.5, y + 3.2, 'TITLE', size=2.2, anchor='start')
        s.text(x + 4, y + 12.5, title, size=7, anchor='start', weight='bold')
        s.text(x + w - 2, y + 12.5, course, size=3.5, anchor='end')
        for i, (t, b) in enumerate([('UNLESS OTHERWISE SPECIFIED:', True), (f'DIMENSIONS ARE IN {units}', False),
                                    ('TOLERANCES:', True), (f'LINEAR {linear}', False), (f'ANGULAR {angular}', False)]):
            s.text(x + 1.5, y + 20.2 + i * 4.4, t, size=2.6, anchor='start', weight='bold' if b else 'normal')
        cell(c2, y + 16, 'SCALE', scale); cell(c3, y + 16, 'SIZE / SHEET', f'{s.size}   1 OF 1')
        cell(c2, y + 28, 'DRAWN', drawn, vs=3.0)
        s.text(c3 + 1.5, y + 30.6, 'PROJECTION', size=2.2, anchor='start')
        # third-angle symbol: frustum with its large end left, end view (two circles) on its small-end side
        px, py = c3 + 12, y + 35.3
        s.svg.append(f'<polygon points="{px - 6},{py - 3.2} {px + 1},{py - 1.6} {px + 1},{py + 1.6} {px - 6},{py + 3.2}" '
                     f'fill="none" stroke="#000" stroke-width="{THIN}"/>')
        s.line((px - 7.5, py), (px + 2.5, py), THIN, '2 0.8 0.6 0.8')
        cx = px + 11
        for rr in (3.2, 1.6):
            s.svg.append(f'<circle cx="{cx}" cy="{py}" r="{rr}" fill="none" stroke="#000" stroke-width="{THIN}"/>')
        s.line((cx - 4.5, py), (cx + 4.5, py), THIN, '2 0.8 0.6 0.8'); s.line((cx, py - 3.6), (cx, py + 3.6), THIN, '2 0.8 0.6 0.8')
        s.text(x + w - 2, y + 39, 'THIRD ANGLE', size=2.2, anchor='end')
    def iso(s, shape, box, vdir=(1.0, 0.82, 1.0), up=(0, 1, 0), color=(91, 127, 166)):
        """Shaded isometric for orientation, never dimensioned. box = (x, y, w, h) on the sheet.
        Default color is the course steel blue #5B7FA6."""
        here = os.path.dirname(os.path.abspath(__file__))
        sys.path.insert(0, os.path.join(os.path.dirname(here), 'individual_project'))
        from crender import Scene, camera
        sc = Scene(); sc.R, sc.U, sc.V = camera(vdir, up0=up); sc.add(shape, color, tol=0.03)
        lo, hi = sc.extent(); cen = (lo + hi) / 2; ext = hi - lo
        Wp, Hp = 1100, 1000; k = min(Wp / ext[0], Hp / ext[1]) * 0.9
        img, _ = sc.render(Wp, Hp, k, cen)
        b = io.BytesIO(); img.save(b, 'PNG')
        s.svg.append(f'<image x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" '
                     f'href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>')
    def save(s, out, name, title):
        doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.W}mm" height="{s.H}mm" viewBox="0 0 {s.W} {s.H}">'
               f'<title>{title}</title><rect width="100%" height="100%" fill="#fff"/>' + ''.join(s.svg) + '</svg>')
        os.makedirs(out, exist_ok=True)
        open(os.path.join(out, name + '.svg'), 'w').write(doc)
        import cairosvg
        cairosvg.svg2pdf(bytestring=doc.encode(), write_to=os.path.join(out, name + '.pdf'))
        cairosvg.svg2png(bytestring=doc.encode(), write_to=os.path.join(out, name + '.png'), output_width=3400)
        print(f'{name}: svg, pdf, png -> {out}')

"""A1 Tank exam drawing, lettered (base) and filled-in (per variant).

Usage:
  FONTCONFIG_FILE=~/fonts.conf python3 tank_drawing.py <out dir>             base sheet, letters A to E
  FONTCONFIG_FILE=~/fonts.conf python3 tank_drawing.py <out dir> --variants  one filled-in sheet per sweep.csv row

Built on src/drawings/drawkit.py, process and rulings in src/drawings/README.md. Geometry comes from
tank_model.py (Marty's 5B Tank Drawing rev 2, mm, ABS), sectioned on the port plane, so the views always
match the model that produced the answers.

Every sheet is drawn at the BASE values. Only the dimension text and the values table change between the
lettered sheet and the filled-in variants, and a note says the views are not to scale for other values
(Marty, Dec 10): students trust the numbers, not the picture.

Letters (Marty, Dec 11): A wall thickness, B top draft, C port length from the axis, D top height,
E bottom height. Fixed values: the 75 diameter at the parting line, the 7 degree bottom draft, the port
diameter 15 and their 15 locations from the top and bottom faces, R10 and R3.

Dimensioning choices:
- The parting line (the sharp edge at the 75 diameter) is the datum for D and E, in line on the right.
  It is a real edge, and it is where both drafts start, so B and 7 degrees are measured there too.
- Each port is located 15 from its own end face (top or bottom), the way the part is designed, and by C
  from the tank axis. The axis is located by the 75 diameter. No overall height (it would close D and E).
- The port diameter is on the top view, where the port shows its width with nothing around it.
- Wall thickness A is dimensioned once on the section, and note 4 says it holds throughout. No TYP:
  Y14.5 dropped it, so a value that applies everywhere goes in a general note (Marty, Dec 11).
- The NPT threads come from McMaster-Carr 5350K32, called out on the section.
"""
import os, sys, csv, math
from functools import lru_cache
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(SRC, 'drawings')); sys.path.insert(0, HERE)
import yaml
import cadquery as cq
import drawkit
from drawkit import Sheet, lettering, THICK, THIN
import tank_model as tm

SPEC = yaml.safe_load(open(os.path.join(HERE, 'family.yaml')))
BASE = {k: v['base'] for k, v in SPEC['variables'].items()}
LETTERS = [('A', 't', 'Wall thickness', 'mm'), ('B', 'draft_up', 'Top draft angle', 'deg'),
           ('C', 'L_port', 'Port length from axis', 'mm'), ('D', 'H_up', 'Top height', 'mm'),
           ('E', 'H_dn', 'Bottom height', 'mm')]
MATERIALS = {'abs': 'ABS'}


def fmt(v, unit='mm'):
    """Metric value with no trailing zeros; degrees get the symbol."""
    s = f'{float(v):.2f}'.rstrip('0').rstrip('.')
    return s + ('°' if unit == 'deg' else '')


def section_edges(solid):
    """The solid cut by the port plane (model y = 0): the section faces and their edges as polylines in
    (x, z). OpenCascade's face and slab intersects come back empty on the shelled tank, so the plane
    section edges are joined into closed wires and each wire becomes a face."""
    from OCP.BRepAlgoAPI import BRepAlgoAPI_Section
    from OCP.gp import gp_Pln, gp_Pnt, gp_Dir
    se = BRepAlgoAPI_Section(solid.wrapped, gp_Pln(gp_Pnt(0, 0, 0), gp_Dir(0, 1, 0))); se.Build()
    edges = cq.Shape.cast(se.Shape()).Edges()
    sec = cq.Compound.makeCompound([cq.Face.makeFromWires(w) for w in cq.Wire.combine(edges, tol=1e-4)])
    lines = []
    for e in edges:
        n = 2 if e.geomType() == 'LINE' else 40
        lines.append([(q.x, q.z) for q in (e.positionAt(i / n) for i in range(n + 1))])
    return sec, lines


def section_triangles(sec):
    vs, tr = sec.tessellate(0.02)
    P = [(q.x, q.z) for q in vs]
    return [[P[a], P[b], P[c]] for a, b, c in tr]


def find_arc(lines, near):
    """Point on the outline closest to a model point, for leaders."""
    return min((pt for ln in lines for pt in ln), key=lambda q: (q[0] - near[0]) ** 2 + (q[1] - near[1]) ** 2)


_ISO = None


@lru_cache(None)
def geometry():
    """Base geometry, built once: every sheet is drawn at the base values."""
    solid = tm.build(BASE, drop=('shell',)).val()
    shell = tm.build(BASE).val()
    _, outer = section_edges(solid)
    sec, wall = section_edges(shell)
    return solid, shell, outer, sec, wall


def small_angle(s, vertex, a_ref, a_line, r, label, label_deg):
    """Angle too small for arrows inside: the arc runs past both lines and the arrows point in from
    outside (Y14.5 small-angle form). Angles in sheet degrees (y down); label at label_deg on the arc."""
    lo, hi = min(a_ref, a_line), max(a_ref, a_line)
    p = lambda a, rr=r: (vertex[0] + rr * math.cos(math.radians(a)), vertex[1] + rr * math.sin(math.radians(a)))
    step = math.degrees(drawkit.ARROW_L / r)
    a0, a1 = lo - 1.5 * step, hi + 1.5 * step
    q0, q1 = p(a0), p(a1)
    s.svg.append(f'<path d="M {q0[0]:.3f} {q0[1]:.3f} A {r} {r} 0 0 1 {q1[0]:.3f} {q1[1]:.3f}" fill="none" stroke="#000" stroke-width="{THIN}"/>')
    s.arrow(p(lo), p(lo - step)); s.arrow(p(hi), p(hi + step))
    t = p(label_deg, r + 1.5)
    s.text(t[0], t[1] + drawkit.TXT / 2 - 0.3, label, anchor='start' if math.cos(math.radians(label_deg)) >= 0 else 'end')


def draw(out, name, labels, table_head, table_vals, title_note):
    p = dict(BASE)
    f = lettering(6.5)
    s = Sheet('C')
    K = 1.5
    F, T = (175.0, 290.0), (175.0, 108.0)
    fv, tv = Sheet.front(*F, K), Sheet.top(*T, K)
    L, Hu, Hd, t = p['L_port'], p['H_up'], p['H_dn'], p['t']
    zi, zo = Hu - tm.PORT_Z, -(Hd - tm.PORT_Z)
    R0 = tm.D / 2
    rt = R0 - Hu * math.tan(math.radians(p['draft_up']))
    rb = R0 - Hd * math.tan(math.radians(p['draft_dn']))
    pr = tm.PORT_D / 2

    solid, shell, outer, sec, wall = geometry()

    # ---------------- section A-A in the front view position (L02) ----------------
    tris = section_triangles(sec)
    polys = ''.join('<polygon points="' + ' '.join(f'{fv(*q)[0]:.3f},{fv(*q)[1]:.3f}' for q in tri) + '"/>' for tri in tris)
    s.svg.append(f'<clipPath id="hatchA">{polys}</clipPath><g clip-path="url(#hatchA)">')
    x0, x1, y0, y1 = F[0] - 90, F[0] + 90, F[1] - 90, F[1] + 90
    k = x0 - (y1 - y0)
    while k < x1:
        s.line((k, y1), (k + (y1 - y0), y0), 0.25); k += 2.5
    s.svg.append('</g>')
    for ln in wall:
        for a_, b_ in zip(ln, ln[1:]): s.visible(fv(*a_), fv(*b_))
    ri = R0 - t / math.cos(math.radians(p['draft_up']))                # inner parting line, seen beyond the cut
    s.visible(fv(-ri, 0), fv(ri, 0))
    s.centerline(fv(0, Hu + 5), fv(0, -Hd - 5))                         # tank axis
    s.centerline(fv(-L - 4, zi), fv(-R0 + 8, zi))                       # inlet axis
    s.centerline(fv(R0 - 8, zo), fv(L + 4, zo))                         # outlet axis
    # 1/4 NPT threads, simplified (Y14.6): line at the major diameter for the thread length
    for sign, z0 in ((-1, zi), (1, zo)):
        for dz in (-tm.FIT_R_MAX, tm.FIT_R_MAX):
            s.line(fv(sign * L, z0 + dz), fv(sign * (L - tm.THREAD_LEN), z0 + dz), 0.35)
    s.text(F[0], F[1] + K * Hd + 44, 'SECTION A-A', size=6.5, weight='bold')

    # D and E in line on the right, from the parting line
    xr = F[0] + K * L + 26 * f
    s.vdim(fv(rt - tm.R_BIG * 0.2, Hu), fv(R0, 0), xr, labels['D'])
    s.vdim(fv(R0, 0), fv(rb - tm.R_BIG * 0.2, -Hd), xr, labels['E'], ext=(False, True))
    # outlet located 15 from the bottom face, inside D and E
    s.vdim(fv(rb - tm.R_BIG * 0.2, -Hd), fv(L + 4, zo), F[0] + K * L + 10 * f, '15', ext=(False, True), side='right')
    # inlet located 15 from the top face, on the left
    s.line(fv(-rt + tm.R_BIG * 0.2 - drawkit.GAP, Hu), (F[0] - K * L - 12 * f - drawkit.OVER, fv(0, Hu)[1]))
    s.vdim(fv(-L - 4, Hu), fv(-L - 4, zi), F[0] - K * L - 12 * f, '15', ext=(False, False), side='left')
    s.line(fv(-L - 4, zi), (F[0] - K * L - 12 * f - drawkit.OVER, fv(0, zi)[1]), THIN, drawkit.CENTER)
    # C, port length from the axis: inlet above the view, outlet below
    s.to_centerline('h', fv(-L, zi + pr), fv(0, Hu + 5), F[1] - K * Hu - 14 * f, labels['C'])
    s.to_centerline('h', fv(L, zo - pr), fv(0, -Hd - 5), F[1] + K * Hd + 14 * f, labels['C'])
    # drafts at the parting line, each against a short vertical reference line
    s.line(fv(R0, 0), fv(R0, 34))
    small_angle(s, fv(R0, 0), -90, -90 - p['draft_up'], 30, labels["B"], -62)
    s.line(fv(-R0, 0), fv(-R0, -34))
    small_angle(s, fv(-R0, 0), 90, 90 - p['draft_dn'], 30, fmt(p['draft_dn'], 'deg'), 110)
    # fillets
    pt = find_arc(outer, (-rb - 2, -Hd + 3)); s.leader(fv(*pt), (fv(*pt)[0] - 22, fv(*pt)[1] + 16), ['2X R10'], side='left')
    pt = find_arc(outer, (-R0 + 1.5, zi - pr - 1.5)); s.leader(fv(*pt), (fv(*pt)[0] - 34, fv(*pt)[1] + 42), ['2X R3'], side='left')

    # ---------------- top view ----------------
    s.circle(tv(0, 0), K * R0)
    for sign in (-1, 1):
        x0 = sign * math.sqrt(max(R0 ** 2 - pr ** 2, 0))
        for y in (-pr, pr): s.visible(tv(sign * L, y), tv(x0, y))
        s.visible(tv(sign * L, -pr), tv(sign * L, pr))
    s.centerline(tv(-R0 - 5, 0), tv(-L + 2, 0)); s.centerline(tv(0, -R0 - 5), tv(0, R0 + 5))
    s.vdim(tv(-L, -pr), tv(-L, pr), T[0] - K * L - 12 * f, '2X Ø15', side='left')
    a = math.radians(-45); pt = (T[0] + K * R0 * math.cos(a), T[1] + K * R0 * math.sin(a))
    s.leader(pt, (pt[0] + 18, pt[1] - 14), ['Ø75'])
    # cutting plane A-A on the port plane, looking from the front (arrows point up the sheet)
    xa, xb = T[0] - K * L - 10, T[0] + K * L + 10
    s.line((xa, T[1]), (xb, T[1]), THICK * 1.4, '18 3 4 3')
    for x in (xa, xb):
        s.line((x, T[1]), (x, T[1] - 10), THICK * 1.2); s.arrow((x, T[1] - 10), (x, T[1] - 2))
        s.text(x, T[1] - 13, 'A', size=8, weight='bold')

    # wall thickness A across the top wall, arrows in from outside; thread callout under the inlet
    xa_ = fv(14, 0)[0]; yo, yi = fv(0, Hu)[1], fv(0, Hu - t)[1]; tail = 5.0 * drawkit.TXT / 3.5
    s.line((xa_, yo - tail - 4), (xa_, yi + tail)); s.arrow((xa_, yo), (xa_, yo - tail)); s.arrow((xa_, yi), (xa_, yi + tail))
    s.line((xa_, yo - tail - 4), (xa_ + 3, yo - tail - 4))
    s.text(xa_ + 4, yo - tail - 4 + drawkit.TXT / 2 - 0.4, labels['A'], anchor='start')
    q = fv(-L + 3, zi - pr + 0.4)
    s.leader(q, (q[0] - 16, q[1] + 9), ['2X 1/4-18 NPT', 'FOR McMASTER-CARR', '5350K32 FITTING'], side='left', size=4.6)

    # ---------------- isometric ----------------
    global _ISO
    if _ISO is None:
        s.iso(shell.rotate(cq.Vector(), cq.Vector(1, 0, 0), -90), (372, 205, 150, 160)); _ISO = s.svg[-1]
    else:
        s.svg.append(_ISO)

    # ---------------- values table ----------------
    tx, ty, rh = 320.0, 152.0, 8.0
    cw = (12, 80, 26)
    s.svg.append(f'<rect x="{tx}" y="{ty}" width="{sum(cw)}" height="{rh * 6}" fill="none" stroke="#000" stroke-width="{THICK}"/>')
    for i in range(1, 6): s.line((tx, ty + i * rh), (tx + sum(cw), ty + i * rh))
    s.line((tx + cw[0], ty), (tx + cw[0], ty + 6 * rh)); s.line((tx + cw[0] + cw[1], ty), (tx + cw[0] + cw[1], ty + 6 * rh))
    for j, h in enumerate(('', 'DIMENSION', table_head)):
        s.text(tx + sum(cw[:j]) + 1.5, ty + rh - 2.2, h, size=4.2, anchor='start', weight='bold')
    for i, (letter, key, desc, unit) in enumerate(LETTERS, start=1):
        yy = ty + (i + 1) * rh - 2.2
        s.text(tx + 1.5, yy, letter, size=4.6, anchor='start', weight='bold')
        s.text(tx + cw[0] + 1.5, yy, desc.upper(), size=4.2, anchor='start')
        s.text(tx + cw[0] + cw[1] + 1.5, yy, table_vals[key], size=4.6, anchor='start')

    # ---------------- notes and title block ----------------
    s.notes(320, 30, ['1. INTERPRET PER ASME Y14.5-2018.',
                      f'2. MATERIAL: {MATERIALS[SPEC["material"]]}.',
                      '3. VERTICAL CENTERLINE IS THE TANK AXIS. BOTH',
                      '\u00a0\u00a0\u00a0\u00a0PORT AXES LIE IN SECTION PLANE A-A.',
                      '4. WALL THICKNESS A THROUGHOUT. BOTH PORT',
                      '\u00a0\u00a0\u00a0\u00a0ENDS ARE OPEN.',
                      '5. PORT THREADS MATCH McMASTER-CARR 5350K32',
                      '\u00a0\u00a0\u00a0\u00a0SEATED WITH ITS HEX ON THE PORT END.',
                      '6. VIEWS ARE DRAWN AT THE BASE VALUES.',
                      '\u00a0\u00a0\u00a0\u00a0PROPORTIONS CHANGE WITH THE VALUES IN',
                      '\u00a0\u00a0\u00a0\u00a0THE TABLE. DO NOT SCALE THIS DRAWING.'] + title_note, size=4.6)
    s.title_block('TANK', 'ME1670 A1', 'M. JACOBSON  DEC 2026', scale='1.5:1')
    s.save(out, name, 'A1 Tank exam drawing')


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    if '--variants' not in sys.argv:
        draw(out, 'Tank_Exam_Base', {l: l for l, *_ in LETTERS} | {'A': 'A'}, 'BASE',
             {k: fmt(BASE[k], u) for _, k, _, u in LETTERS}, [])
        return
    rows = list(csv.DictReader(open(os.path.join(HERE, 'sweep.csv'))))
    for r in rows:
        vals = {k: fmt(r[k], u) for _, k, _, u in LETTERS}
        draw(out, f"Tank_Exam_{r['item']}_{int(r['variant']):02d}", {l: vals[k] for l, k, _, _ in LETTERS}, 'VALUE',
             vals, [f"7. VARIANT {r['item']}-{int(r['variant']):02d}."])


if __name__ == '__main__':
    main()

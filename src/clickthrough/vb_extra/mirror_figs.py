"""V-Block Feature 3 and 5 intro figures: the plan-style picture (red copy of the cut) with the mirror plane shown."""
import re, sys
src = open(sys.argv[1]).read()
src = src[:src.index('rows = []')]          # definitions only from src/a1_vblock/pages/vblock/stages.py
src = src.replace("os.makedirs('images', exist_ok=True)", '')
ns = {}; exec(src, ns)
def fig(P, tool, plane, label, out, top=False):
    W, H, sc = 480, 210, 1.25
    pts = [ns['proj']((x, y, z)) for x, y in P + [p for T in tool for p in T] for z in (-56, 56)] + [ns['proj'](p) for p in plane]
    x0 = min(a for a, b in pts); x1 = max(a for a, b in pts) + 80/sc; y0 = min(b for a, b in pts); y1 = max(b for a, b in pts)
    ox = W/2 - (x0+x1)/2*sc; oy = H/2 - (y0+y1)/2*sc
    o = ns['svg_prism'](P, ox, oy, sc, tool)
    pr = lambda p: (ox + ns['proj'](p)[0]*sc, oy + ns['proj'](p)[1]*sc)
    q = [pr(p) for p in plane]
    o.append("<polygon points='%s' fill='#3a7bd5' fill-opacity='0.16' stroke='#3a7bd5' stroke-width='1.4' stroke-dasharray='6 3'/>" % ' '.join(f'{x:.1f},{y:.1f}' for x, y in q))
    lx, ly = min(q, key=lambda p: p[1]) if top else max(q, key=lambda p: p[0])
    o.append(ns['text'](lx + 6, ly + 5, label, 15, '#1f5fbf', 'bold'))
    svg = f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}'><rect width='{W}' height='{H}' fill='white'/>" + ''.join(o) + '</svg>'
    ns['png'](svg, out)
o = ns['outline']
fig(o(1, 0, 0, 0), [ns['mirY'](ns['VTOOL'])], [(-42, 0, -60), (42, 0, -60), (42, 0, 60), (-42, 0, 60)], 'Top Plane', 'vb_pic_3m.png')
fig(o(1, 1, 1, 0), [ns['mirX'](ns['NTOOL'])], [(0, -42, -60), (0, 42, -60), (0, 42, 60), (0, -42, 60)], 'Right Plane', 'vb_pic_5m.png', top=True)

"""Build a single review page showing every Individual Project page as students will see it (Dec 4, 2026).

Usage: python3 preview.py <out.html> <figure dir from figs.py>
Links between the pages jump within the preview. Content carried over from Canvas
(hero GIFs, the Inspiration list, the drawing tutorial embed, past report examples, the existing
detailed drawing practices) shows as a gray note, since it is unchanged."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spec, figs, base64
from render import render, source
FIGDIR = sys.argv[2]

KEPT = {
    'intro_hero': 'Latch mechanism GIF and its Printables credit, kept from the current page.',
    'intro_inspiration': 'Inspiration section (507 Mechanical Movements, Mechanical Design Sourcebook, Printables links), kept from the current page.',
    'drawing_tutorial': 'Basic Drawing Creation Tutorial (embedded activity), kept from the current drawing assignment.',
    'report_examples': 'Links to the four past example reports, kept from the current report assignment.',
}
def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

def resolve(kind, arg):
    if kind in ('page', 'assign'): return '#' + slug(arg)
    if kind == 'file': return '#file'
    if kind == 'block': return f'<div class="kept">{html.escape(KEPT[arg])}</div>'
    if kind == 'fig':
        b = base64.b64encode(open(os.path.join(FIGDIR, arg + '.png'), 'rb').read()).decode()
        return f'<p><img src="data:image/png;base64,{b}" alt="{html.escape(figs.alt(arg))}" style="max-width:100%;height:auto" width="{figs.width(arg)}"></p>'

def due(a):
    m, d = int(a['day'][5:7]), int(a['day'][8:10])
    return f'{m}/{d} at 11:59 pm'

docs = []
seen = {}
for t, _, src, kind in spec.PAGES:
    if kind.startswith('swap:'):
        seen[t] = ('<div class="kept">Slider crank animation, kept.</div>' + render(source(src), resolve)
                   + '<div class="kept">Replaces the old tree image and its text version. Steps 1 to 3 follow, unchanged.</div>')
        continue
    if kind == 'replace': body = render(source(src), resolve)
    elif kind.startswith('before:'):
        body = (seen.pop(t, '') + render(source(src), resolve) + '<div class="kept">Going forward and Remember! sections follow, unchanged.</div>')
    else:
        body = (render(source(src[0]), resolve) + '<h2>Detailed Practices</h2><div class="kept">The existing detailed practices '
                '(Dimension Fully through SolidWorks Clean-Up Before You Export) follow here, unchanged.</div>'
                + ''.join(render(source(t), resolve) for t in src[1:]))
    docs.append((t, 'Page', '', body))
order = ['Individual Project: Start Here']
for a in spec.ASSIGNMENTS:
    meta = f'<b>Points</b> {a["points"]:g} &nbsp; <b>Due</b> {due(a)} &nbsp; <b>Submitting</b> file upload ({a["ext"]})'
    if a.get('peer_review'):
        meta += ' &nbsp; <b>Peer review</b> 1 named classmate in your section, due 3/23'
    docs.append((a['title'], 'Assignment', meta, render(source(a['page']), resolve, a)))
docs = [d for d in docs if d[0] == order[0]] + [d for d in docs if d[1] == 'Assignment'] + [d for d in docs if d[1] == 'Page' and d[0] != order[0]]

nav = ''.join(f'<a href="#{slug(t)}"><span>{k}</span>{html.escape(t)}</a>' for t, k, _, _ in docs)
secs = ''.join(f'<section id="{slug(t)}"><div class="kind">{k}</div><h1>{html.escape(t)}</h1>'
               + (f'<div class="meta">{m}</div>' if m else '') + f'<div class="body">{b}</div></section>' for t, k, m, b in docs)
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>ME1670 Individual Project pages (draft)</title>
<style>
:root {{ --ink:#2d3b45; --muted:#6b7780; --line:#c7cdd1; --link:#0770a3; --bg:#f5f5f5; --gold:#b3a369; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; font:16px/1.5 Lato, "Helvetica Neue", Arial, sans-serif; color:var(--ink); background:var(--bg); }}
nav {{ position:fixed; top:0; left:0; bottom:0; width:280px; overflow:auto; background:#fff; border-right:1px solid var(--line); padding:20px 12px; }}
nav .title {{ font-weight:700; margin:0 8px 4px; }} nav .sub {{ color:var(--muted); font-size:13px; margin:0 8px 16px; }}
nav a {{ display:block; padding:8px; border-radius:6px; color:var(--ink); text-decoration:none; font-size:14px; }}
nav a:hover {{ background:#eef4f8; }} nav a span {{ display:block; font-size:11px; color:var(--muted); text-transform:uppercase; letter-spacing:.04em; }}
main {{ margin-left:280px; padding:24px; }}
section {{ max-width:960px; margin:0 auto 40px; background:#fff; border:1px solid var(--line); border-radius:8px; padding:28px 36px; }}
.kind {{ color:var(--muted); font-size:12px; text-transform:uppercase; letter-spacing:.06em; }}
h1 {{ font-size:28px; font-weight:400; margin:4px 0 12px; }}
h2 {{ font-size:22px; font-weight:400; margin:28px 0 8px; border-bottom:1px solid var(--line); padding-bottom:4px; }}
h3 {{ font-size:18px; margin:20px 0 6px; }}
.meta {{ border-top:1px solid var(--line); border-bottom:1px solid var(--line); padding:8px 0; margin-bottom:12px; font-size:14px; }}
a {{ color:var(--link); }}
table {{ border-collapse:collapse; width:100%; margin:8px 0; font-size:15px; }} td, th {{ border:1px solid var(--line); padding:6px 8px; vertical-align:top; }}
th {{ background:#f2f4f5; }}
pre {{ background:#f7f7f7; border:1px solid var(--line); padding:10px; white-space:pre-wrap; font-size:14px; }}
.kept {{ background:#eef0f1; border:1px dashed #9aa5ad; color:var(--muted); padding:10px 12px; border-radius:6px; margin:10px 0; font-size:14px; }}
@media (max-width:800px) {{ nav {{ position:static; width:auto; border-right:0; }} main {{ margin-left:0; padding:8px; }} section {{ padding:18px; }} }}
</style></head><body>
<nav><div class="title">ME1670 Individual Project</div><div class="sub">Spring 2027 draft pages for review. Gray boxes are content kept from Canvas.</div>{nav}</nav>
<main>{secs}</main></body></html>'''
open(sys.argv[1], 'w', encoding='utf-8').write(page)
print('preview written:', sys.argv[1], len(docs), 'pages')

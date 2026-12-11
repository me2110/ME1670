"""v4 step: the new SolidWorks tutorials become click-through players hosted on GitHub Pages (Dec 9, 2026).

Each tutorial page in src/clickthrough/site.json keeps its title, module item and settings. Its body becomes an
iframe to the hosted player plus an "Open the tutorial in its own tab" link. The players themselves live in the
public Pages repo (me2110/me1670-tutorials, branch spring-2027) and are updated there, not in the package
(v4 plan, decision 7). The old feature-box body is replaced; its images stay in Course Files.
The A1 Yoke and QS Coilover 2: Preload Nut joined the list on Dec 10.

Usage: python3 s21_clickthrough_pages.py <unzipped baseline export> <figure dir>"""
import os, sys, json, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cclib import Course, rd, wr

X = sys.argv[1]
SITE = json.load(open(os.path.join(os.path.dirname(HERE), 'clickthrough', 'site.json')))
H = 900
c = Course(X)
for t in SITE['tutorials']:
    if t.get('canvas'): continue   # the page is made by its own step (QS Coilover: Spring, s23)
    url = SITE['base'] + t['path']
    page = c.page_file(t['page'])
    s = rd(page)
    assert url not in s, 'already applied: ' + t['page']
    a, b = s.index('<body>') + 6, s.rindex('</body>')
    title = html.escape(t['title'])
    body = (f'\n<p><iframe style="width: 100%; min-width: 320px; height: {H}px; border: 0;" title="{title} click-through tutorial" '
            f'src="{url}" width="100%" height="{H}" allowfullscreen="allowfullscreen"></iframe></p>\n'
            f'<p><a href="{url}" target="_blank" rel="noopener">Open the tutorial in its own tab</a></p>\n')
    for ch in ('—', '–'): assert ch not in body
    wr(page, s[:a] + body + s[b:])
    print('click-through:', t['page'], '->', url)

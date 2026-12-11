"""v4 step: QS Coilover: Spring joins the Quick Start (Dec 10, 2026). It was written Nov 30 but dropped from the
build by mistake. The page is a click-through player hosted on GitHub Pages, like the other new tutorials (s21):
an iframe plus an "Open the tutorial in its own tab" link. It sits after the Rod End and before the Assembly,
which inserts the Spring and uses its Preloaded configuration. View requirement, matching the other parts.

Usage: python3 s23_qs_spring_page.py <unzipped baseline export> <figure dir>"""
import os, sys, json, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cclib import Course, rd, wr, gid, esc

X = sys.argv[1]
c = Course(X)
QS = 'SolidWorks Quick Start: Coilover Build'
SITE = json.load(open(os.path.join(os.path.dirname(HERE), 'clickthrough', 'site.json')))
t = next(t for t in SITE['tutorials'] if t['key'] == 'me1670-qs-spring')
url, title, H = SITE['base'] + t['path'], t['page'], 900
assert not any(i['title'] == title for i in c.items(QS)), 'already applied: ' + title
body = (f'\n<p><iframe style="width: 100%; min-width: 320px; height: {H}px; border: 0;" title="{html.escape(t["title"])} click-through tutorial" '
        f'src="{url}" width="100%" height="{H}" allowfullscreen="allowfullscreen"></iframe></p>\n'
        f'<p><a href="{url}" target="_blank" rel="noopener">Open the tutorial in its own tab</a></p>\n')
for ch in ('—', '–'): assert ch not in body
pid = gid(); slug = 'qs-coilover-spring'
wr(os.path.join(X, 'wiki_content', slug + '.html'),
   f'<html>\n<head>\n<meta http-equiv="Content-Type" content="text/html; charset=utf-8"/>\n<title>{esc(title)}</title>\n'
   f'<meta name="identifier" content="{pid}"/>\n<meta name="editing_roles" content="teachers"/>\n'
   f'<meta name="workflow_state" content="active"/>\n<meta name="editor_type" content="rce"/>\n</head>\n<body>{body}</body>\n</html>\n')
c.add_resource(f'    <resource identifier="{pid}" type="webcontent" href="wiki_content/{slug}.html">\n'
               f'      <file href="wiki_content/{slug}.html"/>\n    </resource>\n')
c.insert_item(QS, c.item_xml('WikiPage', title, pid), after_title='QS Coilover: Rod End')
c.set_requirement(QS, title, 'must_view')
c.save()
print('page:', title, '->', url)

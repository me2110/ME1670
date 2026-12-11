"""v4 step: Identifying the Seven Basic Features gets the interactive explainer (Dec 11, 2026).

The explainer is hosted with the click-through tutorials on GitHub Pages (me2110/me1670-tutorials, branch spring-2027,
path basic-features/), master copy in src/basic_features/. It goes in an iframe right after the page's intro
paragraph, with an "Open the explainer in its own tab" link, the same way s21 embeds the players. The seven still
strips stay below it as the static and screen reader version.

Usage: python3 s24_basic_features_explainer.py <unzipped baseline export> <figure dir>"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cclib import Course, rd, wr

X = sys.argv[1]
SITE = json.load(open(os.path.join(os.path.dirname(HERE), 'clickthrough', 'site.json')))
url, H = SITE['base'] + 'basic-features/', 900
c = Course(X)
page = c.page_file('Identifying the Seven Basic Features')
s = rd(page)
assert url not in s, 'already applied'
a = s.index('</p>', s.index('<body>')) + 4   # after the intro paragraph
block = (f'\n<p><iframe style="width: 100%; min-width: 320px; height: {H}px; border: 0;" title="Seven basic features interactive explainer" '
         f'src="{url}" width="100%" height="{H}" allowfullscreen="allowfullscreen"></iframe></p>\n'
         f'<p><a href="{url}" target="_blank" rel="noopener">Open the explainer in its own tab</a></p>\n'
         '<p>The same seven features as still figures:</p>\n')
for ch in ('—', '–'): assert ch not in block
wr(page, s[:a] + block + s[a:])
print('basic features explainer ->', url)

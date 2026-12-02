"""Add the QS Coilover: Assembly page to the Spring 2027 build (Dec 1, 2026).

Usage: python3 patch_asm.py <unzipped export dir> <out.imscc> [--no-zip]
Run LAST, on the same unzipped export folder, after patch_icons.py. The page already carries its
library icons, so patch_icons must not touch it. Refuses to run twice.
Input next to it: qs-coilover-assembly/ (canvas_body.html, images/), copied from the Dropbox build folder
Canvas Build/qs-coilover-assembly/.
What it does:
  1. Copies qsasm_* images into web_resources/QS Coilover/Assembly/images and swi_* icons into
     web_resources/SW Icons/ (an icon already there is reused), and lists the new files in the manifest.
  2. Writes wiki_content/qs-coilover-assembly.html (unpublished) with FILEBASE image links, and points
     the Dos and Don'ts link at SolidWorks Assembly Dos and Don'ts as a $WIKI_REFERENCE$ link.
  3. Puts the page in the module right after the QS Coilover Rod End item (module_meta.xml) and renumbers.
  4. Checks links, alt text and dashes, then zips."""
import os, re, sys, shutil, uuid, html, zipfile, glob
X, OUT = sys.argv[1], sys.argv[2]
ZIP = '--no-zip' not in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'qs-coilover-assembly')
WR = os.path.join(X, 'web_resources'); WC = os.path.join(X, 'wiki_content')
FB = '$IMS-CC-FILEBASE$/'
FOLDER = 'QS Coilover/Assembly'; ICONS = 'SW Icons'
TITLE = 'QS Coilover: Assembly'; SLUG = 'qs-coilover-assembly'
DD_TITLE = "SolidWorks Assembly Dos and Don'ts"
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
def gid(): return 'g' + uuid.uuid4().hex
def title_of(f):
    m = re.search(r'<title>(.*?)</title>', rd(f), re.S); return html.unescape(m.group(1)).strip() if m else ''
page_path = os.path.join(WC, SLUG + '.html')
assert not os.path.exists(page_path), 'already patched'

# 1. files
new_files = []
d1 = os.path.join(WR, FOLDER, 'images'); os.makedirs(d1, exist_ok=True)
d2 = os.path.join(WR, ICONS); os.makedirs(d2, exist_ok=True)
imgs = sorted(os.listdir(os.path.join(SRC, 'images')))
for f in imgs:
    s = os.path.join(SRC, 'images', f)
    if f.startswith('swi_'):
        if not os.path.exists(os.path.join(d2, f)):
            shutil.copy(s, d2); new_files.append(f'web_resources/{ICONS}/{f}')
    else:
        assert f.startswith('qsasm_'), f
        assert not os.path.exists(os.path.join(d1, f)), f'name clash {f}'
        shutil.copy(s, d1); new_files.append(f'web_resources/{FOLDER}/images/{f}')

# 2. page
dd = [f for f in glob.glob(os.path.join(WC, '*.html')) if title_of(f) == DD_TITLE]
assert len(dd) == 1, 'Assembly Dos and Don\'ts page not found'
dd_slug = os.path.splitext(os.path.basename(dd[0]))[0]
body = rd(os.path.join(SRC, 'canvas_body.html'))
body = re.sub(r'href="/courses/\d+/pages/[^"]*dos-and-donts[^"]*"', f'href="$WIKI_REFERENCE$/pages/{dd_slug}"', body)
def link(m):
    f = m.group(1)
    p = f'{ICONS}/{f}' if f.startswith('swi_') else f'{FOLDER}/images/{f}'
    return f'src="{FB}{p.replace(" ", "%20")}"'
body = re.sub(r'src="images/([^"]+)"', link, body)
pid = gid()
wr(page_path, f'''<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<title>{TITLE}</title>
<meta name="identifier" content="{pid}">
<meta name="editing_roles" content="teachers">
<meta name="workflow_state" content="unpublished">
</head>
<body>
{body}
</body>
</html>''')

# 3. module item after the Rod End tutorial
mm = os.path.join(X, 'course_settings', 'module_meta.xml'); s = rd(mm)
items = list(re.finditer(r'<item identifier="[^"]+">.*?</item>', s, re.S))
def _t(m):
    t = re.search(r'<title>(.*?)</title>', m.group(0), re.S); return html.unescape(t.group(1)).strip() if t else ''
hit = [m for m in items if _t(m).startswith('QS Coilover') and 'Rod End' in _t(m)]
assert len(hit) == 1, f'Rod End module item: {[ _t(m) for m in hit ]}'
h = hit[0]; item = h.group(0)
mod = [m for m in re.finditer(r'<module identifier="[^"]+">.*?</module>', s, re.S) if m.start() < h.start() < m.end()][0]
new = re.sub(r'identifier="[^"]+"', f'identifier="{gid()}"', item, count=1)
new = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', new, flags=re.S)
new = re.sub(r'<identifierref>.*?</identifierref>', f'<identifierref>{pid}</identifierref>', new, flags=re.S)
new = re.sub(r'<workflow_state>.*?</workflow_state>', '<workflow_state>unpublished</workflow_state>', new, flags=re.S)
assert 'WikiPage' in new, 'Rod End item is not a WikiPage item'
block = mod.group(0).replace(item, item + '\n    ' + new, 1)
pos = iter(range(1, 1000))
block = re.sub(r'(<item identifier="[^"]+">.*?<position>)\d+(</position>)', lambda m: m.group(1) + str(next(pos)) + m.group(2), block, flags=re.S)
wr(mm, s[:mod.start()] + block + s[mod.end():])

# manifest
p = os.path.join(X, 'imsmanifest.xml'); m = rd(p)
res = [(pid, f'wiki_content/{SLUG}.html')] + [(gid(), f) for f in new_files]
add = ''.join(f'    <resource type="webcontent" identifier="{i}" href="{html.escape(f)}">\n      <file href="{html.escape(f)}"/>\n    </resource>\n' for i, f in res)
assert m.count('</resources>') == 1
wr(p, m.replace('</resources>', add + '  </resources>'))

# 4. checks
t = rd(page_path)
bad = [r for r in re.findall(r'\$IMS-CC-FILEBASE\$/([^"?#]+)', t) if not os.path.exists(os.path.join(WR, r.replace('%20', ' ')))]
assert '—' not in t and '–' not in t, 'dash'
for im in re.findall(r'<img[^>]*>', t): assert 'alt="' in im, 'missing alt'
assert 'images/' not in re.sub(r'\$IMS-CC-FILEBASE\$/[^"]+', '', t), 'relative image link left'
print('page', TITLE, '| images', len(imgs), '| new files', len(new_files) + 1, '| unresolved links', len(bad), '| D&D slug', dd_slug)
for b in bad[:20]: print('  ', b)
if ZIP:
    if os.path.exists(OUT): os.remove(OUT)
    with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(X):
            for fn in files:
                full = os.path.join(root, fn); z.write(full, os.path.relpath(full, X))
    print('wrote', OUT, os.path.getsize(OUT) // 1024 // 1024, 'MB')

"""Add the Introduction to Mates page to the Spring 2027 build (Nov 30, 2026).

Usage: python3 patch_mates.py <unzipped export dir> <out.imscc> [--no-zip]
Run on the same unzipped export folder as the other steps, after patch_export.py and before patch_icons.py
(patch_icons then puts mate icons on the page like any other wiki page). Refuses to run twice.
Inputs next to it: mates_intro/canvas_body.html and mates_intro/images/mates_*.png (15 figures).
What it does:
  1. Copies the figures into web_resources/Intro to Mates/images and lists them in the manifest.
  2. Writes wiki_content/introduction-to-mates.html (unpublished) with FILEBASE image links, and lists it.
  3. Puts the page in the module that holds SolidWorks Assembly Dos and Don'ts, right before that item
     (module_meta.xml), and renumbers the positions in that module.
  4. Adds a pointer to the new page at the top of the Assembly Dos and Don'ts page.
  5. Checks links, alt text and dashes, then zips."""
import os, re, sys, shutil, uuid, html, zipfile, glob
X, OUT = sys.argv[1], sys.argv[2]
ZIP = '--no-zip' not in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'mates_intro')
WR = os.path.join(X, 'web_resources'); WC = os.path.join(X, 'wiki_content')
FB = '$IMS-CC-FILEBASE$/'
FOLDER = 'Intro to Mates'
TITLE = 'Introduction to Mates'
SLUG = 'introduction-to-mates'
ASM_TITLE = "SolidWorks Assembly Dos and Don'ts"
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
def gid(): return 'g' + uuid.uuid4().hex
def sub1(s, old, new, label):
    n = s.count(old); assert n == 1, f'{label}: found {n} times'
    return s.replace(old, new)

page_path = os.path.join(WC, SLUG + '.html')
assert not os.path.exists(page_path), 'already patched'

# 1. images
dst = os.path.join(WR, FOLDER, 'images'); os.makedirs(dst)
new_files = []
for f in sorted(glob.glob(os.path.join(SRC, 'images', 'mates_*.png'))):
    shutil.copy(f, dst); new_files.append(f'web_resources/{FOLDER}/images/{os.path.basename(f)}')
assert len(new_files) == 15, len(new_files)

# 2. page. The Assembly page is found by its title, so its file name does not matter.
asm_file = None
for f in glob.glob(os.path.join(WC, '*.html')):
    m = re.search(r'<title>(.*?)</title>', rd(f), re.S)
    if m and html.unescape(m.group(1)).strip() == ASM_TITLE: asm_file = f
assert asm_file, 'Assembly Dos and Don\'ts page not found'
asm_slug = os.path.splitext(os.path.basename(asm_file))[0]
body = rd(os.path.join(SRC, 'canvas_body.html'))
body = body.replace('pages/solidworks-assembly-dos-and-donts', f'pages/{asm_slug}')
body = re.sub(r'src="images/([^"]+)"', lambda m: f'src="{FB}{(FOLDER + "/images/" + m.group(1)).replace(" ", "%20")}"', body)
pid = gid()
doc = f'''<html>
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
</html>'''
wr(page_path, doc)

# 3. module item, right before the Assembly Dos and Don'ts item
mm = os.path.join(X, 'course_settings', 'module_meta.xml'); s = rd(mm)
items = list(re.finditer(r'<item identifier="[^"]+">.*?</item>', s, re.S))
def _t(m):
    t = re.search(r'<title>(.*?)</title>', m.group(0), re.S)
    return html.unescape(t.group(1)).strip() if t else ''
hit = [m for m in items if _t(m) == ASM_TITLE]
assert len(hit) == 1, f'module item for Assembly page: {len(hit)}'
h = hit[0]
mod = [m for m in re.finditer(r'<module identifier="[^"]+">.*?</module>', s, re.S) if m.start() < h.start() < m.end()]
assert len(mod) == 1
mod = mod[0]
item = h.group(0)
new = re.sub(r'identifier="[^"]+"', f'identifier="{gid()}"', item, count=1)
new = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', new, flags=re.S)
new = re.sub(r'<identifierref>.*?</identifierref>', f'<identifierref>{pid}</identifierref>', new, flags=re.S)
new = re.sub(r'<workflow_state>.*?</workflow_state>', '<workflow_state>unpublished</workflow_state>', new, flags=re.S)
assert 'WikiPage' in new, 'Assembly item is not a WikiPage item'
block = mod.group(0)
block = block.replace(item, new + '\n    ' + item, 1)
# renumber positions of the items in this module
pos = iter(range(1, 1000))
block = re.sub(r'(<item identifier="[^"]+">.*?<position>)\d+(</position>)', lambda m: m.group(1) + str(next(pos)) + m.group(2), block, flags=re.S)
s = s[:mod.start()] + block + s[mod.end():]
wr(mm, s)

# 4. pointer on the Assembly page
a = rd(asm_file)
ptr = (f'<p><strong>New to mates?</strong> Start with <a href="$WIKI_REFERENCE$/pages/{SLUG}">{TITLE}</a>, '
       'which shows what each mate removes and how to pick faces well.</p>\n')
k = a.index('<p>An assembly is a second layer of design intent.')
a = a[:k] + ptr + a[k:]
wr(asm_file, a)

# 5. manifest
p = os.path.join(X, 'imsmanifest.xml'); m = rd(p)
res = [(pid, f'wiki_content/{SLUG}.html')] + [(gid(), f) for f in new_files]
add = ''.join(f'    <resource type="webcontent" identifier="{i}" href="{html.escape(f)}">\n      <file href="{html.escape(f)}"/>\n    </resource>\n' for i, f in res)
m = sub1(m, '</resources>', add + '  </resources>', 'manifest')
wr(p, m)

# checks
bad = []
for f in glob.glob(os.path.join(WC, '*.html')):
    t = rd(f)
    for r in re.findall(r'\$IMS-CC-FILEBASE\$/([^"?#]+)', t):
        if not os.path.exists(os.path.join(WR, r.replace('%20', ' '))): bad.append((os.path.basename(f), r))
for f in (page_path, asm_file):
    t = rd(f); assert '—' not in t and '–' not in t, f'dash in {f}'
    for im in re.findall(r'<img[^>]*>', t): assert 'alt="' in im, f'missing alt in {f}'
assert len(set(os.path.basename(f) for f in new_files)) == 15
print('new files', len(new_files) + 1, '| unresolved links', len(bad), '| asm slug', asm_slug)
for b in bad[:20]: print('  ', b)
if ZIP:
    if os.path.exists(OUT): os.remove(OUT)
    with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(X):
            for fn in files:
                full = os.path.join(root, fn); z.write(full, os.path.relpath(full, X))
    print('wrote', OUT, os.path.getsize(OUT) // 1024 // 1024, 'MB')

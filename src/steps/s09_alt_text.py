"""v6 step: alt text for SolidWorks icons and filename alts (Dec 4, 2026).

Usage: python3 s09_alt_text.py <unzipped course dir> [figure dir, unused]

The accessibility checker flags images whose alt text is empty but that are not marked decorative.
Every inline SolidWorks icon (Files folder "SW Icons", placed by patch_icons and the page builders)
had alt="". This step gives each one the tool's name from src/SW_Icon_Library_Index.md, so the
icon library is the single source: "Fillet icon", "Coincident mate icon", "Coincident relation icon".
Images already marked decorative (role="presentation") are left alone.
It also replaces alt text that is only a file name, from the alt text registers.
Runs on every page, assignment, quiz and the syllabus, after all other content steps."""
import os, re, sys, html
from urllib.parse import unquote
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from cclib import rd, wr

X = sys.argv[1]
idx = rd(os.path.join(SRC, 'SW_Icon_Library_Index.md'))
NAMES = {k: n.strip() for n, k in re.findall(r'([^,`\n|]+?)\s*`([a-z0-9_]+__[a-z0-9_]+)`', idx)}
KIND = {'mates': 'mate', 'relations': 'relation'}

def icon_alt(key):
    tb = key.split('__')[0]
    return f"{NAMES[key]} {KIND[tb] + ' ' if tb in KIND else ''}icon"

# alt text that is only a file name, replaced from ME1670_Alt_Text_Register.md and the page plans
FILENAME_ALTS = {
    'Parametric CAD Process Flowchart.png': 'Parametric CAD Flowchart by Marty Jacobson, with the Systematic Sketch Simplification Strategy as a side panel.',
    'nut_overlap_regions.png': 'Two panels. Left, a sketch with two overlapping circles forms three regions and the Contour Select tool offers each one, so it is unclear which becomes the solid. Right, two concentric circles form one ring region, which is unambiguous.',
}

counts = {'icons': 0, 'filename': 0}
missing = set()
def fix_tag(tag, escaped):
    if 'role="presentation"' in tag or "role=&quot;presentation&quot;" in tag: return tag
    q = '&quot;' if escaped else '"'
    m = re.search(rf'src={q}([^"&]*?)(?:\?[^"]*)?{q}', tag) if not escaped else re.search(r'src=&quot;(.*?)&quot;', tag)
    if not m: return tag
    src = unquote(m.group(1)); name = src.split('/')[-1].split('?')[0]
    am = re.search(rf'alt={q}(.*?){q}', tag)
    alt = am.group(1) if am else None
    new = None
    if name.startswith('swi_') and (alt is None or alt.strip() == ''):
        key = name[4:-4]
        if key not in NAMES: missing.add(key); return tag
        new = icon_alt(key); counts['icons'] += 1
    elif alt and alt.strip() in FILENAME_ALTS:
        new = FILENAME_ALTS[alt.strip()]; counts['filename'] += 1
    if new is None: return tag
    val = html.escape(new, quote=True)
    if escaped: val = html.escape(val, quote=False)
    if am: return tag[:am.start()] + f'alt={q}{val}{q}' + tag[am.end():]
    return tag.replace('<img', f'<img alt={q}{val}{q}', 1) if not escaped else tag.replace('&lt;img', f'&lt;img alt={q}{val}{q}', 1)

for root, _, fs in os.walk(X):
    for f in fs:
        if not f.endswith(('.html', '.xml')): continue
        p = os.path.join(root, f); s = rd(p)
        n = re.sub(r'<img\b[^>]*>', lambda m: fix_tag(m.group(0), False), s)
        if f.endswith('.xml'):
            n = re.sub(r'&lt;img\b.*?&gt;', lambda m: fix_tag(m.group(0), True), n)
        if n != s: wr(p, n)

assert not missing, f'icons not in SW_Icon_Library_Index.md: {sorted(missing)}'
print(f"s09 done: alt text on {counts['icons']} SolidWorks icons, {counts['filename']} filename alts replaced")

"""Put SolidWorks toolbar icons next to every tool name in the SolidWorks tutorial pages (Nov 29, 2026).
Run AFTER patch_export.py and patch_layout.py, on the same unzipped export folder:

    python3 patch_icons.py <unzipped export dir> <out.imscc> [page.html ...] [--no-zip]

--no-zip patches the folder in place and skips the package, for when more steps follow.

Needs next to it: sw_icon_map.py and swicons/ (the PNG library built from SWX2016-Symbolwoerterbuch.xlsx).
Steps: 1 swaps old icon_*.png crops for library icons by alt text. 2 adds tool icons in step text, feature lines, notes
and Another Way tables (once per paragraph, never in headings, the navy bar or alt text). 2b adds sketch relation icons
and 2c mate icons on every wiki and assignment page where the word means the relation or the mate. 3 copies used icons
to web_resources/SW Icons and lists them. 4 checks links, dashes and alt text, writes icon_report.txt, zips.
Dec 1: pages matching ASSEMBLY_PAGE (now also 'mates') get mate icons, never relation icons, for capitalized names.
"""
import os, re, sys, uuid, html, zipfile, shutil, collections
from urllib.parse import unquote
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from sw_icon_map import SAFE, BOLD, NOT_TOOL_AFTER, PAGE_OVERRIDES, RELATIONS, HAND_DRAWING_PAGE, MATES, MATE_CAPITAL_ONLY, ASSEMBLY_PAGE, lookup

NOZIP = '--no-zip' in sys.argv; sys.argv = [a for a in sys.argv if a != '--no-zip']
X, OUT = sys.argv[1], sys.argv[2]
WR = os.path.join(X, 'web_resources'); WC = os.path.join(X, 'wiki_content')
LIB = os.path.join(HERE, 'swicons'); FOLDER = 'SW Icons'; DST = os.path.join(WR, FOLDER)
FB = '$IMS-CC-FILEBASE$/'
MARK = '<!-- sw icons, Nov 29 2026 -->'

def page_list():
    if len(sys.argv) > 3: return sys.argv[3:]
    out = []
    for f in sorted(os.listdir(WC)):
        if not f.endswith('.html'): continue
        t = open(os.path.join(WC, f), encoding='utf-8').read()
        if re.match(r'qs-coilover|.*dos-and-don|good-sketch-habits|engineering-drawing-best-practices', f) or re.search(r'/icon_[a-z0-9_]+\.png', t): out.append(f)
    return out

used = set(); report = collections.defaultdict(list)
def icon_tag(fn, alt=''):
    w, h = Image.open(os.path.join(LIB, fn)).size; used.add(fn)
    src = FB + (FOLDER + '/' + fn).replace(' ', '%20')
    return f'<img src="{src}" alt="{html.escape(alt, quote=True)}" width="{w}" height="{h}" style="vertical-align: middle; margin-right: 4px;" />'

def swap_old(body, page):
    def r(m):
        tag = m.group(0); alt = re.search(r'alt="([^"]*)"', tag)
        fn = lookup(html.unescape(alt.group(1))) if alt else None
        if not fn: report[page].append(f'LEFT old icon (no match): {tag[:120]}'); return tag
        report[page].append(f'swapped {re.search(r"icon_[a-z0-9_]+", tag).group(0)} -> {fn}')
        return icon_tag(fn, html.unescape(alt.group(1)))
    return re.sub(r'<img[^>]*?/icon_[a-z0-9_]+\.png"[^>]*>(?: (?=<strong))?', lambda m: r(re.match(r'<img[^>]*>', m.group(0))), body)

SAFE_RE = re.compile(r'(?<![\w/])(' + '|'.join(re.escape(k) for k in sorted(SAFE, key=len, reverse=True)) + r')s?(?![\w/])')
BOLD_RE = re.compile(r'^\s*(' + '|'.join(re.escape(k) for k in sorted(BOLD, key=len, reverse=True)) + r')(?=$|[\s.,:;)])')
MENU_RE = re.compile(r'(&gt;|>)\s*(' + '|'.join(re.escape(k) for k in sorted(list(SAFE) + list(BOLD), key=len, reverse=True)) + r')(?![\w/])')
BLOCK = {'p', 'li', 'td', 'th', 'div'}
SKIP = {'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'th', 'title', 'script', 'style'}
TOK = re.compile(r'(<!--.*?-->|<[^>]+>)', re.S)

def add_icons(body, page):
    SAFE = dict(globals()['SAFE']); SAFE.update(PAGE_OVERRIDES.get(page, {}))
    toks = TOK.split(body); out = []
    skip = 0; navy = []; block_used = [set()]
    last_img = False
    i = 0
    def ok_here(): return skip == 0 and not any(navy)
    while i < len(toks):
        t = toks[i]; i += 1
        if not t: continue
        if t.startswith('<!--'): out.append(t); continue
        if t.startswith('<'):
            m = re.match(r'<(/?)([a-zA-Z0-9]+)', t)
            if not m: out.append(t); continue
            close, tag = m.group(1) == '/', m.group(2).lower()
            if tag in SKIP: skip += -1 if close else 1
            if tag == 'td':
                if close: navy and navy.pop()
                else: navy.append('#003057' in t)
            if tag in BLOCK:
                if close: len(block_used) > 1 and block_used.pop()
                else: block_used.append(set())
            if tag == 'img':
                last_img = True
                src = re.search(r'src="[^"]*/(swi_[a-z0-9_]+\.png)"', t)
                if src: block_used[-1].add(src.group(1))
            elif tag == 'strong' and not close and ok_here():
                text = toks[i] if i < len(toks) else ''
                after = toks[i + 2] if i + 2 < len(toks) else ''
                m2 = BOLD_RE.match(html.unescape(text)) or (SAFE_RE.match(html.unescape(text).lstrip()))
                if m2:
                    name = m2.group(1); fn = SAFE.get(name) or BOLD.get(name)
                    nxt = re.sub(r'<[^>]+>', '', after + ''.join(toks[i + 3:i + 5]))
                    rest = html.unescape(text)[m2.end():] + nxt
                    bad = rest.strip().split(' ')[0].strip('.,:;') in NOT_TOOL_AFTER
                    if not last_img and not bad and fn not in block_used[-1]:
                        out.append(icon_tag(fn)); block_used[-1].add(fn); report[page].append(f'+ {name} (bold)')
                    elif last_img: block_used[-1].add(fn)
                out.append(t); continue
            elif not (tag in ('strong', 'em', 'b', 'span') and not close): last_img = False
            out.append(t); continue
        if not ok_here() or not t.strip():
            out.append(t); continue
        inside_strong = bool(out) and re.match(r'<strong', out[-1] or '')
        def sub(m):
            name = m.group(m.lastindex); fn = SAFE.get(name) or BOLD.get(name)
            pre = t[:m.start()]
            if fn in block_used[-1]: return m.group(0)
            if inside_strong and not pre.strip(): return m.group(0)
            if not pre.strip() and last_img: block_used[-1].add(fn); return m.group(0)
            block_used[-1].add(fn); report[page].append(f'+ {name} (text)')
            if m.lastindex == 2: return m.group(1) + ' ' + icon_tag(fn) + name
            return icon_tag(fn) + m.group(0)
        t2 = MENU_RE.sub(sub, t)
        t2 = SAFE_RE.sub(sub, t2) if '<img' not in t2 else re.sub(r'([^<]+)(?=<img|$)', lambda mm: SAFE_RE.sub(sub, mm.group(1)), t2)
        out.append(t2); last_img = False
    return ''.join(out)

REL_RE = re.compile(r'\b(' + '|'.join(sorted(RELATIONS, key=len, reverse=True)) + r')\b', re.I)
def _sentence(plain, k):
    a = max(plain.rfind('. ', 0, k), plain.rfind('? ', 0, k), plain.rfind('! ', 0, k), plain.rfind('\n', 0, k))
    b = min([x for x in (plain.find('. ', k), plain.find('? ', k), plain.find('\n', k)) if x >= 0] or [len(plain)])
    return plain[a + 1:b + 1], k - (a + 1)
def add_relations(body, page):
    toks = TOK.split(body); out = []; skip = 0; navy = []; block_used = [set()]; in_strong = False
    hand = bool(re.match(HAND_DRAWING_PAGE, page))
    pos = []; plain = ''
    for t in toks:
        pos.append(len(plain)); plain += (' ' if t.startswith('<') and re.match(r'</?(p|li|td|th|div|h\d|br|tr)\b', t) and False else '')
        if t.startswith('<'):
            if re.match(r'</?(p|li|td|th|div|h\d|tr|br)\b', t): plain += '\n'
        else: plain += html.unescape(t)
    for i, t in enumerate(toks):
        if not t: continue
        if t.startswith('<!--'): out.append(t); continue
        if t.startswith('<'):
            m = re.match(r'<(/?)([a-zA-Z0-9]+)', t)
            if m:
                close, tag = m.group(1) == '/', m.group(2).lower()
                if tag in SKIP: skip += -1 if close else 1
                if tag == 'td':
                    if close: navy and navy.pop()
                    else: navy.append('#003057' in t)
                if tag in BLOCK:
                    if close: len(block_used) > 1 and block_used.pop()
                    else: block_used.append(set())
                if tag == 'strong': in_strong = not close
                if tag == 'img':
                    src = re.search(r'/(swi_relations__[a-z]+\.png)"', t)
                    if src: block_used[-1].add(src.group(1))
            out.append(t); continue
        if skip or any(navy) or not t.strip(): out.append(t); continue
        ut = html.unescape(t); base = pos[i]
        exact = in_strong and re.fullmatch(r'\s*(' + '|'.join(RELATIONS) + r')[.,:;]?\s*', ut, re.I)
        def sub(m):
            w = m.group(1); fn = RELATIONS[w.lower()]
            if fn in block_used[-1]: return m.group(0)
            sent, k = _sentence(plain, base + len(html.unescape(t[:m.start()])))
            if re.search(r'\bmat(e|es|ed|ing)\b', sent, re.I): return m.group(0)
            after = t[m.end():]; nxtword = re.match(r'\s*([A-Za-z]+)', after); nxt = nxtword.group(1) if nxtword else ''
            why = None
            if exact and w[0].isupper(): why = 'bold'
            elif re.match(r'\s+icon\b', after): why = 'icon'
            elif re.search(r'\brelation', sent, re.I) and not (nxt[:1].isupper()) and not in_strong: why = 'relation sentence'
            elif (not hand and not re.match(ASSEMBLY_PAGE, page) and w[0].isupper() and sent[:k].strip() and not nxt[:1].isupper() and not in_strong
                  and w.lower() in ('coincident', 'concentric', 'midpoint', 'tangent', 'collinear', 'coradial', 'perpendicular', 'parallel', 'horizontal', 'vertical', 'symmetric', 'equal')):
                why = 'capitalized'
            if not why: return m.group(0)
            block_used[-1].add(fn); report[page].append(f'+ relation {w} ({why}): ...{sent.strip()[:110]}')
            return icon_tag(fn) + w
        out.append(REL_RE.sub(sub, t))
    return ''.join(out)

MATE_RE = re.compile(r'(?<![\w-])(' + '|'.join(re.escape(k) for k in sorted(MATES, key=len, reverse=True)) + r')(?![\w-])', re.I)
def add_mates(body, page):
    toks = TOK.split(body); out = []; skip = 0; navy = []; block_used = [set()]; in_strong = False
    asm = bool(re.match(ASSEMBLY_PAGE, page)); hand = bool(re.match(HAND_DRAWING_PAGE, page))
    pos = []; plain = ''
    for t in toks:
        pos.append(len(plain))
        if t.startswith('<'):
            if re.match(r'</?(p|li|td|th|div|h\d|tr|br)\b', t): plain += '\n'
        else: plain += html.unescape(t)
    for i, t in enumerate(toks):
        if not t: continue
        if t.startswith('<!--'): out.append(t); continue
        if t.startswith('<'):
            m = re.match(r'<(/?)([a-zA-Z0-9]+)', t)
            if m:
                close, tag = m.group(1) == '/', m.group(2).lower()
                if tag in SKIP: skip += -1 if close else 1
                if tag == 'td':
                    if close: navy and navy.pop()
                    else: navy.append('#003057' in t)
                if tag in BLOCK:
                    if close: len(block_used) > 1 and block_used.pop()
                    else: block_used.append(set())
                if tag == 'strong': in_strong = not close
                if tag == 'img':
                    src = re.search(r'/(swi_mates__[a-z_]+\.png)"', t)
                    if src: block_used[-1].add(src.group(1))
            out.append(t); continue
        if skip or any(navy) or hand or not t.strip(): out.append(t); continue
        base = pos[i]
        def sub(m):
            w = m.group(1); key = w.lower(); fn = MATES[key]
            if fn in block_used[-1]: return m.group(0)
            if key in MATE_CAPITAL_ONLY and not w[0].isupper(): return m.group(0)
            if t[:m.start()].rstrip().endswith('<img') : return m.group(0)
            sent, k = _sentence(plain, base + len(html.unescape(t[:m.start()])))
            mate_sent = bool(re.search(r'\bmat(e|es|ed|ing)\b', sent, re.I))
            nxt = re.match(r'\s*([A-Za-z]+)', t[m.end():]); nxt = nxt.group(1) if nxt else ''
            if key in ('path', 'distance', 'angle') and not ((mate_sent or asm) and (nxt.lower() in ('mate', 'mates', 'and') or in_strong or t[m.end():m.end() + 1] == ',' or t[:m.start()].endswith('and '))):
                return m.group(0)
            why = None
            if mate_sent: why = 'mate sentence'
            elif asm and w[0].isupper() and (sent[:k].strip() or t[m.end():m.end() + 1] == ',') and not nxt[:1].isupper(): why = 'assembly page'
            if not why: return m.group(0)
            block_used[-1].add(fn); report[page].append(f'+ mate {w} ({why}): ...{sent.strip()[:110]}')
            return icon_tag(fn) + w
        out.append(MATE_RE.sub(sub, t))
    return ''.join(out)

pages = page_list()
done = [p for p in pages if MARK in open(os.path.join(WC, p), encoding='utf-8').read()]
if done: sys.exit(f'already has icons: {done}')
os.makedirs(DST, exist_ok=True)
dashes = {}; PAGE_PATH = {}
for page in pages:
    p = os.path.join(WC, page); s = open(p, encoding='utf-8').read(); dashes[page] = s.count('—') + s.count('–')
    a, b = s.index('<body>') + 6, s.rindex('</body>')
    body = add_icons(swap_old(s[a:b], page), page)
    open(p, 'w', encoding='utf-8').write(s[:a] + '\n' + MARK + body + s[b:])
    n = sum(1 for r in report[page] if r.startswith('+')); w = sum(1 for r in report[page] if r.startswith('swapped'))
    print(f'{page}: {w} swapped, {n} added')

REL_MARK = '<!-- sw relation and mate icons, Nov 30 2026 -->'
rel_pages = [os.path.join('wiki_content', f) for f in sorted(os.listdir(WC)) if f.endswith('.html')]
rel_pages += sorted(os.path.relpath(os.path.join(r, f), X) for r, _, fs in os.walk(X) for f in fs
                    if f.endswith('.html') and os.path.basename(r).startswith('g') and os.path.dirname(os.path.join(r, f)) != WC)
for rp_ in rel_pages:
    p = os.path.join(X, rp_); s = open(p, encoding='utf-8').read()
    if REL_MARK in s: sys.exit(f'{rp_} already has relation icons')
    if '<body>' not in s: continue
    a, b = s.index('<body>') + 6, s.rindex('</body>'); key = os.path.basename(rp_)
    before = len(report[key]); dashes.setdefault(key, s.count('—') + s.count('–'))
    body = add_mates(add_relations(s[a:b], key), key)
    if len(report[key]) > before:
        open(p, 'w', encoding='utf-8').write(s[:a] + '\n' + REL_MARK + body + s[b:])
        if key not in pages: pages.append(key); PAGE_PATH[key] = p
        print(f'{rp_}: {len(report[key]) - before} relation and mate icons')

new_files = []
for fn in sorted(used):
    shutil.copy(os.path.join(LIB, fn), os.path.join(DST, fn)); new_files.append(f'web_resources/{FOLDER}/{fn}')
mp = os.path.join(X, 'imsmanifest.xml'); m = open(mp, encoding='utf-8').read()
add = ''.join(f'    <resource type="webcontent" identifier="g{uuid.uuid4().hex}" href="{html.escape(f)}">\n      <file href="{html.escape(f)}"/>\n    </resource>\n'
              for f in new_files if f'href="{html.escape(f)}"' not in m)
assert m.count('</resources>') == 1
open(mp, 'w', encoding='utf-8').write(m.replace('</resources>', add + '  </resources>'))

bad = []
for page in pages:
    t = open(PAGE_PATH.get(page, os.path.join(WC, page)), encoding='utf-8').read()
    assert t.count('—') + t.count('–') == dashes[page], f'dash added in {page}'
    for im in re.findall(r'<img[^>]*>', t): assert 'alt="' in im, f'missing alt in {page}'
    for l in re.findall(r'\$IMS-CC-FILEBASE\$/([^"?#]+)', t):
        if not os.path.exists(os.path.join(WR, unquote(l))): bad.append((page, l))
print('icons used', len(new_files), '| unresolved links', len(bad)); assert not bad, bad[:10]
rp = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'icon_report.txt')
open(rp, 'w').write('\n\n'.join(f'== {p}\n' + '\n'.join(report[p]) for p in pages))
if NOZIP: sys.exit('patched in place, no package written (--no-zip)')
if os.path.exists(OUT): os.remove(OUT)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(X):
        for fn in files:
            full = os.path.join(root, fn); z.write(full, os.path.relpath(full, X))
print('wrote', OUT, os.path.getsize(OUT) // 1024 // 1024, 'MB | report', rp)

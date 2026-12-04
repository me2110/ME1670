"""ME1670 SolidWorks tutorial layout (locked Nov 29, 2026).

Converts a page body built with the older card helpers (springseat/cylinder make_page style) into the
feature-box layout: The Build roadmap first, slim phase bands, one bordered box per feature with a navy
header bar, a Result (vector stage) / Drawing pair, numbered step rows with the picture on top and
badge-led instructions under it, and notes attached under their step.

Use:  convert(body_html, part)  -> new body html (relative images/ paths)
New pages can call the same helpers directly: Box(...).step(...).note(...).html()
"""
import re, os
from lxml import html as LH
from PIL import Image, ImageChops

NAVY = '#003057'; LINE = '#c9d2dc'; PANEL = '#f5f7fa'; GRAY = '#5b6470'
NOTE = {'tip': ('#E8F0FB', '#1f5fbf'), 'help': ('#FDF6D8', '#DDBD1D'), 'hint': ('#FBEAE8', '#b3261e'), 'check': ('#eef7f1', '#03893d')}
FONT_B = os.path.expanduser('~/.fonts/roboto/Roboto-Bold.ttf')

# ------------------------------------------------------------------ assets
def make_badges(folder, n=9):
    """Red numbered circles matching the figure badges, 44 px PNG shown at 22 px."""
    from PIL import ImageDraw, ImageFont
    for k in range(1, n + 1):
        S = 176; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse((8, 8, S - 8, S - 8), fill=(179, 38, 30), outline=(255, 255, 255), width=14)
        f = ImageFont.truetype(FONT_B, int(S * 0.52)); b = d.textbbox((0, 0), str(k), font=f)
        d.text(((S - (b[2] - b[0])) / 2 - b[0], (S - (b[3] - b[1])) / 2 - b[1]), str(k), font=f, fill='white')
        im.resize((44, 44), Image.LANCZOS).save(f'{folder}/badge_{k}.png')

def _trim(im, m=16):
    bg = Image.new('RGB', im.size, 'white')
    bb = ImageChops.difference(im, bg).point(lambda v: 255 if v > 8 else 0).getbbox()
    if not bb: return im
    return im.crop((max(bb[0] - m, 0), max(bb[1] - m, 0), min(bb[2] + m, im.size[0]), min(bb[3] + m, im.size[1])))

def _count(im, rgb, tol=40):
    px = im.convert('RGB').getdata()
    return sum(1 for p in px if all(abs(p[i] - rgb[i]) < tol for i in range(3)))

RED = (179, 38, 30); GREEN = (3, 137, 61)
def sign_of(label_im):
    r, g = _count(label_im, RED), _count(label_im, GREEN)
    if max(r, g) < 30: return None
    return '-' if r > g else '+'

def picture_from_stage(path):
    """Picture-only crop of a stage image, and its +/- sign. Stacked rows have the label on the left,
    grid panels have it on top."""
    im = Image.open(path).convert('RGB'); W, H = im.size
    if W / H > 3:   # stacked row
        lab = im.crop((0, 0, int(W * 0.245), H)); pic = im.crop((int(W * 0.245), 0, W, H))
    else:           # grid panel
        lab = im.crop((0, 0, W, int(H * 0.2))); pic = im.crop((0, int(H * 0.2), W, H))
    return _trim(pic), sign_of(lab)

def slice_phase(path):
    """Split a stacked phase figure into its rows at the light gray dividers."""
    im = Image.open(path).convert('RGB'); W, H = im.size
    cuts = [0]
    for y in range(H):
        row = im.crop((int(W * 0.02), y, int(W * 0.98), y + 1)).getcolors(4096)
        if row and len(row) <= 3:
            c = max(row)[1]
            if 200 < c[0] < 245 and abs(c[0] - c[2]) < 14 and (y - cuts[-1]) > 60: cuts.append(y)
    cuts.append(H)
    return [im.crop((0, a + 2, W, b - 1)) for a, b in zip(cuts, cuts[1:]) if b - a > 120]

def has_badges(path):
    try: return _count(Image.open(path), RED, 22) > 60
    except Exception: return False

# ------------------------------------------------------------------ html pieces
def img_tag(src, alt, w=None, h=None, border=True):
    wh = (f' width="{w}"' if w else '') + (f' height="{h}"' if h else '')
    b = ' border: 1px solid #d0d0d0;' if border else ''
    return f'<img src="{src}" alt="{alt}"{wh} style="max-width: 100%; height: auto;{b}" />'

def badge(k): return f'<img src="images/badge_{k}.png" alt="{k}" width="22" height="22" style="vertical-align: middle; margin-right: 6px;" />'

def pill(sign):
    if sign is None: return ''
    txt, bg = {'+': ('+ Add', '#03893d'), '-': ('− Cut', '#b3261e'), '~': ('± Fillet', GRAY), 'o': ('Looks only', GRAY)}[sign]
    return f'<span style="background-color: {bg}; color: #ffffff; font-size: 13px; font-weight: bold; padding: 3px 10px; margin-left: 10px; vertical-align: middle;">{txt}</span>'

def band(name, rng=''):
    r = f' <span style="color: {GRAY}; font-size: 14px;">· {rng}</span>' if rng else ''
    return f'<p style="margin: 34px 0 10px 0; padding: 6px 14px; background-color: #e8edf3; border-left: 6px solid {NAVY}; font-size: 18px;"><strong style="color: {NAVY};">{name}</strong>{r}</p>'

CAP = f'style="margin: 0 0 6px 0; font-size: 12px; font-weight: bold; color: {GRAY};"'

class Box:
    """One feature (or setup / final check) box."""
    def __init__(self, title, crumb='', sign=None):
        self.rows = [f'<tr><td colspan="2" style="background-color: {NAVY}; color: #ffffff; padding: 10px 14px; border: none;">'
                     + (f'<span style="font-size: 12px; color: #c9d6e6;">{crumb}</span><br />' if crumb else '')
                     + f'<span style="font-size: 22px; font-weight: bold; vertical-align: middle;">{title}</span>{pill(sign)}</td></tr>']
        self.n = 0; self.title = title; self.crumb = crumb
    def set_sign(self, sign):
        self.rows[0] = self.rows[0].replace('</span></td></tr>', '</span>' + pill(sign) + '</td></tr>', 1) if pill(sign) and 'margin-left: 10px' not in self.rows[0] else self.rows[0]
    def pair(self, result, drawing, line):
        """result, drawing: img tags (either may be '') ; line: the feature-type sentence"""
        cells = ''
        wide = bool(re.search(r'width="(\d+)"', drawing or '')) and int(re.search(r'width="(\d+)"', drawing).group(1)) > 600
        if wide and result:
            self.pair(result, '', '')
            result = ''
        if result: cells += f'<td style="padding: 12px 14px; vertical-align: top; border: none;"><p {CAP}>RESULT</p>{result}</td>'
        if drawing: cells += f'<td style="padding: 12px 14px; vertical-align: top; border: none;"><p {CAP}>DRAWING</p>{drawing}</td>'
        if cells:
            self.rows.append(f'<tr><td colspan="2" style="padding: 0; border: none; background-color: {PANEL};"><table style="width: 100%; border-collapse: collapse;"><tbody><tr>{cells}</tr></tbody></table></td></tr>')
        if line:
            self.rows.append(f'<tr><td colspan="2" style="padding: 10px 14px; border: none; background-color: {PANEL}; border-top: 1px solid {LINE};"><p style="margin: 0;">{line}</p></td></tr>')
        return self
    def step(self, label, lines, pic='', badges=True):
        num = f'<td style="width: 44px; padding: 12px 0 0 14px; vertical-align: top; border: none; border-top: 1px solid {LINE};"><span style="font-size: 18px; font-weight: bold; color: {NAVY};">{label}</span></td>'
        body = f'<div style="margin-bottom: 8px;">{pic}</div>' if pic else ''
        body += ''.join(f'<p style="margin: 0 0 6px 0;">{badge(i + 1) if (badges and pic) else ""}{t}</p>' for i, t in enumerate(lines))
        self.rows.append(f'<tr>{num}<td style="padding: 12px 14px 8px 8px; vertical-align: top; border: none; border-top: 1px solid {LINE};">{body}</td></tr>')
        return self
    def note(self, kind, inner):
        bg, bc = NOTE[kind]
        self.rows.append(f'<tr><td style="border: none;"></td><td style="padding: 0 14px 10px 8px; border: none;"><div style="padding: 6px 12px; background-color: {bg}; border-left: 5px solid {bc};">{inner}</div></td></tr>')
        return self
    def html(self):
        return f'<table style="width: 100%; border-collapse: collapse; border: 1px solid {LINE}; margin-bottom: 28px;"><tbody>' + '\n'.join(self.rows) + '</tbody></table>'

# ------------------------------------------------------------------ converter
from urllib.parse import unquote
def fname(src): return os.path.basename(unquote(src or ''))
def _s(el): return LH.tostring(el, encoding='unicode')
def _inner(el):
    return (el.text or '') + ''.join(LH.tostring(c, encoding='unicode') for c in el)

def note_kind(el):
    st = el.get('style') or ''
    for k, (bg, bc) in NOTE.items():
        if bc.lower() in st.lower(): return k
    return None

def is_header(el): return el.tag == 'table' and PANEL in (el.get('style') or '')
def is_card(el): return el.tag == 'table' and 'margin-bottom: 18px' in (el.get('style') or '') and el.xpath('.//ol')
def imgs(el): return el.xpath('.//img[not(ancestor::li)]')

def strip_marker_text(inner):
    return inner

def convert(body, part, images_dir, phases=None, stage_pics=None, signs=None, total=None):
    """phases: list of (phase name, phase figure filename, [feature numbers]) for phase pages, else None.
    stage_pics: {feature n: picture filename}; signs: {n: '+','-','~','o'}"""
    doc = LH.fragment_fromstring(body, create_parent='div')
    els = list(doc)
    out = []; box = None; fnum = None; label_n = 0; title = None
    ph_of = {}
    if phases:
        for name, fig, ns in phases:
            for n in ns: ph_of[n] = name
    feats = [int(m) for m in re.findall(r'<h2>(\d+)\.', body)]
    total = total or (max(feats) if feats else 0)

    def flush():
        nonlocal box
        if box: out.append(box.html()); box = None

    i = 0
    build_done = False
    while i < len(els):
        el = els[i]; i += 1
        if el.tag == 'h2':
            t = (el.text_content() or '').strip()
            flush()
            m = re.match(r'(\d+)\.\s*(.*)', t)
            if phases and any(t == p[0] for p in phases):
                # drop the phase figure that follows; emit a band
                ns = [p[2] for p in phases if p[0] == t][0]
                out.append(band(t, f'Features {ns[0]} to {ns[-1]}' if len(ns) > 1 else f'Feature {ns[0]}'))
                fig = ph[1] if (ph := [p for p in phases if p[0] == t][0]) else ''
                for j in range(i, min(i + 3, len(els))):
                    e = els[j]
                    if e.tag == 'p' and any(x.get('src', '').endswith(fig) for x in e.xpath('.//img')):
                        e.getparent().remove(e); els.pop(j); break
                # skip the one-line intro paragraph of the phase, keep it as the band subtitle? keep it plain
                continue
            if t == 'Set Up the Part' and phases and not build_done:
                figs = []
                for name, f, ns in phases:
                    tag = [x for x in doc.xpath('.//img') if x.get('src', '').endswith(f)]
                    if tag:
                        t2 = re.sub(r'style="[^"]*"', 'style="max-width: 100%; height: auto;"', _s(tag[0]))
                        t2 = re.sub(r'\swidth="\d+"', ' width="940"', re.sub(r'\sheight="\d+"', '', t2))
                    else:
                        t2 = img_tag("images/" + f, name, 940, None, False)
                    figs.append(f'<p style="margin: 0 0 6px 0;">{t2}</p>')
                out.append('<h2>The Build</h2>' + ''.join(figs))
                build_done = True
            if m:
                fnum = int(m.group(1)); label_n = 0
                crumb = (f'{ph_of[fnum]} · ' if fnum in ph_of else '') + f'Feature {fnum} of {total}'
                box = Box(f'{fnum}. {m.group(2)}', crumb, (signs or {}).get(fnum))
            elif t in ('Another Way', 'Quick Refresher', 'Read the Drawing'):
                fnum = None; out.append(_s(el))
            else:
                fnum = 0; label_n = 0
                box = Box(t)
            continue
        if box is None:
            out.append(_s(el)); continue
        k = note_kind(el)
        if is_header(el):
            ims = imgs(el)
            dw = [x for x in ims if 'dwg' in x.get('src')]
            dtag = ''.join(_s(x) for x in dw)
            res = ''
            alt = [x.get('alt') for x in ims if 'stage' in x.get('src')]
            st = [fname(x.get('src')) for x in ims if 'stage' in x.get('src')]
            p = (stage_pics or {}).get(fnum)
            if not p and st:
                pic, sg = picture_from_stage(f'{images_dir}/{st[0]}')
                p = st[0].replace('_stage_', '_pic_'); pic.save(f'{images_dir}/{p}')
                if box and sg and (signs or {}).get(fnum) is None: box.set_sign(sg)
            if p:
                W, _ = Image.open(f'{images_dir}/{p}').size
                res = img_tag('images/' + p, (alt[0] if alt else f'Result of feature {fnum}.'), W // 2, None, False)
            line = ''.join(_inner(p) for p in el.xpath('.//p'))
            box.pair(res, dtag, line)
        elif is_card(el):
            label_n += 1
            ims = imgs(el)
            pic = ''.join(_s(x) for x in ims)
            src = ims[0].get('src') if ims else ''
            lines = [_inner(li) for li in el.xpath('.//ol/li')]
            b = bool(ims) and has_badges(f'{images_dir}/{fname(src)}')
            box.step(f'{fnum}.{label_n}' if fnum else f'{label_n}', lines, pic, b)
        elif k:
            if el.tag == 'table':
                inner = ''.join(f'<p style="margin: 0 0 6px 0;">{_inner(p)}</p>' for p in el.xpath('.//p')) + ''.join(_s(x) for x in imgs(el))
            else:
                inner = _inner(el)
            box.note(k, inner)
        elif el.tag == 'p' and el.text_content().strip():
            # loose text step (e.g. Convert Entities line)
            label_n += 1
            box.step(f'{fnum}.{label_n}' if fnum else f'{label_n}', [_inner(el)], '', False)
        else:
            # tables (final check values), images: keep inside the box as a full-width row
            box.rows.append(f'<tr><td colspan="2" style="padding: 10px 14px; border: none; border-top: 1px solid {LINE};">{_s(el)}</td></tr>')
    flush()
    res = '\n'.join(out)
    return res

# ------------------------------------------------------------------ outputs
def to_canvas(h):
    """Existing Canvas files keep their ids; new files stay images/ until the listing swap."""
    def r(m):
        tag = m.group(0)
        api = re.search(r'data-api-endpoint="[^"]*/files/(\d+)"', tag)
        if api and 'IMS-CC-FILEBASE' in tag:
            tag = re.sub(r'src="[^"]*"', f'src="/courses/593354/files/{api.group(1)}/preview"', tag)
        elif 'IMS-CC-FILEBASE' in tag:   # in Canvas but its id is unknown: relink from a folder listing
            tag = re.sub(r'src="([^"]*)"', lambda m: f'src="images/{fname(m.group(1))}"', tag)
        return re.sub(r'\s*loading="lazy"', '', tag)
    return re.sub(r'<img[^>]*>', r, h)

def to_preview(h):
    def r(m):
        tag = m.group(0)
        src = re.search(r'src="([^"]*)"', tag).group(1)
        if 'IMS-CC-FILEBASE' in src:
            tag = tag.replace(src, 'images/' + fname(src))
        return re.sub(r'\s*loading="lazy"', '', tag)
    return re.sub(r'<img[^>]*>', r, h)
trim_pic = _trim

"""Convert a feature-box tutorial page (Style Guide Section 3 layout) into click-through steps.

convert(html, figs, plates, page_img) -> (S, FIGALT, extra_images)
  html      the page body (v4 source)
  figs      {figure name: {'plate': plate key, 'items': [...]}} for every screenshot figure.
            Items in plate pixels: ('r', n, x0, y0, x1, y1), ('c', n, cx, cy, r), ('t', text, x, y), ('a', x0, y0, x1, y1, bend)
  plates    {plate key: path to the full-window PNG}
  page_img  folder holding the page's own images (explainers, drawing, Result pictures, Dos and Don'ts figures)
The caller builds the player from S with build_player.py. Every guess this makes is printed with REVIEW."""
import re, os
from bs4 import BeautifulSoup, NavigableString
from PIL import Image, ImageDraw, ImageFont

NOTE = {'03893d': 'check', 'ddbd1d': 'tip', 'b3261e': 'hint', '1f5fbf': 'pro'}
CLICK_VERBS = ('click', 'open', 'press', 'hover', 'select', 'move', 'slide', 'choose', 'check', 'uncheck', 'pick', 'expand',
               'right-click', 'ctrl+click', 'shift+click', 'double-click', 'drag', 'type', 'turn', 'set', 'enter', 'put', 'save',
               'apply', 'close', 'insert', 'browse', 'place', 'go', 'switch', 'zoom', 'rotate', 'use', 'start', 'end', 'draw')
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'

def icon(tag):
    m = re.search(r'(swi_[a-z0-9_]+)\.png', tag.get('src', ''))
    return f'<img class="ic" src="img/{m.group(1)}.png" alt="" width="20" height="20">' if m else ''

def clean(node, extra):
    """Inner HTML of a paragraph: badges dropped, icons kept, styles dropped, figures collected."""
    out = []
    for ch in node.children:
        if isinstance(ch, NavigableString): out.append(str(ch).replace('<', '&lt;')); continue
        if ch.name == 'img':
            src = ch.get('src', '')
            if 'badge_' in src: continue
            if 'swi_' in src: out.append(icon(ch)); continue
            name = os.path.basename(src); extra.add(name)
            alt = ch.get("alt", "").replace('"', '&quot;')
            out.append(f'<details class="tipd"><summary>Show the figure</summary><img class="tipfig" src="img/{name}" alt="{alt}"></details>'); continue
        if ch.name == 'br': out.append('<br>'); continue
        inner = clean(ch, extra)
        if ch.name in ('strong', 'b'): out.append(f'<strong>{inner}</strong>')
        elif ch.name in ('em', 'i'): out.append(f'<em>{inner}</em>')
        elif ch.name == 'span' and '6a3d9a' in (ch.get('style', '').lower()): out.append(f'<strong>{inner}</strong>')
        elif ch.name == 'a': out.append(inner)
        else: out.append(inner)
    return re.sub(r'\s+', ' ', ''.join(out)).strip()

def badge_of(p):
    for im in p.find_all('img'):
        m = re.search(r'badge_(\d+)\.png', im.get('src', ''))
        if m: return int(m.group(1))
    return None

def plain(h): return re.sub(r'<[^>]+>', '', h).strip()

def note_type(div):
    st = (div.get('style') or '').lower()
    m = re.search(r'border-left:\s*\d+px solid #([0-9a-f]{6})', st)
    return NOTE.get(m.group(1), 'info') if m else None

def strip_label(kind, h):
    for lab in ('Pro tip.', 'Try it.', "In case it didn't work.", 'In case it didn&#x27;t work.', 'Hint.'):
        h = re.sub(r'^<strong>' + re.escape(lab) + r'</strong>\s*', '', h)
    return h

def composite(res, dwg, out):
    """RESULT and DRAWING side by side (stacked if the drawing is wide), gray caps captions."""
    a, b = Image.open(res).convert('RGB'), Image.open(dwg).convert('RGB')
    f = ImageFont.truetype(FONT, 40); f.set_variation_by_name('Bold')
    side = b.width / b.height < 2.2
    H = 640 if side else 520
    a = a.resize((int(a.width * H / a.height), H));
    if side: b = b.resize((int(b.width * H / b.height), H))
    else: b = b.resize((a.width * 2 if a.width * 2 > 900 else 1400, int(b.height * (a.width * 2 if a.width * 2 > 900 else 1400) / b.width)))
    pad, cap = 30, 46
    if side: W, Ht = a.width + b.width + pad * 3, H + cap + pad * 2
    else: W, Ht = max(a.width, b.width) + pad * 2, a.height + b.height + cap * 2 + pad * 3
    im = Image.new('RGB', (W, Ht), '#f5f7fa'); d = ImageDraw.Draw(im)
    if side:
        d.text((pad, pad), 'RESULT', font=f, fill='#3a4350'); im.paste(a, (pad, pad + cap))
        d.text((pad * 2 + a.width, pad), 'DRAWING', font=f, fill='#3a4350'); im.paste(b, (pad * 2 + a.width, pad + cap))
    else:
        d.text((pad, pad), 'RESULT', font=f, fill='#3a4350'); im.paste(a, ((W - a.width) // 2, pad + cap))
        y = pad * 2 + cap + a.height
        d.text((pad, y), 'DRAWING', font=f, fill='#3a4350'); im.paste(b, ((W - b.width) // 2, y + cap))
    im.save(out, optimize=True)

def convert(html, figs, plates, page_img, out_img, prefix):
    soup = BeautifulSoup(html, 'html.parser')
    S, FIGALT, extra = [], {}, set()
    last_plate = [None]
    def add(**k): S.append(k); return k
    def attach_note(kind, h):
        if not S: return
        st = S[-1]
        if kind == 'pro' and h.startswith('<strong>Try it.</strong>'): kind = 'tryit'
        h = strip_label(kind, h)
        st[kind] = (st.get(kind, '') + ' ' + h).strip() if st.get(kind) else h

    top = [c for c in soup.contents if getattr(c, 'name', None)]
    intro, i, phase_info = [], 0, None
    while i < len(top):
        el = top[i]
        if el.name == 'p' and not el.find('img') and not S and not el.find('strong'):
            intro.append(clean(el, extra)); i += 1; continue
        if el.name == 'img' or (el.name == 'p' and el.find('img') and 'dwg' in el.find('img').get('src', '') and not S):
            im = el if el.name == 'img' else el.find('img'); n = os.path.splitext(os.path.basename(im['src']))[0]
            FIGALT[n] = im.get('alt', ''); extra.add(n + '.png')
            if any(s['sec'] == 'Read the drawing' for s in S):
                add(sec='__next__', f=n, kind='ex', html=phase_info or im.get('alt', '')); phase_info = None
            else:
                add(sec='Read the drawing', f=n, kind='ex', html=' '.join(intro) or 'The drawing.'); intro = []
            i += 1; continue
        if el.name == 'h2' and 'Build' in el.get_text():
            i += 1; first = True
            while i < len(top) and top[i].name == 'p' and top[i].find('img'):
                for im in top[i].find_all('img'):
                    n = os.path.splitext(os.path.basename(im['src']))[0]; FIGALT[n] = im.get('alt', ''); extra.add(n + '.png')
                    k = dict(sec='Build plan', f=n, kind='ex', html='<strong>The build plan.</strong> ' + im.get('alt', ''))
                    # no 'plan, not the instructions' note: in the click-through the plan is its own step (Marty, Dec 9)
                    S.insert(0 if not any(s['sec'] == 'Build plan' for s in S) and False else len(S), k)
                i += 1
            # the build plan goes first
            bp = [s for s in S if s['sec'] == 'Build plan']; S[:] = bp + [s for s in S if s['sec'] != 'Build plan']
            continue
        if el.name == 'p' and el.find('strong') and not el.find('img') and '·' in el.get_text():
            # phase band, the next <p> is its intro
            title = el.find('strong').get_text().strip(); nxt = top[i + 1] if i + 1 < len(top) and top[i + 1].name == 'p' else None
            phase_info = f'<strong>{title}.</strong> ' + (clean(nxt, extra) if nxt else ''); i += 2 if nxt else 1; continue
        if el.name == 'table' and el.find('th') and not el.find('table'):
            trs = el.find_all('tr'); hd = [c.get_text(strip=True) for c in trs[0].find_all(['th', 'td'])]
            S.append(dict(sec='Another way', kind='html', html='There is no one right way. Each option has a trade-off.', head=hd,
                          table=[[clean(c, extra) for c in r.find_all(['td', 'th'])] for r in trs[1:]])); i += 1; continue
        if el.name == 'h2' and 'Another' in el.get_text(): i += 1; continue
        if el.name == 'table':
            convert_box(el, S, FIGALT, extra, figs, plates, page_img, out_img, prefix, last_plate, phase_info, attach_note); phase_info = None
            i += 1; continue
        if el.name == 'p' and el.get_text(strip=True):
            if S: attach_note('info', clean(el, extra))
            else: intro.append(clean(el, extra))
        i += 1
    for j, s in enumerate(S):
        if s['sec'] == '__next__': s['sec'] = next((x['sec'] for x in S[j + 1:] if x['sec'] != '__next__'), 'Final check')
    return S, FIGALT, extra

def convert_box(tb, S, FIGALT, extra, figs, plates, page_img, out_img, prefix, last_plate, phase_info, attach_note):
    rows = tb.find('tbody').find_all('tr', recursive=False) if tb.find('tbody') else tb.find_all('tr', recursive=False)
    head = rows[0].get_text(' ', strip=True)
    m = re.search(r'(Feature|Step) (\d+) of (\d+)', head); W = m.group(1) if m else ''
    spans = [s.get_text(strip=True) for s in rows[0].find_all('span')]
    if 'Another Way' in head or 'Another way' in head:
        sub = rows[1].find('table') if len(rows) > 1 else None
        if sub:
            trs = sub.find_all('tr'); hd = [c.get_text(strip=True) for c in trs[0].find_all(['th', 'td'])]
            body = [[clean(c, extra) for c in r.find_all(['td', 'th'])] for r in trs[1:]]
            S.append(dict(sec='Another way', kind='html', html='There is no one right way. Each option has a trade-off.', head=hd, table=body))
        return
    if m:
        title = next((s for s in spans if re.match(r'^\d+\.\s', s)), spans[1] if len(spans) > 1 else head)
        title = re.sub(r'^\d+\.\s*', '', title)
        tag = next((s for s in spans if s in ('+ Add', '− Cut', '± Fillet', 'Looks only', 'Mate')), None)
        sec = f'{W} {m.group(2)} of {m.group(3)}: {title}'
    else:
        title = spans[0] if spans else head; sec = title[:1].upper() + title[1:].lower() if title.isupper() else title
        sec = {'Set Up the Part': 'Set up the part', 'Final Check': 'Final check'}.get(title, sec); tag = None
    feat_step = None
    for r in rows[1:]:
        tds = r.find_all('td', recursive=False)
        inner = r.find('table')
        if inner and 'RESULT' in inner.get_text():
            ims = inner.find_all('img'); n = f'{prefix}_feat{m.group(2) if m else len(S)}'
            if len(ims) >= 2:
                composite(os.path.join(page_img, os.path.basename(ims[0]['src'])), os.path.join(page_img, os.path.basename(ims[1]['src'])), os.path.join(out_img, n + '.png'))
                FIGALT[n] = 'Result: ' + ims[0].get('alt', '') + ' Drawing: ' + ims[1].get('alt', '')
            else:
                n = os.path.splitext(os.path.basename(ims[0]['src']))[0]; extra.add(n + '.png'); FIGALT[n] = ims[0].get('alt', '')
                print('REVIEW feature', m.group(2) if m else '', 'has only one Result/Drawing picture')
            tg = {'+ Add': ' <span class="add">+ Add</span>', '− Cut': ' <span class="cut">&minus; Cut</span>'}.get(tag, f' <span class="mix">{tag}</span>' if tag else '')
            feat_step = dict(sec=sec, f=n, kind='ex', html=f'<strong>{W} {m.group(2)} of {m.group(3)}. {title}.</strong>{tg}')
            if phase_info: feat_step['info'] = phase_info
            S.append(feat_step); continue
        if len(tds) == 1 and tds[0].get('colspan') == '2':
            ps = tds[0].find_all('p')
            if feat_step and ps: feat_step['html'] += ' ' + ' '.join(clean(p, extra) for p in ps)
            elif ps: attach_note('info', ' '.join(clean(p, extra) for p in ps))
            continue
        if len(tds) != 2: continue
        label = tds[0].get_text(strip=True); content = tds[1]
        div = content.find('div', recursive=False)
        nt = note_type(div) if div is not None else None
        if not label and div is not None and (nt or not content.find('p', recursive=False)):
            attach_note(nt or 'info', clean(div, extra)); continue
        img = div.find('img') if div is not None else None
        ps = content.find_all('p', recursive=False)
        fig = os.path.splitext(os.path.basename(img['src']))[0] if img else None
        if fig and fig in figs:
            row_steps(sec, fig, figs[fig], ps, S, extra, last_plate, img.get('alt', ''), FIGALT)
        elif fig:
            extra.add(fig + '.png'); FIGALT[fig] = img.get('alt', '')
            S.append(dict(sec=sec, f=fig, kind='ex', html=' '.join(clean(p, extra) for p in ps) or img.get('alt', '')))
            print('REVIEW explainer step on', fig)
        else:
            txt = ' '.join(clean(p, extra) for p in ps)
            if last_plate[0]: S.append(dict(sec=sec, f=last_plate[0], kind='ex', html=txt)); print('REVIEW text-only step on previous plate:', plain(txt)[:70])
            elif S: attach_note('info', txt)

def row_steps(sec, fig, fd, ps, S, extra, last_plate, alt, FIGALT):
    plate = fd['plate']; last_plate[0] = plate
    items = {it[1]: it for it in fd['items'] if it[0] in ('r', 'c') and it[1]}
    pills = [it for it in fd['items'] if it[0] == 't']
    arrows = [it for it in fd['items'] if it[0] == 'a']; views = [it for it in fd['items'] if it[0] == 'v']
    FIGALT.setdefault(plate, alt)
    loose = []
    for p in ps:
        n = badge_of(p); h = clean(p, extra)
        if n is not None and n not in items and 'drag' in plain(h).lower() and arrows:
            a = arrows[0]; S.append(dict(sec=sec, f=plate, kind='act', act='drag', key='Drag', arc=[round(a[1]), round(a[2]), round(a[3]), round(a[4]), a[5]],
                                         t={'ring': [round(a[3]), round(a[4]), 18]}, html=h, n=n, _fig=fig)); continue
        if n is None or n not in items:
            if n is not None: print('REVIEW badge', n, 'has no target on', fig)
            if S and S[-1].get('f') == plate and S[-1]['kind'] == 'act' and S[-1].get('_fig') == fig: S[-1]['html'] += ' ' + h
            else: loose.append(h)
            continue
        it = items[n]
        t = {'box': [round(v) for v in it[2:6]]} if it[0] == 'r' else {'ring': [round(v) for v in it[2:5]]}
        txt = plain(h).lower()
        first = re.sub(r'^[^a-z]*', '', txt).split(' ')[0].rstrip('.,')
        starts_icon = h.startswith('<img class="ic"')
        LOOK = ('the', 'solidworks', 'fully', 'under', 'mass', 'direction', 'this', 'that', 'it', 'aisi', 'now', 'both', 'two', 'a', 'an', 'each', 'here', 'status', 'volume', 'surface', 'center', 'material', 'over')
        act = 'look' if (first in LOOK or ' is set' in txt or 'now shows' in txt or 'turns on' in txt or 'in the status bar' in txt) and not starts_icon else 'click'
        k = dict(sec=sec, f=plate, kind='act', act=act, t=t, html=h, n=n, _fig=fig)
        c = ((t['box'][0] + t['box'][2]) / 2, (t['box'][1] + t['box'][3]) / 2) if 'box' in t else tuple(t['ring'][:2])
        near = lambda L: min(L, key=lambda q: (q[-2] - c[0]) ** 2 + (q[-1] - c[1]) ** 2) if L else None
        if 'right-click' in txt: k.update(act='rclick', key='Right-click')
        elif 'ctrl+click' in txt or 'ctrl-click' in txt: k.update(act='ctrl', key='Ctrl+click')
        elif 'shift+click' in txt: k.update(act='ctrl', key='Shift+click')
        elif re.search(r'\btype\s+(<strong>)?[\d.]', h.lower()) or re.search(r'^(depth|distance|radius|angle|diameter|offset|height|width)\s*:?\s*[\d.]+', txt):
            vals = [v for v in re.findall(r'<strong>([^<]+)</strong>', h) if re.search(r'\d', v)]
            if not vals:
                mt = re.search(r'type\s+(.*?)(?:\.\s|\.$|$)', plain(h), re.I)
                vals = [mt.group(1)] if mt else re.findall(r'\b\d+(?:\.\d+)?\b', txt)[:1]
            vp = [q for q in pills if q[1] not in ('Ctrl+click', 'Drag', 'Shift+click', 'Wheel drag', 'Right-click')]
            v = ', '.join(vals) if vals else (vp[0][1] if vp else '')
            v = re.sub(r'\s*\([^)]*\)', '', v)
            k.update(act='type', key=f'Type {v}'.strip())
            q = near(vp)
            if q: k['kp'] = [round(q[2]), round(q[3])]
        if views and ('wheel' in txt or 'turn the view' in txt or 'rotate' in txt):
            a = views[0]; k.update(act='wheel', key='Wheel drag', arc=[round(a[1]), round(a[2]), round(a[3]), round(a[4]), a[5]])
        if 'drag' in txt and arrows:
            a = arrows[0]; k.update(act='drag', key='Drag', arc=[round(a[1]), round(a[2]), round(a[3]), round(a[4]), a[5] if len(a) > 5 else 0])
        if k['act'] in ('ctrl', 'rclick', 'drag'):
            q = near([q for q in pills if q[1] == k['key']])
            if q: k['kp'] = [round(q[2]), round(q[3])]
        S.append(k)
    if loose and views and any(w in plain(' '.join(loose)).lower() for w in ('wheel', 'turn the view', 'rotate', 'turn it')):
        h = ' '.join(loose); a = views[0]; loose = []
        S.append(dict(sec=sec, f=plate, kind='act', act='wheel', key='Wheel drag', arc=[round(a[1]), round(a[2]), round(a[3]), round(a[4]), a[5]],
                      t={'ring': [round(a[3]), round(a[4]), 16]}, html=h, _fig=fig))
        vp = [q for q in pills if q[1] == 'Wheel drag']
        if vp: S[-1]['kp'] = [round(vp[0][2]), round(vp[0][3])]
    if loose and not items and (pills or arrows):
        h = ' '.join(loose); txt = plain(h).lower(); loose = []
        vp = [q for q in pills if q[1] not in ('Ctrl+click', 'Drag', 'Shift+click')]
        if 'drag' in txt and arrows:
            a = arrows[0]; S.append(dict(sec=sec, f=plate, kind='act', act='drag', key='Drag', arc=[round(a[1]), round(a[2]), round(a[3]), round(a[4]), a[5]],
                                         t={'ring': [round(a[3]), round(a[4]), 16]}, html=h, _fig=fig))
            dp = [q for q in pills if q[1] == 'Drag']
            if dp: S[-1]['kp'] = [round(dp[0][2]), round(dp[0][3])]
        elif vp and re.search(r'\btype\b', txt):
            q = vp[0]; vals = re.findall(r'<strong>([^<]+)</strong>', h)
            S.append(dict(sec=sec, f=plate, kind='act', act='type', key=f'Type {vals[-1] if vals else q[1]}', kp=[round(q[2]), round(q[3])],
                          t={'box': [round(q[2]) - 60, round(q[3]) - 70, round(q[2]) + 60, round(q[3]) - 30]}, html=h, _fig=fig))
            print('REVIEW type target guessed from the value pill on', fig)
        else: loose = [h]
    if loose:
        if S and S[-1].get('_fig') == fig: S[-1]['html'] += ' ' + ' '.join(loose)
        else: S.append(dict(sec=sec, f=plate, kind='ex', html=' '.join(loose), _fig=fig))

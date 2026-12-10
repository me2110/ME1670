"""QS Coilover: Assembly click-through from the v4 sources: src/qs_assembly/canvas_body.html (step s19) and the shot
definitions in src/asm_page_bundle.py, raw captures in Dropbox."""
import sys, os, json, re, shutil, types
sys.path.insert(0, '/home/claude/ct')
from PIL import Image
from plates import find_origin
from fb_convert import convert

SRC = '/home/claude/me1670/src'
DB = '/mnt/user-data/uploads/Dropbox/ME1670 Spring 2027'
RAW = DB + '/QS Coilover/Rebuild/claude/'
OUT = '/home/claude/ct/asm'; IMG = OUT + '/img'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(IMG)

calls = []
kit = types.ModuleType('kit'); kit.shot = lambda name, src, box, items, scale=1, **k: calls.append((name, src, box, items)) or (0, 0)
sys.modules['kit'] = kit
sec = open(SRC + '/asm_page_bundle.py').read().split('# ===== shots.py =====')[1].split('# ===== build.py =====')[0]
g = {'__name__': '__main__'}; exec(sec, g)

VBREF = DB + '/A1/V-Block/screenshots/2026-12-05 13_49_18-Greenshot.png'
ref0 = Image.open(VBREF)
# window origin of the reference assembly capture, found with the V-Block logo
REF = RAW + '2026-12-01 13_13_25-Greenshot.png'; ref = Image.open(REF)
rx, ry, e = find_origin(ref, ref0, (124, 86), search=160); print('assembly window origin', rx, ry, round(e, 1))
FRAME = (1606, 892)
figs, plates, origins = {}, {}, {}
for name, src, box, items in calls:
    if not name or 'Greenshot' not in src:
        if name: print('REVIEW no raw capture for', name, '(pasted screenshot); it stays a picture step')
        continue
    ts = re.search(r'(\d\d-\d\d \d\d_\d\d_\d\d)', src).group(1); key = 'asm_scr_' + re.sub(r'\D', '', ts)
    if key not in plates:
        im = Image.open(RAW + f'2026-{ts}-Greenshot.png')
        x, y, e = find_origin(im, ref, (rx, ry))
        if e > 6:
            near = min(origins, key=lambda k: abs(int(k[-10:]) - int(re.sub(r'\D', '', ts)))) if origins else None
            x, y = origins[near] if near else (rx, ry); print('REVIEW window hidden in', ts, 'using', near)
        origins[key] = (x, y)
        im.convert('RGB').crop((x, y, x + FRAME[0], y + FRAME[1])).save(f'{IMG}/{key}.png', optimize=True)
        plates[key] = f'{IMG}/{key}.png'
    ox, oy = origins[key]
    cx = lambda v: min(max(v, 2), FRAME[0] - 2); cy = lambda v: min(max(v, 2), FRAME[1] - 2)
    its = []
    for it in items:
        k = it[0]
        if k == 'r': its.append(('r', it[1], cx(it[2] - ox), cy(it[3] - oy), cx(it[4] - ox), cy(it[5] - oy)))
        elif k in ('c', 'z'):
            r = max(it[4], 14); its.append(('c', it[1], min(cx(it[2] - ox), FRAME[0] - r - 1), min(cy(it[3] - oy), FRAME[1] - r - 1), r))
        elif k == 't': its.append(('t', it[1], it[2] - ox, it[3] - oy))
        elif k in ('a', 'v'): its.append((k, it[1] - ox, it[2] - oy, it[3] - ox, it[4] - oy, it[5]))
    figs['qsasm_' + name] = {'plate': key, 'items': its}
print(len(figs), 'figures,', len(plates), 'plates')

PAGEIMG = '/home/claude/ct/asm_pageimg'
os.makedirs(PAGEIMG, exist_ok=True)
for f in os.listdir('/home/claude/v4/web_resources/QS Coilover/Assembly/images'): shutil.copy('/home/claude/v4/web_resources/QS Coilover/Assembly/images/' + f, PAGEIMG)
for f in os.listdir(DB + '/Canvas Build/qs-coilover-assembly/images'): shutil.copy(DB + '/Canvas Build/qs-coilover-assembly/images/' + f, PAGEIMG)
html = open(SRC + '/qs_assembly/canvas_body.html').read()
html = re.sub(r'<a href="[^"]*">([^<]*)</a>', r'<strong>\1</strong>', html)
S, FIGALT, extra = convert(html, figs, plates, PAGEIMG, IMG, 'asm')
for n in extra:
    if os.path.exists(f'{PAGEIMG}/{n}'): shutil.copy(f'{PAGEIMG}/{n}', f'{IMG}/{n}')
    elif os.path.exists('/home/claude/v4/web_resources/ME1670 Dos and Donts/images/' + n): shutil.copy('/home/claude/v4/web_resources/ME1670 Dos and Donts/images/' + n, f'{IMG}/{n}')
    else: print('REVIEW missing page image', n)
for s in S: s.pop('_fig', None)
# Marty, Dec 9: File > New > Assembly and Begin Assembly > Browse as click steps on his two pasted screenshots
# (full screen, cropped above the taskbar and scaled to the main frame). They replace the Place info note.
EX = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'asm_extra')
for n in ('asm_scr_new_assembly', 'asm_scr_begin_assembly'): shutil.copy(f'{EX}/{n}.png', IMG)
i0 = next(i for i, s in enumerate(S) if s.get('html', '') == 'Cylinder is now in the list.')
sec = S[i0]['sec']; S[i0 - 1].pop('info', None)
NEWI = '<img class="ic" src="img/swi_standard__new.png" alt="" width="20" height="20">'
INSI = '<img class="ic" src="img/swi_assembly__insert_components.png" alt="" width="20" height="20">'
S[i0:i0] = [
    dict(sec=sec, f='asm_scr_new_assembly', kind='act', act='click', t={'box': [788, 307, 886, 404]}, html=NEWI + 'File > New. Click <strong>Assembly</strong>.'),
    dict(sec=sec, f='asm_scr_new_assembly', kind='act', act='click', t={'box': [888, 626, 951, 642]}, html='OK.'),
    dict(sec=sec, f='asm_scr_begin_assembly', kind='act', act='click', t={'box': [98, 505, 174, 521]}, html=INSI + 'Begin Assembly opens on its own. Click <strong>Browse</strong>, pick Cylinder.SLDPRT, click Open.'),
]
FIGALT['asm_scr_new_assembly'] = 'The New SOLIDWORKS Document dialog with Part, Assembly and Drawing. Assembly is selected, and OK is at the bottom right.'
FIGALT['asm_scr_begin_assembly'] = 'A new empty assembly with the Begin Assembly PropertyManager open. The Part/Assembly to Insert list is empty, with a Browse button under it.'
# Marty, Dec 9: the faces-not-edges hint (and its figure) comes up before the green check, the Concentric pro tip stays after it
gc = next(i for i, s in enumerate(S) if s.get('sec', '').startswith('Step 2 of 12') and 'hint' in s and 'pro' in s)
S[gc - 1]['hint'] = S[gc].pop('hint')
# Marty, Dec 9: Step 4 clicks the Cylinder Right Plane in the fly-out tree, then the RodEnd one
i = next(i for i, s in enumerate(S) if s.get('html', '').startswith('In the fly-out tree, click the arrow beside Cylinder'))
S[i].update(t={'box': [368, 503, 487, 521]}, html='In the fly-out tree, click the arrow beside <strong>Cylinder</strong> to expand it. Click its <strong>Right Plane</strong>.')
assert S[i + 1].get('html', '').startswith('Each Right Plane is in its own part')
S[i + 1].update(act='look', t={'box': [52, 353, 245, 396]}, html='Expand <strong>RodEnd</strong> the same way and click its <strong>Right Plane</strong>. Both land in Mate Selections.')
exec(open('/home/claude/ct/asm_fix1.py').read())
json.dump({'S': S, 'FIGALT': FIGALT}, open(OUT + '/steps.json', 'w'), indent=1, ensure_ascii=False)
print(len(S), 'steps')

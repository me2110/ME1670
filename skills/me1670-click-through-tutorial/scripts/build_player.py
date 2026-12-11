"""Build a click-through tutorial player.

python3 build_player.py --steps part_steps.py --img plates_dir --icons swicons_dir --out out_dir \
    --title "QS Coilover: Piston Rod" --key me1670-qs-rod --desc "One sentence for search."

--steps   a .py that fills tutkit.S (and optionally FIGALT), or a .json list of steps
--img     folder with every figure named in the steps, as <f>.png (screen plates and explainers)
--icons   folder with the library icons swi_*.png
Writes out_dir/index.html and out_dir/img/. Fails on any rule in references/spec.md, section Build checks."""
import argparse, json, os, re, shutil, sys, runpy
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
for a in ('steps', 'img', 'icons', 'out', 'title', 'key'): ap.add_argument('--' + a, required=True)
ap.add_argument('--desc', default='')
ap.add_argument('--titles', default='', help="json list of [opening words of a sub-step, step title or '+', nth match]: a title opens a step there, '+' joins the step before")
ap.add_argument('--template', default=os.path.join(HERE, '..', 'assets', 'player_template.html'))
A = ap.parse_args()

if A.steps.endswith('.json'):
    J = json.load(open(A.steps)); S, FIGALT = (J['S'], J.get('FIGALT', {})) if isinstance(J, dict) else (J, {})
else:
    sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(os.path.abspath(A.steps)))
    g = runpy.run_path(A.steps); S = g['S']; FIGALT = g.get('FIGALT', {})

sys.path.insert(0, HERE); from grouping import group
# Marty, Dec 11: the "Now open SolidWorks and follow along" note is gone from every tutorial, old sources included
for _s in S:
    if re.search(r'open SolidWorks and follow along', _s.get('info', '') or '', re.I): _s.pop('info')
if A.titles:
    for row in json.load(open(A.titles)):
        pre, t, nth = (row + [0])[:3]
        hits = [s for s in S if re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s.get('html', ''))).strip().startswith(pre)]
        if len(hits) <= nth: sys.exit(f'BUILD FAILED\ntitle "{t}": no sub-step starts with "{pre}" (match {nth})')
        if t == '+': hits[nth]['g_join'] = True        # '+' keeps this sub-step with the step before it
        else: hits[nth]['gt'] = t; hits[nth]['g_new'] = True   # a titled sub-step opens its step
if not all('g' in s for s in S): group(S)
plain = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h)).replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').strip()
err = []
os.makedirs(f'{A.out}/img', exist_ok=True)
FIG, screens, where = {}, set(), {}
for i, s in enumerate(S, 1):
    txt = json.dumps(s, ensure_ascii=False)
    if '\u2014' in txt or '\u2013' in txt: err.append(f'step {i}: en or em dash')
    if s['kind'] == 'html':
        if not s.get('head') or not s.get('table'): err.append(f'step {i}: html step needs head and table')
        continue
    f = s['f']; src = f'{A.img}/{f}.png'
    if not os.path.exists(src): err.append(f'step {i}: missing image {src}'); continue
    if f not in FIG:
        w, h = Image.open(src).size
        FIG[f] = {'w': w, 'h': h, 't': {}, 'alt': FIGALT.get(f, plain(s['html']))}
        shutil.copy(src, f'{A.out}/img/{f}.png')
    w, h = FIG[f]['w'], FIG[f]['h']
    if s['kind'] == 'act':
        if s.get('nocur') is None: screens.add((w, h)); where.setdefault((w, h), []).append(i)
        t = s['t']
        if not isinstance(t, dict) or not ('box' in t or 'ring' in t): err.append(f'step {i}: t must be box(...) or ring(...)'); continue
        b = t['box'] if 'box' in t else [t['ring'][0] - t['ring'][2], t['ring'][1] - t['ring'][2], t['ring'][0] + t['ring'][2], t['ring'][1] + t['ring'][2]]
        pts = [b[:2], b[2:]] + [s[k] for k in ('p', 'kp') if k in s] + ([s['arc'][:2], s['arc'][2:4]] if 'arc' in s else [])
        for x, y in pts:
            if not (0 <= x <= w and 0 <= y <= h): err.append(f'step {i}: point {x},{y} outside {f} ({w}x{h})')
        if s['act'] in ('wheel', 'drag') and 'arc' not in s: err.append(f'step {i}: {s["act"]} needs arc')
        if s['act'] in ('type', 'rclick', 'ctrl', 'wheel', 'drag') and 'key' not in s: err.append(f'step {i}: {s["act"]} needs a key pill')
        # one action per card (spec Section 5): the card names only the click it shows
        tx = re.sub(r'<[^>]+>', '', s.get('html', '')).strip()
        if 'Green check' in tx and not tx.startswith('Green check'): print(f'WARNING: step {i}: "Green check" shares a card with another action. Give it its own step on the PropertyManager OK: {tx[:80]}')
        elif re.search(r'\bthen\b|, (click|pick|select)\b|\. (Click|Pick|Select|Press)\b', tx): print(f'WARNING: step {i}: the card may name a second action that is not shown: {tx[:80]}')
if len(screens) > 1:
    main = max(where, key=lambda k: len(where[k]))
    for k, v in where.items():
        if k != main and abs(k[0] / k[1] - main[0] / main[1]) > 0.01: print(f'WARNING: steps {v} use a {k[0]}x{k[1]} frame, the rest {main[0]}x{main[1]}. The window will jump there. Recapture at the main frame.')
for ref in sorted(set(re.findall(r'img/([A-Za-z0-9_.-]+\.(?:png|svg))', json.dumps(S))) - set(f + '.png' for f in FIG)):
    if ref.startswith('swi_'): continue
    if os.path.exists(f'{A.img}/{ref}'): shutil.copy(f'{A.img}/{ref}', f'{A.out}/img/{ref}')
    else: err.append(f'missing note image {ref}')
for ic in sorted(set(re.findall(r'img/(swi_[a-z0-9_]+\.png)', json.dumps(S)))):
    if os.path.exists(f'{A.icons}/{ic}'): shutil.copy(f'{A.icons}/{ic}', f'{A.out}/img/{ic}')
    else: err.append(f'missing icon {ic} (add it to the library first)')
if err: sys.exit('BUILD FAILED\n' + '\n'.join(err))
h = open(A.template).read()
h = h.replace('{{TITLE}}', A.title).replace('{{DESC}}', A.desc.replace('"', '&quot;')).replace('{{KEY}}', A.key)
h = h.replace('/*FIGS*/null', json.dumps(FIG, ensure_ascii=False)).replace('/*STEPS*/null', json.dumps(S, ensure_ascii=False))
open(f'{A.out}/index.html', 'w').write(h)
print(f'{max(s["g"] for s in S)} steps ({len(S)} sub-steps), {len(FIG)} figures, screen frame {sorted(screens)}, out {A.out}')

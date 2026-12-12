"""Assemble the GitHub Pages site from the built players (spec Section 15, v4 plan decision 7).

python3 publish_site.py <work dir with the *_out folders> <site checkout of me2110/me1670-tutorials>
python3 publish_site.py --index-only <site checkout>

Copies each player to its stable path from site.json, then writes the landing page: one card per tutorial in
site.json order, grouped by series, with a picture of the finished part cut from the player's own figure (thumb:
[figure, [x0, y0, x1, y1] as fractions]) and the step count read from the player, then the practice tools.
--index-only skips the copy and rebuilds just the landing page and thumbs/ from the players already in the checkout.
Never rename a published path. The CNAME file (me1670.martinjacobson.com) is left alone."""
import os, sys, json, shutil, html
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = json.load(open(os.path.join(HERE, 'site.json')))
args = sys.argv[1:]
index_only = '--index-only' in args
args = [a for a in args if a != '--index-only']
dest = args[-1]

if not index_only:
    work = args[0]
    for t in SITE['tutorials']:
        src, d = os.path.join(work, t['out']), os.path.join(dest, t['path'])
        assert os.path.exists(os.path.join(src, 'index.html')), src
        shutil.rmtree(d, ignore_errors=True); shutil.copytree(src, d)
        ix = os.path.join(d, 'index.html')   # review artifacts carry a draft suffix in the title; the live page never does
        txt = open(ix).read()   # read before opening for write, or the page is truncated to nothing
        assert len(txt) > 1000, ix
        open(ix, 'w').write(txt.replace(' (click-through draft)', '').replace(' (uncropped trial)', ''))

# The Seven Basic Features explainer (one self-contained page, master copy in src/basic_features/) rides along in both modes.
BF = os.path.join(os.path.dirname(HERE), 'basic_features', 'index.html')
os.makedirs(os.path.join(dest, 'basic-features'), exist_ok=True)
shutil.copy(BF, os.path.join(dest, 'basic-features', 'index.html'))

# Certification study matrices (src/cert_matrix/, one data file per exam) ride along too.
import subprocess, glob
for exam in sorted(glob.glob(os.path.join(os.path.dirname(HERE), 'cert_matrix', '*.json'))):
    subprocess.run([sys.executable, os.path.join(os.path.dirname(HERE), 'cert_matrix', 'build_matrix.py'), exam, dest], check=True)



def player_steps(path):
    h = open(os.path.join(dest, path, 'index.html'), encoding='utf-8').read()
    S, _ = json.JSONDecoder().raw_decode(h, h.index('const S0 = ') + 11)
    return max(s.get('g') or 0 for s in S)


def thumb(t):
    fig, (x0, y0, x1, y1) = t['thumb']
    im = Image.open(os.path.join(dest, t['path'], 'img', fig + '.png')).convert('RGB')
    w, h = im.size
    im = im.crop((round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)))
    im.thumbnail((720, 440), Image.LANCZOS)
    name = t['path'].strip('/').replace('/', '-') + '.png'
    os.makedirs(os.path.join(dest, 'thumbs'), exist_ok=True)
    im.save(os.path.join(dest, 'thumbs', name))
    return 'thumbs/' + name


ICON = {  # small line drawings for the practice tools, in the house colors
    'matrix': ('<svg viewBox="0 0 240 140" aria-hidden="true"><rect x="40" y="22" width="160" height="96" rx="6" fill="#fff" stroke="#9AA2AD" stroke-width="1.5"/>'
               + ''.join(f'<line x1="40" y1="{y}" x2="200" y2="{y}" stroke="#E3E6EA" stroke-width="1.5"/>' for y in (46, 70, 94))
               + '<line x1="96" y1="22" x2="96" y2="118" stroke="#E3E6EA" stroke-width="1.5"/>'
               + '<rect x="52" y="30" width="34" height="8" rx="2" fill="#5E6773"/><rect x="52" y="54" width="28" height="8" rx="2" fill="#9AA2AD"/>'
               + '<rect x="52" y="78" width="32" height="8" rx="2" fill="#9AA2AD"/><rect x="52" y="102" width="24" height="8" rx="2" fill="#9AA2AD"/>'
               + '<circle cx="116" cy="58" r="7" fill="#1E2329"/><circle cx="144" cy="58" r="7" fill="#fff" stroke="#1E2329" stroke-width="2.5"/><path d="M144 51 a7 7 0 0 0 0 14 z" fill="#1E2329"/>'
               + '<circle cx="172" cy="82" r="7" fill="#1E2329"/><circle cx="116" cy="82" r="7" fill="#fff" stroke="#9AA2AD" stroke-width="2"/>'
               + '<rect x="108" y="100" width="72" height="12" rx="6" fill="#FFF4DC"/></svg>'),  # skill rows, tutorial columns, the three dot levels
    'stack': '<svg viewBox="0 0 240 140" aria-hidden="true"><line x1="20" y1="96" x2="220" y2="96" stroke="#9AA2AD" stroke-width="2"/>'
             + ''.join(f'<line x1="{x}" y1="90" x2="{x}" y2="102" stroke="#9AA2AD" stroke-width="2"/>' for x in range(20, 221, 25))
             + '<rect x="58" y="52" width="70" height="26" rx="3" fill="#E8F0FB" stroke="#1f5fbf" stroke-width="2.5"/>'
             + '<rect x="112" y="34" width="70" height="26" rx="3" fill="#FBEAE8" stroke="#b3261e" stroke-width="2.5"/>'
             + '<path d="M112 112 v-18 M128 112 v-18" stroke="#6A3D9A" stroke-width="2.5"/><path d="M112 116 h16" stroke="#6A3D9A" stroke-width="2.5"/></svg>',
    'basics': ('<svg viewBox="0 0 240 140" aria-hidden="true"><path d="M48 92 L120 50 L192 92 L120 134 Z" fill="#EEF0F3" stroke="#9AA2AD" stroke-width="1.5"/>'
               '<path d="M96 84 L96 40 L120 54 L120 98 Z" fill="#E8F0FB" stroke="#1E2329" stroke-width="2.5" stroke-linejoin="round"/>'
               '<path d="M144 84 L144 40 L120 54 L120 98 Z" fill="#D5E2F5" stroke="#1E2329" stroke-width="2.5" stroke-linejoin="round"/>'
               '<path d="M96 40 L120 26 L144 40 L120 54 Z" fill="#fff" stroke="#1E2329" stroke-width="2.5" stroke-linejoin="round"/>'
               '<path d="M96 84 L120 98 L144 84" fill="none" stroke="#0E9F8E" stroke-width="3" stroke-linejoin="round"/>'
               '<path d="M72 96 v-50" stroke="#7B3FBF" stroke-width="2.5"/><path d="M66 50 l6 -11 l6 11 z" fill="#7B3FBF"/></svg>'),  # a square sketch on a plane, extruded along its normal
    'persp': ('<svg viewBox="0 0 240 140" aria-hidden="true"><line x1="0" y1="40" x2="240" y2="40" stroke="#9AA2AD" stroke-width="2"/><path d="M8.0 40.0 L108.0 58.0 M8.0 40.0 L108.0 94.0 M232.0 40.0 L108.0 58.0 M232.0 40.0 L108.0 94.0 M80.0 53.0 L232.0 40.0 M146.0 52.5 L8.0 40.0" fill="none" stroke="#b3261e" stroke-width="1.2" stroke-dasharray="4 4"/><path d="M108.0 58.0 L80.0 53.0 L80.0 78.9 L108.0 94.0 Z" fill="#E8F0FB" stroke="#1E2329" stroke-width="2.5" stroke-linejoin="round"/><path d="M108.0 58.0 L146.0 52.5 L146.0 77.5 L108.0 94.0 Z" fill="#D5E2F5" stroke="#1E2329" stroke-width="2.5" stroke-linejoin="round"/><path d="M108.0 58.0 L80.0 53.0 L116.7 49.8 L146.0 52.5 Z" fill="#fff" stroke="#1E2329" stroke-width="2.5" stroke-linejoin="round"/><circle cx="8" cy="40" r="4" fill="#b3261e"/><circle cx="232" cy="40" r="4" fill="#b3261e"/></svg>'),  # true two-point perspective: receding edges run to the two vanishing points, verticals stay vertical
}
E = html.escape
sections, groups = '', {}
for t in SITE['tutorials']:
    groups.setdefault(t['series'], []).append(t)
for series, ts in groups.items():
    cards = ''.join(
        f'<a class="card" href="{t["path"]}"><div class="pic"><img src="{thumb(t)}" alt="Finished {E(t["name"])}" loading="lazy"></div>'
        f'<div class="body"><h3>{E(t["name"])}</h3><p>{E(t["blurb"])}</p><p class="meta">{player_steps(t["path"])} steps</p></div></a>'
        for t in ts)
    sections += f'<section><h2>{E(series)}</h2><div class="grid">{cards}</div></section>'


def tool_card(x):
    return (f'<a class="card" href="{E(x["url"])}"><div class="pic">'
            + (f'<img src="{E(x["thumb"])}" alt="{E(x.get("alt", x["name"]))}" loading="lazy">' if x.get('thumb') else ICON[x['icon']]) + '</div>'
            f'<div class="body"><h3>{E(x["name"])}</h3><p>{E(x["blurb"])}</p><p class="meta">{E(x.get("meta", "Practice tool"))}</p></div></a>')


# Practice tools, then Reference (study guides such as the certification matrices): a tool's "section" picks its group.
for head in ('Practice tools', 'Reference'):
    cards = ''.join(tool_card(x) for x in SITE.get('tools', []) if x.get('section', 'Practice tools') == head)
    if cards:
        sections += f'<section><h2>{head}</h2><div class="grid">{cards}</div></section>'

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>ME1670 SolidWorks tutorials</title>
<meta name="description" content="Click-through SolidWorks tutorials and practice tools for ME1670 Introduction to Engineering Graphics and Design at Georgia Tech.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto+Flex:opsz,wdth,wght@8..144,25..151,300..800&display=swap" rel="stylesheet">
<style>
:root{{--paper:#F4F5F7;--sheet:#fff;--rule:#E3E6EA;--ink:#1E2329;--ink2:#5E6773;--ink3:#9AA2AD;--pur:#6A3D9A;
--font:"Roboto Flex",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--paper);color:var(--ink);font:15px/1.5 var(--font)}}
header,main,footer{{max-width:1120px;margin:0 auto;padding:0 20px}}
header{{padding-top:56px;padding-bottom:8px}}
.kicker{{margin:0 0 6px;font-size:13px;font-weight:650;letter-spacing:.08em;text-transform:uppercase;color:var(--ink2)}}
h1{{margin:0;font-size:clamp(30px,4.6vw,44px);line-height:1.1;font-weight:720;font-stretch:88%;letter-spacing:-.01em}}
.lede{{margin:12px 0 0;max-width:640px;font-size:17px;color:var(--ink2)}}
section{{margin-top:40px}}
h2{{margin:0 0 14px;font-size:13px;font-weight:650;letter-spacing:.08em;text-transform:uppercase;color:var(--ink2);
display:flex;align-items:center;gap:14px}}
h2::after{{content:"";flex:1;height:1px;background:var(--rule)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px}}
.card{{display:flex;flex-direction:column;background:var(--sheet);border:1px solid var(--rule);border-radius:12px;overflow:hidden;
color:inherit;text-decoration:none;transition:border-color .15s,box-shadow .15s,transform .15s}}
.card:hover{{border-color:#C9CED5;box-shadow:0 6px 20px rgba(30,35,41,.08);transform:translateY(-2px)}}
.card:focus-visible{{outline:2px solid var(--pur);outline-offset:3px}}
.pic{{position:relative;aspect-ratio:16/10;background:#fff;border-bottom:1px solid var(--rule)}}
.pic img,.pic svg{{position:absolute;left:22px;top:18px;width:calc(100% - 44px);height:calc(100% - 36px);object-fit:contain;display:block}}
.body{{padding:14px 16px 16px;display:flex;flex-direction:column;flex:1}}
h3{{margin:0;font-size:18px;font-weight:680;line-height:1.25}}
.body p{{margin:6px 0 0;font-size:14px;color:var(--ink2)}}
.body .meta{{margin-top:auto;padding-top:12px;font-size:13px;font-weight:600;color:var(--ink3);font-variant-numeric:tabular-nums}}
footer{{margin-top:56px;padding-top:18px;padding-bottom:40px;border-top:1px solid var(--rule);font-size:13px;color:var(--ink3)}}
@media (prefers-reduced-motion:reduce){{.card{{transition:none}}.card:hover{{transform:none}}}}
</style></head>
<body>
<header><p class="kicker">ME1670 · Marty Jacobson</p><h1>SolidWorks tutorials</h1>
<p class="lede">Click-through tutorials for Introduction to Engineering Graphics and Design. Each one walks a part or assembly one click at a time, with the real SolidWorks window. Open them from the course in Canvas, or start here.</p></header>
<main>{sections}</main>
<footer>ME1670 Introduction to Engineering Graphics and Design, George W. Woodruff School of Mechanical Engineering, Georgia Tech.</footer>
</body></html>
'''
open(os.path.join(dest, '.nojekyll'), 'w').close()
open(os.path.join(dest, 'index.html'), 'w', encoding='utf-8').write(page)
print('site at', dest, len(SITE['tutorials']), 'tutorials,', len(SITE.get('tools', [])), 'tools')

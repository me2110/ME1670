"""Certification study matrix: which ME1670 tutorial teaches each exam topic (Dec 11, 2026).

python3 build_matrix.py <exam .json> <site checkout of me2110/me1670-tutorials> [icon library folder]

One data file per exam (cswa.json now, cswp.json later) gives the official exam topics, the skills under each, and
for every skill the lessons that teach it: F (taught click by click), R (used again), T (tested: an assignment the
student does on their own, checked against a solution video).
A skill with no tutorial shows as not covered yet. Writes <site>/<path>/index.html, one self-contained page in the
click-through players' look (Roboto Flex, paper gray, graphite ink). Source of truth for the depth codes:
src/ME1670_Skills_Register.md. Student-facing text: no en or em dashes.
A row's third field names its SolidWorks icon (swi_<name>.png from the course icon library, Dropbox
ME1670_SW_Icon_Library.zip). Icons are copied to <path>/img/ on the site. The library folder is only needed for a new
icon: otherwise the copy already on the site, or one in any player's img/ folder, is reused, so the publish script
can rebuild the page without the library."""
import sys, os, re, json, html, glob, shutil

data = json.load(open(sys.argv[1]))
site = sys.argv[2]
LIB = sys.argv[3] if len(sys.argv) > 3 else None
IMG = os.path.join(site, data['path'], 'img')


def icon(name):
    """Copy swi_<name>.png into the page's img/ folder (library, then this page, then any player) and return its tag."""
    if not name: return ''
    f = f'swi_{name}.png'
    dst = os.path.join(IMG, f)
    if not os.path.exists(dst):
        found = ([os.path.join(LIB, f)] if LIB else []) + glob.glob(os.path.join(site, '*', '*', 'img', f)) + glob.glob(os.path.join(site, '*', 'img', f))
        src = next((x for x in found if os.path.exists(x)), None)
        assert src, 'icon not found: ' + f
        os.makedirs(IMG, exist_ok=True); shutil.copy(src, dst)
    return f'<img class="ic" src="img/{f}" alt="" width="20" height="20">'
E = html.escape
COLS = data['columns']
LEVEL = {'F': ('Taught step by step', 'f'), 'R': ('Used again', 'r'), 'T': ('Tested in an assignment', 't')}


def cells(spec):
    out = {}
    for tok in spec.split():
        k, v = tok.split(':')
        assert k in {c['id'] for c in COLS} and v in LEVEL, tok
        out[k] = v
    return out


def link(col, inner, cls, extra=''):
    """A tutorial on the site links to it. A Canvas assignment has no stable URL across semesters, so it is plain."""
    if col.get('url'):
        return f'<a class="{cls}" href="{E(col["url"])}" target="_blank" rel="noopener"{extra}>{inner}</a>'
    return f'<span class="{cls}"{extra}>{inner}</span>'


def mark(level, col, skill):
    label, cls = LEVEL[level]
    return link(col, '', f'm {cls}', f' title="{E(col["name"])}: {label}" aria-label="{E(skill)}: {label} in {E(col["name"])}"')


# a column that starts a new group gets a rule on its left; practice (tested) columns get a tint
GS = {i for i, c in enumerate(COLS) if i and c['group'] != COLS[i - 1]['group']}
def ccls(i):
    return (' gs' if i in GS else '') + (' tc' if 'Practice' in COLS[i]['group'] else '')


# ---------- table (wide screens) and cards (phones) ----------
gslug = lambda g: re.sub(r'[^a-z0-9]+', '-', g.lower()).strip('-')
head = ''.join(f'<th scope="col" class="col g-{gslug(c["group"])}{ccls(i)}">'
               + link(c, f'<span class="nm">{E(c["name"])}</span>', 'hd') + '</th>' for i, c in enumerate(COLS))
# group row above the names: one cell per run of columns in the same group
groups = []
for i, c in enumerate(COLS):
    if groups and groups[-1][0] == c['group']: groups[-1][1] += 1
    else: groups.append([c['group'], 1, i])
ghead = ''.join(f'<th scope="colgroup" colspan="{n}" class="grp g-{gslug(g)}{ccls(i)}">{E(g)}</th>' for g, n, i in groups)
rows, cards, jump = '', '', ''
n_skill = n_gap = 0
for ti, t in enumerate(data['topics']):
    tid = f't{ti + 1}'
    jump += f'<a href="#{tid}">{E(t["name"])}</a>'
    rows += (f'<tr class="topic" id="{tid}"><th scope="rowgroup" colspan="{len(COLS) + 1}"><span class="tn">{E(t["name"])}</span>'
             f'<span class="te">{E(t["exam"])}</span></th></tr>')
    card_items = ''
    for row in t['rows']:
        skill, spec = row[0], row[1]; ic = icon(row[2] if len(row) > 2 else '')
        c = cells(spec); n_skill += 1
        gap = not c
        n_gap += gap
        tds = ''.join(f'<td class="{ccls(k).strip()}">{mark(c[col["id"]], col, skill) if col["id"] in c else ""}</td>' for k, col in enumerate(COLS))
        flag = '<span class="gapflag">Not in the course yet</span>' if gap else ''
        rows += f'<tr class="sk{" gap" if gap else ""}"><th scope="row"><span class="sn">{ic or '<span class="ic"></span>'}<span>{E(skill)}{flag}</span></span></th>{tds}</tr>'
        chips = ''.join(link(col, f'<i></i>{E(col["name"])}', f'chip {LEVEL[c[col["id"]]][1]}') for col in COLS if col['id'] in c)
        card_items += (f'<li class="{"gap" if gap else ""}"><span class="cs">{ic}{E(skill)}</span>'
                       f'<span class="chips">{chips}{flag}</span></li>')
    cards += f'<section class="card" id="c{tid}"><h3>{E(t["name"])}</h3><p class="te">{E(t["exam"])}</p><ul>{card_items}</ul></section>'

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>ME1670 {E(data["title"])}</title>
<meta name="description" content="{E(data["lede"])}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto+Flex:opsz,wdth,wght@8..144,25..151,300..800&display=swap" rel="stylesheet">
<style>
/* VOICE: a quiet lab handout. IDEA: the study map pinned beside the bench, one row per exam skill.
   PICTURE: the matrix itself; dots link straight to the tutorial. COLOUR and TYPE: ME1670 teaching-app tokens, Roboto Flex.
   LAYOUT: one column for a Canvas iframe; table above 760 px, topic cards below. */
:root{{--paper:#F4F5F7;--sheet:#fff;--fill:#EEF0F3;--rule:#E3E6EA;--ink:#1E2329;--ink2:#5E6773;--ink3:#9AA2AD;
--pur:#6A3D9A;--grn:#03893d;--amb:#9a6200;--ambf:#FFF4DC;
--font:"Roboto Flex",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--paper);color:var(--ink);font:15px/1.5 var(--font);overflow-x:clip}}
a{{color:inherit}}
:focus-visible{{outline:2px solid var(--pur);outline-offset:2px}}
header,main,footer{{max-width:1180px;margin:0 auto;padding:0 20px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body>

<style>
header{{padding-top:44px}}
.kicker{{margin:0 0 6px;font-size:13px;font-weight:650;letter-spacing:.08em;text-transform:uppercase;color:var(--ink2)}}
.kicker a{{text-decoration:none}}.kicker a:hover{{text-decoration:underline}}
h1{{margin:0;font-size:clamp(30px,4.6vw,44px);line-height:1.1;font-weight:720;font-stretch:88%;letter-spacing:-.01em;text-wrap:balance}}
.lede{{margin:12px 0 0;max-width:680px;font-size:17px;color:var(--ink2)}}
.exam{{margin:8px 0 0;max-width:680px;color:var(--ink2)}}
.stats{{display:flex;flex-wrap:wrap;gap:10px;margin:20px 0 0}}
.stat{{background:var(--sheet);border:1px solid var(--rule);border-radius:10px;padding:10px 16px}}
.stat b{{display:block;font-size:26px;font-weight:720;font-stretch:88%;line-height:1.1}}
.stat span{{font-size:13px;color:var(--ink2)}}
.stat.gapst b{{color:var(--amb)}}
</style>
<header>
<p class="kicker"><a href="../">ME1670 SolidWorks tutorials</a></p>
<h1>{E(data["title"])}</h1>
<p class="lede">{E(data["lede"])}</p>
<p class="exam">{E(data["exam_note"])}</p>
<div class="stats"><div class="stat"><b>{len(data["topics"])}</b><span>exam topics</span></div>
<div class="stat"><b>{n_skill - n_gap}</b><span>skills taught or tested</span></div>
<div class="stat gapst"><b>{n_gap}</b><span>to study elsewhere</span></div></div>
</header>

<style>
.bar{{position:sticky;top:0;z-index:5;background:var(--paper);padding:14px 0 10px;margin-top:22px;border-bottom:1px solid var(--rule)}}
.legend{{display:flex;flex-wrap:wrap;align-items:center;gap:8px 18px;font-size:14px;color:var(--ink2)}}
.legend .m{{pointer-events:none}}
.legend span{{display:inline-flex;align-items:center;gap:7px}}
.tog{{margin-left:auto;display:inline-flex;align-items:center;gap:8px;cursor:pointer;font-weight:600;color:var(--ink);min-height:44px}}
.tog input{{width:20px;height:20px;accent-color:var(--pur)}}
.jump{{display:flex;gap:6px;overflow-x:auto;padding:8px 0 2px;scrollbar-width:thin}}
.jump a{{flex:none;font-size:13px;font-weight:600;text-decoration:none;background:var(--sheet);border:1px solid var(--rule);border-radius:999px;padding:5px 11px;color:var(--ink2)}}
.jump a:hover{{color:var(--ink);border-color:var(--ink3)}}
.m{{display:inline-block;width:18px;height:18px;border-radius:50%;vertical-align:middle;flex:none}}
.m.f{{background:var(--ink)}}
.m.r{{background:linear-gradient(90deg,var(--ink) 50%,var(--sheet) 50%);box-shadow:inset 0 0 0 2px var(--ink)}}
.m.t{{background:radial-gradient(circle,var(--pur) 0 3px,var(--sheet) 3.5px);box-shadow:inset 0 0 0 2px var(--pur)}}
a.m:hover{{transform:scale(1.25)}}
.sn{{display:flex;align-items:flex-start;gap:8px}} .sn .ic{{margin-top:1px}}
.ic{{width:20px;height:20px;flex:none}}
tr.sk.gap img.ic{{opacity:.55}}
.gapflag{{display:inline-block;margin-left:8px;font-size:12px;font-weight:650;color:var(--amb);background:var(--ambf);border-radius:999px;padding:1px 9px;white-space:nowrap;vertical-align:1px}}
</style>
<main>
<div class="bar">
<div class="legend"><span><i class="m f"></i>Taught step by step</span><span><i class="m r"></i>Used again</span>
<span><i class="m t"></i>Tested in an assignment</span><span><span class="gapflag" style="margin:0">Not in the course yet</span></span>
<label class="tog"><input type="checkbox" id="gaps"> Show only skills to study elsewhere</label></div>
<nav class="jump" aria-label="Exam topics">{jump}</nav>
</div>

<style>
.wrap{{background:var(--sheet);border:1px solid var(--rule);border-radius:12px;margin-top:16px;overflow-x:auto}}
table{{border-collapse:separate;border-spacing:0;width:100%;font-size:14px}}
thead th{{background:var(--sheet)}}
th.col{{vertical-align:bottom;padding:8px 0 10px;border-bottom:1px solid var(--rule);width:40px;min-width:40px;height:160px}}
thead tr:first-child th{{height:auto}}
th.col .hd{{display:block;margin:0 auto;writing-mode:vertical-rl;transform:rotate(180deg);text-decoration:none;text-align:left;line-height:1.1;height:148px;white-space:normal}}
th.col a.hd:hover .nm{{text-decoration:underline}}
th.grp{{font-size:11px;font-weight:650;letter-spacing:.06em;text-transform:uppercase;color:var(--ink3);padding:10px 4px 4px;text-align:center;white-space:nowrap;position:static}}
th.col .nm{{font-weight:600;font-size:13px;font-stretch:88%}}
th.grp.g-a1,th.grp.tc{{color:var(--pur)}}
.tc{{background:#FAF8FD}} thead th.tc{{background:#FAF8FD}}
th.corner{{text-align:left;vertical-align:bottom;padding:12px 16px 10px;border-bottom:1px solid var(--rule);font-size:13px;color:var(--ink2);font-weight:600;min-width:250px}}
tr.topic th{{text-align:left;background:var(--fill);padding:9px 16px;border-top:1px solid var(--rule);scroll-margin-top:120px}}
tr.topic .tn{{font-weight:720;font-size:15px}}
tr.topic .te{{margin-left:10px;font-weight:400;color:var(--ink2);font-size:13px}}
tr.sk th{{text-align:left;font-weight:500;padding:8px 16px;border-top:1px solid var(--rule);position:sticky;left:0;background:var(--sheet);z-index:1}}
tr.sk td{{text-align:center;border-top:1px solid var(--rule);padding:6px 0}}
tr.sk:hover th,tr.sk:hover td{{background:#F3F4F7}}
tr.sk.gap th{{color:var(--ink2)}}
.gs{{border-left:1px solid var(--rule)}}
.cards{{display:none}}
body.only-gaps tr.sk:not(.gap){{display:none}}
body.only-gaps .card li:not(.gap){{display:none}}
@media (max-width:760px){{
 .wrap{{display:none}}.cards{{display:grid;gap:12px;margin-top:14px}}
 .card{{background:var(--sheet);border:1px solid var(--rule);border-radius:12px;padding:14px 16px;scroll-margin-top:120px}}
 .card h3{{margin:0;font-size:17px}} .card .te{{margin:2px 0 8px;font-size:13px;color:var(--ink2)}}
 .card ul{{list-style:none;margin:0;padding:0}} .card li{{border-top:1px solid var(--rule);padding:9px 0}}
 .cs{{display:flex;align-items:center;gap:8px;font-weight:600;margin-bottom:5px}}
 .chips{{display:flex;flex-wrap:wrap;gap:6px}}
 .chip{{display:inline-flex;align-items:center;gap:6px;font-size:13px;text-decoration:none;border:1px solid var(--rule);border-radius:999px;padding:4px 10px 4px 6px;min-height:32px}}
 .chip i{{width:14px;height:14px;border-radius:50%;flex:none}}
 .chip.f i{{background:var(--ink)}} .chip.r i{{background:linear-gradient(90deg,var(--ink) 50%,#fff 50%);box-shadow:inset 0 0 0 2px var(--ink)}}
 .chip.t i{{background:radial-gradient(circle,var(--pur) 0 2.5px,#fff 3px);box-shadow:inset 0 0 0 2px var(--pur)}}
 .gapflag{{margin-left:0}}
 .tog{{margin-left:0}}
}}
</style>
<div class="wrap"><table>
<thead><tr><th class="corner" rowspan="2" scope="col">Exam topic and skill</th>{ghead}</tr><tr>{head}</tr></thead>
<tbody>{rows}</tbody></table></div>
<div class="cards">{cards}</div>

<style>
.how{{margin:28px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:12px}}
.how div{{background:var(--sheet);border:1px solid var(--rule);border-radius:12px;padding:14px 16px}}
.how h2{{margin:0 0 4px;font-size:15px}} .how p{{margin:0;color:var(--ink2)}}
footer{{padding:24px 20px 48px;font-size:13px;color:var(--ink3)}}
</style>
<div class="how">
<div><h2>How to use it</h2><p>Find a skill you are unsure of and click a dot. A solid dot opens the tutorial that teaches it step by step. Redo that part of the tutorial, then try the skill on a part of your own. A purple ring marks a practice assignment in Canvas that tests the skill: do it on your own, then check your work against its solution video.</p></div>
<div><h2>Not in the course yet</h2><p>These skills are on the exam but not yet in an ME1670 tutorial or assignment. Practice them with the SOLIDWORKS CSWA practice problems and sample exam, and ask in class if you get stuck.</p></div>
</div>
</main>
<footer>Exam topics from the <a href="{E(data["source"]["url"])}" target="_blank" rel="noopener">{E(data["source"]["text"])}</a>. The exam can include related topics not listed here.</footer>

<script>{{
const box=document.getElementById('gaps');
try{{box.checked=localStorage.getItem('me1670-{data["exam"].lower()}-gaps')==='1'}}catch(e){{}}
const set=()=>{{document.body.classList.toggle('only-gaps',box.checked);try{{localStorage.setItem('me1670-{data["exam"].lower()}-gaps',box.checked?'1':'0')}}catch(e){{}}}};
box.addEventListener('change',set);set();
const narrow=matchMedia('(max-width:760px)');
for(const a of document.querySelectorAll('.jump a'))a.addEventListener('click',e=>{{
  const id=a.getAttribute('href').slice(1),el=document.getElementById(narrow.matches?'c'+id:id);
  if(el){{e.preventDefault();el.scrollIntoView({{block:'start'}});history.replaceState(null,'','#'+id)}}}});
}}</script>
</body></html>
'''
for ch in ('—', '–'):
    assert ch not in page, 'en or em dash in student text'
out = os.path.join(site, data['path'])
os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
print(f'{data["exam"]} matrix: {len(data["topics"])} topics, {n_skill} skills, {n_gap} not covered yet -> {out}')

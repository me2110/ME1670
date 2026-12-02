"""Fix the Mastery Paths rules in the Spring 2027 build (Dec 1, 2026).

Usage: python3 patch_mastery.py <unzipped export dir> <out.imscc> [--no-zip]
Run on the same unzipped export folder as the other steps (any order; it touches only
external_content/conditional_release.json). Refuses to run twice (stops if an attestation already has a rule).

The export carries one rule, on QS Screener. This step:
  1. Fixes the 50 to 80% band so it releases A2 Completion (Accelerated) and Pro Completion (Accelerated)
     instead of A2 Completion (CSWA) and Pro Completion (CSWP). The 80% and up and below 50% bands are kept.
  2. Adds a rule on CSWA Attestation and one on CSWP Attestation: 100% releases
     Certificate Credit: First Module and Certificate Credit: Second Module.
Everything is found by title, so ids from a new export work too."""
import os, re, sys, json, glob, html, zipfile
X, OUT = sys.argv[1], sys.argv[2]
ZIP = '--no-zip' not in sys.argv
CR = os.path.join(X, 'external_content', 'conditional_release.json')

def rd(p): return open(p, encoding='utf-8').read()
# title -> assignment id (quizzes and graded surveys by assessment_meta.xml, pages by assignment_identifier)
ids = {}
for f in glob.glob(os.path.join(X, '*', 'assessment_meta.xml')):
    s = rd(f); t = re.search(r'<title>(.*?)</title>', s, re.S); a = re.search(r'<assignment identifier="([^"]+)"', s)
    if t and a: ids[html.unescape(t.group(1)).strip()] = a.group(1)
for f in glob.glob(os.path.join(X, 'wiki_content', '*.html')):
    s = rd(f); t = re.search(r'<title>(.*?)</title>', s, re.S); a = re.search(r'name="assignment_identifier" content="([^"]+)"', s)
    if t and a: ids[html.unescape(t.group(1)).strip()] = a.group(1)
def aid(title):
    assert title in ids, f'not found: {title}'
    return ids[title]
def setof(*titles): return [{'assignment_set_associations': [{'$canvas_assignment_id': aid(t)} for t in titles]}]

d = json.load(open(CR))
rules = d['rules']
scr = [r for r in rules if r['trigger_assignment_id']['$canvas_assignment_id'] == aid('QS Screener')]
assert len(scr) == 1, 'QS Screener rule not found'
mid = [r for r in scr[0]['scoring_ranges'] if r['lower_bound'] == 0.5 and r['upper_bound'] == 0.8]
assert len(mid) == 1, 'screener 50 to 80 band not found'
mid[0]['assignment_sets'] = setof('QS Your Track: CSWA Accelerated', 'A2 Completion (Accelerated)', 'Pro Completion (Accelerated)')

for att in ('CSWA Attestation', 'CSWP Attestation'):
    assert not any(r['trigger_assignment_id']['$canvas_assignment_id'] == aid(att) for r in rules), f'{att} already has a rule'
    rules.append({'trigger_assignment_id': {'$canvas_assignment_id': aid(att)},
                  'scoring_ranges': [{'lower_bound': 1.0, 'upper_bound': None,
                                      'assignment_sets': setof('Certificate Credit: First Module', 'Certificate Credit: Second Module')}]})
json.dump(d, open(CR, 'w'), indent=1)

names = {v: k for k, v in ids.items()}
for r in rules:
    print('rule on', names[r['trigger_assignment_id']['$canvas_assignment_id']])
    for sr in r['scoring_ranges']:
        rel = [names[a['$canvas_assignment_id']] for s in sr['assignment_sets'] for a in s['assignment_set_associations']]
        print(f"  {sr['lower_bound']} to {sr['upper_bound']}: {', '.join(rel)}")
if ZIP:
    if os.path.exists(OUT): os.remove(OUT)
    with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(X):
            for fn in files:
                full = os.path.join(root, fn); z.write(full, os.path.relpath(full, X))
    print('wrote', OUT, os.path.getsize(OUT) // 1024 // 1024, 'MB')

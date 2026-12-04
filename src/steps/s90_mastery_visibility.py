"""v4 step: make every item a Mastery Path releases visible only through Mastery Paths (Dec 2, 2026).

Usage: python3 s90_mastery_visibility.py <course dir>   (runs after patch_mastery.py, see build.sh)

The export brings the Your Track pages in with a "Mastery Paths" override, but the completion surveys
and certificate credit claims come in visible to everyone. With the missing-submission policy on,
every student would then get a 0 for every other track's survey. This step gives each released quiz
or assignment the Mastery Paths (Noop) override and turns on only_visible_to_overrides, so a student
sees only what their path released. Items are read from conditional_release.json, so it follows the rules."""
import os, re, sys, json, glob

X = sys.argv[1]
cr = json.load(open(os.path.join(X, 'external_content', 'conditional_release.json'), encoding='utf-8'))
released = {a['$canvas_assignment_id'] for r in cr['rules'] for sr in r['scoring_ranges']
            for st in sr['assignment_sets'] for a in st['assignment_set_associations']}
OV = ('<assignment_overrides>\n      <override set_type="Noop" set_id="1" title="Mastery Paths"/>\n    </assignment_overrides>')
done = []
for f in glob.glob(os.path.join(X, '*', 'assessment_meta.xml')) + glob.glob(os.path.join(X, '*', 'assignment_settings.xml')):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<assignment identifier="([^"]+)"', s)
    if not m or m.group(1) not in released: continue
    s = re.sub(r'<assignment_overrides>.*?</assignment_overrides>|<assignment_overrides/>', OV, s, count=1, flags=re.S)
    s = s.replace('<only_visible_to_overrides>false</only_visible_to_overrides>', '<only_visible_to_overrides>true</only_visible_to_overrides>')
    open(f, 'w', encoding='utf-8').write(s)
    done.append(re.search(r'<title>(.*?)</title>', s).group(1))
pages = []
for f in glob.glob(os.path.join(X, 'wiki_content', '*.html')):
    m = re.search(r'name="assignment_identifier" content="([^"]+)"', open(f, encoding='utf-8').read())
    if m and m.group(1) in released: pages.append(f)
print(f's90 done: Mastery Paths override on {len(done)} quizzes ({", ".join(sorted(done))}); {len(pages)} pages already had it')
missing = len(released) - len(done) - len(pages)
assert missing == 0, f'{missing} released items not found'

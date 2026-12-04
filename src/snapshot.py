"""Write a text snapshot of a Canvas course export into the repo (Dec 2, 2026).

Usage: python3 snapshot.py <unzipped export dir> <out dir, e.g. baseline/>

Writes one readable file per item, named by title, with Canvas ids stripped, so
`git diff` between two snapshots shows only real changes:
  pages/<title>.html        page body (images shown as their file names)
  quizzes/<title>.txt       quiz description and every question and answer
  assignments/<title>.html  assignment description
  inventory.csv             module structure (inventory.py)
The out dir is replaced each run. Reads the export only."""
import os, re, sys, glob, html, shutil, subprocess

X, OUT = sys.argv[1], sys.argv[2]
shutil.rmtree(OUT, ignore_errors=True)
for d in ('pages', 'quizzes', 'assignments'): os.makedirs(os.path.join(OUT, d))

def rd(p): return open(p, encoding='utf-8').read()
def safe(t): return re.sub(r'[\\/:*?"<>|]', '_', html.unescape(t)).strip()[:120]
def clean(s):
    s = re.sub(r'g[0-9a-f]{32}', '', s)
    s = re.sub(r'\$IMS-CC-FILEBASE\$/[^"]*?/([^/"?]+)(\?[^"]*)?"', r'\1"', s)  # keep image file names only
    s = re.sub(r'\s+loading="lazy"', '', s)
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    s = re.sub(r'>\s*<', '>\n<', s)  # one tag per line so diffs stay readable
    return s.strip() + '\n'
def write(sub, title, body, ext):
    p = os.path.join(OUT, sub, safe(title) + ext)
    n = 2
    while os.path.exists(p): p = os.path.join(OUT, sub, f'{safe(title)} ({n}){ext}'); n += 1
    open(p, 'w', encoding='utf-8').write(body)

for f in glob.glob(os.path.join(X, 'wiki_content', '*.html')):
    s = rd(f); t = re.search(r'<title>(.*?)</title>', s, re.S).group(1)
    body = re.search(r'<body>(.*)</body>', s, re.S)
    write('pages', t, clean(body.group(1) if body else s), '.html')

for f in glob.glob(os.path.join(X, '*', 'assessment_meta.xml')):
    meta = rd(f); t = re.search(r'<title>(.*?)</title>', meta).group(1)
    qid = re.search(r'<quiz identifier="([^"]+)"', meta).group(1)
    desc = html.unescape(re.search(r'<description>(.*?)</description>', meta, re.S).group(1)) if '<description>' in meta else ''
    lines = ['DESCRIPTION', clean(desc)]
    q = os.path.join(X, 'non_cc_assessments', qid + '.xml.qti')
    if os.path.exists(q):
        for item in re.findall(r'<item [^>]*title="([^"]*)"[^>]*>(.*?)</item>', rd(q), re.S):
            texts = [html.unescape(m) for m in re.findall(r'<mattext texttype="text/html">(.*?)</mattext>', item[1], re.S)]
            qtype = re.search(r'<fieldlabel>question_type</fieldlabel>\s*<fieldentry>(.*?)</fieldentry>', item[1])
            lines += ['', f'QUESTION: {html.unescape(item[0])} [{qtype.group(1) if qtype else "?"}]'] + [clean(x) for x in texts]
    write('quizzes', t, '\n'.join(lines), '.txt')

for f in glob.glob(os.path.join(X, '*', 'assignment_settings.xml')):
    t = re.search(r'<title>(.*?)</title>', rd(f)).group(1)
    for h in glob.glob(os.path.join(os.path.dirname(f), '*.html')):
        body = re.search(r'<body>(.*)</body>', rd(h), re.S)
        write('assignments', t, clean(body.group(1) if body else rd(h)), '.html')

subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inventory.py'),
                X, os.path.join(OUT, 'inventory.csv')], check=True, stderr=subprocess.DEVNULL)
print('snapshot written to', OUT, {d: len(os.listdir(os.path.join(OUT, d))) for d in ('pages', 'quizzes', 'assignments')})

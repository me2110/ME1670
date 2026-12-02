"""v4 step: restore the bold text Canvas stripped on import (Dec 2, 2026).

Usage: python3 s06_restore_bold.py <unzipped baseline export>

Canvas's HTML cleanup dropped `font-weight: bold` from inline styles when v3 was imported
(808 places: the navy feature-box titles, step numbers and labels on the coilover, Dos and Don'ts,
Mates and Visualize pages). It leaves a double space where the property was ("22px;  vertical-align"),
which is how this step finds them: every one of the 808 was mid-style, so the signature is exact.
The content of each such element is wrapped in <strong>, which Canvas keeps.
New page builders should use <strong>, not font-weight, for the same reason."""
import os, re, sys, glob

X = sys.argv[1]
OPEN = re.compile(r'<(span|p|td|div|li|th)( [^>]*?style="[^"]*;  [^"]*"[^>]*)>')

def close_index(s, tag, start):
    depth, pat = 1, re.compile(rf'<{tag}[\s>]|</{tag}>')
    for m in pat.finditer(s, start):
        depth += -1 if m.group(0).startswith('</') else 1
        if depth == 0: return m.start()
    raise ValueError('unclosed ' + tag)

total = 0
for f in glob.glob(os.path.join(X, 'wiki_content', '*.html')) + glob.glob(os.path.join(X, '*', '*.html')):
    s = open(f, encoding='utf-8').read(); n = 0
    while True:
        m = OPEN.search(s)
        if not m: break
        tag, attrs = m.group(1), m.group(2).replace(';  ', '; ')
        end = close_index(s, tag, m.end())
        inner = s[m.end():end]
        s = s[:m.start()] + f'<{tag}{attrs}><strong>' + inner + '</strong>' + s[end:]
        n += 1
    if n:
        open(f, 'w', encoding='utf-8').write(s); total += n
print('s06 done: bold restored in', total, 'elements')

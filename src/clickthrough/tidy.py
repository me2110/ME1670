"""One action per card (Marty, Dec 9). Splits a step whose card also says 'Green check' into the step itself and a
Green check click on the PropertyManager OK, found in the same screenshot. Anything else that still names a second
action is printed for review."""
import re, os
from gcheck import find_ok
GC = re.compile(r'\s*(<strong>)?Green check(</strong>)?\s*(✅)?\s*\.?\s*(✅)?\s*$')
def plain(h): return re.sub(r'<[^>]+>', '', h).strip()
def tidy(S, IMG, name=''):
    out, n_split, review = [], 0, []
    for s in S:
        h = s.get('html', '')
        if s.get('kind') == 'act' and GC.search(h) and not plain(h).startswith('Green check') and s.get('f'):
            ok = find_ok(f"{IMG}/{s['f']}.png")
            if ok:
                first = dict(s); first['html'] = GC.sub('', h).rstrip(' ,;')
                if not first['html'].endswith(('.', '?', '!', '>')): first['html'] += '.'
                notes = {k: first.pop(k) for k in ('info', 'hint', 'pro', 'tryit', 'tip', 'check') if k in first}
                out.append(first)
                out.append(dict(sec=s['sec'], f=s['f'], kind='act', act='click', t={'ring': [round(ok[0]), round(ok[1]), 14]}, html='Green check ✅.', **notes))
                n_split += 1; continue
            review.append(('no PM green check found', plain(h)))
        if s.get('kind') == 'act' and re.search(r'\bthen\b|, (click|pick|select)\b|\. (Click|Pick|Select|Press|Type)\b', plain(h), re.I):
            review.append(('second action?', plain(h)[:120]))
        out.append(s)
    for r in review: print('REVIEW', name, r[0] + ':', r[1])
    print(name, n_split, 'green checks split,', len(review), 'to review')
    return out

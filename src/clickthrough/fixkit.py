"""Helpers for the one-action-per-card fixes (Marty, Dec 9). Each tutorial's build ends with its own list of rewrites."""
import re, json
from gcheck import find_ok
def plain(h): return re.sub(r'<[^>]+>', '', h or '').strip()
def B(*b): return {'box': list(b)}
def R(*r): return {'ring': list(r)}
NOTES = ('info', 'hint', 'pro', 'tryit', 'tip', 'check')
def ok_ring(IMG, f):
    o = find_ok(f'{IMG}/{f}.png'); assert o, 'no PM green check on ' + f
    return {'ring': [round(o[0]), round(o[1]), 14]}
def find(S, prefix, f=None, start=0):
    for i in range(start, len(S)):
        if plain(S[i].get('html')).startswith(prefix) and (f is None or S[i].get('f') == f): return i
    raise KeyError(prefix)
def rewrite(S, IMG, prefix, rows, f=None, plate=None):
    """Replace the step whose text starts with prefix by rows: (html, act, target[, key]). act 'ex' = no cursor,
    target 'OK' = the PropertyManager green check on that plate. Notes stay on the last row."""
    i = find(S, prefix, f); o = S[i]; out = []
    for html, act, t, *k in rows:
        s = dict(sec=o['sec'], f=plate or o['f'], html=html)
        if act == 'ex': s['kind'] = 'ex'
        else: s.update(kind='act', act=act, t=ok_ring(IMG, s['f']) if t == 'OK' else t)
        if k: s['key'] = k[0]
        for kk in ('arc', 'kp', 'nocur'):
            if kk in o and act == o.get('act') and t == o.get('t'): s[kk] = o[kk]
        out.append(s)
    for k in NOTES:
        if k in o: out[-1][k] = o[k]
    S[i:i + 1] = out
    return i
def retarget_ok(S, IMG, f, html_prefix='Green check'):
    """A standalone Green check step whose target is a field: point it at the PM OK."""
    for s in S:
        if s.get('f') == f and s.get('kind') == 'act' and plain(s.get('html')).startswith(html_prefix): s['t'] = ok_ring(IMG, f); s['act'] = 'click'; s.pop('key', None)


def click_cmds(S, table):
    """Dec 10 (Marty): a step that names a command always shows its click. table: [(plate, html prefix, target)].
    Turns the matching text-only step on that plate into a click. Every row must match once."""
    for f, pre, t in table:
        k = [i for i, s in enumerate(S) if s.get('f') == f and s.get('kind') == 'ex' and plain(s.get('html')).startswith(pre)]
        assert len(k) == 1, (f, pre, k)
        S[k[0]].update(kind='act', act='click', t=t)

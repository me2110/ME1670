"""Steps and sub-steps (Marty, Dec 10): consecutive sub-steps that make one logical action (start a sketch,
add a dimension, apply a feature) share one numbered step. Next still advances one sub-step at a time.

A step closes after a green check, Esc, Enter, OK, Close or Save, after a measurement check, at a new section,
and around picture steps (feature intros, drawings). A long run splits where the screenshot changes.
A step may set g_new=True to force a new step there, g_join=True to stay with the one before, and gt to name it.
Writes on each step: g (step number, from 1), n (sub-step number in that step), gt (step title)."""
import re

plain = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h or '')).replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&').strip()
CLOSE = re.compile(r'^(Green check|Click the green check|Click green check)|Press (Esc|Enter)|\b(Click|Press) (OK|Close|Save)\b|^(OK|Close|Save)\b', re.I)
FEAT = re.compile(r'img/swi_(features|assembly|tools|view|annotation)__([a-z_]+)\.png[^>]*>\s*(?:<strong>)?([^<.,:]+)')
TOOL = re.compile(r'img/swi_(sketch|relations_and_menus|standard)__([a-z_]+)\.png[^>]*>\s*(?:<strong>)?([^<.,:]+)')
MAX = 7

def title(steps):
    for s in steps:
        if s.get('gt'): return s['gt']
    for s in steps:   # a picture step that opens a feature names it
        m = re.match(r'\s*<strong>([^<]{4,80})</strong>', s.get('html', ''))
        if s['kind'] != 'act' and m: return m.group(1).rstrip('.')
    v = [x['key'][5:] for x in steps if x.get('act') == 'type' and x.get('key', '').startswith('Type ')]
    for rx in (FEAT, TOOL):
        for s in steps:
            m = rx.search(s.get('html', ''))
            if m and m.group(2) not in ('ok', 'sketch_or_exit_sketch', 'new', 'save'):
                if m.group(2) == 'smart_dimension': return 'Dimension ' + ', '.join(v) if v else 'Smart Dimension'
                return m.group(3).strip()
    if v: return 'Dimension ' + ', '.join(v)
    for s in steps:
        m = re.search(r'img/swi_relations__([a-z_]+)\.png[^>]*>\s*(?:<strong>)?([^<.,:]+)', s.get('html', ''))
        if m: return 'Relation: ' + m.group(2).strip()
    for s in steps:
        if 'sketch_or_exit_sketch' in s.get('html', ''): return 'Start the sketch'
    t = plain(steps[0].get('html', '')).split('. ')[0].rstrip('.')
    return t if len(t) <= 60 else t[:57].rsplit(' ', 1)[0] + '...'

START = re.compile(r'^\s*(<img[^>]*>\s*)?(<strong>)?(Extruded (Boss|Cut)|Revolved (Boss|Cut)|Fillet|Chamfer|Mirror\b|Hole Wizard|Circular Pattern|Linear Pattern|Insert > Features|Insert Components|Mate\b)|^\s*(Features tab|Evaluate tab|Assembly tab|<img class="ic" src="img/swi_(features|assembly)__)|^\s*(Click )?(<strong>)?(Front|Top|Right) Plane(</strong>)? in the|^\s*Sketch on', re.I)

SDIM = re.compile(r'^\s*(With |Pick )?(<img[^>]*swi_relations_and_menus__smart_dimension[^>]*>\s*)?(<strong>)?Smart Dimension')
TOOLSTART = re.compile(r'^\s*(Pick |With |Click )?(the )?<img class="ic" src="img/swi_sketch__(?!sketch_or_exit_sketch)')

def group(S, act_plates=None):
    act_plates = act_plates or {s['f'] for s in S if s['kind'] == 'act'}
    first = {id(s) for i, s in enumerate(S) if i == 0 or S[i - 1]['sec'] != s['sec']}
    pic = lambda s: s['kind'] == 'html' or (s['kind'] == 'ex' and s.get('f') not in act_plates
                                             and (id(s) in first or re.match(r'\s*<strong>(Feature|Step) \d', s.get('html', '')) is not None))
    G, cur, closed = [], None, True
    for s in S:
        h = s.get('html', '')
        narr = cur is not None and (s['kind'] == 'ex' or s.get('act') == 'look') and not pic(s) and not pic(cur[-1]) and s['sec'] == cur[-1]['sec'] and not START.search(h) and not SDIM.search(h) and not TOOLSTART.search(h)
        if closed and narr and not s.get('g_new'):   # a remark after the closing click stays with its step
            cur.append(s); closed = closed or bool(s.get('check')); continue
        new = (cur is None or closed or s['sec'] != cur[-1]['sec'] or pic(s) or pic(cur[-1]) or s.get('g_new')
               or (START.search(h) and len(cur) >= 2 and not re.search(r'arrow (under|next to|beside)|flyout', plain(cur[-1].get('html', ''))))
               or (SDIM.search(h) and len(cur) >= 2)
               or (TOOLSTART.search(h) and any(TOOLSTART.search(x.get('html', '')) for x in cur))
               or (len(cur) >= MAX and s.get('f') != cur[-1].get('f') and s['kind'] == 'act' and s.get('act') != 'look'))
        if s.get('g_join') and cur is not None: new = False
        if new: G.append(cur := [])
        cur.append(s)
        closed = bool(CLOSE.search(plain(h))) or bool(s.get('check')) or (s.get('act') == 'click' and re.match(r'\s*(Click )?<img[^>]*swi_relations__', h) is not None)
    out = []
    for g in G:   # a lone sub-step joins the step before it
        if out and len(g) == 1 and not pic(g[0]) and not pic(out[-1][-1]) and g[0]['sec'] == out[-1][-1]['sec'] and not g[0].get('g_new') and not START.search(g[0].get('html', '')): out[-1] += g
        else: out.append(g)
    for k, g in enumerate(out, 1):
        t = title(g)
        for n, s in enumerate(g, 1): s['g'], s['n'], s['gt'] = k, n, t
    return out

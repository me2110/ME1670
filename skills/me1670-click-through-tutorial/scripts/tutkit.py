"""Helpers for writing a click-through step list. Import in <part>_steps.py:

    from tutkit import S, FIGALT, ex, act, panel, I, OK

All coordinates are pixels of the image named by f (for screen plates, the full SolidWorks window).
See references/spec.md, section Step schema."""
S = []        # the step list the builder reads
FIGALT = {}   # optional: figure name -> alt text (default: plain text of the first step that shows it)

def I(name):
    """Library icon inline, before the tool name: I('features__chamfer')."""
    return f'<img class="ic" src="img/swi_{name}.png" alt="" width="20" height="20">'

OK = I('standard__ok')

def ex(sec, f, html, **k):
    """Explainer figure (build plan, concept figure, drawing, feature Result/Drawing). Fitted, no cursor."""
    S.append(dict(sec=sec, f=f, kind='ex', html=html, **k))

def box(x0, y0, x1, y1): return {'box': [x0, y0, x1, y1]}
def ring(cx, cy, r): return {'ring': [cx, cy, r]}

def act(sec, f, a, t, html, **k):
    """One action on a screen plate. a: click | rclick | ctrl | type | wheel | look.
    t: box(...) or ring(...). k: n (badge number), p (click point), key (purple pill text), kp (pill point),
    arc [x0,y0,x1,y1,bend] (wheel), nocur, info, hint, pro, tryit, tip, check."""
    S.append(dict(sec=sec, f=f, kind='act', act=a, t=t, html=html, **k))

def panel(sec, html, head, rows, **k):
    """Table step with no picture (Try this, Another way)."""
    S.append(dict(sec=sec, kind='html', html=html, head=head, table=rows, **k))

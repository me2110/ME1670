# Spring Seat: one action per card (Marty, Dec 9). exec'd at the end of ss_build.py with S, IMG in scope.
from fixkit import rewrite, B, R, find, plain
rewrite(S, IMG, 'File > New > Part.', [('<strong>File > New > Part</strong>. Check the units at the bottom right of the status bar say <strong>MMGS</strong>.', 'ex', None),
        ('Right-click <strong>Material</strong> in the tree and pick <strong>Edit Material</strong>.', 'rclick', B(186, 326, 266, 344), 'Right-click')])
rewrite(S, IMG, 'Apply, then Close.', [('<strong>Apply</strong>.', 'click', B(837, 667, 886, 686)), ('<strong>Close</strong>.', 'click', B(902, 667, 951, 686)),
        ('Save as <strong>SpringSeat.SLDPRT</strong>.', 'ex', None)])
rewrite(S, IMG, 'Check the preview, then the green check.', [('Green check ✅ once the yellow preview looks right.', 'click', 'OK')])
rewrite(S, IMG, 'Open the Positions tab', [('Open the <strong>Positions</strong> tab.', 'click', B(127, 264, 208, 285)),
        ('Click the <strong>top face</strong>. The view turns to face it.', 'click', R(600, 560, 19))])
for f in ('ss_scr_115304', 'ss_scr_115446'):
    i = find(S, 'Ctrl+6 (Bottom view).', f); o = S[i]; t = o['t']
    rewrite(S, IMG, 'Ctrl+6 (Bottom view).', [('Press <strong>Ctrl+6</strong> for the Bottom view.', 'ex', None), ('Click ' + o['html'].split('Click ', 1)[1], 'click', t)], f=f)
rewrite(S, IMG, 'Blind, depth 8.5.', [('Direction 1: <strong>Blind</strong>.', 'look', B(88, 350, 262, 369)), ('Depth <strong>8.5</strong>.', 'type', B(88, 421, 262, 441), 'Type 8.5')])
rewrite(S, IMG, 'Blind, depth 10.', [('Direction 1: <strong>Blind</strong>.', 'look', B(88, 350, 262, 369)), ('Depth <strong>10</strong>. The preview should go up into the part.', 'type', B(88, 421, 262, 441), 'Type 10')])
for pre in ('Turn the view (wheel drag or arrow keys) to look up into the recess.', 'Turn the view (wheel drag or arrow keys) to look up under the flange.'):
    i = find(S, pre); o = dict(S[i]); a, b = o['html'].split(' Click ', 1)
    S[i] = dict(o, html=a); S[i].pop('n', None)
    c = dict(sec=o['sec'], f=o['f'], kind='act', act='click', t=o['t'], html='Click ' + b)
    if 'n' in o: c['n'] = o['n']
    S.insert(i + 1, c)
for s in S:   # a Green check on a field target points at the PropertyManager OK
    if s.get('kind') == 'act' and plain(s.get('html')).startswith('Green check'):
        from fixkit import ok_ring; s['t'] = ok_ring(IMG, s['f'])

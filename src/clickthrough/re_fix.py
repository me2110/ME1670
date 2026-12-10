# Rod End review fixes (Marty's artifact comments)
# Dec 9: purple "Unchecked" pill on the Direction 2 checkbox step
s = next(s for s in S if s.get('html', '').startswith('Uncheck <strong>Direction 2</strong>'))
s['key'] = 'Unchecked'; s['kp'] = [212, 578]  # right of the label, clear of the cursor
# Dec 9: one action per card
import sys as _s; _s.path.insert(0, '/home/claude/ct')
from fixkit import rewrite, B, R, find, plain, ok_ring
IMG = '/home/claude/ct/re/img'
def ic(n): return f'<img class="ic" src="img/{n}.png" alt="" width="20" height="20">'
rewrite(S, IMG, 'File > New > Part.', [('<strong>File > New > Part</strong>. Check the units at the bottom right of the status bar say <strong>MMGS</strong>.', 'ex', None),
        ('Right-click <strong>Material</strong> in the tree and pick <strong>Edit Material</strong>.', 'rclick', B(171, 325, 266, 344), 'Right-click')])
rewrite(S, IMG, 'Apply, then Close.', [('<strong>Apply</strong>.', 'click', B(837, 667, 886, 686)), ('<strong>Close</strong>.', 'click', B(902, 667, 951, 686)), ('Save as <strong>RodEnd.SLDPRT</strong>.', 'ex', None)])
for pre in ('Click straight up, watching for the', 'Up until the line touches the circle'):
    i = find(S, pre); o = S[i]; a, b = o['html'].split(' Press <strong>Esc</strong>.', 1)
    S[i] = dict(o, html=a + '.' if not a.endswith('.') else a)
    S.insert(i + 1, dict(sec=o['sec'], f=o['f'], kind='ex', html='Press <strong>Esc</strong>.' + b))
rewrite(S, IMG, 'Revolved Boss/Base. Click the axis line', [(ic('swi_features__revolved_boss_base') + '<strong>Revolved Boss/Base</strong>: click the <strong>axis line</strong> for Axis of Revolution.', 'click', R(753, 484, 19)),
        ('Blind, 360° are already set.', 'ex', None), ('Green check ✅.', 'click', 'OK')])
rewrite(S, IMG, 'Sketch on Front Plane. Corner Rectangle', [('Sketch on <strong>Front Plane</strong> and pick ' + ic('swi_sketch__corner_rectangle') + '<strong>Corner Rectangle</strong>.', 'ex', None),
        ('Click inside the neck for the first corner.', 'click', R(826, 504, 19))])
rewrite(S, IMG, 'then up and right, past the ball.', [('Click up and right, past the ball.', 'click', R(938, 214, 19))])
rewrite(S, IMG, 'Place it below the part. Type 8. Then dimension', [('Place it below the part. Type <strong>8</strong>.', 'type', R(799, 629, 19), 'Type 8'),
        ('Dimension the bottom edge to the origin the same way, placed to the right: <strong>13</strong>.', 'ex', None)])
rewrite(S, IMG, 'Then the bottom edge. Green check.', [("Click the rectangle's <strong>bottom edge</strong>.", 'click', R(891, 511, 19)), ('Green check ✅.', 'click', 'OK')])
rewrite(S, IMG, "Delete the chamfer's 4.00 dimension.", [("Delete the chamfer's 4.00 dimension.", 'ex', None), ("Click the chamfer's lower <strong>endpoint</strong> (a point).", 'click', R(872, 511, 19))])
rewrite(S, IMG, 'Place the angle below the chamfer.', [('Place the angle below the chamfer. Type <strong>62</strong>.', 'type', R(837, 548, 19), 'Type 62'),
        ('Dimension the right edge to the origin <strong>25</strong> (below) and the top edge to the origin <strong>60</strong> (right).', 'ex', None)])
rewrite(S, IMG, 'Extruded Cut. Set Direction 1 to Through All - Both.', [('<strong>Extruded Cut</strong>. Direction 1: <strong>Through All - Both</strong>.', 'click', B(88, 350, 262, 369)), ('Green check ✅.', 'click', 'OK')])
for pre, t in (('Mirror. Open the small feature tree', B(276, 151, 297, 172)), ('Mirror. Open the small tree.', B(276, 151, 297, 172))):
    rewrite(S, IMG, pre, [('Features tab > ' + ic('swi_features__mirror_feature') + '<strong>Mirror</strong>.', 'ex', None),
            ('Click the <strong>arrow</strong> at the top left of the graphics area to open the small feature tree.', 'click', t)])
for pre, feat in (('Click Right Plane in that tree. Cut-Extrude1', 'Cut-Extrude1'), ('Click Right Plane. Cut-Extrude3', 'Cut-Extrude3')):
    rewrite(S, IMG, pre, [(f'Click <strong>Right Plane</strong> in that tree. {feat} is already listed.', 'click', B(323, 327, 411, 348)), ('Green check ✅.', 'click', 'OK')])
rewrite(S, IMG, 'Sketch, then Ctrl+8', [(ic('swi_sketch__sketch_or_exit_sketch') + '<strong>Sketch</strong>.', 'click', B(9, 46, 48, 99)), ('Press <strong>Ctrl+8</strong> (Normal To).', 'ex', None)])
rewrite(S, IMG, 'Draw a circle. Click the circle.', [('Draw a circle anywhere on the face.', 'ex', None), ('Click the <strong>circle</strong>.', 'click', R(786, 253, 19))])
rewrite(S, IMG, 'Extruded Cut, Through All - Both. Green check.', [('<strong>Extruded Cut</strong>. Direction 1: <strong>Through All - Both</strong>.', 'click', B(88, 350, 262, 369)), ('Green check ✅.', 'click', 'OK')])
i = find(S, 'Fillet. Click the neck-to-flange edge.'); S[i]['html'] = S[i]['html'].replace('. Click', ': click', 1)
rewrite(S, IMG, 'The list shows Edge', [('The list shows Edge&lt;1> to Edge&lt;3> and nothing else.', 'look', B(87, 392, 239, 441)), ('Green check ✅.', 'click', 'OK')])
i = find(S, '5.25.'); S[i].update(html='Offset distance <strong>5.25</strong>.', act='type', key='Type 5.25')
i = find(S, 'Uncheck Direction 2. Green check.'); o = S[i]
S[i:i + 1] = [dict(o, html='Uncheck <strong>Direction 2</strong>.'), dict(sec=o['sec'], f=o['f'], kind='act', act='click', t=ok_ring(IMG, o['f']), html='Green check ✅.')]
rewrite(S, IMG, 'Ctrl+6 (Bottom view). Click the bottom face, then', [('Press <strong>Ctrl+6</strong> (Bottom view), click the <strong>bottom face</strong> and pick ' + ic('swi_sketch__sketch_or_exit_sketch') + '<strong>Sketch</strong>.', 'ex', None),
        (ic('swi_sketch__circle') + '<strong>Circle</strong>: click the <strong>origin</strong> for the center (look for the ' + ic('swi_relations__coincident') + 'coincident icon).', 'click', R(769, 422, 19)),
        ('Click outward to finish the circle.', 'click', R(840, 350, 19))])
rewrite(S, IMG, 'Extruded Cut, Blind, depth 15.', [('<strong>Extruded Cut</strong>, Blind. Depth <strong>15</strong>.', 'type', B(88, 421, 262, 441), 'Type 15'), ('Green check ✅.', 'click', 'OK')])

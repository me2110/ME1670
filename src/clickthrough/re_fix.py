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

# Dec 10 (Marty): simpler body plan. Three revolves (ball, neck, flange) from new full-screen captures in
# Dropbox QS Coilover/Rebuild/claude/rod_end_reshoot, a new-part click-through, and the old units and material steps kept.
from PIL import Image as _Im
RS = '/home/claude/ct/re_reshoot'
def P_(ts):
    k = 'rodend_rs_' + ts.replace('_', '')
    # cropped to 1662 x 1040, the same aspect as the 1266 x 792 frame, so the stage does not jump
    _Im.open(f'{RS}/{ts}.png').convert('RGB').crop((0, 0, 1662, 1040)).save(f'{IMG}/{k}.png', optimize=True)
    return k
def A_(sec, f, html, act, t, key=None, **kw):
    d = dict(sec=sec, f=f, kind='act', act=act, t=t, html=html, **kw)
    if key: d['key'] = key
    return d
def E_(sec, f, html): return dict(sec=sec, f=f, kind='ex', html=html)
OKR = R(16, 233, 13)
FT, RB = B(4, 118, 62, 135), B(68, 38, 128, 88)
p = {ts: P_(ts) for ts in ('16_45_40', '16_46_10', '16_46_22', '16_46_44', '16_47_12', '16_48_53', '16_49_07', '16_49_43', '16_49_50', '16_50_11',
                          '16_50_39', '16_50_54', '16_51_02', '16_51_18', '16_51_36', '16_52_02', '16_52_55', '16_53_20', '16_53_24', '16_53_39',
                          '16_53_57', '16_55_00', '16_55_27', '16_55_37', '16_55_48', '16_56_22')}
for k, v in {'16_45_40': 'SolidWorks with the File menu open and New at the top.', '16_46_10': 'New SOLIDWORKS Document dialog with Part selected.',
             '16_46_22': 'New part with Front Plane selected in the tree.', '16_46_44': 'Circle tool on the Front Plane at the origin.',
             '16_47_12': 'A circle drawn from the origin.', '16_48_53': 'Smart Dimension on the circle with 36 in the Modify box.',
             '16_49_07': 'Fully defined Ø36 circle.', '16_49_43': 'Line tool at the top quarter point of the circle.',
             '16_49_50': 'Vertical line to the bottom quarter point.', '16_50_11': 'Trim PropertyManager with Trim to closest.',
             '16_50_39': 'Revolve PropertyManager with the orange axis line.', '16_50_54': 'Revolve preview of the sphere with Line1 as the axis.',
             '16_51_02': 'The finished sphere.', '16_51_18': 'Front Plane selected over the sphere.', '16_51_36': 'Rectangle flyout with Corner Rectangle.',
             '16_52_02': 'Corner rectangle from the origin with on-screen entry.', '16_52_55': 'Fully defined 15.5 by 35 rectangle.',
             '16_53_20': 'Revolve with the orange axis line on the rectangle.', '16_53_24': 'Revolve preview of the neck cylinder.',
             '16_53_39': 'Ball and neck, Front Plane selected.', '16_53_57': 'Corner rectangle at the midpoint of the bottom edge.',
             '16_55_00': 'Flange rectangle 4 tall with the width entry box.', '16_55_27': 'Width entry box reading 43/2.',
             '16_55_37': 'Fully defined 21.5 by 4 flange rectangle.', '16_55_48': 'Revolve with the short orange axis line on the flange rectangle.',
             '16_56_22': 'Ball, neck and flange.'}.items():
    FIGALT[p[k]] = v
def ic_(n): return f'<img class="ic" src="img/{n}.png" alt="" width="20" height="20">'
SU = S[find(S, 'File > New > Part.')]['sec']
i = find(S, 'File > New > Part.')
S[i:i + 1] = [
    A_(SU, p['16_45_40'], 'Open SolidWorks. ' + ic_('swi_standard__new') + '<strong>File > New</strong>.', 'click', B(140, 42, 260, 60)),
    A_(SU, p['16_46_10'], 'Click <strong>Part</strong>.', 'click', B(680, 352, 792, 468)),
    A_(SU, p['16_46_10'], 'Click <strong>OK</strong>.', 'click', B(1028, 722, 1098, 742)),
    E_(SU, S[i]['f'], 'Check the units at the bottom right of the status bar say <strong>MMGS</strong>. If not, click them and pick MMGS.')]
a = next(k for k, s in enumerate(S) if s['sec'].startswith('Feature 1 of 6') and s['kind'] == 'ex' and 'Feature 1 of 6.' in s['html'])
F1 = S[a]['sec']
S[a]['html'] = ('<strong>Feature 1 of 6. Revolve the Body (Ball, Neck, and Flange).</strong> ' + ic_('swi_features__revolved_boss_base') +
                '<strong>Revolved Boss/Base</strong>, three times. The body is round about one axis, so each piece is a simple half profile on the '
                'Front Plane revolved 360°: first the Ø36 ball, then the Ø31 neck, then the Ø43 flange.')
b = find(S, 'Evaluate tab > ')
NUM = ('On-screen numeric entry is on in these screenshots, so the sizes are typed while the rectangle is drawn. '
       'If no entry box shows, click to finish the rectangle and add the two dimensions with Smart Dimension. '
       'To turn it on: Tools > Options > System Options > Sketch > <strong>Enable on screen numeric input on entity creation</strong>.')
S[a + 1:b] = [
    A_(F1, p['16_46_22'], 'Click <strong>Front Plane</strong> in the tree.', 'click', B(24, 327, 114, 348)),
    A_(F1, p['16_46_22'], 'Click ' + ic_('swi_sketch__sketch_or_exit_sketch') + '<strong>Sketch</strong> on the Sketch tab.', 'click', B(6, 38, 48, 100)),
    A_(F1, p['16_46_44'], 'Pick ' + ic_('swi_sketch__circle') + '<strong>Circle</strong>.', 'click', B(158, 38, 182, 60)),
    A_(F1, p['16_46_44'], 'Click the <strong>origin</strong> for the center. Look for the orange circle.', 'click', R(1072, 540, 16)),
    A_(F1, p['16_47_12'], 'Move out and click to finish the circle. Any size works.', 'click', R(1164, 403, 18)),
    E_(F1, p['16_48_53'], ic_('swi_relations_and_menus__smart_dimension') + '<strong>Smart Dimension</strong>: click the circle and place the dimension outside it.'),
    A_(F1, p['16_48_53'], 'Type <strong>36</strong> and press Enter.', 'type', B(900, 878, 1080, 898), 'Type 36'),
    E_(F1, p['16_49_07'], 'The circle turns black: Ø36, fully defined.'),
    A_(F1, p['16_49_07'], 'Pick ' + ic_('swi_sketch__line') + '<strong>Line</strong>.', 'click', B(118, 38, 145, 62)),
    A_(F1, p['16_49_43'], 'Click the <strong>top quarter point</strong> of the circle.', 'click', R(945, 240, 14)),
    A_(F1, p['16_49_50'], 'Click the <strong>bottom quarter point</strong>. The line is vertical through the center.', 'click', R(945, 747, 14)),
    E_(F1, p['16_49_50'], 'Press <strong>Esc</strong> twice.'),
    A_(F1, p['16_50_11'], ic_('swi_sketch__trim_entities') + '<strong>Trim Entities</strong>.', 'click', B(273, 40, 313, 87)),
    A_(F1, p['16_50_11'], 'Pick <strong>Trim to closest</strong>.', 'click', B(4, 585, 140, 620)),
    A_(F1, p['16_50_11'], 'Check <strong>Keep trimmed entities as construction geometry</strong>.', 'click', B(4, 640, 160, 668)),
    A_(F1, p['16_50_11'], 'Click the <strong>left side</strong> of the circle. It turns dashed, leaving a closed half circle.', 'click', R(696, 502, 16)),
    A_(F1, p['16_50_39'], 'Click the <strong>Features</strong> tab.', 'click', FT),
    A_(F1, p['16_50_39'], ic_('swi_features__revolved_boss_base') + '<strong>Revolved Boss/Base</strong>.', 'click', RB),
    A_(F1, p['16_50_39'], 'Axis of Revolution: click the <strong>orange line</strong>, the straight edge of the half circle.', 'click', R(1035, 640, 16)),
    A_(F1, p['16_50_54'], 'Line1 fills Axis of Revolution and the yellow preview is a sphere.', 'look', B(42, 281, 208, 302)),
    A_(F1, p['16_50_54'], 'Green check ✅.', 'click', OKR),
    E_(F1, p['16_51_02'], 'The ball. Next, the neck.'),
    A_(F1, p['16_51_18'], 'Click <strong>Front Plane</strong> in the tree.', 'click', B(22, 349, 112, 367)),
    A_(F1, p['16_51_18'], 'Click ' + ic_('swi_sketch__sketch_or_exit_sketch') + '<strong>Sketch</strong>.', 'click', B(6, 38, 48, 100)),
    A_(F1, p['16_51_36'], 'Open the rectangle flyout.', 'click', B(146, 58, 158, 78)),
    A_(F1, p['16_51_36'], 'Pick ' + ic_('swi_sketch__corner_rectangle') + '<strong>Corner Rectangle</strong>.', 'click', B(122, 92, 335, 111)),
    A_(F1, p['16_52_02'], 'Click the <strong>origin</strong> for the first corner. Look for the orange circle.', 'click', R(967, 527, 14)),
    A_(F1, p['16_52_02'], 'Move down and to the right. Do not click yet.', 'hover', R(1230, 927, 16)),
    A_(F1, p['16_52_02'], 'Type <strong>35</strong> for the height and press Tab.', 'type', B(893, 716, 932, 736), 'Type 35', info=NUM),
    A_(F1, p['16_52_02'], 'Type <strong>31/2</strong> for the width and press Enter. SolidWorks does the math: 15.5, half the Ø31 neck.', 'type', B(1000, 456, 1170, 476), 'Type 31/2'),
    E_(F1, p['16_52_55'], 'The sketch is fully defined: 35 tall, 15.5 wide.'),
    A_(F1, p['16_53_20'], 'Click the <strong>Features</strong> tab.', 'click', FT),
    A_(F1, p['16_53_20'], ic_('swi_features__revolved_boss_base') + '<strong>Revolved Boss/Base</strong>.', 'click', RB),
    A_(F1, p['16_53_20'], 'Axis of Revolution: click the <strong>orange line</strong>, the left edge on the origin.', 'click', R(932, 660, 14)),
    A_(F1, p['16_53_24'], 'Line2 fills Axis of Revolution and the preview is the neck.', 'look', B(42, 281, 208, 302)),
    A_(F1, p['16_53_24'], 'Green check ✅.', 'click', OKR),
    A_(F1, p['16_53_39'], 'Click <strong>Front Plane</strong> in the tree.', 'click', B(22, 349, 112, 367)),
    A_(F1, p['16_53_39'], 'Click ' + ic_('swi_sketch__sketch_or_exit_sketch') + '<strong>Sketch</strong>.', 'click', B(6, 38, 48, 100)),
    E_(F1, p['16_53_57'], 'Pick ' + ic_('swi_sketch__corner_rectangle') + '<strong>Corner Rectangle</strong> from the rectangle flyout.'),
    A_(F1, p['16_53_57'], 'Hover the <strong>midpoint</strong> of the bottom edge and click once.', 'click', R(911, 835, 14)),
    A_(F1, p['16_55_00'], 'Move up and to the right without clicking. Type <strong>4</strong> for the height and press Tab.', 'type', B(838, 790, 860, 830), 'Type 4'),
    A_(F1, p['16_55_27'], 'Type <strong>43/2</strong> for the width and press Enter.', 'type', B(1028, 880, 1066, 898), 'Type 43/2'),
    E_(F1, p['16_55_37'], 'The sketch is fully defined: 4 tall, 21.5 wide.'),
    A_(F1, p['16_55_48'], 'Click the <strong>Features</strong> tab.', 'click', FT),
    A_(F1, p['16_55_48'], ic_('swi_features__revolved_boss_base') + '<strong>Revolved Boss/Base</strong>.', 'click', RB),
    A_(F1, p['16_55_48'], 'Axis of Revolution: click the short <strong>orange line</strong> on the left of the flange rectangle.', 'click', R(918, 790, 12)),
    E_(F1, p['16_55_48'], 'Line7 fills Axis of Revolution and the preview is the flange.'),
    A_(F1, p['16_55_48'], 'Green check ✅.', 'click', OKR),
    E_(F1, p['16_56_22'], 'Ball, neck and flange: three revolves. Later screenshots show one Revolve1 in the tree, because they were made with the older one-sketch plan. The part and its mass are the same.')]

# Dec 10 (Marty): Feature 2 without the sketch chamfer. Rectangle, an angled line at 62°, trim, cut. Mirror steps unchanged.
q = {ts: P_(ts) for ts in ('16_59_43', '17_00_10', '17_00_27', '17_00_53', '17_01_10', '17_01_23', '17_01_49', '17_03_17', '17_05_11', '17_05_23',
                          '17_05_32', '17_05_39', '17_05_46', '17_06_21', '17_06_44', '17_06_53', '17_07_08', '17_07_12', '17_07_15', '17_07_43', '17_07_47')}
for k, v in {'16_59_43': 'Body with Front Plane selected.', '17_00_10': 'Corner rectangle drawn over the ball and neck.', '17_00_27': 'Under-defined rectangle.',
             '17_00_53': 'Smart Dimension from the rectangle bottom edge to the part bottom edge.', '17_01_10': '13 dimension placed to the right.',
             '17_01_23': 'Dimension from the origin to the rectangle left edge, placed above.', '17_01_49': '8 dimension, the rectangle still blue.',
             '17_03_17': 'Rectangle fully defined with 8, 30, 50 and 13.', '17_05_11': 'Line tool on the rectangle left edge below the seam.',
             '17_05_23': 'Line drawn down to the rectangle bottom edge.', '17_05_32': 'The blue angled line.', '17_05_39': 'Line end dragged onto the orange part edge.',
             '17_05_46': 'Line end locked to the part edge.', '17_06_21': 'Angle dimension between the two light blue lines.', '17_06_44': 'Modify box with 62.',
             '17_06_53': 'Fully defined sketch with the 62° angle.', '17_07_08': 'Trim to closest, first segment in orange.', '17_07_12': 'Second segment in orange.',
             '17_07_15': 'Shaded closed contour after trimming.', '17_07_43': 'Extruded Cut preview, Through All - Both.', '17_07_47': 'The first flat.'}.items():
    FIGALT[q[k]] = v
a = next(k for k, s in enumerate(S) if s['kind'] == 'ex' and 'Feature 2 of 6.' in s['html'])
F2 = S[a]['sec']
S[a]['html'] = ('<strong>Feature 2 of 6. Cut the Flats.</strong> ' + ic_('swi_features__extruded_cut') + '<strong>Extruded Cut, then Mirror.</strong> '
                'The flats are two parallel faces 16 apart (8 each side of center). Sketch one side as a rectangle with a 62° line across its lower corner, '
                'cut it, then mirror it so both always match.')
b = next(k for k, s in enumerate(S) if k > a and 'mirror_feature' in s['html'])
S[a + 1:b] = [
    A_(F2, q['16_59_43'], 'Click <strong>Front Plane</strong> in the tree.', 'click', B(22, 349, 112, 367)),
    A_(F2, q['16_59_43'], 'Click ' + ic_('swi_sketch__sketch_or_exit_sketch') + '<strong>Sketch</strong>.', 'click', B(6, 38, 48, 100)),
    E_(F2, q['17_00_10'], 'Pick ' + ic_('swi_sketch__corner_rectangle') + '<strong>Corner Rectangle</strong> from the rectangle flyout.'),
    A_(F2, q['17_00_10'], 'Click up and to the left, above the ball, for the first corner.', 'click', R(980, 216, 14)),
    A_(F2, q['17_00_10'], 'Click down and to the right, below the ball, for the second corner.', 'click', R(1283, 743, 14)),
    E_(F2, q['17_00_27'], 'The rectangle is completely undefined: blue, no dimensions.'),
    E_(F2, q['17_00_53'], ic_('swi_relations_and_menus__smart_dimension') + '<strong>Smart Dimension</strong>.'),
    A_(F2, q['17_00_53'], "Click the rectangle's <strong>bottom edge</strong>.", 'click', R(1180, 743, 12)),
    A_(F2, q['17_00_53'], 'Click the <strong>bottom edge of the part</strong>. It turns orange.', 'click', R(900, 897, 12)),
    A_(F2, q['17_01_10'], 'Drop the dimension off to the right. Type <strong>13</strong> and press Enter.', 'type', B(1355, 790, 1382, 862), 'Type 13'),
    A_(F2, q['17_01_23'], 'Click the <strong>origin</strong>. It turns orange.', 'click', R(920, 496, 14)),
    A_(F2, q['17_01_23'], "Click the rectangle's <strong>left edge</strong>.", 'click', R(979, 620, 14)),
    A_(F2, q['17_01_23'], 'Move the dimension above the part. Type <strong>8</strong> and press Enter.', 'type', B(925, 165, 975, 195), 'Type 8'),
    E_(F2, q['17_01_49'], 'Still blue: you can drag the rectangle around.'),
    E_(F2, q['17_03_17'], 'Add <strong>30</strong> for the width and <strong>50</strong> for the height. They only need to clear the ball, and they make the sketch fully defined and clean.'),
    A_(F2, q['17_05_11'], 'Pick ' + ic_('swi_sketch__line') + '<strong>Line</strong>. Start on the left edge, below the seam between the ball and the neck.', 'click', R(845, 700, 14)),
    A_(F2, q['17_05_23'], 'Draw down and to the right until the line hits the bottom edge, and click. Do not click on the midpoint.', 'click', R(946, 741, 14)),
    E_(F2, q['17_05_32'], 'The line is blue: it can still move.'),
    A_(F2, q['17_05_39'], 'Drag the lower end left until it snaps onto the <strong>orange line</strong>, the edge of the part.', 'drag', R(918, 742, 12), 'Drag', arc=[958, 740, 918, 742, 0.3]),
    E_(F2, q['17_05_46'], 'That end of the line can no longer move around.'),
    A_(F2, q['17_06_21'], ic_('swi_relations_and_menus__smart_dimension') + '<strong>Smart Dimension</strong>: click the light blue <strong>left edge</strong>.', 'click', R(843, 600, 12)),
    A_(F2, q['17_06_21'], 'Click the light blue <strong>angled line</strong> and place the angle below.', 'click', R(890, 721, 12)),
    A_(F2, q['17_06_44'], 'Type <strong>62</strong> and press Enter.', 'type', B(930, 962, 1110, 982), 'Type 62'),
    E_(F2, q['17_06_53'], 'The sketch is fully defined.'),
    A_(F2, q['17_07_08'], ic_('swi_sketch__trim_entities') + '<strong>Trim Entities</strong>.', 'click', B(273, 40, 313, 87)),
    A_(F2, q['17_07_08'], 'Pick <strong>Trim to closest</strong>.', 'click', B(4, 585, 140, 620)),
    A_(F2, q['17_07_08'], 'Check <strong>Keep trimmed entities as construction geometry</strong>.', 'click', B(4, 640, 160, 668)),
    A_(F2, q['17_07_08'], 'Click the short piece of the left edge below the angled line, shown in orange.', 'click', R(845, 725, 10)),
    A_(F2, q['17_07_12'], 'Click the short piece of the bottom edge left of the angled line, shown in orange.', 'click', R(875, 743, 10)),
    E_(F2, q['17_07_15'], 'The shaded outline shows the contour of the valid sketch, with no extra geometry.'),
    A_(F2, q['17_07_43'], 'Click the <strong>Features</strong> tab.', 'click', FT),
    A_(F2, q['17_07_43'], ic_('swi_features__extruded_cut') + '<strong>Extruded Cut</strong>.', 'click', B(278, 38, 328, 88)),
    A_(F2, q['17_07_43'], 'Direction 1: <strong>Through All - Both</strong>.', 'click', B(40, 343, 212, 362)),
    A_(F2, q['17_07_43'], 'Green check ✅.', 'click', OKR),
    E_(F2, q['17_07_47'], 'One flat. Next, mirror it to the other side.')]

# Dec 10 (Marty, comment on step 21): the enclosed region best practices figure on the trimmed contour
shutil.copy('/home/claude/ct/vb_out/img/pm_one_region.png', f'{IMG}/pm_one_region.png')
_ALT_OR = ("Three panels. Avoid, a square and a circle that overlap into three regions, with A and B shaded and picked in a Selected Contours box "
           "as Sketch1-Region 1 and Sketch1-Region 2, labeled picked by number. Acceptable, the same shape trimmed to one closed outline with the "
           "overlap kept as dashed construction, and nothing to pick in Selected Contours. Preferred, the square and the circle split into separate "
           "features, Boss-Extrude1 from Sketch1, the square, and Boss-Extrude2 from Sketch2, the circle, which overshoots into the block.")
_n = [s for s in S if s.get('f') == q['17_07_15']]
assert len(_n) == 1
_n[0]['pro'] = ("<strong>Why one region?</strong> A cut or boss needs exactly one closed region. Overlapping shapes make several regions, and "
    "picking them by number works only until an edit renumbers them (left). Trimming to one closed outline is acceptable: nothing to pick "
    "(middle). Splitting shapes into separate features is better still (right). This flat is one cut, so its sketch gets trimmed. "
    "From SolidWorks Part Modeling Dos and Don'ts, item 8, One enclosed region per sketch."
    f'<br><details class="tipd"><summary>Show the figure</summary><img class="tipfig" src="img/pm_one_region.png" alt="{_ALT_OR}"></details>')

# Dec 10: flats Mirror reshoot (17_28_28, 17_28_47, 17_29_06). Features to Mirror starts empty in the new model,
# so the cut is picked in the fly-out tree; Marty's part shows Cut-Extrude2 because of an earlier try.
m = {ts: P_(ts) for ts in ('17_28_28', '17_28_47', '17_29_06')}
FIGALT[m['17_28_28']] = 'Mirror PropertyManager with Right Plane as the Mirror Face/Plane, the fly-out tree open beside it, and the Right Plane shown on the rod end.'
FIGALT[m['17_28_47']] = 'Cut-Extrude2 picked in the fly-out tree and listed under Features to Mirror, with the flat highlighted on the rod end.'
FIGALT[m['17_29_06']] = 'The rod end with a flat on each side of the ball. Mirror1 is at the bottom of the FeatureManager design tree.'
a = next(k for k, s in enumerate(S) if 'mirror_feature' in s['html'] and k > 0 and s['sec'].startswith('Feature 2'))
b = next(k for k, s in enumerate(S) if k > a and plain(s['html']).startswith('Both flats, 16 apart'))
_tip, _chk, _sec = S[a + 3].get('tip'), S[b].get('check'), S[a]['sec']
S[a:b + 1] = [
    E_(_sec, m['17_28_28'], 'Features tab > ' + ic_('swi_features__mirror_feature') + '<strong>Mirror</strong>.'),
    A_(_sec, m['17_28_28'], 'Click the <strong>arrow</strong> at the top left of the graphics area to open the small feature tree.', 'click', B(229, 146, 245, 162)),
    A_(_sec, m['17_28_28'], 'Mirror Face/Plane: click <strong>Right Plane</strong> in that tree.', 'click', B(272, 322, 361, 340)),
    A_(_sec, m['17_28_47'], 'Features to Mirror: click the flat cut in that tree. In a fresh part it is <strong>Cut-Extrude1</strong>. Here it reads Cut-Extrude2 because of an earlier try.', 'click', B(272, 431, 370, 449)),
    A_(_sec, m['17_28_47'], 'Green check ✅.', 'click', OKR),
    E_(_sec, m['17_29_06'], 'Both flats, 16 apart. <strong>Mirror1</strong> is in the tree.')]
if _tip: S[a + 1]['tip'] = _tip
if _chk: S[a + 5]['check'] = _chk

# Dec 10: Feature 6 rod hole circle, the outward click that finishes it (17_31_17, new model)
_k = P_('17_31_17')
FIGALT[_k] = 'Bottom view of the flange with a circle sketched from the origin. The radius line runs out to the click point and reads 14.75 while the circle is still being sized.'
_i = [k for k, s in enumerate(S) if s['sec'].startswith('Feature 6') and plain(s['html']).startswith('Click outward to finish the circle')]
assert len(_i) == 1
S[_i[0]].update(f=_k, t=R(1185, 491, 14))
S[_i[0]]['html'] = 'Move outward and click to finish the circle. Any size works. The dimension sets it next.'

# Dec 10 (Marty): the build plan figures back at the start, redrawn for three revolves and the 62 degree flats
# (src/rodend_fig_plan.py renders them into /home/claude/ct/re_plan)
# one stage per sub-step (Marty, Dec 10), in one step titled The build plan
_ST = [('<strong>1.</strong> Sketch three profiles on the Front Plane: a half circle and two half rectangles, all on one vertical axis.',
        'Stage 1: three closed profiles on the Front Plane beside a vertical axis, a half circle, a tall half rectangle and a short wide half rectangle.'),
       ('<strong>2.</strong> Revolve each one 360°: the Ø36 ball, the Ø31 neck and the Ø43 flange.', 'Stage 2, add: the revolved ball, neck and flange.'),
       ('<strong>3.</strong> Cut one flat from a rectangle and a 62° line, then mirror it.', 'Stage 3, cut: two red cut bodies, each a rectangle with an angled lower corner, slicing a flat on each side of the ball.'),
       ('<strong>4.</strong> Cut the Ø26 bore across both flats.', 'Stage 4, cut: a red Ø26 cylinder cutting the bore across both flats.'),
       ('<strong>5.</strong> Fillet the three inside corners R10.', 'Stage 5, add: the fillets where the neck meets the ball and the flange, shaded green.'),
       ('<strong>6.</strong> Cut the two ring grooves and the Ø15 rod hole.', 'Stage 6, cut: the finished rod end with the ring grooves in the bore and the hidden rod hole drawn dashed.')]
_new = []
for _k, (_h, _a) in enumerate(_ST, 1):
    shutil.copy(f'/home/claude/ct/re_plan/rodend_stage_{_k}.png', f'{IMG}/rodend_stage_{_k}.png'); FIGALT[f'rodend_stage_{_k}'] = _a
    _new.append(dict(sec='Build plan', f=f'rodend_stage_{_k}', kind='ex', html='', **({'gt': 'The build plan', 'g_new': True} if _k == 1 else {'g_join': True})))
S[0:0] = _new

# Dec 10 (Marty): restore the Dos and Don'ts drag figure (pm_drag_blue) the rework dropped, on the first fully defined sketch
shutil.copy('/home/claude/ct/re_reshoot/pm_drag_blue.png', f'{IMG}/pm_drag_blue.png')
_i = next(k for k, s in enumerate(S) if plain(s['html']).startswith('The circle turns black'))
S[_i]['tip'] = ("<strong>In case it didn't work</strong> Still blue lines? Drag a blue line or point to see which way it can still move, then add the dimension or relation that stops it."
    '<details class="tipd"><summary>Show the figure</summary><img class="tipfig" src="img/pm_drag_blue.png" alt="Two panels. 1, a rectangle on the origin with a height of 20, its right, top and bottom lines blue, a dashed copy stretched to the right, and a green arrow labeled Drag on the right edge, status Under Defined. 2, the same rectangle with a width of 40 added, all black, status Fully Defined."></details>')

# Dec 10 (Marty): Dos and Don'ts cards. One sketch per feature on the three revolves, modifiers last on the fillets.
from dd_cards import card as _card
_i = next(k for k, s in enumerate(S) if plain(s.get('html', '')).startswith('Ball, neck and flange: three revolves.'))
S[_i]['pro'] = ('<strong>One sketch per feature.</strong> Each revolve has its own simple sketch, so you can change the ball without touching the neck or the flange. '
                'This is item 19 in SolidWorks Part Modeling Dos and Don\'ts.' + _card(IMG, 'pm_one_sketch_per_feature'))
_i = next(k for k, s in enumerate(S) if plain(s.get('html', '')).startswith('These fillets fill inside corners'))
S[_i]['pro'] = ('<strong>Fillets go late, and nothing is located from them.</strong> The grooves and the rod hole come next. Place them from the faces and the axis, '
                'never from a fillet edge, so a new fillet radius cannot move them. This is item 20 in SolidWorks Part Modeling Dos and Don\'ts.'
                + _card(IMG, 'pm_modifier_reference'))

# Dec 10 (Marty): command steps show their click.
from fixkit import click_cmds
click_cmds(S, [('rodend_rs_165357', 'Pick Corner Rectangle', B(116, 58, 150, 84)), ('rodend_rs_170010', 'Pick Corner Rectangle', B(116, 58, 150, 84)),
               ('rodend_rs_172828', 'Features tab > Mirror.', B(716, 90, 758, 110)), ('rodend_scr_211708', 'Features tab > Mirror.', B(716, 98, 758, 117))])

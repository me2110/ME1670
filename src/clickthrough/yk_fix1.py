# Dec 9: one action per card (Yoke). Exec'd by yk_build.py with S and IMG in scope.
import sys as _s; _s.path.insert(0, '/home/claude/ct')
from fixkit import rewrite, B, R, find
def ic(n): return f'<img class="ic" src="img/{n}.png" alt="" width="20" height="20">'
GC = ('Green check ✅.', 'click', 'OK')
def X(pre, rows):
    o = S[find(S, pre)]; t, k, a = o.get('t'), o.get('key'), o.get('act')
    out = []
    for r in rows:
        if r[1] == '=': out.append((r[0], a, t, k) if k else (r[0], a, t))
        elif r[1] == 'look': out.append((r[0], 'look', t))
        else: out.append(r)
    rewrite(S, IMG, pre, out)
ESC2 = ('Press <strong>Esc</strong> twice.', 'ex', None); ESC = ('Press <strong>Esc</strong>.', 'ex', None)
X('Click the origin when the yellow coincident', [('Click the origin when the yellow coincident decoration shows (inset).', '='), ('Move out and click again anywhere. Press <strong>Esc</strong>.', 'ex', None)])
X('Smart Dimension. Click the circle and place', [(ic('swi_relations_and_menus__smart_dimension') + '<strong>Smart Dimension</strong>: click the circle and place the dimension.', 'ex', None), ('Type <strong>72</strong>.', '=')])
X('Direction 1: Mid Plane. Click in the depth box', [('Direction 1: <strong>Mid Plane</strong>.', 'ex', None), ('Click in the depth box and type <strong>=</strong>.', 'look')])
X('Click below and right. Press Esc.', [('Click below and right. Do not try to land on anything.', '='), ESC])
X('Features tab, Extruded Boss/Base. Look at the depth box', [('Features tab > ' + ic('swi_features__extruded_boss_base') + '<strong>Extruded Boss/Base</strong>.', 'ex', None), ('Look at the depth box: 20.00mm is already there. It is left over from the last extrude and is not linked.', 'look')])
X('Type = in the depth box, then Global Variables', [('Type <strong>=</strong> in the depth box and pick Global Variables > <strong>YokeThickness</strong>.', 'ex', None), ('The box reads <strong>="YokeThickness"</strong>.', 'look'), ('Click the green check inside the box.', 'ex', None), GC])
X('Front Plane, Sketch. Circle on the origin. Smart Dimension 48', [('Front Plane, ' + ic('swi_sketch__sketch_or_exit_sketch') + 'Sketch. ' + ic('swi_sketch__circle') + 'Circle on the origin.', 'ex', None), ('Smart Dimension <strong>48</strong>. In the PropertyManager pick Leaders > <strong>Radius</strong>.', 'ex', None), ('It reads <strong>R24</strong>.', 'look')])
X('Features tab, Extruded Cut. Direction 1: Through All - Both.', [('Features tab > ' + ic('swi_features__extruded_cut') + '<strong>Extruded Cut</strong>.', 'ex', None), ('Direction 1: <strong>Through All - Both</strong>.', '=')])
X('Front Plane, Sketch. Center Rectangle.', [('Front Plane, ' + ic('swi_sketch__sketch_or_exit_sketch') + 'Sketch. Pick ' + ic('swi_sketch__center_rectangle') + '<strong>Center Rectangle</strong>.', 'ex', None), ('Click in open space to the right of the part.', '=')])
X('Type 60, Enter, 60, Enter.', [('Type <strong>60</strong>, Enter, <strong>60</strong>, Enter.', '='), ESC2])
X('Front Plane, Sketch. Corner Rectangle', [('Front Plane, ' + ic('swi_sketch__sketch_or_exit_sketch') + 'Sketch. Pick ' + ic('swi_sketch__corner_rectangle') + '<strong>Corner Rectangle</strong> (not a center rectangle).', 'ex', None),
   ('Click in open space between the legs.', '='), ('Type <strong>12</strong>, Enter, <strong>16</strong>, Enter. Press <strong>Esc</strong> twice.', 'ex', None)])
X('Select Boss-Extrude3, then Features tab, Mirror.', [('Select <strong>Boss-Extrude3</strong> and pick Features tab > ' + ic('swi_features__mirror_feature') + '<strong>Mirror</strong>.', 'ex', None), ('Mirror Face/Plane: click <strong>Right Plane</strong> in the fly-out tree.', 'click', B(335, 349, 420, 367))])
X('Centerline. Click the origin.', [('Pick ' + ic('swi_sketch__centerline') + '<strong>Centerline</strong>.', 'ex', None), ('Click the <strong>origin</strong>.', '=')])
X('Slide to the midpoint of the rectangle top line', [('Slide to the midpoint of the rectangle top line and click when the midpoint decoration shows (inset).', '='), ESC2])
X('Features tab, Fillet. Pick the four inside edges.', [('Features tab > ' + ic('swi_features__fillet') + '<strong>Fillet</strong>.', 'ex', None), ('Pick the four inside edges. Rotate the view to reach the ones on the far side.', 'ex', None), ('Items To Fillet lists four edges.', 'look')])
X('Click the origin when the coincident decoration shows (inset 2).', [('Click the origin when the coincident decoration shows (inset 2).', '='), ESC])
X('With the sketch selected, Features tab, Hole Wizard.', [('With the sketch selected, Features tab > ' + ic('swi_features__hole_wizard') + '<strong>Hole Wizard</strong>.', 'ex', None), ('Hole Type: <strong>Straight Tap</strong>.', '=')])
X('The hole is already on the sketch point. Green check.', [('The hole is already on the sketch point.', 'look'), GC])

# Dec 10 (Marty): build plan as one step, one stage per sub-step
exec(open('/home/claude/ct/plan_split.py').read())
split_plan(S, IMG, FIGALT, [('yk_build', 402)], [
    ('<strong>1.</strong> Start with a circle: Ø72 (R36), extruded Mid Plane to "YokeThickness".', 'Stage 1, add: a disc, circle Ø72 as R36, Mid Plane to YokeThickness.'),
    ('<strong>2.</strong> Add the base: a corner rectangle 80 × 36, its top edge midpoint on the origin.', 'Stage 2, add: a green 80 by 36 block under the disc.'),
    ('<strong>3.</strong> Cut the bore: circle Ø48 as R24, Through All - Both.', 'Stage 3, cut: a red Ø48 cylinder through the center of the disc.'),
    ('<strong>4.</strong> Cut the slot: center rectangle 60 × 60 on the origin, Through All - Both.', 'Stage 4, cut: a red 60 by 60 block through the bottom of the part.'),
    ('<strong>5.</strong> Add the right foot: corner rectangle 16 × 12, snapped to the part corner.', 'Stage 5, add: a small green block at the bottom right corner.'),
    ('<strong>6.</strong> Mirror the foot about the Right Plane.', 'Stage 6, add: the foot mirrored to the bottom left corner in green.'),
    ('<strong>7.</strong> Add the top tab: rectangle 24 wide, its top edge 80 above the base.', 'Stage 7, add: a green tab on top of the ring.'),
    ('<strong>8.</strong> Fillet 4X R4 where the tab and the feet meet the ring.', 'Stage 8, add: four small fillets at the inside corners.'),
    ('<strong>9.</strong> Tapped hole: Hole Wizard, M10 × 1.25 through, countersink Ø11 × 90°.', 'Stage 9, cut: a tapped hole down through the top tab.'),
    ('<strong>Done.</strong> The yoke in AISI 304, 343.94 g.', 'The finished yoke, AISI 304, 343.94 grams.')], 'yk')

# Dec 10 (Marty, comment on step 4): no "Ring" label; a blue circle over the R36 on the drawing
_i = [k for k, s in enumerate(S) if s.get('f') == 'yk_feat1']
assert len(_i) == 1
S[_i[0]]['info'] = 'Start with a circle. Everything else will be built from this foundation.'
from PIL import ImageDraw as _ID
_im = Image.open(f'{IMG}/yk_feat1.png').convert('RGB'); _d = _ID.Draw(_im)
_d.ellipse((1691 - 139, 363 - 139, 1691 + 139, 363 + 139), outline=(31, 95, 191), width=6)
_im.save(f'{IMG}/yk_feat1.png', optimize=True)
FIGALT['yk_feat1'] = FIGALT.get('yk_feat1', '') + ' A blue circle on the drawing traces the full R36 circle that the yoke starts from.'

# Dec 10: page edit carried over (step 32.1 wording)
_i = [k for k, s in enumerate(S) if s.get('html', '').startswith('If the centerline start missed the origin')]
assert len(_i) == 1
S[_i[0]]['html'] = 'The tab is upright now, but it is still off to the right of the part. That means the bottom end of the centerline never snapped onto the origin, so nothing holds it there. Click that loose bottom end.'

# Dec 10 (Marty): tab centerline and tangent reshoot (17_45_26 to 17_47_38). Centerline from the top-edge midpoint
# to the origin, Vertical from the pop-up toolbar, then bottom line Tangent to the bore. Full-window captures cropped
# to the 1562 x 958 frame's aspect.
from fixkit import plain as _pl
_Y = {}
for _ts in ('17_45_26', '17_45_31', '17_45_37', '17_45_43', '17_45_54', '17_46_07', '17_46_17', '17_47_11', '17_47_15', '17_47_21', '17_47_35', '17_47_38'):
    _k = 'yk_rs_' + _ts.replace('_', '')
    Image.open(f'/home/claude/ct/yk_reshoot/{_ts}.png').convert('RGB').crop((0, 0, 1688, 1035)).save(f'{IMG}/{_k}.png', optimize=True)
    _Y[_ts] = _k
FIGALT.update({
    _Y['17_45_26']: 'The tab rectangle sketched on top of the ring, 24 wide and 80 tall overall, under defined, off to the right of center.',
    _Y['17_45_31']: 'The Line fly-out open on the Sketch tab, with Line, Centerline and Midpoint Line.',
    _Y['17_45_37']: 'Insert Line PropertyManager open, the cursor on the midpoint of the tab top edge, which shows orange with the midpoint decoration.',
    _Y['17_45_43']: 'A centerline stretched from the tab top midpoint down to the origin, the cursor on the origin with the coincident decoration.',
    _Y['17_45_54']: 'The finished centerline from the tab top midpoint to the origin, highlighted orange under the cursor.',
    _Y['17_46_07']: 'The centerline selected, with the pop-up toolbar open and Make Vertical highlighted.',
    _Y['17_46_17']: 'The centerline is vertical and the tab has moved to the center of the ring. The PropertyManager lists Vertical and Fully Defined.',
    _Y['17_47_11']: 'Zoomed in on the tab, centered on the ring, with its bottom line still blue below the top of the bore.',
    _Y['17_47_15']: 'The cursor on the bottom line of the tab, which shows orange.',
    _Y['17_47_21']: 'The bottom line selected, and the inner R24 bore arc orange under the cursor.',
    _Y['17_47_35']: 'Both entities selected. The Properties PropertyManager lists Edge and Line3, with Tangent under Add Relations.',
    _Y['17_47_38']: 'Tangent applied. The tab bottom line sits on the top of the bore and the sketch is Fully Defined.'})
_a = next(k for k, s in enumerate(S) if _pl(s.get('html')).startswith('Pick Centerline'))
_b = next(k for k, s in enumerate(S) if k > _a and _pl(s.get('html')).startswith('The bottom line drops onto the top of the bore'))
_sec, _pro = S[_a]['sec'], S[_b].get('pro')
def _A(ts, html, act, t, **kw): return dict(sec=_sec, f=_Y[ts], kind='act', act=act, t=t, html=html, **kw)
def _E(ts, html, **kw): return dict(sec=_sec, f=_Y[ts], kind='ex', html=html, **kw)
_CL = R(1146, 431, 14)
_new = [
    _E('17_45_26', 'The tab is fully defined except left to right. It can still slide from side to side.', gt='Draw a centerline from the tab to the origin', g_new=True),
    _A('17_45_26', 'Click the small arrow beside ' + ic('swi_sketch__line') + '<strong>Line</strong> on the Sketch tab.', 'click', B(144, 40, 157, 58)),
    _A('17_45_31', 'Pick ' + ic('swi_sketch__centerline') + '<strong>Centerline</strong>.', 'click', B(128, 90, 285, 107)),
    _A('17_45_37', 'Click the <strong>midpoint</strong> of the tab top edge when it turns orange and the midpoint decoration shows.', 'click', R(1336, 265, 14)),
    _A('17_45_43', 'Click the <strong>origin</strong> when the coincident decoration shows.', 'click', R(959, 597, 14)),
    _E('17_45_54', 'Press <strong>Esc</strong> twice to drop the Centerline tool.'),
    _A('17_45_54', 'Hover over the <strong>centerline</strong>. It turns orange.', 'hover', _CL, gt='Make the centerline vertical', g_new=True),
    _A('17_45_54', 'Click the centerline. A pop-up toolbar opens.', 'click', _CL),
    _A('17_46_07', 'Click ' + ic('swi_relations__vertical') + '<strong>Make Vertical</strong> on the pop-up toolbar.', 'click', B(1132, 411, 1150, 435)),
    _E('17_46_17', 'The centerline is vertical, so the tab centers on the ring. The sketch is <strong>Fully Defined</strong> left to right.'),
    _E('17_47_11', 'Last, set the tab height: the bottom line of the tab sits on top of the bore.', gt='Make the bottom line tangent to the bore', g_new=True),
    _A('17_47_15', 'Hover over the <strong>bottom line</strong> of the tab. It turns orange.', 'hover', R(975, 361, 14)),
    _A('17_47_15', 'Click it.', 'click', R(975, 361, 14)),
    _A('17_47_21', 'Hold <strong>Ctrl</strong> and click the R24 <strong>bore arc</strong> when it turns orange.', 'ctrl', R(1038, 400, 14), key='Ctrl+click'),
    _A('17_47_35', 'Click ' + ic('swi_relations__tangent') + '<strong>Tangent</strong> under Add Relations.', 'click', B(8, 544, 80, 566)),
    _E('17_47_38', 'The bottom line drops onto the top of the bore. Every line is black: the sketch is <strong>Fully Defined</strong>.')]
for _d in _new[1:]:
    if 'gt' not in _d: _d['g_join'] = True
if _pro: _new[-1]['pro'] = _pro
S[_a:_b + 1] = _new

# Dec 10 (Marty, comment on step 3): the units step on his mmgs_set capture (an empty new part with the status bar
# unit menu open). Cropped right-aligned to the frame's aspect so the menu stays in view.
Image.open('/home/claude/ct/yk_extra/mmgs_set.png').convert('RGB').crop((232, 0, 1920, 1035)).save(f'{IMG}/yk_mmgs_set.png', optimize=True)
FIGALT['yk_mmgs_set'] = 'A new empty part. The unit menu at the bottom right of the status bar is open, with MMGS (millimeter, gram, second) checked.'
_i = next(k for k, s in enumerate(S) if s.get('f') == 'vb_s2_units')
_o = S[_i]
S[_i:_i + 1] = [
    dict(sec=_o['sec'], f='yk_mmgs_set', kind='ex', html=ic('swi_standard__new') + '<strong>File > New > Part</strong>.', tip=_o.get('tip')),
    dict(sec=_o['sec'], f='yk_mmgs_set', kind='act', act='click', t=B(1560, 1015, 1652, 1032), html='Click the unit system at the bottom right of the status bar.', g_join=True),
    dict(sec=_o['sec'], f='yk_mmgs_set', kind='act', act='click', t=B(1484, 929, 1680, 951), html='Choose <strong>MMGS</strong> (millimeter, gram, second), the same as Lesson 1.', g_join=True)]

# Dec 10 (Marty): the tab extrude on a full-window capture (17_53_21) in place of the pasted yk_f6_extrude figure
Image.open('/home/claude/ct/yk_reshoot/17_53_21.png').convert('RGB').crop((0, 0, 1688, 1035)).save(f'{IMG}/yk_rs_175321.png', optimize=True)
FIGALT['yk_rs_175321'] = 'Boss-Extrude4 PropertyManager with Direction 1 set to Mid Plane and the depth linked to ="YokeThickness". The tab preview shows in yellow on top of the ring.'
_i = next(k for k, s in enumerate(S) if s.get('f') == 'yk_f6_extrude')
_o = S[_i]
S[_i:_i + 1] = [
    dict(sec=_o['sec'], f='yk_rs_175321', kind='ex', html='Features tab > ' + ic('swi_features__extruded_boss_base') + '<strong>Extruded Boss/Base</strong>.', **({'hint': _o['hint']} if _o.get('hint') else {})),
    dict(sec=_o['sec'], f='yk_rs_175321', kind='act', act='click', t=B(40, 341, 215, 360), html='Direction 1: <strong>Mid Plane</strong>.', g_join=True),
    dict(sec=_o['sec'], f='yk_rs_175321', kind='act', act='type', t=B(40, 415, 215, 435), key='Type ="YokeThickness"', html='Depth: type <strong>="YokeThickness"</strong> to link it to the variable.', g_join=True),
    dict(sec=_o['sec'], f='yk_rs_175321', kind='act', act='click', t=R(15, 232, 13), html='Green check ✅.', g_join=True)]

# Dec 10 (Marty, comment on step 37): Feature 9 figure rebuilt sharp, drawing cut from the vector PDF
# (src/a1_vblock/pages/yoke/feat9_hires.py -> yk_extra/yk_feat9_hires.png)
shutil.copy('/home/claude/ct/yk_extra/yk_feat9_hires.png', f'{IMG}/yk_feat9.png')

# Dec 10 (Marty): step 8.8 on a full-window capture (17_41_30): the Equations folder expanded in the tree
# 20_04_02 (replaces 18_56_51 and 17_41_30): the sketch is still open and nothing comes after it in the tree, as at this point in the build
Image.open('/home/claude/ct/yk_reshoot/20_04_02.png').convert('RGB').crop((0, 0, 1688, 1035)).save(f'{IMG}/yk_rs_185651.png', optimize=True)
FIGALT['yk_rs_185651'] = 'The R36 circle sketch still open on the Front Plane. In the tree the Equations folder is expanded, showing "YokeThickness"=20.00mm, and Sketch2 is the last item.'
_i = next(k for k, s in enumerate(S) if s.get('f') == 'yk_f1_eqfolder')
_o = S[_i]
S[_i:_i + 1] = [
    dict(sec=_o['sec'], f='yk_rs_185651', kind='act', act='look', t=B(46, 306, 222, 345), html='The <strong>Equations</strong> folder now shows in the tree. Expand it to see "YokeThickness"=20.00mm.'),
    dict(sec=_o['sec'], f='yk_scr_210549', kind='ex', html='Features tab > ' + ic('swi_features__extruded_boss_base') + '<strong>Extruded Boss/Base</strong>.', g_new=True)]

# Dec 10 (Marty): restore the Dos and Don'ts figures the conversion dropped (v4 Yoke page): Start Simple
# (yk_concept) and item 5 Keep sketches stupid simple (pm_simple_kernel) on Read the drawing; item on global
# variable links (pm_global_link) on the Add global variable step. Dec 10 (Marty): yk_concept only on Start simple, both was too much.
for _n in ('yk_concept', 'pm_simple_kernel', 'pm_global_link'): shutil.copy(f'/home/claude/ct/yk_extra/{_n}.png', f'{IMG}/{_n}.png')
def _fig(n, alt, open_=False): return f'<details class="tipd"{" open" if open_ else ""}><summary>Show the figure</summary><img class="tipfig" src="img/{n}.png" alt="{alt}"></details>'
_A1 = ('Two ways to start. Left, marked avoid with a red X: brute force sketching, the whole front view in one sketch as drawn, one sketch with 20 lines and arcs, 9 dimensions and about 30 relations, labeled bad practice, slower, breaks models, because one wrong relation breaks the sketch and every feature after it. Right, marked preferred with a green check: start with one circle, 1 dimension, fully defined after one click and one value, labeled fast, easy to fix, changes cleanly, then one simple shape per feature, each with one or two dimensions.')
_A2 = ('Avoid, a feature tree with every feature showing a red error, beside the big sketch after the notch is changed from 10 by 15 to 15 by 40, where its lines now cross the step. Preferred, a clean feature tree beside an isometric part where the same 15 by 40 notch is a separate red cut that rebuilds without errors.')
_A3 = ('Avoid, a Modify box holding the plain number 20, typed to match YokeThickness. After YokeThickness changes from 20 to 25, the ring dimension shows sigma 25 but the tab still reads 20 in red and stops short of the ring, circled. Preferred, the Modify box holds equals, YokeThickness in quotes, with the equals sign and the quoted name called out. After the change both the ring and the tab show sigma 25 and finish flush, with the sigma on the dimension called out.')
_i = next(k for k, s in enumerate(S) if s.get('f') == 'yk_dwg_full' and 'stupid simple' in s.get('info', ''))
S[_i]['html'] += ' The crossed centerlines on the front view meet at the center of R36 and R24. That point is the origin, and the R36 circle holds most of the material. Start there.'
S[_i].pop('info')
S[_i]['pro'] = ('<strong>Start simple.</strong> A sketch is the first link in the chain. When a big sketch breaks, its feature fails, and every feature built on it fails too. '
    'This is item 5 in SolidWorks Part Modeling Dos and Don\'ts, Keep sketches stupid simple.' + _fig('yk_concept', _A1))
_i = next(k for k, s in enumerate(S) if 'only as reliable as its links' in s.get('hint', ''))
S[_i]['hint'] += _fig('pm_global_link', _A3)

# Dec 10: page edit carried over: the Options reminder moves from 3.1 (tip) to 3.3 (info), after MMGS is set
_i = next(k for k, s in enumerate(S) if s.get('f') == 'yk_mmgs_set' and 'tip' in s and s.get('tip'))
_t = S[_i].pop('tip')
_j = next(k for k, s in enumerate(S) if s.get('f') == 'yk_mmgs_set' and 'MMGS</strong> (millimeter' in s.get('html', ''))
S[_j]['info'] = _t

# Dec 10 (Marty): more Dos and Don'ts cards. Overshoot on the top tab, modifiers last on the fillets, flex test at the end.
from dd_cards import card as _card
def _at(pred): return next(k for k, s in enumerate(S) if pred(s))
_p = lambda s: _pl(s.get('html', ''))
_i = _at(lambda s: _p(s).startswith('The bottom line drops onto the top of the bore.'))
S[_i]['pro'] += (' The tab reaches down through the ring, so it overlaps the ring and merges into one body. A boss that only touches another body can come out as two bodies. '
                 'This is item 17 in SolidWorks Part Modeling Dos and Don\'ts, Overshoot, don\'t just touch.' + _card(IMG, 'pm_overshoot_boss'))
_i = _at(lambda s: _p(s).startswith('Items To Fillet lists four edges.'))
S[_i]['pro'] = ('<strong>Fillets go last, and nothing is located from them.</strong> The tapped hole next is placed from the origin, not from a fillet edge, '
                'so changing a fillet radius never moves it. This is item 20 in SolidWorks Part Modeling Dos and Don\'ts.' + _card(IMG, 'pm_modifier_reference'))
_i = _at(lambda s: s.get('pro', '').startswith('<strong>Next, check your model.</strong>'))
S[_i]['pro'] += (' Flex test it first. Change YokeThickness to 25, rebuild, and look. Every feature should follow, and the tapped hole should stay centered on the tab. Then set it back to 20. '
                 'This is item 23 in SolidWorks Part Modeling Dos and Don\'ts.' + _card(IMG, 'pm_flex_test'))

# Dec 10 (Marty, comment on 9/43): the extrude in step 9 gets real clicks. Features tab on the Equations plate,
# drop the extra Mid Plane card at 9.2.
_a = next(k for k, s in enumerate(S) if s.get('f') == 'yk_rs_185651' and 'Equations folder' in _pl(s.get('html', '')))
_b = _a + 1
assert _pl(S[_b]['html']).startswith('Features tab > Extruded Boss/Base.') and _pl(S[_b + 1]['html']).startswith('Direction 1: Mid Plane.')
# Marty: only the extra Mid Plane card was wrong. Step 9.1 gets its click, the later Mid Plane click stays.
S[_b].update(kind='act', act='click', f='yk_scr_210549', t=B(8, 64, 70, 97),
             html='<img class="ic" src="img/swi_features__extruded_boss_base.png" alt="" width="20" height="20"><strong>Features tab > Extruded Boss/Base</strong>.')
del S[_b + 1]

# Dec 10 (Marty): "if we have the step we should show the click even if we don't have the perfect screenshot".
# Every Features tab command step becomes a click on its button. The 1562 plates all show the same Features
# CommandManager. The 1688 tab plate is still on the Sketch tab, so its click goes on the Features tab.
_BTN = {'Extruded Boss/Base': B(8, 62, 70, 97), 'Extruded Cut': B(278, 62, 332, 97), 'Hole Wizard': B(336, 62, 376, 97),
        'Fillet': B(548, 50, 582, 85), 'Mirror': B(718, 98, 756, 116)}
for _s in S:
    _t = _pl(_s.get('html', ''))
    _m = re.search(r'Features tab > ([A-Za-z /]+?)\.$', _t)
    if _s.get('kind') != 'ex' or not _m or _m.group(1) not in _BTN: continue
    _w = Image.open(f"{IMG}/{_s['f']}.png").size[0]
    _s.update(kind='act', act='click', t=_BTN[_m.group(1)] if _w == 1562 else B(2, 118, 58, 138))

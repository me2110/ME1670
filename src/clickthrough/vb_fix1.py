# Dec 9: one action per card (V-Block). Exec'd by vb_build.py with S and IMG in scope.
import sys as _s; _s.path.insert(0, '/home/claude/ct')
from fixkit import rewrite, B, R, find
def ic(n): return f'<img class="ic" src="img/{n}.png" alt="" width="20" height="20">'
i = find(S, 'New. Click Part.'); S[i]['html'] = 'Click <strong>Part</strong> in the New SOLIDWORKS Document dialog.'
for pre, n in (('Type 60 in the second box.', '60'), ('Type 12 in the second box.', '12')):
    i = find(S, pre); t = S[i]['t']; k = S[i].get('key')
    rewrite(S, IMG, pre, [(f'Type <strong>{n}</strong> in the second box.', 'type', t, k), ('Press <strong>Enter</strong>. Press <strong>Esc</strong> twice to drop the tool.', 'ex', None)])
i = find(S, 'Click again inside the block.'); t = S[i]['t']
rewrite(S, IMG, 'Click again inside the block.', [('Click again inside the block.', 'click', t), ('Press <strong>Esc</strong>. No dimensions yet.', 'ex', None)])
i = find(S, 'Slide along the top line'); t = S[i]['t']
rewrite(S, IMG, 'Slide along the top line', [('Slide along the top line of the rectangle to its midpoint. Click when the line turns orange and the midpoint decoration appears (inset).', 'click', t), ('Press <strong>Esc</strong> twice.', 'ex', None)])
i = find(S, 'Click the centerline, then'); t = S[i]['t']
rewrite(S, IMG, 'Click the centerline, then', [('Click the <strong>centerline</strong>.', 'click', R(966, 390, 14)), ('Click ' + ic('swi_relations__vertical') + '<strong>Vertical</strong> in the PropertyManager.', 'click', t)])
i = find(S, 'Smart Dimension. Click the top line, then'); t = S[i]['t']; k = S[i].get('key')
rewrite(S, IMG, 'Smart Dimension. Click the top line, then', [(ic('swi_relations_and_menus__smart_dimension') + '<strong>Smart Dimension</strong>: click the top line and place the dimension above the part.', 'ex', None), ('Type <strong>40</strong> in the Modify box.', 'type', t, k)])
i = find(S, 'Move down and click on the bottom line'); t = S[i]['t']
rewrite(S, IMG, 'Move down and click on the bottom line', [('Move down and click on the bottom line, away from its midpoint, when the coincident decoration shows (inset).', 'click', t), ('Press <strong>Esc</strong>.', 'ex', None)])
i = find(S, 'Smart Dimension. Click the left angled line.'); S[i]['html'] = 'With ' + ic('swi_relations_and_menus__smart_dimension') + '<strong>Smart Dimension</strong>, click the left angled line.'
i = find(S, 'Mirror Face/Plane: Top Plane.'); S[i].update(html='Mirror Face/Plane: click <strong>Top Plane</strong> in the fly-out tree at the top left of the graphics area.', t=B(320, 307, 400, 325))
i = find(S, 'Click Front Plane in the tree, then'); t = S[i]['t']
rewrite(S, IMG, 'Click Front Plane in the tree, then', [('Click <strong>Front Plane</strong> in the tree.', 'click', B(20, 304, 97, 319)), (ic('swi_sketch__sketch_or_exit_sketch') + '<strong>Sketch</strong> in the context toolbar.', 'click', t)])
i = find(S, 'Center Rectangle. Click in empty space'); t = S[i]['t']
rewrite(S, IMG, 'Center Rectangle. Click in empty space', [('Pick ' + ic('swi_sketch__center_rectangle') + '<strong>Center Rectangle</strong>.', 'ex', None), ('Click in empty space to the right of the block for the center.', 'click', t)])
i = find(S, 'Features tab, Extruded Cut. Set Direction 1'); t = S[i]['t']
rewrite(S, IMG, 'Features tab, Extruded Cut. Set Direction 1', [('Features tab > ' + ic('swi_features__extruded_cut') + '<strong>Extruded Cut</strong>.', 'ex', None), ('Direction 1: pick <strong>Through All - Both</strong>.', 'click', t)])
# Step titles (Marty, Dec 10: one numbered step per logical action)
from fixkit import plain as _pl
def GT(prefix, t, nth=0):
    hits = [i for i, s in enumerate(S) if _pl(s.get('html')).startswith(prefix)]
    S[hits[nth]]['gt'] = t
for args in [('The V-block holds round stock', 'Read the drawing'), ('Click Part in the New SOLIDWORKS', 'Start a new part'),
             ('Click the unit system at the bottom', 'Set the units and sketch options'), ('Body. Find the simplest', 'Find the body'),
             ('Click Front Plane in the FeatureManager', 'Sketch the 60 x 60 square'), ('Features tab, Extruded Boss/Base.', 'Extrude it 100, Mid Plane'),
             ('Right-click Material in the tree.', 'Set the material and save'), ('Click Front Plane in the tree.', 'Sketch the groove rectangle'),
             ('Open the line flyout.', 'Add the centerline'), ('Click the centerline.', 'Make the centerline vertical'),
             ('Smart Dimension: click the top line', 'Dimension the rectangle width 40'), ('Click the bottom line of the rectangle.', 'Set the groove depth 20'),
             ('Click the left line of the rectangle.', 'Dimension the rectangle height 40'), ('Line.', 'Draw the two angled lines'),
             ('Click the left line.', 'Make the lines symmetric'), ('Trim Entities.', 'Trim to the V'),
             ('With Smart Dimension, click the left angled', 'Dimension the 80° angle'), ('Features tab > Extruded Cut.', 'Cut Through All - Both'),
             ('Features tab, Mirror.', 'Mirror about the Top Plane'), ('Click Front Plane in the tree.', 'Sketch the 12 x 12 square', 1),
             ('Click the center point of the square.', 'Center it on the side edge'), ('Extruded Cut, Through All - Both.', 'Cut Through All - Both'),
             ('Mirror Face/Plane: Right Plane.', 'Mirror about the Right Plane'), ('Evaluate tab.', 'Check the mass and save'),
             ('There is no one right way.', 'Other ways to build it')]:
    GT(*args)

# Dec 10 (Marty, reshoot list step 115): result after Mirror2, both side grooves cut
# full-window capture (not the old 1606x892 window): crop to the same 1.8 aspect, keeping the tree and status bar
Image.open('/home/claude/ct/vb_extra/vb_after_mirror2.png').convert('RGB').crop((0, 0, 1863, 1035)).save(f'{IMG}/vb_scr_171952.png', optimize=True)
FIGALT['vb_scr_171952'] = ('Isometric view of the finished V-block: the V-groove along the top and a side groove on both sides. '
                           'The FeatureManager design tree lists Boss-Extrude1, Cut-Extrude1, Mirror1, Cut-Extrude2 and Mirror2.')
_i = [k for k, s in enumerate(S) if s.get('f') == 'vb_scr_135538' and 'Green check' in s.get('html', '')]
assert len(_i) == 1
S.insert(_i[0] + 1, dict(sec=S[_i[0]]['sec'], f='vb_scr_171952', kind='ex',
    html='<strong>Mirror2</strong> appears in the tree, and the side groove is now cut on both sides. All five features are done.'))

# Dec 10 (Marty): build plan as one step, one stage per sub-step
exec(open('/home/claude/ct/plan_split.py').read())
split_plan(S, IMG, FIGALT, [('vb_build', 402)], [
    ('<strong>1.</strong> Add the block: center rectangle 60 × 60, extruded Mid Plane 100.', 'Stage 1, add: a 60 by 60 by 100 block.'),
    ('<strong>2.</strong> Cut the V-groove: sketch on the Front Plane, Extruded Cut Through All - Both.', 'Stage 2, cut: a red V-shaped body along the top of the block.'),
    ('<strong>3.</strong> Mirror the V-groove about the Top Plane.', 'Stage 3, cut: the V-groove mirrored to the bottom of the block in red.'),
    ('<strong>4.</strong> Cut the side groove: a 12 × 12 square on the edge, Through All - Both.', 'Stage 4, cut: a red 12 by 12 groove along one side.'),
    ('<strong>5.</strong> Mirror the side groove about the Right Plane.', 'Stage 5, cut: the side groove mirrored to the other side in red.'),
    ('<strong>Done.</strong> The V-block in AISI 1020, 1996.55 g.', 'The finished V-block, AISI 1020, 1996.55 grams.')], 'vb')

# Dec 10 (Marty): Dos and Don'ts item 7, define sketches in priority order, where the V-groove gets its relations before its dimensions.
from dd_cards import card as _card
_i = next(k for k, s in enumerate(S) if _pl(s.get('html', '')).startswith('The centerline stands up and pulls the rectangle with it.'))
S[_i]['pro'] = ('<strong>Relations first, then dimensions.</strong> Use what the sketch already has, the origin, the block edges and a Vertical relation, '
                'and add dimensions only for what is left. This is item 7 in SolidWorks Part Modeling Dos and Don\'ts, Define sketches in priority order.'
                + _card(IMG, 'pm_sketch_priority'))

# Dec 10 (Marty): command steps show their click. The Extruded Cut plate is still on the Sketch tab, so the Features tab.
from fixkit import click_cmds
click_cmds(S, [('vb_scr_135443', 'Features tab > Extruded Cut.', B(2, 126, 58, 143)), ('vb_scr_135646', 'Pick Center Rectangle.', B(116, 66, 150, 92))])

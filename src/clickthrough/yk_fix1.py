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

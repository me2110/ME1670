# Dec 9: one action per card (Cylinder). Exec'd by cyl_build.py with S and IMG in scope.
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
X('Sketch a Ø54 circle', [('Sketch a <strong>Ø54</strong> circle on the origin on <strong>Front Plane</strong>.', 'ex', None), (ic('swi_features__extruded_boss_base') + '<strong>Extruded Boss/Base</strong>.', 'ex', None), ('Direction 1: <strong>Blind</strong>.', '=')])
X('Depth 165. Green check.', [('Depth <strong>165</strong>.', '='), GC])
X('Leave Draft outward unchecked', [('Leave <strong>Draft outward</strong> unchecked so it tapers in.', 'look'), ('<em>Try it:</em> check it and watch the preview flare. Uncheck it again.', 'ex', None)])
X('No draft this time. Green check.', [('No draft this time.', 'look'), GC])
X('Fillet. Click the end face of the stub', [(ic('swi_features__fillet') + '<strong>Fillet</strong>. Click the <strong>end face</strong> of the stub, not its edge.', 'ex', None), ('The list shows <strong>Face&lt;1></strong>.', 'look')])
for pre, v in (('Radius 4. Green check.', '4'), ('Radius 2. Green check.', '2')): X(pre, [(f'Radius <strong>{v}</strong>.', '='), GC])
X('Click Top Plane, Sketch, then Ctrl+8', [('Click <strong>Top Plane</strong> and pick ' + ic('swi_sketch__sketch_or_exit_sketch') + '<strong>Sketch</strong>. Press <strong>Ctrl+8</strong> to face it.', 'ex', None), ('Press <strong>S</strong>: the shortcut bar opens at your pointer.', 'look')])
X('Click up past the dome.', [('Click up past the dome. It snaps vertical.', '='), ('Press <strong>Esc</strong> twice.', 'ex', None)])
X('Press Esc, click the line, and check For construction.', [('Press <strong>Esc</strong> and click the line.', 'ex', None), ('Check <strong>For construction</strong>. It turns dashed, so it guides the rectangle but is not part of the cut.', '=')])
X('Drag big, down and to the right', [('Drag <strong>big</strong>, down and to the right, past the part.', '='), ('Press <strong>Esc</strong>.', 'ex', None)])
X('Mirror Entities. Click the four rectangle lines.', [(ic('swi_sketch__mirror_entities') + '<strong>Mirror Entities</strong>. Click the <strong>four rectangle lines</strong>.', 'ex', None), ('Entities to mirror lists all four.', 'look')])
X('Click the centerline. The yellow preview shows the copy. Green check.', [('Click the <strong>centerline</strong>. The yellow preview shows the copy.', '='), GC])
X('Select the sketch, then Extruded Cut.', [('Select the sketch and pick ' + ic('swi_features__extruded_cut') + '<strong>Extruded Cut</strong>.', 'ex', None), ('Direction 1: <strong>Through All - Both</strong>.', '=')])
X('SolidWorks fills in Direction 2 to match. Green check.', [('SolidWorks fills in Direction 2 to match.', 'look'), GC])
X('Sketch on one flat face, Ctrl+8.', [('Sketch on one <strong>flat face</strong> and press <strong>Ctrl+8</strong>. Draw a ' + ic('swi_sketch__circle') + 'Circle near the dome center.', 'ex', None),
   ('Ctrl+click the circle and the <strong>dome edge</strong> and add ' + ic('swi_relations__concentric') + '<strong>Concentric</strong>. Click the circle to check it.', 'ex', None), ('Existing Relations lists Concentric.', 'look')])
X('Direction 2 matches. Green check.', [('Direction 2 matches.', 'look'), GC])
X('Depth 1.3. The groove spans', [('Depth <strong>1.3</strong>. The groove spans 5.25 to 6.55 from the middle.', '='), ('<em>Try it:</em> click <strong>Reverse Direction</strong> beside Offset and watch the ring jump sides. Click it again to put it back.', 'ex', None)])
X('Features tab > Mirror. Open the small tree', [('Features tab > ' + ic('swi_features__mirror_feature') + '<strong>Mirror</strong>.', 'ex', None), ('Click the <strong>arrow</strong> at the top left of the graphics area to open the small tree.', '=')])
X('Features to Mirror: Cut-Extrude3. Green check.', [('Features to Mirror: <strong>Cut-Extrude3</strong>.', '='), GC])
X('Sketch a Ø15 circle', [('Sketch a <strong>Ø15</strong> circle on the origin on the <strong>open end face</strong>.', 'ex', None), (ic('swi_features__extruded_cut') + '<strong>Extruded Cut</strong>.', 'ex', None), ('Direction 1: <strong>Blind</strong>.', '=')])
X('The Ø15 circle on the end face. Green check.', [('The Ø15 circle on the end face.', 'look'), GC])
X('Chamfer, Angle Distance. Click the outer edge', [(ic('swi_features__chamfer') + '<strong>Chamfer</strong>, Angle Distance. Click the <strong>outer edge</strong> of the open end.', 'ex', None), ('Items to Chamfer shows Edge&lt;1>.', 'look')])
X('Angle 45. Green check.', [('Angle <strong>45</strong>.', '='), GC])
X('Type: Metric Die', [('Type: <strong>Metric Die</strong> (outside thread). Size: <strong>M48x3.0</strong>.', '='), GC])

# Dec 10 (Marty): build plan as one step, one stage per sub-step
exec(open('/home/claude/ct/plan_split.py').read())
split_plan(S, IMG, FIGALT, [('cyl_phase_body', 400), ('cyl_phase_end', 400), ('cyl_phase_eye', 400), ('cyl_phase_thread', 400)], [
    ('<strong>1.</strong> Extruded Boss/Base: a Ø54 circle on the Front Plane, Blind 165.', 'Stage 1, add: a gray Ø54 cylinder, Blind 165.'),
    ('<strong>2.</strong> Extrude with draft: a cone on the far end, Blind 10, draft 40°.', 'Stage 2, add: a green cone on the far end, Blind 10, draft 40 degrees.'),
    ('<strong>3.</strong> Extruded Boss/Base: a stub past the cone, Blind 37.', 'Stage 3, add: a green stub past the cone, Blind 37.'),
    ('<strong>4.</strong> Fillet the end face R18 to round the stub into a dome.', 'Stage 4, cut: red shows the material the R18 fillet removes to round the stub, with a dashed blue half section.'),
    ('<strong>5.</strong> Fillet two edges 2X R4 at both ends of the taper.', 'Stage 5, add: green arcs mark 2X R4 at both ends of the taper, with a zoomed section.'),
    ('<strong>6.</strong> Extruded Cut, flats: two rectangles, mirrored, Through All - Both, leaving a 16 thick tongue.', 'Stage 6, cut: red blocks on both sides of the stub, leaving a 16 thick tongue.'),
    ('<strong>7.</strong> Fillet 2X R2 where the flats meet the shoulder.', 'Stage 7, add: thin green strips in the corners where the flats meet the shoulder, 2X R2.'),
    ('<strong>8.</strong> Extruded Cut, eye: a Ø26 circle concentric with the dome, Through All - Both.', 'Stage 8, cut: a red Ø26 cylinder through the tongue.'),
    ('<strong>9.</strong> Cut with offset, then Mirror: 2X Ø27.2 grooves 1.3 wide, starting 5.25 off center.', 'Stage 9, cut: the finished eye, with a zoomed section showing two small red grooves 10.5 apart.'),
    ('<strong>10.</strong> Extruded Cut, rod bore: a Ø15 hole inside the body.', 'Stage 10, cut: a red Ø15 cylinder inside the body, with a dashed blue half section.'),
    ('<strong>11.</strong> Chamfer the open end edge 2 × 45°.', 'Stage 11, cut: a red ring at the open end edge, with a zoomed corner showing 2 by 45 degrees.'),
    ('<strong>12.</strong> Thread: M54 × 3 along the body, for looks only.', 'Stage 12: purple helix lines along the body, M54 by 3, cosmetic.'),
    ('<strong>Done.</strong> The cylinder in 6061-T6 aluminum.', 'The finished cylinder in a steel blue tint, labeled 6061-T6 Aluminum.')], 'cyl')

# Dec 10 (Marty): command steps show their click. The Mirror plate is still on the Sketch tab, so the Features tab.
from fixkit import click_cmds
click_cmds(S, [('cyl_scr_213046', 'Features tab > Mirror.', B(2, 126, 58, 144))])

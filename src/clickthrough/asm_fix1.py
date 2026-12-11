# Dec 9: one action per card (Assembly). Exec'd by asm_build.py with S and IMG in scope.
import sys as _s; _s.path.insert(0, '/home/claude/ct')
from fixkit import rewrite, B, R, find
def ic(n): return f'<img class="ic" src="img/{n}.png" alt="" width="20" height="20">'
def T(pre): return S[find(S, pre)]['t']
MS = B(52, 353, 245, 396)
rewrite(S, IMG, 'File > New. Click Assembly.', [(ic('swi_standard__new') + '<strong>File > New</strong>.', 'ex', None), ('Click <strong>Assembly</strong>.', 'click', T('File > New. Click Assembly.'))])
rewrite(S, IMG, 'Begin Assembly opens on its own.', [(ic('swi_assembly__insert_components') + 'Begin Assembly opens on its own. Click <strong>Browse</strong>.', 'click', T('Begin Assembly opens on its own.')), ('Pick <strong>Cylinder.SLDPRT</strong> and click <strong>Open</strong>.', 'ex', None)])
rewrite(S, IMG, 'Open the Appearances, Scenes and Decals tab', [('Open the ' + ic('swi_view__edit_appearance') + '<strong>Appearances, Scenes and Decals</strong> tab on the right and expand Appearances > Metal.', 'ex', None), ('Click <strong>Aluminum</strong>.', 'click', T('Open the Appearances, Scenes and Decals tab'))])
t = T('Insert Components on the Assembly tab. Click Browse, pick RodEnd')
rewrite(S, IMG, 'Insert Components on the Assembly tab. Click Browse, pick RodEnd', [
    (ic('swi_assembly__insert_components') + '<strong>Insert Components</strong> on the Assembly tab. Browse to <strong>RodEnd.SLDPRT</strong> and open it.', 'ex', None),
    ('Click in an open spot beside the Rod to drop it, not on top of it. Color it.', 'ex', None),
    ('Rotate the view (hold the scroll wheel and drag) until you can see into the Rod End bore and the round face of the Rod at the same time. You can only click faces you can see.', 'wheel', t, 'Wheel drag')])
for pre, a, b in (('Rotate the view until you can see the flat end of the Rod', 'Rotate the view until you can see the flat end of the Rod.', 'Click the <strong>flat end</strong> of the Rod.'),
                  ('Rotate the view until you can see the round end coil of the spring next to the nut', 'Rotate the view until you can see the round end coil of the spring next to the nut.', 'Click the <strong>end coil</strong>.')):
    t = T(pre); rewrite(S, IMG, pre, [(a, 'wheel', t, 'Wheel drag'), (b, 'click', t)])
t = T('Mate. Click the Sketch1 line')
rewrite(S, IMG, 'Mate. Click the Sketch1 line', [(ic('swi_assembly__mate') + '<strong>Mate</strong>. Click the <strong>Sketch1 line</strong> and the <strong>round face</strong> of the Rod.', 'ex', None), ('Both are listed in Mate Selections.', 'look', MS)])
rewrite(S, IMG, 'Concentric. Green check. Click Clear All Filters.', [('Click ' + ic('swi_mates__concentric') + '<strong>Concentric</strong>.', 'click', t), ('Green check ✅.', 'click', 'OK'), ('Click ' + ic('swi_selection_filter__clear_all_filters') + '<strong>Clear All Filters</strong> on the Selection Filter toolbar.', 'ex', None)])
rewrite(S, IMG, 'Mate. Click that flat ring on the Spring Seat.', [(ic('swi_assembly__mate') + '<strong>Mate</strong>. Click that flat ring on the Spring Seat.', 'ex', None),
    ('Rotate the view until you can see the round end coil of the spring next to it. Click the coil.', 'ex', None), ('Both faces are listed in Mate Selections.', 'look', MS)])
t = T('Clean up. In the tree, under Spring > Sweep1')
rewrite(S, IMG, 'Clean up. In the tree, under Spring > Sweep1', [('Clean up. In the tree, expand <strong>Spring > Sweep1</strong>.', 'ex', None), ('Click <strong>Sketch1</strong>.', 'click', B(117, 775, 183, 790)), ('Click ' + ic('swi_assembly__hide_show_components') + '<strong>Hide</strong>.', 'click', t)])
t = T('Click the Spring in the graphics area.')
rewrite(S, IMG, 'Click the Spring in the graphics area.', [('Click the <strong>Spring</strong> in the graphics area.', 'click', R(840, 592, 18)), ('Open the configuration list on the context toolbar that pops up.', 'click', t)])
t = T('Click Browse and pick a folder')
rewrite(S, IMG, 'Click Browse and pick a folder', [('Click <strong>Browse</strong>.', 'click', t), ('Pick a folder you can find again, like your Desktop, and click <strong>Select Folder</strong>.', 'ex', None)])
t = T('In the fly-out tree, click the arrow beside')
rewrite(S, IMG, 'In the fly-out tree, click the arrow beside', [('In the fly-out tree, click the arrow beside <strong>Cylinder</strong> to expand it.', 'ex', None), ('Click its <strong>Right Plane</strong>.', 'click', t)])
rewrite(S, IMG, 'Mate. The nut face you picked is already', [(ic('swi_assembly__mate') + '<strong>Mate</strong>.', 'click', R(166, 68, 26)), ('The nut face you picked is already in Mate Selections.', 'look', MS)])

# Dec 10 (Marty): the plane-to-plane mate click by click, from the 17_35_56 to 17_36_39 reshoot. Full-window captures,
# cropped to the 1606 x 892 frame's 1.8 aspect so the stage does not jump.
from fixkit import plain as _pl
_K = {}
for _ts in ('17_35_56', '17_35_59', '17_36_06', '17_36_17', '17_36_22', '17_36_30', '17_36_39'):
    _k = 'asm_rs_' + _ts.replace('_', '')
    Image.open(f'/home/claude/ct/asm_reshoot/{_ts}.png').convert('RGB').crop((0, 0, 1863, 1035)).save(f'{IMG}/{_k}.png', optimize=True)
    _K[_ts] = _k
FIGALT.update({
    _K['17_35_56']: 'The Mate PropertyManager open with Mate Selections empty. The fly-out tree at the top left of the graphics area is collapsed to the assembly name.',
    _K['17_35_59']: 'The fly-out tree open over the model, listing the assembly planes and the Cylinder, Rod and RodEnd components, each with an expand arrow.',
    _K['17_36_06']: 'Cylinder expanded in the fly-out tree, showing its features and its Front, Top and Right Planes.',
    _K['17_36_17']: 'The Cylinder Right Plane picked. It is listed in Mate Selections and shown on the model.',
    _K['17_36_22']: 'Cylinder collapsed again in the fly-out tree, with the Right Plane still in Mate Selections.',
    _K['17_36_30']: 'RodEnd expanded in the fly-out tree with its Right Plane highlighted and previewed in orange on the rod end.',
    _K['17_36_39']: 'Both Right Planes in Mate Selections, Coincident chosen, and the mate pop-up toolbar with the Add/Finish Mate check.'})
_a = next(k for k, s in enumerate(S) if 'small arrow at the top' in s.get('html', ''))
_b = next(k for k, s in enumerate(S) if k > _a and _pl(s.get('html')).startswith('Coincident, green check'))
_sec = S[_a]['sec']
def _A(ts, html, t): return dict(sec=_sec, f=_K[ts], kind='act', act='click', t=t, html=html)
_AR = B(516, 322, 532, 338)
S[_a:_b + 1] = [
    dict(sec=_sec, f=_K['17_35_56'], kind='ex', html='Assembly tab > ' + ic('swi_assembly__mate') + '<strong>Mate</strong>. Mate Selections is empty.'),
    _A('17_35_56', 'Click the small <strong>arrow</strong> at the top left of the graphics area. The FeatureManager tree flies out over the model.', B(495, 146, 509, 162)),
    _A('17_35_59', 'Click the arrow beside <strong>Cylinder</strong> to expand it.', _AR),
    _A('17_36_06', 'Click the Cylinder\'s <strong>Right Plane</strong>.', B(559, 520, 648, 537)),
    dict(_A('17_36_17', 'Click the arrow beside <strong>Cylinder</strong> again to collapse it.', _AR), info='The Cylinder Right Plane is now in Mate Selections.'),
    _A('17_36_22', 'Click the arrow beside <strong>RodEnd</strong> to expand it.', B(516, 366, 532, 382)),
    _A('17_36_30', 'Click the RodEnd\'s <strong>Right Plane</strong>.', B(559, 564, 648, 581)),
    dict(_A('17_36_39', 'Click the green check on the pop-up toolbar.', R(603, 607, 13)), info='Both Right Planes are in Mate Selections, and <strong>Coincident</strong> is already picked.')]

# Dec 10 (Marty): build plan as one step, one stage per sub-step
exec(open('/home/claude/ct/plan_split.py').read())
split_plan(S, IMG, FIGALT, [('qsasm_asm_phase2_place', 420), ('qsasm_asm_phase2_rod', 420), ('qsasm_asm_phase2_nut', 420), ('qsasm_asm_phase2_spring', 420)], [
    ('<strong>1.</strong> Place the Cylinder with the green check and give it a color.', 'Step 1, place: the cylinder alone, fixed at the origin.'),
    ('<strong>2.</strong> Rod to Cylinder: Concentric.', 'Step 2, mate: the rod inside the cylinder, Concentric, faces only.'),
    ('<strong>3.</strong> Rod End to Rod: Concentric and Coincident.', 'Step 3, mate: the rod end on the end of the rod, Concentric and Coincident.'),
    ('<strong>4.</strong> Stop the twist: Coincident Right Planes.', 'Step 4, mate: the eyes lined up, Coincident Right Planes.'),
    ('<strong>5.</strong> Spring Seat to Rod End: Concentric and Coincident.', 'Step 5, mate: the spring seat against the rod end, Concentric and Coincident.'),
    ('<strong>6.</strong> Preload nut on the Cylinder: temporary axes Coincident.', 'Step 6, mate: the nut on the cylinder by its temporary axes.'),
    ('<strong>7.</strong> Clear the threads in a section view.', 'Step 7: a section view through the nut and the cylinder threads.'),
    ('<strong>8.</strong> Screw mate, 3 mm per revolution.', 'Step 8, mate: Screw, 3 mm per revolution.'),
    ('<strong>9.</strong> Distance 150 from the cylinder front to the flat back of the nut.', 'Step 9, mate: Distance 150 from the cylinder front to the nut.'),
    ('<strong>10.</strong> Spring Sketch1 Concentric to the rod.', 'Step 10, mate: the spring around the rod, Concentric.'),
    ('<strong>11.</strong> Two Tangent mates, the spring flats to the seats.', 'Step 11, mate: the spring ends Tangent to the nut and the spring seat.'),
    ('<strong>Done.</strong> 6 parts, 2454.7 g.', 'The finished coilover assembly, 6 parts, 2454.7 grams.')], 'asm')

# Dec 10 (Marty): Screw mate card on its first use, and two assembly Dos and Don'ts cards at the end.
from dd_cards import card as _card
def _at(pred): return next(k for k, s in enumerate(S) if pred(s))
_p = lambda s: _pl(s.get('html', ''))
_i = _at(lambda s: s.get('sec', '').startswith('Step 8 of 12') and _p(s).startswith('Green check'))
S[_i]['pro'] = (ic('swi_mates__screw') + '<strong>New mate: Screw.</strong> What it does and what it removes. More in Introduction to Mates.'
                + _card(IMG, 'qsasm_mates_screw'))
_i = _at(lambda s: _p(s).startswith('The assembly is done.'))
S[_i]['pro'] = ('<strong>Mate to something stable.</strong> Every link in a long chain of mates adds the errors of the parts before it. '
                'Where you can, mate a part to the fixed part or to a part that cannot move, not just to the last part you added. '
                'This is item 6 in SolidWorks Assembly Dos and Don\'ts.' + _card(IMG, 'asm_mate_chain'))
_i = _at(lambda s: _p(s).startswith('Uncompressed. The coilover is at its longest.'))
S[_i]['pro'] = ('<strong>Test it before you trust it.</strong> An assembly can look right in one position and collide in another. '
                'Stepping through Preloaded, Compressed and Uncompressed is that test. This is item 16 in SolidWorks Assembly Dos and Don\'ts.'
                + _card(IMG, 'asm_motion_test'))

# Dec 10 (Marty): command steps show their click.
from fixkit import click_cmds
click_cmds(S, [('asm_rs_173556', 'Assembly tab > Mate.', B(150, 44, 186, 76))])

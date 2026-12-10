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

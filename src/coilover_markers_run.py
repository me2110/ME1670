"""Mouse action markers for the coilover tutorial figures (Nov 28, 2026). Coordinates are pixels of the finished figure
(the output of rod_run2.py, nut_run.py, cylinder_run.py, springseat_build_figs.py and sw_tutorial_build_figs2.py),
which is the same size as the figures in Canvas.

Build step: run the part's figure script first, then
    python3 coilover_markers_run.py fig            # marks every listed figure found in fig/, in place
    python3 coilover_markers_run.py fig rod_       # only names starting with rod_
The run files call apply('fig', prefix) at the end, so a normal rebuild already includes the markers.
A figure is only marked once per render: apply() records each marked file's mtime in .markers_done.json and skips it
until the figure is rendered again."""
import os, sys, json
from tut_markers import mark
J = [
 # Piston Rod
 ('rod_s06_material_menu', [('t', 'Right-click', 72, 150)], None),
 ('rod_f3_03_rotate', [('v', 250, 330, 560, 130, -0.3), ('t', 'Wheel drag', 330, 175)], None),
 ('rod_f3_04_second_edge', [('t', 'Ctrl+click', 1000, 100)], None),
 # Preload Nut
 ('nut_f5_01_sketch', [('a', 295, 72, 340, 118, 0.0), ('t', 'Drag', 395, 140)], None),
 # Cylinder
 ('cyl_f1_02_status', [('t', 'Ctrl+click', 775, 200)], None),
 ('cyl_f6_03_rect', [('a', 228, 188, 536, 489, 0.12), ('t', 'Drag', 430, 300)], None),
 # Spring Seat (older engine, smaller badges)
 ('seat_s01_material_menu', [('t', 'Right-click', 58, 240)], 14),
 ('seat_f7_03_midpoint', [('t', 'Ctrl+click', 700, 395)], 14),
 ('seat_f6_01_fillet', [('v', 1100, 600, 1100, 300, -0.35), ('t', 'Wheel drag', 1120, 650)], 14),
 ('seat_f8_01_fillet', [('v', 380, 620, 380, 300, 0.35), ('t', 'Wheel drag', 380, 660)], 14),
 # Rod End (older engine, smaller badges)
 ('rodend_s01_material_menu', [('t', 'Right-click', 58, 240)], 14),
 ('rodend_f2_05_coincident', [('t', 'Ctrl+click', 780, 548)], 14),
 ('rodend_f3_02_concentric', [('t', 'Ctrl+click', 672, 222)], 14),
 ('rodend_f4_02_back_edge', [('v', 1010, 560, 1010, 300, -0.35), ('t', 'Wheel drag', 1030, 600)], 14),
]
def apply(d='fig', prefix=None, out=None):
    out = out or d
    log = os.path.join(out, '.markers_done.json')
    done = json.load(open(log)) if os.path.exists(log) else {}
    for name, items, R in J:
        if prefix and not name.startswith(prefix): continue
        src = os.path.join(d, name + '.png'); dst = os.path.join(out, name + '.png')
        if not os.path.exists(src): continue
        if out == d and done.get(name) == os.path.getmtime(src): continue
        mark(src, dst, items, R)
        done[name] = os.path.getmtime(dst)
        print('marked', name)
    json.dump(done, open(log, 'w'), indent=0)

if __name__ == '__main__':
    apply(sys.argv[1] if len(sys.argv) > 1 else 'fig', sys.argv[2] if len(sys.argv) > 2 else None)

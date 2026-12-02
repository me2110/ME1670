"""Mouse action markers for figs_e.py figures. Coordinates are 2x PNG pixels (SVG units times 2)."""
from tut_markers import mark
X2=lambda *v: tuple(2*x for x in v)
J=[
 ('pm_drag_blue', [('a',*X2(360,315,430,315),0.0), ('t','Drag',*X2(420,246))]),
 ('pm_rollback_bar', [('a',*X2(968,380,968,302),-0.35), ('t','Drag',*X2(918,352))]),
 ('pm_draw_wonky', []),
]
for n,items in J: print(n, mark(f'{n}.png', f'out/{n}.png', items, R=40))

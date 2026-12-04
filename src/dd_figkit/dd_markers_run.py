"""Mouse action markers on three Assembly Dos and Don'ts figures (Nov 28, 2026).
Render the figures first with claude/dd_figkit (figs_asm.py), then run this. Coordinates are 2x PNG pixels
(SVG units times 2). R=40 so the pills read at the same size as the figure labels."""
from tut_markers import mark
X2=lambda *v: tuple(2*x for x in v)
J=[
 ('asm_hover_axes', [('t','Hover',*X2(325,402)), ('t','Hover',*X2(700,402)), ('t','Hover',*X2(1090,372))]),
 ('asm_motion_test', [('a',*X2(28,276,128,232),-0.3), ('t','Drag',*X2(205,218))]),
 ('asm_extract_zip', [('t','Double-click',*X2(322,326)), ('t','Right-click',*X2(905,160))]),
]
for n,items in J: print(n, mark(f'{n}.png', f'out/{n}.png', items, R=40))

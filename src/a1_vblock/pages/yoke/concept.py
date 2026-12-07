"""One sketch vs. start with a circle. Writes images/yk_concept.png (940 wide)."""
import cairosvg, math
from stages import yoke, arc
INK = '#1a1a1a'; BLUE = '#1f5fbf'; GRAY = '#5b6470'; RED = '#b3261e'; GRN = '#03893d'; NAVY = '#003057'
F = "font-family='Roboto, Arial, sans-serif'"
W, H = 940, 500; DIV = 470
o = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><rect width='{W}' height='{H}' fill='white'/>"]
def T(x, y, s, sz=15, col=INK, w='normal', a='middle'): o.append(f"<text x='{x}' y='{y}' {F} font-size='{sz}' font-weight='{w}' fill='{col}' text-anchor='{a}'>{s}</text>")
def L(x0, y0, x1, y1, col=INK, w=1.2, dash=''): o.append(f"<line x1='{x0:.1f}' y1='{y0:.1f}' x2='{x1:.1f}' y2='{y1:.1f}' stroke='{col}' stroke-width='{w}' {dash}/>")
def head(x, y, ang, col):
    a, b = ang + math.radians(155), ang - math.radians(155)
    o.append(f"<polygon points='{x},{y} {x+9*math.cos(a):.1f},{y+9*math.sin(a):.1f} {x+9*math.cos(b):.1f},{y+9*math.sin(b):.1f}' fill='{col}'/>")
def dim(p0, p1, txt, col=GRAY):
    (x0, y0), (x1, y1) = p0, p1; ang = math.atan2(y1-y0, x1-x0)
    L(x0, y0, x1, y1, col, 1); head(x0, y0, ang+math.pi, col); head(x1, y1, ang, col)
    mx, my = (x0+x1)/2, (y0+y1)/2
    o.append(f"<rect x='{mx-17}' y='{my-10}' width='34' height='18' fill='white'/>"); T(mx, my+5, txt, 13, col, 'bold')
# header
o.append(f"<rect x='0' y='0' width='{DIV-6}' height='44' fill='#FBEAE8'/><rect x='{DIV+6}' y='0' width='{W-DIV-6}' height='44' fill='#eef7f1'/>")
T(DIV/2 + 14, 29, 'Avoid: brute force sketching', 20, RED, 'bold'); T(DIV + (W-DIV)/2 + 14, 29, 'Preferred: start with a circle', 20, GRN, 'bold')
def xmark(x, y, r=11): o.append(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{RED}'/><path d='M {x-5} {y-5} L {x+5} {y+5} M {x+5} {y-5} L {x-5} {y+5}' stroke='white' stroke-width='3' stroke-linecap='round'/>")
def check(x, y, r=11): o.append(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{GRN}'/><path d='M {x-5.5} {y} L {x-1.5} {y+4.5} L {x+6} {y-4.5}' stroke='white' stroke-width='3' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")
xmark(DIV/2 - 142, 23); check(DIV + (W-DIV)/2 - 140, 23)
# left: whole profile as one sketch
s = 2.35; cx, cy = 235, 205
P = yoke(2, True)[0]
q = ' '.join(f'{cx+x*s:.1f},{cy-y*s:.1f}' for x, y in P)
o.append(f"<polygon points='{q}' fill='#e8eef8' stroke='{BLUE}' stroke-width='2'/>")
for x, y in P:
    pass
X = lambda x: cx + x*s; Y = lambda y: cy - y*s
L(X(0), Y(50), X(0), Y(-42), GRAY, 1, "stroke-dasharray='8 4 2 4'")
dim((X(-40), Y(-50)), (X(40), Y(-50)), '80'); dim((X(-30), Y(-41)), (X(30), Y(-41)), '60')
dim((X(-24), Y(-29)), (X(24), Y(-29)), '48'); dim((X(-12), Y(51)), (X(12), Y(51)), '24')
dim((X(-48), Y(-36)), (X(-48), Y(0)), '36'); dim((X(54), Y(-36)), (X(54), Y(44)), '80')
dim((X(45), Y(-36)), (X(45), Y(-24)), '12')
for r, a, t in ((36, 135, 'R36'), (24, 60, 'R24')):
    ex, ey = X(r*math.cos(math.radians(a))), Y(r*math.sin(math.radians(a)))
    lx, ly = X((r+12)*math.cos(math.radians(a))), Y((r+12)*math.sin(math.radians(a)))
    L(X(0), Y(0), ex, ey, GRAY, 1); head(ex, ey, math.atan2(ey-Y(0), ex-X(0)), GRAY)
    o.append(f"<rect x='{lx-19}' y='{ly-10}' width='38' height='18' fill='white'/>"); T(lx, ly+5, t, 13, GRAY, 'bold')
o.append(f"<rect x='{DIV/2-150}' y='{H-128}' width='300' height='30' rx='15' fill='{RED}'/>")
T(DIV/2, H-107, 'BAD PRACTICE · SLOWER · BREAKS MODELS', 14, 'white', 'bold')
T(DIV/2, H-76, '20 lines and arcs, 9 dimensions, about 30 relations.', 15, INK, 'bold')
T(DIV/2, H-54, 'Much slower to define, and one wrong relation', 15, RED)
T(DIV/2, H-34, 'breaks the sketch and every feature after it.', 15, RED)
L(DIV, 56, DIV, H-14, '#c9d2dc', 2)
# right: one circle
cx2, cy2 = DIV + (W-DIV)/2, 195; r = 36*2.6
o.append(f"<circle cx='{cx2}' cy='{cy2}' r='{r}' fill='#e8eef8' stroke='{INK}' stroke-width='2'/>")
o.append(f"<path d='M {cx2} {cy2} l 0 -14 M {cx2} {cy2} l 14 0' stroke='{RED}' stroke-width='2'/>")
ex, ey = cx2 + r*math.cos(math.radians(-40)), cy2 + r*math.sin(math.radians(-40))
L(cx2, cy2, ex + 40*math.cos(math.radians(-40)), ey + 40*math.sin(math.radians(-40)), INK, 1); head(ex, ey, math.radians(-40), INK)
T(ex + 58, ey - 30, 'R36', 15, INK, 'bold')
o.append(f"<rect x='{cx2-150}' y='{H-128}' width='300' height='30' rx='15' fill='{GRN}'/>")
T(cx2, H-107, 'FAST · EASY TO FIX · CHANGES CLEANLY', 14, 'white', 'bold')
T(cx2, 336, 'Sketch 1 · 1 circle · 1 dimension', 16, INK, 'bold')
T(cx2, 360, 'Fully Defined after one click and one value.', 15, GRAY)
T(cx2, H-76, 'Then one simple shape per feature:', 15, INK, 'bold')
T(cx2, H-54, 'rectangle, circle, square, foot, tab,', 15, GRAY)
T(cx2, H-34, 'each with one or two dimensions.', 15, GRAY)
o.append('</svg>')
cairosvg.svg2png(bytestring=''.join(o).encode(), write_to='images/yk_concept.png', scale=2)
print('ok')

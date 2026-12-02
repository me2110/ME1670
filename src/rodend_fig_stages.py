"""Rod end stage diagrams. Writes rodend_stages (all six panels) and rodend_stage_1..6 (one panel each).
Run from this folder: python3 fig_stages.py   (needs cadquery, cairosvg, Roboto per the tutorial guide)."""
import os; os.environ.setdefault("FONTCONFIG_FILE",os.path.join(os.path.dirname(os.path.abspath(__file__)),"fonts.conf"))
from render import *; from model import *
import math
s1,s2,s3,s4,s5,s6=stages()
RED="#b3261e"; GRN="#03893d"; INK="#1a1a1a"; GREY="#555"; BLUE="#1f5fbf"
PW,PH,SC=446,440,4.6           # one panel: 446 x 440 px, 4.6 px per mm
def clipbox(): return cq.Workplane("XY").box(60,57,44,centered=(True,False,True))

def p1(F):
    yi_=yi
    arc=[(R_BALL*math.cos(math.radians(a)),CY+R_BALL*math.sin(math.radians(a)),0) for a in np.linspace(math.degrees(math.atan2(yi_-CY,R_SH)),90,40)]
    circ=[(R_BALL*math.cos(t),CY+R_BALL*math.sin(t),0) for t in np.linspace(math.pi/2,2*math.pi+math.atan2(yi_-CY,R_SH),120)]
    F.lines(s1,"#c9ced4",1.0,("V","O"))
    F.poly3(circ,"#7aa0d8",1.4,"7 5")
    F.poly3([(0,0,0),(R_FL,0,0),(R_FL,T_FL,0),(R_SH,T_FL,0),(R_SH,yi_,0)]+arc+[(0,0,0)],BLUE,3)
    F.poly3([(0,-6,0),(0,H+6,0)],INK,1.0,"14 4 4 4")
def p2(F): F.solid(s1); F.lines(s1,INK,1.3,("V","O"),2.0)
def p3(F):
    p2(F)
    for sg in (1,-1): F.ghost(flat_tool(sg).intersect(clipbox()).val())
def p4(F):
    F.solid(s2); F.lines(s2,INK,1.3,("V","O"),2.0)
    F.ghost(bore_tool().intersect(cq.Workplane("YZ").workplane(offset=-14).center(CY,0).circle(13).extrude(28)).val())
def p5(F): F.solid(s4,hl=((60,120,80),(200,235,210))); F.lines(s4,INK,1.3,("V","O"),2.0)
def p6(F):
    F.solid(s6); F.lines(s6,INK,1.3,("V","O"),2.0)
    # the whole rod hole is hidden from this view, so draw the hole body's own edges dashed
    F.lines(rod_tool(),INK,1.1,("V","O","H"),dash="7 4")

PANELS=[
 (p1,"1",None,INK,"Sketch the half profile","Front Plane. The axis line is its left edge."),
 (p2,"2",None,INK,"Revolve 360°","One feature makes the ball, neck, and flange."),
 (p3,"3","−",RED,"Cut the flats","Two parallel flat faces. Cut one, then mirror it."),
 (p4,"4","−",RED,"Cut the bore","A through hole across both flats."),
 (p5,"5","+",GRN,"Fillet the inside corners","Fillets on inside corners add material."),
 (p6,"6","−",RED,"Cut the ring grooves and rod hole","Dashed lines show the hidden rod hole."),
]
def draw_panel(F,x0,y0,spec):
    fn,num,sym,sc_,t1,t2=spec
    F.text(x0+30,y0+44,num,26,INK,"bold","start"); tx=x0+64
    if sym: F.text(tx,y0+44,sym,26,sc_,"bold","start"); tx+=24
    F.text(tx,y0+44,t1,22,INK,"bold","start"); F.text(x0+64,y0+70,t2,17,GREY,"normal","start")
    F.panel(x0+PW/2+20,y0+PH-55,SC); fn(F)

if __name__=="__main__":
    W=3*PW; F=Fig(W,2*PH+20)
    for c in (1,2): F.raw(f'<line x1="{c*PW}" y1="30" x2="{c*PW}" y2="{2*PH-10}" stroke="#cfcfcf" stroke-width="1.5"/>')
    F.raw(f'<line x1="30" y1="{PH+5}" x2="{W-30}" y2="{PH+5}" stroke="#cfcfcf" stroke-width="1.5"/>')
    for i,sp in enumerate(PANELS):
        r,c=divmod(i,3); draw_panel(F,c*PW,r*PH,sp)
    F.save("rodend_stages")
    for i,sp in enumerate(PANELS):
        G=Fig(PW,PH); draw_panel(G,0,0,sp); G.save(f"rodend_stage_{i+1}")

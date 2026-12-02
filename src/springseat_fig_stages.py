"""Upper spring seat stage diagrams: seat_stages (8 panels, 4 x 2) and seat_stage_1..8.
Full solids. A dashed half-section profile on the Front Plane (z=0, +X side, away from the notch) hints at the hidden inside shape."""
import os; os.environ.setdefault("FONTCONFIG_FILE",os.path.join(os.path.dirname(os.path.abspath(__file__)),"fonts.conf"))
from render import *; from model import *
import math
S=stages()
RED="#b3261e"; GRN="#03893d"; INK="#1a1a1a"; GREY="#555"; BLUE="#1f5fbf"
PW,PH,SC=446,360,4.3
Q=cq.Workplane("XY").box(100,100,100,centered=False).translate((0,-20,0))   # front quarter (x>0, z>0)
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.GCPnts import GCPnts_QuasiUniformDeflection
SEC="#1f5fbf"
import math as _m
SECANG=_m.degrees(_m.atan2(VIEW[0],VIEW[2]))   # half-plane through the axis, square to the viewer
def secface():
    f=cq.Face.makeFromWires(cq.Workplane("XY").center(30,9.5).rect(60,40).val())
    return f.rotate(cq.Vector(0,0,0),cq.Vector(0,1,0),SECANG+180)   # left half, clear of the notch
def fillet_arcs(s,r):
    """section edges that are circular arcs of radius r (the fillet seen in section)"""
    out=[]
    for e in U(s).intersect(secface()).Edges():
        if e.geomType()=="CIRCLE" and abs(e.radius()-r)<0.05:
            c=BRepAdaptor_Curve(e.wrapped); d=GCPnts_QuasiUniformDeflection(c,0.02)
            out.append([(c.Value(d.Parameter(i)).X(),c.Value(d.Parameter(i)).Y(),c.Value(d.Parameter(i)).Z()) for i in range(1,d.NbPoints()+1)])
    return out
def section_edges(s):
    cut=U(s).intersect(secface())
    out=[]
    for e in cut.Edges():
        c=BRepAdaptor_Curve(e.wrapped); d=GCPnts_QuasiUniformDeflection(c,0.02)
        out.append([(c.Value(d.Parameter(i)).X(),c.Value(d.Parameter(i)).Y(),c.Value(d.Parameter(i)).Z()) for i in range(1,d.NbPoints()+1)])
    return out
def section(F,s):
    cut=U(s).intersect(secface()); g=[]
    for f in cut.Faces():
        vs,ts=f.tessellate(0.02,0.1); V=[v.toTuple() for v in vs]
        for t in ts:
            pts=" ".join(f"{x:.2f},{y:.2f}" for x,y in (F.T(P(V[i])) for i in t))
            g.append(f'<polygon points="{pts}" fill="{SEC}" stroke="{SEC}" stroke-width="0.5"/>')
    F.raw('<g opacity="0.16">'+"".join(g)+"</g>")
    for pts in section_edges(s): F.poly3(pts,SEC,2.2,"7 4")
def show(F,s,hl=None,sec=True):
    F.solid(s,hl=hl); F.lines(s,INK,1.3,("V","O"),2.0)
    if sec: section(F,s)
def addarc(F,s,r):
    for pts in fillet_arcs(s,r): F.poly3(pts,GRN,4.5)
def rot(x): return x.rotate((0,0,0),(0,1,0),150)   # notch faces the viewer, 30 deg right of straight on
GHL=((60,120,80),(200,235,210))
def p1(F):
    show(F,S[0],sec=False)
    circ=[(R*math.cos(t),0,R*math.sin(t)) for t in np.linspace(0,2*math.pi,160)]
    F.poly3(circ,BLUE,3)
    F.poly3([(0,0,-6),(0,0,6)],INK,1,"6 3"); F.poly3([(-6,0,0),(6,0,0)],INK,1,"6 3")
def p2(F): show(F,S[0],sec=False); F.ghost(chamfer_tool().intersect(boss()).val()); section(F,S[1])
def p3(F): show(F,S[1]); F.ghost(cbore_tool().intersect(boss()).val())
def p4(F): show(F,S[2]); F.ghost(undercut_tool().intersect(boss()).val())
def p5(F): show(F,S[3]); F.ghost(recess_tool().intersect(S[3]).val())
def p6(F): show(F,S[5]); addarc(F,S[5],10)
def p7(F): show(F,rot(S[5])); F.ghost(rot(notch_tool().intersect(S[5])).val())
def p8(F): show(F,rot(S[7])); addarc(F,rot(S[7]),6)
PANELS=[
 (p1,"1","+",GRN,"Extrude Ø82 × 19","Sketch on Top Plane, circle on the origin."),
 (p2,"2","−",RED,"Chamfer the top edge","8 mm at 62°. The spring cone."),
 (p3,"3","−",RED,"Counterbored hole","Hole Wizard: Ø31.5 thru, Ø43 × 4."),
 (p4,"4","−",RED,"Cut the flange undercut","Ring outside Ø63, 8.5 deep."),
 (p5,"5","−",RED,"Cut the Ø49 recess","10 deep, up from the bottom."),
 (p6,"6","+",GRN,"Fillet R10","Rounds the recess ceiling into a cove (green)."),
 (p7,"7","−",RED,"Cut the insertion notch","17 wide, long enough to clear."),
 (p8,"8","+",GRN,"Fillet R6","The cove that holds the spring (green)."),
]
def draw_panel(F,x0,y0,spec):
    fn,num,sym,sc_,t1,t2=spec
    F.text(x0+26,y0+42,num,26,INK,"bold","start"); tx=x0+58
    if sym: F.text(tx,y0+42,sym,26,sc_,"bold","start"); tx+=24
    F.text(tx,y0+42,t1,22,INK,"bold","start"); F.text(x0+58,y0+68,t2,17,GREY,"normal","start")
    F.panel(x0+PW/2+4,y0+PH-112,SC); fn(F)
if __name__=="__main__":
    import sys
    only=[int(a) for a in sys.argv[1:]]
    W=4*PW; F=Fig(W,2*PH+20)
    for c in (1,2,3): F.raw(f'<line x1="{c*PW}" y1="30" x2="{c*PW}" y2="{2*PH-10}" stroke="#cfcfcf" stroke-width="1.5"/>')
    F.raw(f'<line x1="30" y1="{PH+5}" x2="{W-30}" y2="{PH+5}" stroke="#cfcfcf" stroke-width="1.5"/>')
    for i,sp in enumerate(PANELS):
        r,c=divmod(i,4); draw_panel(F,c*PW,r*PH,sp)
    F.save("seat_stages")
    for i,sp in enumerate(PANELS):
        G=Fig(PW,PH); draw_panel(G,0,0,sp); G.save(f"seat_stage_{i+1}")

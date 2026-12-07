"""asm_edge_face: Avoid/Preferred, an edge vs a face selected for a mate (Dec 7, 2026).
Run in a folder with the dd_figkit files (figs_d.py subset, render.py, sklib.py, me1670_figlib.py). Writes asm_edge_face.png at 2680 x 1200.
Used by the QS Coilover: Assembly page (as qsasm_asm_edge_face.png) and Assembly Dos and Don'ts item 6 (step s20)."""
from figs_d import *
import math
SEL="#1f74d6"
def seat():
    d=cq.Workplane("XY").circle(34).extrude(5)
    b=cq.Workplane("XY").circle(22).extrude(12)
    return d.union(b).cut(cq.Workplane("XY").circle(12).extrude(30,both=True))
def edge_path(e,col,w,dash=None):
    pts=[F.T(P(p.toTuple())) for p in e.positions([i/60 for i in range(61)])]
    d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    da=f' stroke-dasharray="{dash}"' if dash else ''
    L.a(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}"{da} stroke-linecap="round"/>')
def matesel(x,y,item,good):
    L.a(f'<rect x="{x}" y="{y}" width="250" height="88" rx="4" fill="#f3f5f7" stroke="#c4c9d0" stroke-width="1.2"/>')
    text(x+12,y+24,"Mate Selections",16,INK,anchor="start",weight="bold")
    col="#e4f2e7" if good else "#FBEAE8"
    L.a(f'<rect x="{x+12}" y="{y+38}" width="226" height="34" fill="{col}" stroke="{GRN if good else RED}" stroke-width="1.5"/>')
    text(x+22,y+61,item,17,GRN if good else RED,anchor="start",weight="bold")
def fig_asm_edge_face():
    render.setview((0.35,0.75,1.0))
    start(600); header("an edge selected for a mate","a face selected for a mate")
    s=seat(); sh=U(s)
    top_edge=[e for e in sh.Edges() if e.geomType()=="CIRCLE" and abs(e.radius()-12)<0.1 and e.Center().z>6][0]
    hole=[f for f in sh.Faces() if f.geomType()=="CYLINDER" and abs(f.Center().z-6)<1 and f.BoundingBox().xlen<25][0]
    for side,cx in (("a",215),("p",DIV+215)):
        F.fit(s,cx,300,4.6); show(s)
        if side=="a":
            edge_path(top_edge,SEL,4.5)
            q=F.T(P((-12*0.7,-12*0.7,12))); L.redring(q[0],q[1],20,3)
            matesel(385,170,"Edge&lt;1&gt;@Spring Seat-1",False)
            caps(330,520,["An edge is a thin target that is easy to miss, and","a chamfer or fillet on it later breaks the mate."])
        else:
            g=[]
            for tri,_,lam in render.tris(hole):
                pass
            vs,ts=U(hole).tessellate(0.005,0.05); V=np.array([v.toTuple() for v in vs])
            for t in ts:
                p3=V[list(t)]; n=np.cross(p3[1]-p3[0],p3[2]-p3[0]); ln=np.linalg.norm(n)
                if ln<1e-12 or (n/ln)@render.VIEW<0.2: continue
                g.append('<polygon points="'+" ".join(f"{x:.2f},{y:.2f}" for x,y in (F.T(P(q)) for q in p3))+f'" fill="{SEL}" stroke="{SEL}" stroke-width="0.6"/>')
            L.a('<g opacity="0.45">'+"".join(g)+'</g>')
            matesel(DIV+385,170,"Face&lt;1&gt;@Spring Seat-1",True)
            caps(DIV+330,520,["A face is a big target and survives edits to its","edges. Press X to turn on the Faces filter."])
    L.save("asm_edge_face")
if __name__=="__main__": fig_asm_edge_face()

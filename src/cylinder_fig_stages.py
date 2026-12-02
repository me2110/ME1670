"""Cylinder explainer figures in the Piston Rod stacked-row style, grouped in four phases.
Outputs cyl_phase_{body,end,eye,thread}.png/svg and one cyl_stage_N per row for feature headers."""
import os; os.environ.setdefault("FONTCONFIG_FILE",os.path.join(os.path.dirname(os.path.abspath(__file__)),"fonts.conf"))
import render; from render import *
from model import *
import math, numpy as np
V_EYE=(-1.0,0.55,0.38); V_OPEN=(-1.0,0.55,-0.38)
def useview(v):
    global SECD
    render.setview(v)
    SECD=np.cross([0,0,1],[render.VIEW[0],render.VIEW[1],0]); SECD/=np.linalg.norm(SECD)
    if SECD@render.YD<0: SECD=-SECD
S=stages()
RED="#b3261e"; GRN="#03893d"; INK="#1a1a1a"; GREY="#555"; BLUE="#1f5fbf"; SLATE="#4a5568"
W=940; RH=200; SC=1.75
TX=24
useview(V_EYE)

def secface(zmax=176):
    a=np.degrees(math.atan2(SECD[1],SECD[0]))
    f=cq.Face.makeFromWires(cq.Workplane("XZ").center(20,(zmax-2)/2).rect(40,zmax+2).val())   # x>0 half on XZ
    return f.rotate(cq.Vector(0,0,0),cq.Vector(0,0,1),a)
def section(F,s,zmax=176):
    cut=U(s).intersect(secface(zmax)); g=[]
    for f in cut.Faces():
        vs,ts=f.tessellate(0.02,0.1); V=[v.toTuple() for v in vs]
        for t in ts:
            pts=" ".join(f"{x:.2f},{y:.2f}" for x,y in (F.T(P(V[i])) for i in t))
            g.append(f'<polygon points="{pts}" fill="{BLUE}" stroke="{BLUE}" stroke-width="0.5"/>')
    F.raw('<g opacity="0.16">'+"".join(g)+"</g>")
    from OCP.BRepAdaptor import BRepAdaptor_Curve
    from OCP.GCPnts import GCPnts_QuasiUniformDeflection
    for e in cut.Edges():
        c=BRepAdaptor_Curve(e.wrapped); d=GCPnts_QuasiUniformDeflection(c,0.02)
        F.poly3([(c.Value(d.Parameter(i)).X(),c.Value(d.Parameter(i)).Y(),c.Value(d.Parameter(i)).Z()) for i in range(1,d.NbPoints()+1)],BLUE,1.8,"6 4")
def arc3(c,r,p,q,n=30):
    """profile arc (r,z) from p to q about center c, placed on the section half-plane"""
    a0=math.atan2(p[1]-c[1],p[0]-c[0]); a1=math.atan2(q[1]-c[1],q[0]-c[0])
    if a1-a0>math.pi: a1-=2*math.pi
    if a0-a1>math.pi: a1+=2*math.pi
    out=[]
    for t in np.linspace(a0,a1,n):
        rr=c[0]+r*math.cos(t); zz=c[1]+r*math.sin(t); out.append(tuple(SECD*rr+np.array([0,0,zz])))
    return out
def show(F,s): F.solid(s); F.lines(s,INK,1.1,("V","O"),1.8)
def pill(F,x,y,t,col,size=15):
    w=len(t)*size*0.56+30
    F.raw(f'<rect x="{x-w/2:.1f}" y="{y-size*0.95:.1f}" width="{w:.1f}" height="{size*1.75:.1f}" rx="{size*0.87:.1f}" fill="{col}"/>')
    F.text(x,y+size*0.33,t,size,"white","bold")
def axis(F,z0=-12,z1=Z3+12): F.poly3([(0,0,z0),(0,0,z1)],INK,0.8,"10 3 2 3")
CLIPN=[0]
def inset_circle(F,cx,cy,r=62):
    CLIPN[0]+=1; i=CLIPN[0]
    F.raw(f'<defs><clipPath id="ic{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>')
    F.raw(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="none"/>')
    F.raw(f'<g clip-path="url(#ic{i})">')
def inset_end(F,cx,cy,r=62):
    F.raw('</g>'); F.raw(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#8a8f98" stroke-width="1.5"/>')

# ---------- rows ----------
def r1(F):
    sq=[(-33,-33,0),(33,-33,0),(33,33,0),(-33,33,0)]
    F.poly3(sq,BLUE,1.4,fill="#cfe0f5",op=0.7)
    show(F,S[0])
    F.poly3([(R*math.cos(t),R*math.sin(t),0) for t in np.linspace(0,2*math.pi,120)],BLUE,2.6,"7 4")
    
def r2(F): show(F,S[1]); F.ghost(S[1].cut(S[0]).val(),GRN,0.35)
def r3(F): show(F,S[2]); F.ghost(S[2].cut(S[1]).val(),GRN,0.35)
def r4(F):
    show(F,S[3]); F.ghost(S[2].cut(S[3]).val(),RED,0.28); section(F,S[3],213)
def r5(F):
    show(F,S[4]); section(F,S[4],213)
    for k in (F2A,F2B): F.poly3(arc3(k['c'],RF2,k['p'],k['q']),GRN,3.5)
    for k in (F2A,F2B):
        x,y=F.T(P(arc3(k['c'],RF2,k['p'],k['q'])[15])); F.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="none" stroke="{GRN}" stroke-width="1.6"/>')
def flat_faces(shape):
    """The two flats the cut leaves (planar, normal along X, at the tongue faces)."""
    return [f for f in U(shape).Faces() if f.geomType()=="PLANE" and abs(abs(f.normalAt().x)-1)<1e-6 and abs(abs(f.Center().x)-FG/2)<0.05]
def r6(F):
    # Marty, Nov 29: show the result of the cut, with the new faces shaded red, not the removed blocks
    show(F,S[5])
    vis=[f for f in flat_faces(S[5]) if np.array(f.normalAt().toTuple())@render.VIEW>0]
    comp=cq.Compound.makeCompound(vis)
    F.ghost(comp,RED,0.55,edges=False); F.lines(comp,RED,1.6,("V","O"))
def r7(F): show(F,S[6]); F.ghost(fillet3_add().val(),GRN,0.6)
def r8(F): show(F,S[6]); F.ghost(eye_tool().intersect(S[6]).val(),RED,0.32)
def r9(F): show(F,S[8])
def r10(F): show(F,S[8]); F.ghost(bore_tool().intersect(S[8]).val(),RED,0.22); section(F,S[9])
def r11(F): show(F,S[10]); F.ghost(chamfer_tool().intersect(S[9]).val(),RED,0.5); section(F,S[10])
def r12(F):
    show(F,S[10])
    hp=[p for p in helix(z0=1.0) ]
    seg=[]
    for p in hp:
        n=np.array([p[0],p[1],0.0])/R
        if n@render.VIEW>0.02: seg.append(p)
        else:
            if len(seg)>1: F.poly3(seg,"#7a5cc4",1.1)
            seg=[]
    if len(seg)>1: F.poly3(seg,"#7a5cc4",1.1)
def rdone(F): F.solid(S[10],base=(232,238,246),dark=(98,112,136)); F.lines(S[10],INK,1.1,("V","O"),1.8)

# insets (2D schematics in the zoom circle)
def ins_grooves(F,cx,cy):
    r=70; inset_circle(F,cx,cy,r)
    k=5.0; yb=cy+16; d=0.6*k*3      # groove depth drawn 3x so it reads
    x0=cx-8*k; x1=cx+8*k
    F.raw(f'<rect x="{x0:.1f}" y="{cy-r}" width="{16*k:.1f}" height="{yb-(cy-r):.1f}" fill="#c4c9d2"/>')
    for gx in (cx+GO*k, cx-(GO+GW)*k):
        F.raw(f'<rect x="{gx:.1f}" y="{yb-d:.1f}" width="{GW*k:.1f}" height="{d:.1f}" fill="#f2c9c5" stroke="{RED}" stroke-width="1.4"/>')
    F.raw(f'<path d="M{x0:.1f},{cy-r} L{x0:.1f},{yb} L{x1:.1f},{yb} L{x1:.1f},{cy-r}" fill="none" stroke="{INK}" stroke-width="2"/>')
    F.text(cx,yb+20,"Ø26 bore",12,GREY)
    yd=cy-20
    F.raw(f'<line x1="{cx-GO*k:.1f}" y1="{yd}" x2="{cx+GO*k:.1f}" y2="{yd}" stroke="{INK}" stroke-width="1.2"/>')
    for x in (cx-GO*k,cx+GO*k): F.raw(f'<line x1="{x:.1f}" y1="{yd-6}" x2="{x:.1f}" y2="{yb-d-2:.1f}" stroke="{INK}" stroke-width="1"/>')
    F.text(cx,yd-8,"10.5",15,INK,"bold")
    inset_end(F,cx,cy,r)
    F.text(cx,cy+r+22,"Eye in section, zoomed",13,GREY)
def ins_r4(F,cx,cy):
    r=66; inset_circle(F,cx,cy,r)
    k=6.0; z0=170; r0=22.5
    def T2(rr,zz): return (cx+(zz-z0)*k, cy-(rr-r0)*k)
    pts=[(R,150)]+[ (R,F2A['p'][1]) ]
    import numpy as _np
    def arcpts(d):
        c,p,q=d['c'],d['p'],d['q']; a0=math.atan2(p[1]-c[1],p[0]-c[0]); a1=math.atan2(q[1]-c[1],q[0]-c[0])
        if a1-a0>math.pi: a1-=2*math.pi
        if a0-a1>math.pi: a1+=2*math.pi
        return [(c[0]+RF2*math.cos(t),c[1]+RF2*math.sin(t)) for t in _np.linspace(a0,a1,24)]
    A=arcpts(F2A); B=arcpts(F2B)
    prof=[(R,150)]+A+B+[(RS,200)]
    xy=[T2(rr,zz) for rr,zz in prof]
    fill=xy+[T2(0,200),T2(0,150)]
    F.raw('<path d="M'+" L".join(f"{x:.1f},{y:.1f}" for x,y in fill)+' Z" fill="#c4c9d2"/>')
    sharp=[T2(R,150),T2(R,Z1),T2(RS,Z2),T2(RS,200)]
    F.raw('<path d="M'+" L".join(f"{x:.1f},{y:.1f}" for x,y in sharp)+'" fill="none" stroke="#8a8f98" stroke-width="1.2" stroke-dasharray="4 3"/>')
    F.raw('<path d="M'+" L".join(f"{x:.1f},{y:.1f}" for x,y in xy)+'" fill="none" stroke="#1a1a1a" stroke-width="2"/>')
    for P2 in (A,B):
        F.raw('<path d="M'+" L".join(f"{x:.1f},{y:.1f}" for x,y in (T2(rr,zz) for rr,zz in P2))+f'" fill="none" stroke="{GRN}" stroke-width="4.5" stroke-linecap="round"/>')
    inset_end(F,cx,cy,r)
    F.text(cx,cy+r+22,"Taper in section, zoomed",13,GREY)
def ins_chamfer(F,cx,cy):
    inset_circle(F,cx,cy,62)
    k=16
    x0=cx-10; y0=cy-22   # corner at (x0+? ) end face vertical on left, OD on top
    # body: OD along top, end face on left
    F.raw(f'<path d="M{cx-48},{cy-20} L{cx+50},{cy-20} L{cx+50},{cy+50} L{cx-48},{cy+50} Z" fill="#c4c9d2" stroke="none"/>')
    c=2*k*0.75
    F.raw(f'<path d="M{cx-48},{cy-20+c:.1f} L{cx-48+c:.1f},{cy-20} L{cx-48},{cy-20} Z" fill="#f2c9c5" stroke="{RED}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    F.raw(f'<path d="M{cx+50},{cy-20} L{cx-48+c:.1f},{cy-20} L{cx-48},{cy-20+c:.1f} L{cx-48},{cy+50}" fill="none" stroke="{INK}" stroke-width="2"/>')
    F.text(cx+4,cy+28,"2 × 45°",15,INK,"bold")
    inset_end(F,cx,cy,62)
    F.text(cx,cy+84,"Thread lead, zoomed",13,GREY)

ROWS={
 1:(r1,"1","+",GRN,"Extruded Boss/Base","Ø54 circle on the Front Plane,","pushed along the axis",("Blind 165",GRN),None),
 2:(r2,"2","+",GRN,"Extrude with draft","Convert the end edge, 10 long,","40° draft tapers it in (green)",("Blind 10, draft 40°",GRN),None),
 3:(r3,"3","+",GRN,"Extruded Boss/Base","Convert the small edge again,","the stub for the eye (green)",("Blind 37",GRN),None),
 4:(r4,"4","−",RED,"Fillet, face","Pick the end face. R18 rounds","its whole edge into a dome",("R18",RED),None),
 5:(r5,"5","",GRN,"Fillet, two edges","2X R4 smooths both ends of","the taper (green, in section)",("2X R4",GRN),ins_r4),
 6:(r6,"6","−",RED,"Extruded Cut, flats","Two rectangles, mirrored,","Through All - Both",("16 thick tongue",RED),None),
 7:(r7,"7","+",GRN,"Fillet, two edges","2X R2 where the flats meet","the shoulder (green)",("2X R2",GRN),None),
 8:(r8,"8","−",RED,"Extruded Cut, eye","Ø26 circle concentric with","the dome, Through All - Both",("Ø26",RED),None),
 9:(r9,"9","−",RED,"Cut with offset, Mirror","Ø27.2 groove, 1.3 wide, starts","5.25 off center, then mirrored",("2X Ø27.2 × 1.3",RED),ins_grooves),
 10:(r10,"10","−",RED,"Extruded Cut, rod bore","Ø15, 165 deep from the","open end (dashed section)",("Ø15 × 165",RED),None),
 11:(r11,"11","−",RED,"Chamfer","2 × 45° on the outer edge,","a lead for the thread",("2 × 45°",RED),ins_chamfer),
 12:(r12,"12","",GRN,"Thread","M54×3 from the chamfer,","for looks only (purple)",("M54×3",SLATE),None),
 13:(rdone,"Done","",GRN,"Finished cylinder","6061-T6 aluminum,","about 949 g",("6061-T6 Aluminum",SLATE),None),
}
PHASES={"body":[1,2,3],"end":[4,5],"eye":[6,7,8,9],"thread":[10,11,12,13]}
PARTX=500; PARTY=RH/2-4
def draw_row(F,y0,k):
    fn,num,sym,sc_,t1,s1,s2,pl,ins=ROWS[k]
    big=34 if num!="Done" else 38
    F.text(TX,y0+48,num,big,INK,"bold","start")
    if sym: F.text(TX+(22 if len(num)==1 else 42)+14,y0+44,sym,30,sc_,"bold","start")
    F.text(TX,y0+90,t1,19,INK,"bold","start")
    F.text(TX,y0+116,s1,14,GREY,"normal","start"); F.text(TX,y0+136,s2,14,GREY,"normal","start")
    c=render.P((0,0,Z3/2))
    F.panel(PARTX-c[0]*SC, y0+PARTY+c[1]*SC, SC); fn(F)
    if pl: pill(F,PARTX,y0+RH-12,pl[0],pl[1])
    if ins: ins(F,W-92,y0+RH/2-6)
def figure(keys,name):
    F=Fig(W,RH*len(keys))
    for i,k in enumerate(keys):
        if i: F.raw(f'<line x1="0" y1="{i*RH}" x2="{W}" y2="{i*RH}" stroke="#d5d8de" stroke-width="2"/>')
        draw_row(F,i*RH,k)
    F.save(name)
if __name__=="__main__":
    import sys
    only=sys.argv[1:]
    os.makedirs("fig",exist_ok=True)
    for ph,keys in PHASES.items():
        if only and ph not in only: continue
        useview(V_OPEN if ph=="thread" else V_EYE)
        figure(keys,f"fig/cyl_phase_{ph}")
        for k in keys: figure([k],f"fig/cyl_stage_{k}")

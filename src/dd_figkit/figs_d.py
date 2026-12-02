"""Rework after Marty's Nov 23 review. Mixes 2D sketch panels (sklib) with 3D solids (render) on one canvas."""
import render; from render import Fig, P, U
from sklib import *
import me1670_figlib as L
from me1670_figlib import _id
import cadquery as cq, math, numpy as np

class FigL(Fig):
    """3D renderer that writes into the figlib canvas."""
    def __init__(s): pass
    def a(s,x): L.S.append(x)
F=FigL()
def show(sh,base=(243,245,247),dark=(128,136,148)): F.solid(sh,base,dark); F.lines(sh,INK,1.1,("V","O"),1.8)
def pill(x,y,t,col,size=15):
    w=tw(t,size,True)+28
    a(f'<rect x="{x-w/2:.1f}" y="{y-size*0.95:.1f}" width="{w:.1f}" height="{size*1.75:.1f}" rx="{size*0.87:.1f}" fill="{col}"/>')
    text(x,y+size*0.33,t,size,"white",weight="bold")
def box(x0,x1,y0,y1,z0,z1):
    return cq.Workplane("XY").box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def mm(x0,y0,s): return lambda x,y:(x0+x*s,y0-y*s)
V_ISO=(0.55,0.42,1.0)

# ------------------------------------------------------------------ item 3
def fig_feature_mirror():
    render.setview((0.35,0.9,0.75))
    start(620); header("both ears in one sketch","one ear, then mirror the solid")
    s=3.4; R=12*s; cx,cy=330,300
    Pm=lambda x,y:(cx+x*s,cy-y*s)
    cline(cx,cy-25*s-35,cx,cy+25*s+35)
    d=(f"M{Pm(-40,-25)[0]},{Pm(-40,-25)[1]} L{Pm(40,-25)[0]},{Pm(40,-25)[1]} L{Pm(40,-12)[0]},{Pm(40,-12)[1]} L{Pm(52,-12)[0]},{Pm(52,-12)[1]} "
       f"A{R},{R} 0 0 0 {Pm(52,12)[0]},{Pm(52,12)[1]} L{Pm(40,12)[0]},{Pm(40,12)[1]} L{Pm(40,25)[0]},{Pm(40,25)[1]} L{Pm(-40,25)[0]},{Pm(-40,25)[1]} "
       f"L{Pm(-40,12)[0]},{Pm(-40,12)[1]} L{Pm(-52,12)[0]},{Pm(-52,12)[1]} A{R},{R} 0 0 0 {Pm(-52,-12)[0]},{Pm(-52,-12)[1]} L{Pm(-40,-12)[0]},{Pm(-40,-12)[1]} Z")
    a(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
    for x,y in ((-40,-25),(40,-25),(40,-12),(52,-12),(52,12),(40,12),(40,25),(-40,25),(-40,12),(-52,12),(-52,-12),(-40,-12)): dot(*Pm(x,y))
    for hx in (-52,52): scirc(*Pm(hx,0),5*s)
    origin(cx,cy,s=20)
    hdim(Pm(-40,0)[0],Pm(40,0)[0],Pm(0,25)[1]-50,Pm(0,25)[1],Pm(0,25)[1],"80",size=22)
    hdim(Pm(-52,0)[0],Pm(52,0)[0],Pm(0,-25)[1]+55,Pm(0,-25)[1],Pm(0,-25)[1],"104",size=22)
    vdim(Pm(0,25)[1],Pm(0,-25)[1],Pm(-64,0)[0]-50,Pm(-40,0)[0],Pm(-40,0)[0],"50",size=22)
    vdim(Pm(0,12)[1],Pm(0,-12)[1],Pm(52,0)[0]+R+42,Pm(52,0)[0],Pm(52,0)[0],"24",size=22)
    text(Pm(-52,0)[0],Pm(0,12)[1]-14,"Ø10",19)
    for (x,y,k) in ((46,-31,"SYM"),(-46,-31,"SYM"),(30,6,"SYM"),(-58,-18,"EQ"),(58,-18,"EQ"),(-30,6,"SYM")): rel(*Pm(x,y),k)
    text(330,cy+25*s+110,"One sketch: 14 entities, 6 dimensions, 6 relations",18,GREY)
    caps(330,cy+25*s+150,["Every change has to keep both sides in step. One","missed relation and the ears quietly stop matching."])
    # preferred: solids. plate on XZ (y up = thickness)
    T=8
    plate=box(-40,40,0,T,-25,25)
    ear=(cq.Workplane("XZ").center(46,0).rect(12,24).extrude(-T)
         .union(cq.Workplane("XZ").center(52,0).circle(12).extrude(-T))
         .cut(cq.Workplane("XZ").center(52,0).circle(5).extrude(-T)))
    ear_m=ear.mirror("YZ")
    body=plate.union(ear)
    F.fit(plate.union(ear).union(ear_m),1000,300,3.1)
    # right plane as a translucent sheet
    pl=[(0,-12,-38),(0,22,-38),(0,22,38),(0,-12,38)]
    pts=" ".join(f"{x:.1f},{y:.1f}" for x,y in (F.T(P(p)) for p in pl))
    show(body)
    F.ghost(ear_m.val(),GRN,0.30)
    a(f'<polygon points="{pts}" fill="#cfe0f5" fill-opacity="0.45" stroke="{BLUE}" stroke-width="1.4" stroke-dasharray="7 4"/>')
    lp=F.T(P((0,22,-38))); text(lp[0]+8,lp[1]-8,"Right Plane",15,BLUE,anchor="start")
    e1=F.T(P((58,T,0))); e2=F.T(P((-58,T,0)))
    pill(e1[0]+10,e1[1]+105,"Boss-Extrude2, one ear",SLATE if False else "#4a5568")
    pill(e2[0]-10,e2[1]+105,"Mirror1 (green)",GRN)
    text(1000,cy+25*s+110,"One small sketch, then Mirror1 copies the solid.",18,GREY)
    caps(1000,cy+25*s+150,["Edit the one ear and Mirror1 follows exactly.","The symmetry lives in a feature, not in relations."])
    L.save("pm_feature_mirror")

# ------------------------------------------------------------------ item 5 human
PROF=[(0,0),(35,0),(35,15),(45,15),(45,0),(80,0),(80,30),(50,30),(50,50),(10,50),(0,40)]
TH=20
def blk(): return box(0,80,0,50,0,TH)
def step_tool(): return box(50,92,30,60,-4,TH+4)
def notch_tool(w=10,d=15,x0=35): return box(x0,x0+w,-6,d,-4,TH+4)
def holes_tool():
    return (cq.Workplane("XY").pushPoints([(20,25),(65,15)]).circle(4).extrude(TH+8).translate((0,0,-4)))
def monster(F_,P_,s,notch=(10,15),bad=False):
    w,dp=notch
    C=[(0,0),(35,0),(35,dp),(35+w,dp),(35+w,0),(80,0),(80,30),(50,30),(50,50),(10,50),(0,40)]
    spoly([P_(*p) for p in C])
    return C
def fig_simple_human():
    render.setview(V_ISO)
    start(760); header("one sketch does everything","small sketches, one job each")
    s=4.0; Pm=mm(170,400,s)
    spoly([Pm(*p) for p in PROF])
    for hx,hy in ((20,25),(65,15)): scirc(*Pm(hx,hy),4*s)
    origin(*Pm(0,0),s=20)
    D=dict(size=18)
    hdim(Pm(0,0)[0],Pm(80,0)[0],Pm(0,0)[1]+75,Pm(0,0)[1],Pm(80,0)[1],"80",**D)
    hdim(Pm(0,0)[0],Pm(35,0)[0],Pm(0,0)[1]+38,Pm(0,0)[1],Pm(35,0)[1],"35",**D)
    hdim(Pm(35,0)[0],Pm(45,0)[0],Pm(0,0)[1]+38,Pm(35,15)[1],Pm(45,15)[1],"10",**D)
    hdim(Pm(0,0)[0],Pm(50,0)[0],Pm(0,50)[1]-70,Pm(0,40)[1],Pm(50,50)[1],"50",**D)
    hdim(Pm(0,0)[0],Pm(10,0)[0],Pm(0,50)[1]-34,Pm(0,40)[1],Pm(10,50)[1],"10",**D)
    vdim(Pm(0,50)[1],Pm(0,0)[1],Pm(0,0)[0]-75,Pm(10,50)[0],Pm(0,0)[0],"50",**D)
    vdim(Pm(0,40)[1],Pm(0,0)[1],Pm(0,0)[0]-38,Pm(0,40)[0],Pm(0,0)[0],"40",**D)
    vdim(Pm(0,30)[1],Pm(0,0)[1],Pm(80,0)[0]+40,Pm(80,30)[0],Pm(80,0)[0],"30",**D)
    vdim(Pm(0,15)[1],Pm(0,0)[1],Pm(45,0)[0]+16,Pm(45,15)[0],Pm(45,0)[0],"15",small=True,**D)
    vdim(Pm(0,25)[1],Pm(0,0)[1],Pm(20,0)[0]+28,Pm(20,25)[0],Pm(20,0)[0],"25",**D)
    hdim(Pm(0,0)[0],Pm(20,0)[0],Pm(0,25)[1],Pm(0,25)[1],Pm(20,25)[1],"20",**D)
    hdim(Pm(50,0)[0],Pm(65,0)[0],Pm(0,15)[1]+2,Pm(0,15)[1],Pm(65,15)[1],"15",**D)
    vdim(Pm(0,15)[1],Pm(0,0)[1],Pm(80,0)[0]+80,Pm(65,15)[0],Pm(80,0)[0],"15",**D)
    text(*Pm(20,35),"Ø8",17); text(*Pm(65,25),"Ø8",17)
    text(330,650,"Sketch1: 13 dimensions, 15 entities",18,GREY)
    caps(330,695,["Hard to read, hard to change, and one wrong","pick hides somewhere in the middle of it."])
    # right: 2x2 solid stages
    b=blk(); s1=b; s2=b.cut(step_tool()); s3=s2.cut(notch_tool()); s4=s3.cut(holes_tool())
    cells=[(DIV+165,240,"1","Boss-Extrude1","rectangle, 2 dims",s1,None,GRN),
           (DIV+500,240,"2","Cut, step","rectangle, 2 dims",s1,step_tool(),RED),
           (DIV+165,470,"3","Cut, notch","rectangle, 2 dims",s2,notch_tool(),RED),
           (DIV+500,470,"4","Cut, 2 holes","circles, 3 dims",s3,holes_tool(),RED)]
    for cx,cy,n,t1,t2,sh,tool,col in cells:
        text(cx-150,cy-95,n,30,INK,anchor="start",weight="bold")
        text(cx-120,cy-106,t1,16,INK,anchor="start",weight="bold"); text(cx-120,cy-86,t2,14,GREY,anchor="start")
        F.fit(blk(),cx,cy+25,2.45)
        if tool is None:
            show(sh); F.ghost(sh.val(),GRN,0.22,edges=False)
        else:
            show(sh); F.ghost(tool.intersect(sh).val() if n!="2" else tool.val(),RED,0.30)
    text(DIV+340,650,"Then Chamfer1, 10 mm, as a feature.",18,GREY)
    caps(DIV+340,695,["Each sketch is readable at a glance, and when one","breaks you know exactly which feature to open."])
    L.save("pm_simple_human")

# ------------------------------------------------------------------ item 5 kernel (notch 10x15 -> 15x40)
def fig_simple_kernel():
    render.setview(V_ISO)
    start(560); header("one change breaks the big sketch","the same change, one small cut")
    rowsA=[(0,"part","Bracket"),(1,"origin","Origin"),(1,"boss","Boss-Extrude1","err","red"),(2,"sketch","Sketch1","warn","red"),
           (1,"cut","Cut-Extrude1","err"),(1,"fillet","Fillet1","err"),(1,"mirror","Mirror1","err"),(1,"pattern","LPattern1","err")]
    rowsP=[(0,"part","Bracket"),(1,"origin","Origin"),(1,"boss","Boss-Extrude1"),(1,"cut","Cut-Extrude1"),
           (1,"cut","Cut-Extrude2",None,"green"),(1,"cut","Cut-Extrude3"),(1,"fillet","Fillet1"),(1,"mirror","Mirror1")]
    tree(60,140,rowsA,w=240); tree(DIV+60,140,rowsP,w=240)
    s=2.9; Pm=mm(345,380,s)
    C=[(0,0),(35,0),(35,40),(50,40),(50,0),(80,0),(80,30),(50,30),(50,50),(10,50),(0,40)]
    spoly([Pm(*p) for p in C],c=INK)
    sl(*Pm(35,40),*Pm(50,40),c=RED); sl(*Pm(50,0),*Pm(50,40),c=RED)
    redring(*Pm(50,30),13,3); redring(*Pm(50,40),13,3)
    hdim(Pm(35,0)[0],Pm(50,0)[0],Pm(0,0)[1]+34,Pm(35,0)[1],Pm(50,0)[1],"15",c=RED,size=18)
    vdim(Pm(0,40)[1],Pm(0,0)[1],Pm(0,0)[0]-30,Pm(35,40)[0],Pm(0,0)[0],"40",c=RED,size=18)
    text(Pm(80,0)[0]+8,Pm(0,36)[1],"lines cross",16,RED,anchor="start")
    text(475,Pm(0,0)[1]+70,"Notch changed from 10 × 15 to 15 × 40",16,GREY,style="italic")
    caps(330,490,["The notch now runs into the step and the profile crosses","itself. The first feature fails, so everything after it does."])
    b=blk().cut(step_tool()); nt=notch_tool(15,40,35)
    F.fit(blk(),DIV+470,300,2.7)
    res=b.cut(nt).cut(holes_tool())
    show(res); F.ghost(nt.intersect(b).val(),RED,0.30)
    text(DIV+470,Pm(0,0)[1]+70,"Same change to Cut-Extrude2",16,GREY,style="italic")
    caps(1000,490,["The cut just gets bigger. It's its own feature, so","nothing before or after it has a reason to fail."])
    L.save("pm_simple_kernel")

# ------------------------------------------------------------------ item 7 overlap combos
def fig_overlap_combos():
    start(640,div=False)
    title("One sketch, seven possible solids","a square and a circle that overlap")
    BLU="#9bb6de"
    def shapes(cx,cy,k,sel=None,big=False):
        sx,sy,sw=cx-60*k,cy-50*k,100*k; ccx,ccr=cx+40*k,42*k
        _id[0]+=1; i=_id[0]
        circ=f"M{ccx+ccr:.1f},{cy:.1f} A{ccr:.1f},{ccr:.1f} 0 1 0 {ccx-ccr:.1f},{cy:.1f} A{ccr:.1f},{ccr:.1f} 0 1 0 {ccx+ccr:.1f},{cy:.1f} Z"
        sq=f"M{sx:.1f},{sy:.1f} h{sw:.1f} v{sw:.1f} h{-sw:.1f} Z"
        a(f'<defs><clipPath id="csq{i}"><path d="{sq}"/></clipPath><clipPath id="ccc{i}"><path d="{circ}"/></clipPath></defs>')
        if sel:
            if "A" in sel: a(f'<path d="{sq} {circ}" fill="{BLU}" fill-rule="evenodd" clip-path="url(#csq{i})"/>')
            if "B" in sel: a(f'<path d="{circ}" fill="{BLU}" clip-path="url(#csq{i})"/>')
            if "C" in sel: a(f'<path d="{sq} {circ}" fill="{BLU}" fill-rule="evenodd" clip-path="url(#ccc{i})"/>')
        w=2.6 if big else 1.8
        a(f'<path d="{sq}" fill="none" stroke="{INK}" stroke-width="{w}"/>'); a(f'<path d="{circ}" fill="none" stroke="{INK}" stroke-width="{w}"/>')
        if big:
            text(cx-32*k,cy+8,"A",24,GREY,weight="bold"); text(cx+19*k,cy+8,"B",24,GREY,weight="bold"); text(cx+62*k,cy+8,"C",24,GREY,weight="bold")
    shapes(190,300,1.55,big=True); text(190,430,"3 regions",19,GREY)
    line(420,120,420,540,"#e2e4e8",1.2)
    rows=[(["A","B","C"],200,"one region"),(["AB","BC","AC","ABC"],410,"two or three regions")]
    for combos,y,lab in rows:
        text(460,y-80,lab,16,GREY,anchor="start",weight="bold")
        for j,c in enumerate(combos):
            xc=540+j*205
            shapes(xc,y,1.0,sel=c)
            t="+".join(c); text(xc,y+82,t,18,INK,weight="bold")
            note={"AB":"the whole square","BC":"the whole circle","AC":"two separate bodies","ABC":"everything"}.get(c)
            if note: text(xc,y+104,note,14,GREY)
    caps(670,585,["Which one did you mean? Edit the sketch later and the regions renumber,","so the feature can grab a different one or lose its selection completely."])
    L.save("pm_overlap_combos")

# ------------------------------------------------------------------ item 11 (neutral, two valid options)
def fig_dimension_function():
    start(850)
    text(52,60,"Option A",26,INK,anchor="start",weight="bold"); text(52+tw("Option A",26,True)+14,60,"each hole located from its own edge",20,GREY,anchor="start")
    text(DIV+52,60,"Option B",26,INK,anchor="start",weight="bold"); text(DIV+52+tw("Option B",26,True)+14,60,"hole spacing dimensioned directly",20,GREY,anchor="start")
    s=4
    for side,X in (("a",90),("p",DIV+90)):
        for row,(Wd,y0,lab) in enumerate(((60,340,"As modeled"),(80,630,"Width changed to 80"))):
            Pm=mm(X+40,y0,s)
            text(X-30,y0-215,lab,17,GREY,anchor="start",weight="bold")
            spoly([Pm(0,0),Pm(Wd,0),Pm(Wd,30),Pm(0,30)]); origin(*Pm(0,0),s=16)
            h1=10; h2=(Wd-10) if side=="a" else 50
            for hx in (h1,h2): scirc(*Pm(hx,15),3*s)
            hdim(Pm(0,0)[0],Pm(Wd,0)[0],Pm(0,30)[1]-45,Pm(0,30)[1],Pm(Wd,30)[1],str(Wd),size=20)
            hdim(Pm(0,0)[0],Pm(h1,0)[0],Pm(0,0)[1]+40,Pm(0,0)[1],Pm(h1,15)[1]+12,"10",size=20)
            if side=="a": hdim(Pm(h2,0)[0],Pm(Wd,0)[0],Pm(0,0)[1]+40,Pm(h2,15)[1]+12,Pm(0,0)[1],"10",size=20)
            else: hdim(Pm(h1,0)[0],Pm(h2,0)[0],Pm(0,0)[1]+40,Pm(h1,15)[1]+12,Pm(h2,15)[1]+12,"40",size=20)
    caps(330,765,["Holes stay 10 from each edge, so the spacing grows.","Right when the holes must sit near the edges."])
    caps(1000,765,["The spacing stays 40 at any width. Right when the","holes have to line up with a mating part."])
    L.save("pm_dimension_function")

# ------------------------------------------------------------------ item 16 boss (solids)
def fig_overshoot_boss():
    render.setview((0.75,0.45,1.0))
    start(640); header("block sketched tangent to the cylinder","block sketched to the cylinder's axis")
    cyl=cq.Workplane("YZ").circle(20).extrude(60).translate((-30,0,0))
    blkA=box(-8,8,20,60,-10,10); blkP=box(-8,8,0,60,-10,10)
    def poly3(pts,col,w=2.6,dash=None,fill="none",op=None):
        d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in (F.T(P(p)) for p in pts))+" Z"
        da=f' stroke-dasharray="{dash}"' if dash else ''
        fo=f' fill-opacity="{op}"' if op is not None else ''
        a(f'<path d="{d}" fill="{fill}"{fo} stroke="{col}" stroke-width="{w}"{da} stroke-linejoin="round"/>')
    for side,cx in (("a",330),("p",DIV+330)):
        F.fit(cyl.union(blkP),cx,300,3.2)
        y0=20 if side=="a" else 0
        a('<g opacity="0.45">')
        if side=="a": show(cyl); show(blkA)
        else:
            u=cyl.union(blkP)
            try: u=u.edges(cq.selectors.BoxSelector((-9,12,-11),(9,21,11))).fillet(3)
            except Exception: pass
            show(u)
        a('</g>')
        # the cylinder's outline where it crosses the Front Plane (z=0)
        poly3([(-30,-20,0),(30,-20,0),(30,20,0),(-30,20,0)],"#8a929e",1.6,"7 5")
        if side=="p":
            poly3([(-8,0,0),(8,0,0),(8,20,0),(-8,20,0)],BLUE,0,fill=BLUE,op=0.22)
        poly3([(-8,y0,0),(8,y0,0),(8,60,0),(-8,60,0)],BLUE,2.8)
        for p in ((-8,y0,0),(8,y0,0),(8,60,0),(-8,60,0)):
            q=F.T(P(p)); dot(*q,BLUE)
        q=F.T(P((-8,60,0))); text(q[0]-12,q[1]-12,"Sketch on the Front Plane",15,BLUE,anchor="end")
        if side=="a":
            m=F.T(P((0,20,0))); redring(*m,22,3)
            text(m[0]+70,m[1]+6,"touches along one line",17,RED,anchor="start")
            pill(cx,500,"2 bodies",RED)
            caps(330,560,["The rectangle stops exactly on the cylinder, so the","two can't merge and nothing can be filleted across them."])
        else:
            m=F.T(P((8,10,0))); text(m[0]+70,m[1]+6,"overlap (blue)",17,BLUE,anchor="start")
            line(m[0]+8,m[1],m[0]+64,m[1],BLUE,1.2)
            pill(cx,500,"1 body, filleted where they join",GRN)
            caps(1000,560,["The rectangle runs down to the axis, deep into the","cylinder, so they merge into one solid at any Ø."])
    L.save("pm_overshoot_boss")

# ------------------------------------------------------------------ item 16 cut (solids)
def fig_overshoot_cut():
    render.setview(V_ISO)
    start(760); header("cut drawn exactly to the edges","cut drawn past the edges")
    for side,X in (("a",330),("p",DIV+330)):
        for row,(Wd,cy,lab) in enumerate(((60,260,"As modeled"),(70,520,"Block widened to 70"))):
            text(X-270,cy-120,lab,17,GREY,anchor="start",weight="bold")
            b=box(0,Wd,0,40,0,20)
            tool=box(40,60,25,40,0,20) if side=="a" else box(Wd-20,Wd+10,25,52,-5,25)
            F.fit(box(0,70,0,40,0,20),X,cy,3.3)
            show(b.cut(tool)); F.ghost(tool.val(),RED,0.24)
            if side=="a" and row==1:
                c=F.T(P((65,40,10))); redring(c[0],c[1],34,3); text(c[0]+46,c[1]-14,"leftover chunk",17,RED,anchor="start")
    caps(330,690,["The cut was drawn to the old corner. Widen the","block and a 10 mm chunk is left standing."])
    caps(1000,690,["The cut is located from the right edge and runs","past the part, so it always clears the corner."])
    L.save("pm_overshoot_cut")

# ------------------------------------------------------------------ item 20 edit original (boss ring patch)
def fig_edit_original():
    render.setview(V_ISO)
    start(600); header("a ring added to shrink the hole","the hole's own size edited")
    rA=[(0,"part","Bushing Block"),(1,"boss","Boss-Extrude1"),(1,"cut","Cut-Extrude1"),(1,"fillet","Fillet1"),(1,"boss","Boss-Extrude2",None,"red")]
    rP=[(0,"part","Bushing Block"),(1,"boss","Boss-Extrude1"),(1,"cut","Cut-Extrude1",None,"green"),(1,"fillet","Fillet1")]
    tree(60,150,rA,w=240); tree(DIV+60,150,rP,w=240)
    blk_=box(-25,25,0,15,-15,15)
    try: blk_=blk_.edges("|Y").fillet(3)
    except Exception: pass
    hole=lambda d: cq.Workplane("XZ").circle(d/2).extrude(-20).translate((0,-2,0))
    ring=cq.Workplane("XZ").circle(6).circle(4.05).extrude(-15)
    for side,cx in (("a",470),("p",DIV+470)):
        F.fit(blk_,cx,280,5.4)
        if side=="a":
            show(blk_.cut(hole(12))); F.ghost(ring.val(),GRN,0.45)
            a(f'<rect x="{cx-110}" y="390" width="220" height="58" rx="4" fill="#f7f8fa" stroke="#c4c9d0" stroke-width="1.2"/>')
            text(cx,412,"Sketch3, two concentric circles",14,INK,weight="bold"); text(cx,435,"Ø12 and Ø8.1",15,RED)
            caps(330,505,["The hole is Ø12 in one feature and Ø8.1 in another.","Anyone editing Cut-Extrude1 changes the wrong one."])
        else:
            show(blk_.cut(hole(8.1)))
            a(f'<rect x="{cx-95}" y="390" width="190" height="58" rx="4" fill="#f7f8fa" stroke="#c4c9d0" stroke-width="1.2"/>')
            text(cx,412,"Modify, Cut-Extrude1",14,INK,weight="bold"); text(cx,435,"Ø = 8 + 0.1",17,GRN,weight="bold")
            caps(1000,505,["One feature, one size, and the 0.1 clearance is","written into the value where anyone can see it."])
    L.save("pm_edit_original")


# ------------------------------------------------------------------ item 19 modifiers never referenced
def fig_modifier_reference():
    start(760); header("hole concentric with the fillet","hole located from the straight edges")
    s=4.4
    for side,X in (("a",150),("p",DIV+150)):
        for row,(R,y0,lab) in enumerate(((10,330,"As modeled, Fillet1 R10"),(4,630,"Fillet1 changed to R4"))):
            text(X-100,y0-215,lab,17,GREY,anchor="start",weight="bold")
            Pm=mm(X,y0,s)
            # the face of the existing solid, with the filleted corner
            c=Pm(60-R,40-R)
            d=(f"M{Pm(0,0)[0]},{Pm(0,0)[1]} L{Pm(60,0)[0]},{Pm(60,0)[1]} L{Pm(60,40-R)[0]},{Pm(60,40-R)[1]} "
               f"A{R*s},{R*s} 0 0 0 {Pm(60-R,40)[0]},{Pm(60-R,40)[1]} L{Pm(0,40)[0]},{Pm(0,40)[1]} Z")
            a(f'<path d="{d}" fill="#e6e9ee" stroke="#8a929e" stroke-width="1.6"/>')
            hx,hy=((60-R,40-R) if side=="a" else (50,30))
            scirc(*Pm(hx,hy),4*s)
            text(Pm(hx,hy)[0]-24,Pm(hx,hy)[1]-26,"Ø8",18,anchor="end")
            if side=="a":
                rel(Pm(hx,hy)[0]+30,Pm(hx,hy)[1]+30,"CONC")
                if row==0:
                    a(f'<path d="M{Pm(60,40-R)[0]},{Pm(60,40-R)[1]} A{R*s},{R*s} 0 0 0 {Pm(60-R,40)[0]},{Pm(60-R,40)[1]}" fill="none" stroke="{RED}" stroke-width="3.5"/>')
                    text(Pm(60,40)[0]+16,Pm(60,40)[1]-10,"Fillet1 edge",15,RED,anchor="start")
                else:
                    redring(*Pm(hx,hy),4*s+14,3)
                    text(Pm(60,40)[0]+40,Pm(0,36)[1],"hole jumps",15,RED,anchor="start"); text(Pm(60,40)[0]+40,Pm(0,36)[1]+20,"toward the corner",15,RED,anchor="start")
            else:
                hdim(Pm(hx,0)[0],Pm(60,0)[0],Pm(0,40)[1]-40,Pm(hx,hy)[1]-4*s-4,Pm(60,40-R)[1]-2,"10",size=20) if False else None
                hdim_s(Pm(hx,0)[0],Pm(60,0)[0],Pm(0,40)[1]-36,Pm(hx,hy)[1]-4*s-4,Pm(60,40-R)[1])
                vdim(Pm(0,40)[1],Pm(0,hy)[1],Pm(60,0)[0]+40,Pm(60-R,40)[0],Pm(hx,hy)[0]+4*s+4,"10",small=True,size=20)
    caps(330,700,["Change or delete Fillet1 and the hole moves with it,","or loses its reference and the sketch fails."])
    caps(1000,700,["The fillet can change size, or be suppressed,","and the hole doesn't notice."])
    L.save("pm_modifier_reference")

# ------------------------------------------------------------------ item 14 diameters
def fig_revolve_diameters():
    start(590); header("radii from the centerline","diameters across the centerline")
    s=4.4
    for side,X in (("a",120),("p",DIV+120)):
        Pm=mm(X,330,s)
        chain(Pm(-8,0)[0],Pm(0,0)[1],Pm(72,0)[0],Pm(0,0)[1])
        prof=[(0,0),(0,15),(25,15),(25,10),(60,10),(60,0)]
        spoly([Pm(*p) for p in prof])
        if side=="p":
            gh=[(0,0),(0,-15),(25,-15),(25,-10),(60,-10),(60,0)]
            a('<path d="'+"M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in (Pm(*p) for p in gh))+f'" fill="none" stroke="#b8bdc4" stroke-width="1.6" stroke-dasharray="6 4"/>')
        hdim(Pm(0,0)[0],Pm(60,0)[0],Pm(0,15)[1]-60,Pm(0,15)[1],Pm(60,10)[1],"60",size=20)
        hdim(Pm(0,0)[0],Pm(25,0)[0],Pm(0,15)[1]-25,Pm(0,15)[1],Pm(25,15)[1],"25",size=20)
        if side=="a":
            vdim(Pm(0,15)[1],Pm(0,0)[1],Pm(0,0)[0]-40,Pm(0,15)[0],Pm(0,0)[0],"15",c=RED,size=20)
            vdim(Pm(0,10)[1],Pm(0,0)[1],Pm(60,0)[0]+40,Pm(60,10)[0],Pm(60,0)[0],"10",c=RED,size=20)
            caps(330,500,["The drawing calls for Ø30 and Ø20, so every edit","means halving numbers and hoping no one forgets."])
        else:
            vdim(Pm(0,15)[1],Pm(0,-15)[1],Pm(0,0)[0]-40,Pm(0,15)[0],Pm(0,-15)[0],"Ø30",size=20)
            vdim(Pm(0,10)[1],Pm(0,-10)[1],Pm(60,0)[0]+40,Pm(60,10)[0],Pm(60,-10)[0],"Ø20",size=20)
            text(Pm(30,0)[0],Pm(0,-15)[1]+30,"dashed: the mirror image the dimension measures to",14,GREY)
            caps(1000,500,["Dimension to the centerline, then place it across","the line. The values match the drawing and the caliper."])
    L.save("pm_revolve_diameters")

# ------------------------------------------------------------------ item 18 one sketch per feature
def fig_one_sketch_per_feature():
    start(560); header("one sketch drives two features","each feature owns its sketch")
    rA=[(0,"part","Spacer"),(1,"boss","Boss-Extrude1"),(2,"sketch","Sketch1",None,"red"),(1,"cut","Cut-Extrude1"),(2,"sketch","Sketch1",None,"red")]
    rP=[(0,"part","Spacer"),(1,"boss","Boss-Extrude1"),(2,"sketch","Sketch1"),(1,"cut","Cut-Extrude1"),(2,"sketch","Sketch2")]
    tree(60,150,rA,w=240); tree(DIV+60,150,rP,w=240)
    s=3.6
    Pm=mm(400,330,s)
    spoly([Pm(0,0),Pm(50,0),Pm(50,40),Pm(0,40)]); scirc(*Pm(25,20),8*s)
    text(Pm(25,0)[0],Pm(0,0)[1]+36,"Sketch1: rectangle for the boss,",15,GREY); text(Pm(25,0)[0],Pm(0,0)[1]+56,"circle for the cut",15,GREY)
    caps(330,470,["Edit the circle for the cut and the boss rebuilds","too. Hide or delete Sketch1 and both features lose it."])
    Q1=mm(DIV+330,330,2.4); Q2=mm(DIV+480,330,2.4)
    spoly([Q1(0,0),Q1(50,0),Q1(50,40),Q1(0,40)])
    poly([Q2(0,0),Q2(50,0),Q2(50,40),Q2(0,40)],fill="#e6e9ee",w=1.4,c="#8a929e"); scirc(*Q2(25,20),8*2.4)
    text(Q1(25,0)[0],Q1(0,0)[1]+30,"Sketch1",15,GREY); text(Q2(25,0)[0],Q2(0,0)[1]+30,"Sketch2, on the face",15,GREY)
    caps(1000,470,["Each sketch has one job. Change the hole and only","Cut-Extrude1 rebuilds."])
    L.save("pm_one_sketch_per_feature")


# ------------------------------------------------------------------ item 15 DFM clearance
def hatch2(pts,ang=45,sp=9,c=INK):
    _id[0]+=1; cid=f"hh{_id[0]}"
    p=" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    a(f'<polygon points="{p}" fill="{FILL}" stroke="none"/>')
    a(f'<clipPath id="{cid}"><polygon points="{p}"/></clipPath><g clip-path="url(#{cid})">')
    xs=[q[0] for q in pts]; ys=[q[1] for q in pts]; x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys); h=y1-y0
    t=x0-h
    while t<x1+h:
        if ang==45: line(t,y1,t+h,y0,c,0.9)
        else: line(t,y0,t+h,y1,c,0.9)
        t+=sp
    a('</g>')
    a(f'<polygon points="{p}" fill="none" stroke="{INK}" stroke-width="3.2"/>')
def fig_dfm_clearance():
    start(620); header("pin and hole the same size","clearance from our printers' rules")
    s=9
    for side,X in (("a",330),("p",DIV+330)):
        cy=290; g=0 if side=="a" else 0.3
        pr=4*s; hr=(4+g)*s; gpx=max(g*s*5,0)   # gap drawn 5x so it shows
        hrd=pr+gpx
        wx0,wx1=X-60,X+20
        # wall halves (hatched 45), above and below the hole
        hatch2([(wx0,cy-150),(wx1,cy-150),(wx1,cy-hrd),(wx0,cy-hrd)])
        hatch2([(wx0,cy+hrd),(wx1,cy+hrd),(wx1,cy+150),(wx0,cy+150)])
        # pin (hatched the other way)
        hatch2([(X-170,cy-pr),(X+150,cy-pr),(X+150,cy+pr),(X-170,cy+pr)],ang=135,sp=12)
        chain(X-190,cy,X+170,cy)
        text(X-110,cy-pr-18,"pin Ø8",17,GREY); text(wx0+40,cy-160,"bracket",17,GREY)
        if side=="a":
            line(wx0,cy-pr,wx1,cy-pr,RED,4); line(wx0,cy+pr,wx1,cy+pr,RED,4)
            text(X+60,cy+pr+60,"hole Ø8, zero gap",18,RED,anchor="start")
            caps(330,500,["SolidWorks shows a perfect fit. Printed, the pin fuses","to the bracket or won't go in at all."])
        else:
            for yy in (cy-pr-gpx/2,cy+pr+gpx/2): redring(wx1-14,yy,0) if False else None
            text(X+60,cy+pr+60,"hole Ø8.6 = 8 + 2 × 0.3",18,GRN,anchor="start",weight="bold")
            text(X+60,cy+pr+84,"gap drawn 5× so it shows",14,GREY,anchor="start",style="italic")
            caps(1000,500,["Our printers need 0.3 mm around moving parts (0.1 for","press fits). Put it in the model, ideally as a variable."])
    L.save("pm_dfm_clearance")

# ------------------------------------------------------------------ item 15 follow-up: impossible to assemble
def crank():
    sh=lambda x0,x1: cq.Workplane("YZ").circle(4.5).extrude(x1-x0).translate((x0,45,0))
    web=lambda x0: box(x0,x0+4,22,51,-6,6)
    pin=cq.Workplane("YZ").circle(4).extrude(22).translate((-11,27,0))
    return sh(-58,-14).union(web(-15)).union(pin).union(web(11)).union(sh(14,58))
def bracket(split=False):
    base=box(-40,40,0,8,-20,20)
    wl=box(-40,-32,0,80,-20,20); wr=box(32,40,0,80,-20,20)
    hole=lambda: cq.Workplane("YZ").circle(5).extrude(100).translate((-50,45,0))
    if not split: return base.union(wl).union(wr).cut(hole()), None
    return base.union(wl).cut(hole()), box(32,40,8,80,-20,20).cut(hole())
def fig_impossible_assembly():
    render.setview((0.6,0.45,1.0))
    start(640); header("one-piece crank through two walls","one wall bolts on after the crank")
    ck=crank()
    for side,cx in (("a",330),("p",DIV+330)):
        b,wr=bracket(split=(side=="p"))
        allb=bracket()[0]
        F.fit(allb.union(ck).union(box(32,70,0,80,-20,20)),cx,300,2.75)
        comp=lambda *s: cq.Compound.makeCompound([U(x) for x in s])
        if side=="a":
            show(comp(b,ck))
            for x in (-13,13):
                q=F.T(P((x,36,0))); redring(*q,20,3)
            text(cx,150,"crank webs are wider than the Ø10 holes",17,RED)
            pill(cx,505,"Everything works in SolidWorks",RED)
            caps(330,560,["Mates let parts pass through each other. In real","life there is no order of steps that gets this crank in."])
        else:
            wr2=wr.translate((26,0,0)); show(comp(b,ck,wr2))
            for z in (-12,12):
                p1=F.T(P((36+26,4,z))); p2=F.T(P((36+26,-12,z)))
            for z in (-12,12):
                q1=F.T(P((62,40,z))); q2=F.T(P((36,40,z)))
            a1=F.T(P((110,45,0))); a2=F.T(P((74,45,0)))
            line(a1[0],a1[1],a2[0]+18,a2[1],"#9aa0a6",6); arrow(a2[0],a2[1],math.atan2(a2[1]-a1[1],a2[0]-a1[0]),"#9aa0a6",L=22,hw=12)
            pill(cx,505,"Crank in first, then bolt on the right wall",GRN)
            caps(1000,560,["Plan the assembly order while you model. A split","bracket or a two-piece crank both work."])
    L.save("pm_impossible_assembly")

if __name__=="__main__":
    import sys
    for f in sys.argv[1:] or [n for n in dir() if n.startswith("fig_")]:
        globals()[f]()

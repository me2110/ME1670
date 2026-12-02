"""Assembly Dos and Don'ts figures. Same look as the part page (figs_d.py)."""
from figs_d import *
import math

def planes3(size=55,labels=True):
    """Assembly Front/Top/Right planes at the origin as translucent squares."""
    s=size
    for pts,lab in (([(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],"Front"),
                    ([(-s,0,-s),(s,0,-s),(s,0,s),(-s,0,s)],"Top"),
                    ([(0,-s,-s),(0,s,-s),(0,s,s),(0,-s,s)],"Right")):
        q=[F.T(P(p)) for p in pts]
        a('<polygon points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in q)+f'" fill="#cfe0f5" fill-opacity="0.22" stroke="{BLUE}" stroke-width="1.1" stroke-dasharray="6 4"/>')
        if labels: text(q[2][0]+4,q[2][1]-6,lab,13,BLUE,anchor="start")
def triad(o=(0,0,0),L=22):
    for d,c in (((L,0,0),RED),((0,L,0),GRN),((0,0,L),BLUE)):
        p0=F.T(P(o)); p1=F.T(P((o[0]+d[0],o[1]+d[1],o[2]+d[2])))
        line(*p0,*p1,c,2.4); arrow(*p1,math.atan2(p1[1]-p0[1],p1[0]-p0[0]),c,L=9,hw=4)

# ------------------------------------------------------------------ tip 1
ORG="#c06a00"
def xf(p,ang,t):
    c,s_=math.cos(math.radians(ang)),math.sin(math.radians(ang)); x,y,z=p
    return (x*c+z*s_+t[0], y+t[1], -x*s_+z*c+t[2])
def part_planes(ang,t,size=30):
    s=size
    for pts in ([(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],[(-s,0,-s),(s,0,-s),(s,0,s),(-s,0,s)],[(0,-s,-s),(0,s,-s),(0,s,s),(0,-s,s)]):
        q=[F.T(P(xf(p,ang,t))) for p in pts]
        a('<polygon points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in q)+f'" fill="#f6dcb8" fill-opacity="0.30" stroke="{ORG}" stroke-width="1.2" stroke-dasharray="4 3"/>')
def part_triad(ang,t,L=16,c=None):
    c=c or ORG
    o=F.T(P(xf((0,0,0),ang,t)))
    for d in ((L,0,0),(0,L,0),(0,0,L)):
        p1=F.T(P(xf(d,ang,t))); line(*o,*p1,c,2.4); arrow(*p1,math.atan2(p1[1]-o[1],p1[0]-o[0]),c,L=8,hw=3.5)
    a(f'<circle cx="{o[0]:.1f}" cy="{o[1]:.1f}" r="4" fill="white" stroke="{c}" stroke-width="2"/>')
    return o
def fig_asm_anchor():
    render.setview((0.7,0.55,1.0))
    start(580); header("Fixed wherever it landed","part planes mated to assembly planes")
    plate=box(-40,40,-5,5,-25,25)
    for side,cx in (("a",430),("p",DIV+430)):
        F.fit(box(-70,90,-60,60,-60,60),cx,280,1.75)
        planes3(); triad()
        ang,t=((24,(40,30,-30)) if side=="a" else (0,(0,0,0)))
        show(plate.rotate((0,0,0),(0,1,0),ang).translate(t))
        part_planes(ang,t)
        if side=="p": triad(L=30)
        o=part_triad(ang,t)
        ao=F.T(P((0,0,0)))
        if side=="a":
            text(o[0]+30,o[1]-62,"part origin and planes",14,ORG,anchor="start",weight="bold")
            text(ao[0],ao[1]+135,"assembly origin and planes",14,BLUE,weight="bold")
            tree(50,150,[(0,"asm","Suspension"),(1,"plane","Front Plane"),(1,"plane","Top Plane"),(1,"plane","Right Plane"),
                          (1,"part","(f) Base Plate&lt;1&gt;",None,"red"),(1,"matefolder","Mates (empty)")],w=230,size=15,rh=27)
            caps(330,510,["The part's origin is wherever the first click put it.","Moving it means unfixing it and dragging by eye."])
        else:
            text(ao[0],ao[1]+150,"part and assembly origins",14,INK,weight="bold")
            text(ao[0],ao[1]+170,"and planes coincide",14,INK,weight="bold")
            tree(DIV+50,150,[(0,"asm","Suspension"),(1,"part","Base Plate&lt;1&gt;"),(1,"matefolder","Mates"),
                          (2,"mate","Coincident1 (Front)",None,"green"),(2,"mate","Coincident2 (Top)",None,"green"),(2,"mate","Coincident3 (Right)",None,"green")],w=230,size=15,rh=27)
            caps(1000,510,["Three plane mates put the part's planes on the","assembly's. Edit a mate to move it."])
    L.save("asm_anchor")

# ------------------------------------------------------------------ tip 2
def bracket_hole(wizard=False):
    b=box(-30,30,-25,15,-10,10)
    return b.cut(cq.Workplane("XY").circle(6).extrude(30,both=True))
def shaft(): return cq.Workplane("XY").circle(5.7).extrude(28,both=True)
SHC="#6A3D9A"
def fig_asm_plane_mates():
    render.setview((0.75,0.45,1.0))
    start(580); header("mated to faces that a feature edit replaced","mated to the parts' own planes")
    b=bracket_hole()
    for side,cx in (("a",470),("p",DIV+470)):
        F.fit(b.union(box(-30,30,-25,15,-30,30)),cx,270,3.0)
        if side=="a":
            t=(48,-14,10)
            show(cq.Compound.makeCompound([U(b),U(shaft().translate(t))]))
            part_triad(0,(0,0,0),L=24); part_triad(0,t,L=18,c=SHC)
            q=F.T(P((48,-14,38))); text(q[0],q[1]+46,"shaft left behind",16,RED)
            tree(50,150,[(0,"asm","Pivot"),(1,"part","Bracket&lt;1&gt;"),(1,"part","(-) Shaft&lt;1&gt;"),(1,"matefolder","Mates"),
                          (2,"mate","Concentric1","err","red"),(2,"mate","Coincident1","err","red")],w=220,size=15,rh=27)
            caps(330,490,["The hole was remade with Hole Wizard. The faces the","mates pointed at are gone, so both mates fail."])
        else:
            show(cq.Compound.makeCompound([U(b),U(shaft())]))
            part_triad(0,(0,0,0),L=26); part_triad(0,(0,0,0),L=16,c=SHC)
            tree(DIV+50,150,[(0,"asm","Pivot"),(1,"part","Bracket&lt;1&gt;"),(1,"part","Shaft&lt;1&gt;"),(1,"matefolder","Mates"),
                          (2,"mate","Coincident1 (Right, Right)"),(2,"mate","Coincident2 (Top, Top)"),(2,"mate","Coincident3 (Front, Front)")],w=245,size=15,rh=27)
            q=F.T(P((0,-25,10))); text(q[0],q[1]+40,"both origins on the hole axis",15,INK,weight="bold")
            caps(1000,490,["Both parts were built with the origin on the axis,","so planes line them up and survive any feature edit."])
    text(1180,560,"",10)
    for xx,col,lab in ((52,ORG,"bracket origin"),(200,SHC,"shaft origin")):
        line(xx,545,xx+22,545,col,3); text(xx+30,550,lab,14,col,anchor="start")
    L.save("asm_plane_mates")

# ------------------------------------------------------------------ tip 3
def hinge_leaf(ang=-50,dx=0):
    leaf=box(20,40,-2,2,4,46).union(box(0,40,-2,2,10,46)).union(cq.Workplane("YZ").circle(5).extrude(20).translate((20,0,0)))
    return leaf.rotate((0,0,0),(1,0,0),ang).translate((dx,0,0))
def fig_asm_dof():
    render.setview((0.65,0.5,1.0))
    start(580); header("only Concentric, leaf also slides","Concentric plus Coincident, rotate only")
    base=box(0,20,-2,2,-46,-4).union(box(0,40,-2,2,-46,-10)).union(cq.Workplane("YZ").circle(5).extrude(20))
    for side,cx in (("a",330),("p",DIV+330)):
        F.fit(base.union(hinge_leaf(-68)).union(box(-30,70,-5,5,-5,5)),cx,290,3.2)
        lf=hinge_leaf(-68,14 if side=="a" else 0)
        show(cq.Compound.makeCompound([U(base),U(lf)]))
        pts=[F.T(P((20+(14 if side=="a" else 0),56*math.sin(math.radians(t)),56*math.cos(math.radians(t))))) for t in range(40,112,3)]
        d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)
        a(f'<path d="{d}" fill="none" stroke="{GRN}" stroke-width="3"/>')
        arrow(*pts[-1],math.atan2(pts[-1][1]-pts[-2][1],pts[-1][0]-pts[-2][0]),GRN,L=14,hw=7)
        q=pts[-1]; text(q[0]+16,q[1]-6,"rotates (wanted)",15,GRN,anchor="start")
        if side=="a":
            for x0,x1 in ((58,80),(-4,-26)):
                p0=F.T(P((x0,0,0))); p1=F.T(P((x1,0,0)))
                line(*p0,*p1,RED,3); arrow(*p1,math.atan2(p1[1]-p0[1],p1[0]-p0[0]),RED,L=14,hw=7)
            p1=F.T(P((80,0,0))); text(p1[0]+10,p1[1]+20,"also slides",15,RED,anchor="start"); text(p1[0]+10,p1[1]+40,"along the pin",15,RED,anchor="start")
            caps(330,500,["One mate left a degree of freedom the real hinge","doesn't have. The leaf can slide right off the pin."])
        else:
            q=F.T(P((40,0,0))); redring(*q,0) if False else None
            text(q[0]+16,q[1]+30,"ends coincident",15,GREY,anchor="start")
            caps(1000,500,["Exactly the motion the mechanism needs. Drag it","and it swings like the real part, nothing more."])
    L.save("asm_dof")

# ------------------------------------------------------------------ tip 4
def node(x,y,t,state=None,w=118,h=46):
    fill={"err":"#FBEAE8",None:"#f3f5f7","base":"#e6e9ee"}[state]
    st=RED if state=="err" else INK
    a(f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{st}" stroke-width="2"/>')
    text(x,y+6,t,16,st,weight="bold" if state=="base" else "normal")
    if state=="err": flag(x+w/2-4,y-h/2+4,"err")
def link(x1,y1,x2,y2,bad=False):
    c=RED if bad else "#4a6fa5"
    line(x1,y1,x2,y2,c,3 if bad else 2,"7 5" if bad else None)
    if bad:
        mx,my=(x1+x2)/2,(y1+y2)/2; line(mx-8,my-8,mx+8,my+8,RED,3); line(mx+8,my-8,mx-8,my+8,RED,3)
def fig_asm_mate_chain():
    start(600); header("each part mated to the one before","every part mated to the base plate")
    for side,X0 in (("a",0),("p",DIV)):
        cx=X0+190
        # section of a bolted joint, top to bottom: bolt head, mating plate, base plate, washer, nut
        hw=110; t1=36; t2=36
        yb=290                                     # top of base plate
        sh=13
        # plates (hatched), cut by the bolt shank
        hatch2([(cx-hw,yb-t1),(cx-sh-2,yb-t1),(cx-sh-2,yb),(cx-hw,yb)],ang=135)
        hatch2([(cx+sh+2,yb-t1),(cx+hw,yb-t1),(cx+hw,yb),(cx+sh+2,yb)],ang=135)
        hatch2([(cx-hw,yb),(cx-sh-2,yb),(cx-sh-2,yb+t2),(cx-hw,yb+t2)])
        hatch2([(cx+sh+2,yb),(cx+hw,yb),(cx+hw,yb+t2),(cx+sh+2,yb+t2)])
        g="#d9dde3"
        a(f'<rect x="{cx-sh}" y="{yb-t1-4}" width="{2*sh}" height="{t1+t2+70}" fill="{g}" stroke="{INK}" stroke-width="2.6"/>')
        a(f'<rect x="{cx-34}" y="{yb-t1-26}" width="68" height="22" fill="{g}" stroke="{INK}" stroke-width="2.6"/>')
        a(f'<rect x="{cx-30}" y="{yb+t2}" width="60" height="8" fill="{g}" stroke="{INK}" stroke-width="2"/>')
        a(f'<rect x="{cx-26}" y="{yb+t2+8}" width="52" height="24" fill="{g}" stroke="{INK}" stroke-width="2.6"/>')
        lostset=["Mating Plate","Bolt","Washer","Nut"] if side=="a" else ["Mating Plate"]
        tint=lambda x,y,w,h: a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{RED}" fill-opacity="0.30" stroke="{RED}" stroke-width="2.6"/>')
        if "Mating Plate" in lostset: tint(cx-hw,yb-t1,hw-sh-2,t1); tint(cx+sh+2,yb-t1,hw-sh-2,t1)
        if "Bolt" in lostset: tint(cx-sh,yb-t1-4,2*sh,t1+t2+70); tint(cx-34,yb-t1-26,68,22)
        if "Washer" in lostset: tint(cx-30,yb+t2,60,8)
        if "Nut" in lostset: tint(cx-26,yb+t2+8,52,24)
        chain(cx,yb-t1-40,cx,yb+t2+90)
        parts=[("Bolt",yb-t1-15),("Mating Plate",yb-t1/2),("Base Plate",yb+t2/2),("Washer",yb+t2+4),("Nut",yb+t2+20)]
        nx=X0+420; ys={}
        for i,(n,py) in enumerate(parts):
            ny=150+i*62; ys[n]=ny
            line(cx+hw+6 if n in ("Mating Plate","Base Plate") else cx+36,py,nx-70,ny,"#c4c9d0",1)
        links=[("Mating Plate","Base Plate"),("Bolt","Mating Plate"),("Washer","Bolt"),("Nut","Washer")] if side=="a" else \
              [("Mating Plate","Base Plate"),("Bolt","Base Plate"),("Washer","Base Plate"),("Nut","Base Plate")]
        lost=set(["Mating Plate","Bolt","Washer","Nut"]) if side=="a" else set(["Mating Plate"])
        for i,(p,ref) in enumerate(links):
            y1,y2=ys[p],ys[ref]; xo=nx+72+22*i
            bad=(p=="Mating Plate")
            c=RED if bad else "#4a6fa5"
            a(f'<path d="M{nx+60},{y1} H{xo} V{y2} H{nx+60}" fill="none" stroke="{c}" stroke-width="{2.4 if bad else 1.8}" {"stroke-dasharray=\"6 4\"" if bad else ""}/>')
            arrow(nx+60,y2,math.pi,c,L=10,hw=4)
            if bad: mx,my=xo,(y1+y2)/2; line(mx-7,my-7,mx+7,my+7,RED,3); line(mx+7,my-7,mx-7,my+7,RED,3)
        for n,ny in ys.items():
            node(nx,ny,n,"base" if n=="Base Plate" else ("err" if n in lost else None),w=120,h=40)
    caps(330,520,["The mating plate's mate breaks and the bolt, washer","and nut all lose their position with it."])
    caps(1000,520,["The same broken mate costs only the mating plate.","The fastener stack still knows where the hole is."])
    L.save("asm_mate_chain")

# ------------------------------------------------------------------ tip 6
def fig_asm_redundant():
    start(520); header("a mate that repeats another","the minimum set")
    tree(80,150,[(0,"asm","(+) Pivot"),(1,"part","Bracket&lt;1&gt;"),(1,"part","Shaft&lt;1&gt;"),(1,"matefolder","Mates"),
                 (2,"mate","Coincident1 (Right, Right)"),(2,"mate","Coincident2 (Top, Top)"),(2,"mate","Coincident3 (Front, Front)"),
                 (2,"mate","Parallel1 (Top, Top)","err","red")],w=290,size=15,rh=28)
    text(400,256,"(+) Over Defined",17,RED,anchor="start",weight="bold")
    text(400,284,"Parallel1 says what",15,GREY,anchor="start"); text(400,304,"Coincident2 already says.",15,GREY,anchor="start")
    caps(330,440,["Duplicate mates fight each other the moment","anything changes, and the error hides the real cause."])
    tree(DIV+80,150,[(0,"asm","Pivot"),(1,"part","Bracket&lt;1&gt;"),(1,"part","Shaft&lt;1&gt;"),(1,"matefolder","Mates"),
                 (2,"mate","Coincident1 (Right, Right)"),(2,"mate","Coincident2 (Top, Top)"),(2,"mate","Coincident3 (Front, Front)")],w=290,size=15,rh=28)
    text(DIV+400,256,"Fully Defined",17,INK,anchor="start",weight="bold")
    text(DIV+400,284,"Each mate removes",15,GREY,anchor="start"); text(DIV+400,304,"different freedoms, once.",15,GREY,anchor="start")
    caps(1000,440,["Three mates, six degrees of freedom removed, no","overlap. Nothing to argue about when parts change."])
    L.save("asm_redundant")

# ------------------------------------------------------------------ tip 7
def fig_asm_subassemblies():
    start(620); header("every part loose in the top level","the coilover as its own subassembly")
    flat=["Upper Mount","Lower Control Arm","Upright","Cylinder","Piston Rod","Spring","Preload Nut","Spring Seat","Rod End","Bushing","Bolt M10","Nut M10"]
    rows=[(0,"asm","Suspension")]+[(1,"part",n+"&lt;1&gt;") for n in flat]+[(1,"matefolder","Mates (34)")]
    tree(80,135,rows,w=260,size=15,rh=27)
    caps(330,550,["34 mates in one folder. Moving the coilover means","finding which of them belong to it."])
    rows=[(0,"asm","Suspension"),(1,"part","Upper Mount&lt;1&gt;"),(1,"part","Lower Control Arm&lt;1&gt;"),(1,"part","Upright&lt;1&gt;"),
          (1,"asm","Coilover&lt;1&gt; (Flexible)",None,"green"),(2,"part","Cylinder&lt;1&gt;"),(2,"part","Piston Rod&lt;1&gt;"),(2,"part","Spring&lt;1&gt;"),
          (2,"part","Preload Nut&lt;1&gt;"),(2,"part","Spring Seat&lt;1&gt;"),(2,"part","Rod End&lt;1&gt;"),(2,"matefolder","Mates (14)"),(1,"matefolder","Mates (12)")]
    tree(DIV+80,135,rows,w=300,size=15,rh=27)
    caps(1000,550,["The coilover's own mates live inside it. Set it to","Flexible and it still compresses in the suspension."])
    L.save("asm_subassemblies")

# ------------------------------------------------------------------ tip 8
def hexbolt(cx,cy,r=13):
    pts=[(cx+r*math.cos(math.radians(30+60*i)),cy+r*math.sin(math.radians(30+60*i))) for i in range(6)]
    poly(pts,fill="#d9dde3",w=1.8)
    a(f'<circle cx="{cx}" cy="{cy}" r="{r*0.6}" fill="none" stroke="{INK}" stroke-width="1"/>')
def fig_asm_pattern_components():
    start(620); header("six bolts each mated by hand","bolts follow the part's hole pattern")
    for side,cx in (("a",330),("p",DIV+330)):
        cy=290; R=120; br=85
        a(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{FILL}" stroke="{INK}" stroke-width="3.2"/>')
        a(f'<circle cx="{cx}" cy="{cy}" r="35" fill="white" stroke="{INK}" stroke-width="2.6"/>')
        a(f'<circle cx="{cx}" cy="{cy}" r="{br}" fill="none" stroke="{INK}" stroke-width="1" stroke-dasharray="18 5 5 5"/>')
        for i in range(8):
            t=math.radians(90+45*i); hx,hy=cx+br*math.cos(t),cy-br*math.sin(t)
            a(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="9" fill="white" stroke="{INK}" stroke-width="2"/>')
        if side=="a":
            for i in range(6):
                t=math.radians(90+60*i); hexbolt(cx+br*math.cos(t),cy-br*math.sin(t))
            for i in range(8):
                t=math.radians(90+45*i); hx,hy=cx+br*math.cos(t),cy-br*math.sin(t)
                if all(abs(((90+45*i)-(90+60*j)+180)%360-180)>1 for j in range(6)): redring(hx,hy,18,3)
            text(cx,cy+R+40,"holes changed from 6 to 8",16,GREY,style="italic")
            caps(330,520,["The bolts stay where the old holes were. Some miss,","some holes sit empty, and nothing shows an error."])
        else:
            for i in range(8):
                t=math.radians(90+45*i); hexbolt(cx+br*math.cos(t),cy-br*math.sin(t))
            text(cx,cy+R+40,"one bolt mated, then Pattern Driven Component Pattern",16,GREY,style="italic")
            caps(1000,520,["One bolt mated, the rest follow the hole pattern.","Change the count to 8 and you get 8 bolts."])
    L.save("asm_pattern_components")

# ------------------------------------------------------------------ tip 9
def fig_asm_in_context():
    start(500); header("parts sketched from other parts","parts built on their own")
    tree(80,150,[(0,"asm","Pivot"),(1,"part","Bracket&lt;1&gt; -&gt;"),(2,"boss","Boss-Extrude1 -&gt;"),(2,"cut","Cut-Extrude1 -&gt;?","warn","red"),(1,"part","Shaft&lt;1&gt;")],w=260,size=15,rh=28)
    text(400,200,"-&gt;  references another part",15,GREY,anchor="start")
    text(400,226,"-&gt;?  that part isn't open",15,RED,anchor="start")
    caps(330,400,["Open the bracket by itself and its hole can't find","the shaft it was sketched from."])
    tree(DIV+80,150,[(0,"asm","Pivot"),(1,"part","Bracket&lt;1&gt;"),(2,"boss","Boss-Extrude1"),(2,"cut","Cut-Extrude1"),(1,"part","Shaft&lt;1&gt;")],w=260,size=15,rh=28)
    gtag(DIV+400,220,'"Shaft_D" = 12',size=17)
    caps(1000,400,["Each part opens and rebuilds on its own. Shared","sizes come from a shared value, not another part."])
    L.save("asm_in_context")

# ------------------------------------------------------------------ tip 10
def fig_asm_motion_test():
    start(560,div=False)
    title("Test it before you trust it","drag it through its full range, then run Interference Detection")
    xs=[200,640,1080]; labs=["crank at 180°, start","crank at 90°","crank at 0°"]
    for k,(xc,lab,ang) in enumerate(zip(xs,labs,(180,90,0))):
        cy=290; r=55; Lr=190
        t=math.radians(ang)
        px,py=xc-120+r*math.cos(t),cy-r*math.sin(t)
        sx=px+math.sqrt(Lr**2-(py-cy)**2)
        # crank disk and pivot
        a(f'<circle cx="{xc-120}" cy="{cy}" r="{r+14}" fill="{FILL}" stroke="{INK}" stroke-width="2.6"/>')
        plus(xc-120,cy)
        # stop wall
        wallx=xc+140
        a(f'<rect x="{wallx}" y="{cy-55}" width="22" height="110" fill="#e6e9ee" stroke="{INK}" stroke-width="2.6"/>')
        # slider
        bw=52
        over=(sx+bw/2)-wallx
        a(f'<rect x="{sx-bw/2:.1f}" y="{cy-24}" width="{bw}" height="48" fill="#d9dde3" stroke="{INK}" stroke-width="2.6"/>')
        if over>0:
            a(f'<rect x="{wallx}" y="{cy-24}" width="{over:.1f}" height="48" fill="{RED}" fill-opacity="0.55" stroke="{RED}" stroke-width="2"/>')
            redring(wallx+over/2,cy,40,3)
        line(px,py,sx,cy,INK,8,cap="round"); line(px,py,sx,cy,"#b8bdc4",4,cap="round")
        a(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="7" fill="white" stroke="{INK}" stroke-width="2"/>')
        a(f'<circle cx="{sx:.1f}" cy="{cy}" r="7" fill="white" stroke="{INK}" stroke-width="2"/>')
        text(xc,175,lab,18,INK,weight="bold")
        if over>0: text(xc,400,"1 interference found",17,RED,weight="bold")
        else: text(xc,400,"looks fine",16,GREY)
        if k: line(xc-220,140,xc-220,420,"#e2e4e8",1.2)
    caps(670,490,["Screenshots at the starting position look perfect. Only moving it shows the slider","running into the stop. Fix it in the parts, then test the full range again."])
    L.save("asm_motion_test")


# ------------------------------------------------------------------ tip 9 visual: in-context hole follows the shaft
def fig_asm_in_context_move():
    start(560,div=False)
    title("In-context references move with the assembly","the bracket's hole was converted from the shaft's edge")
    s=3.0; cols=[(230,"1. In context","hole converted from the shaft",0,False),
                 (670,"2. Drag the bracket 20 mm","the hole comes along, for now",20,False),
                 (1110,"3. Rebuild","the hole jumps back to the shaft",20,True)]
    for k,(xc,t1,t2,dx,reb) in enumerate(cols):
        if k: line(xc-220,130,xc-220,440,"#e2e4e8",1.2)
        text(xc,165,t1,18,INK,weight="bold"); text(xc,188,t2,15,GREY)
        cy=310; bx=xc-40*s+dx*s-25
        shx=xc-25
        if dx: a(f'<rect x="{bx-dx*s:.1f}" y="{cy-25*s:.1f}" width="{80*s}" height="{50*s}" fill="none" stroke="#b8bdc4" stroke-width="1.6" stroke-dasharray="6 4"/>')
        a(f'<rect x="{bx:.1f}" y="{cy-25*s:.1f}" width="{80*s}" height="{50*s}" fill="{FILL}" fill-opacity="0.85" stroke="{INK}" stroke-width="3.2"/>')
        hx=shx if (reb or dx==0) else shx+dx*s
        if reb:
            a(f'<circle cx="{bx+40*s:.1f}" cy="{cy}" r="{8*s}" fill="none" stroke="#9aa0a6" stroke-width="1.8" stroke-dasharray="6 4"/>')
            text(bx+40*s,cy+8*s+22,"where it was",13,GREY)
        a(f'<circle cx="{hx:.1f}" cy="{cy}" r="{8*s}" fill="white" stroke="{INK}" stroke-width="2.6"/>')
        a(f'<circle cx="{shx:.1f}" cy="{cy}" r="{7.6*s}" fill="#c9ced6" stroke="#6b7380" stroke-width="1.6"/>')
        if k==0:
            a(f'<circle cx="{hx:.1f}" cy="{cy}" r="{8*s}" fill="none" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="7 4"/>')
            text(shx,cy-8*s-14,"shaft (another part)",13,"#6b7380")
        if dx and not reb:
            line(bx-40,cy-25*s-18,bx-6,cy-25*s-18,"#9aa0a6",4); arrow(bx,cy-25*s-18,0,"#9aa0a6",L=14,hw=7)
        if reb:
            redring(hx,cy,8*s+12,3)
            text(xc,cy+25*s+42,"Bracket.SLDPRT itself changed",15,RED,weight="bold")
    caps(670,500,["Moving a part in the assembly rewrote a part file. Anything referenced in context follows the assembly, not your dimensions."])
    L.save("asm_in_context_move")


# ------------------------------------------------------------------ chain links mated by planes
L_STR=30; L_R=10; L_W=2.2
def link():
    half=cq.Workplane("XZ").moveTo(L_R,0).circle(L_W).revolve(180,(0,0,0),(0,1,0))
    r=half.rotate((0,0,0),(0,0,1),-90).translate((L_STR/2,0,0))
    l=half.rotate((0,0,0),(0,0,1),90).translate((-L_STR/2,0,0))
    st=lambda y: cq.Workplane("YZ").center(y,0).circle(L_W).extrude(L_STR).translate((-L_STR/2,0,0))
    return r.union(l).union(st(L_R)).union(st(-L_R))
PITCH=42
def plane_rect(c,u,v,hu,hv,fill,stroke,op=0.22,dash="6 4"):
    pts=[tuple(np.array(c)+su*hu*np.array(u)+sv*hv*np.array(v)) for su,sv in ((-1,-1),(1,-1),(1,1),(-1,1))]
    q=[F.T(P(p)) for p in pts]
    a('<polygon points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in q)+f'" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="1.3" stroke-dasharray="{dash}"/>')
    return q
def fig_asm_chain():
    render.setview((0.3,0.75,1.0))
    start(710,div=False)
    title("Plane mates in practice: a chain","three copies of one link, A to B, then B to A, with a 30° jog")
    lk=link(); th=math.radians(-30)
    d=np.array([math.cos(th),math.sin(th),0.0]); X=np.array([1.0,0,0]); Z=np.array([0,0,1.0])
    c1=np.zeros(3); c2=c1+X*PITCH/2+d*PITCH/2; c3=c2+d*PITCH/2+X*PITCH/2
    l1=lk
    l2=lk.rotate((0,0,0),(1,0,0),90).rotate((0,0,0),(0,0,1),-30).translate(tuple(c2))
    l3=lk.translate(tuple(c3))
    allc=l1.union(l2).union(l3)
    F.fit(allc,440,360,3.7)
    # the shared plane: Front@1 = Top@2 = Front@3 (the XY plane)
    mid=(c1+c3)/2
    Y=np.array([0,1.0,0]); nd=np.cross(Z,d)
    plane_rect(c1,X,Y,36,19,"#cfe0f5",BLUE,op=0.30)
    plane_rect(c3,X,Y,36,19,"#cfe0f5",BLUE,op=0.30)
    # link 2's own Front plane, standing up through its long axis
    plane_rect(c2,d,Z,34,26,"#f6dcb8",ORG)
    show(cq.Compound.makeCompound([U(l1),U(l2),U(l3)]))
    # long axes and angle callouts
    for p0,p1 in ((c1-X*30,c1+X*PITCH/2+X*8),(c2-d*28,c2+d*28),(c3-X*8,c3+X*30)):
        a0=F.T(P(p0)); a1=F.T(P(p1)); line(*a0,*a1,INK,1,"18 5 5 5")
    for cpt,frm,to,lab in ((c1+X*PITCH/2,X,d,"30° down"),(c2+d*PITCH/2,d,X,"30° back up")):
        pts=[F.T(P(cpt+24*(math.cos(t)*frm+math.sin(t)*(to-frm*np.dot(to,frm))/max(1e-9,np.linalg.norm(to-frm*np.dot(to,frm)))))) for t in np.linspace(0,math.radians(30),12)]
        a('<path d="M'+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)+f'" fill="none" stroke="{RED}" stroke-width="2.4"/>')
        q=pts[-1]; text(q[0]+(-30 if lab=="30° down" else 20),q[1]+(48 if lab=="30° down" else 48),lab,15,RED,weight="bold",bg="white")
    for i,cc in enumerate((c1,c2,c3)):
        q=F.T(P(cc)); text(q[0]+(-10 if i==0 else (40 if i==2 else -90)),q[1]+(-75 if i==0 else (40 if i==1 else -75)),f"Link&lt;{i+1}&gt;",15,GREY,bg="white")
    for cc,u,v,lab,dy in ((c1,X,Y,"Front@1",-1),(c3,X,Y,"Front@3",-1)):
        cs=[F.T(P(cc+su*36*u+sv*19*v)) for su in (-1,1) for sv in (-1,1)]
        q=min(cs,key=lambda p:p[0]) if lab=="Front@1" else max(cs,key=lambda p:p[1])
        text(q[0]+(-8 if lab=="Front@1" else 0),q[1]+(6 if lab=="Front@1" else 24),lab,15,BLUE,anchor="end" if lab=="Front@1" else "middle",weight="bold",bg="white")
    text(470,610,"Front@1 and Front@3 are separate planes on separate links. Link 2's Top plane lies on both.",15,BLUE)
    cs=[F.T(P(c2+su*34*d+sv*26*Z)) for su in (-1,1) for sv in (-1,1)]; q=max(cs,key=lambda p:p[0]); text(q[0]+10,q[1]+4,"Front@2",15,ORG,anchor="start",weight="bold",bg="white")
    tree(870,150,[(0,"asm","Chain"),(1,"part","Link&lt;1&gt;"),(1,"part","Link&lt;2&gt;"),(1,"part","Link&lt;3&gt;"),(1,"matefolder","Mates"),
                   (2,"mate","Coincident1 (Top@2, Front@1)"),(2,"mate","Angle1 (Right@2, Right@1) 30°"),(2,"mate","Coincident2 (End@2, End@1)"),
                   (2,"mate","Coincident3 (Front@3, Top@2)"),(2,"mate","Angle2 (Right@3, Right@2) 30°"),(2,"mate","Coincident4 (End@3, End@2)")],w=330,size=15,rh=27)
    text(870,485,"A to B: Link 2's Top on Link 1's Front.",15,GREY,anchor="start")
    text(870,507,"B to A: Link 3's Front on Link 2's Top.",15,GREY,anchor="start")
    text(870,529,"End@ is a reference point at the inside",15,GREY,anchor="start")
    text(870,551,"of each end, part of the link model.",15,GREY,anchor="start")
    caps(670,650,["Every mate references planes or points built into the link, never a curved face. Alternate Front and Top","to turn each link 90°, and an Angle between Right planes bends the chain wherever you need it."])
    L.save("asm_chain")

# ------------------------------------------------------------------ temporary axes
def fig_asm_temp_axes():
    render.setview((0.75,0.45,1.0))
    start(600,div=False)
    title("Temporary axes","every cylindrical face has one. Turn them on with View, Hide/Show, Temporary Axes")
    br=box(-30,30,0,40,-14,14).cut(cq.Workplane("XY").center(0,25).circle(6).extrude(30,both=True))
    sh=cq.Workplane("XY").center(0,25).circle(5.7).extrude(70).translate((0,0,-35))
    F.fit(br.union(box(-30,30,0,40,-40,40)),360,320,3.4)
    show(cq.Compound.makeCompound([U(br),U(sh)]))
    for z0,z1,col,lab,flip in ((-50,50,"#b07cc6","Axis of the bracket hole",False),):
        p0=F.T(P((0,25,z0))); p1=F.T(P((0,25,z1)))
        line(*p0,*p1,col,1.8,"18 5 5 5")
    q=F.T(P((0,25,50))); line(q[0],q[1],q[0]-10,q[1]+60,INK,1.2)
    text(q[0]-10,q[1]+80,"Axis1 (hole) and Axis2 (shaft)",15,INK)
    text(q[0]-10,q[1]+102,"Coincident, axis to axis",15,GRN,weight="bold")
    tree(780,180,[(0,"asm","Pivot"),(1,"part","Bracket&lt;1&gt;"),(1,"part","Shaft&lt;1&gt;"),(1,"matefolder","Mates"),
                   (2,"mate","Coincident1 (Axis1, Axis2)",None,"green"),(2,"mate","Coincident2 (Front@Shaft, Front@Bracket)")],w=400,size=15,rh=28)
    text(780,400,"An axis's direction can flip after an edit, which",15,GREY,anchor="start")
    text(780,422,"can turn a part around. The mate itself rarely",15,GREY,anchor="start")
    text(780,444,"breaks, because the axis still exists.",15,GREY,anchor="start")
    caps(670,540,["Axis mates hold through common changes, such as a new shaft diameter or a step or key added to the shaft.","Remaking the feature itself can still break them, so build those features on planes where you can."])
    L.save("asm_temp_axes")

# ------------------------------------------------------------------ the four ways a mate can flip
def fig_asm_mate_flip():
    render.setview((1.0,0.7,0.45))
    start(780,div=False)
    title("Four ways one Angle mate can land","the same 30° mate, with Flip Dimension and Mate Alignment toggled")
    base=box(0,20,-2,2,-46,-4).union(box(0,40,-2,2,-46,-10)).union(cq.Workplane("YZ").circle(5).extrude(20))
    leaf=(box(20,40,-2,2,4,46).union(box(0,40,-2,2,10,46)).union(cq.Workplane("YZ").circle(5).extrude(20).translate((20,0,0)))).rotate((0,0,0),(1,0,0),-30)
    F.fit(base.union(leaf),190,330,3.4)
    show(cq.Compound.makeCompound([U(base),U(leaf)]))
    text(190,520,"Angle mate between the",15,GREY); text(190,540,"two leaf faces. Side views",15,GREY); text(190,560,"look along the pin.",15,GREY)
    cells=[(560,280,30,"As mated","30°",INK),(1000,280,-30,"Flip Dimension","−30°, mirrored across the base",BLUE),
           (560,590,150,"Mate Alignment flipped","150°, which is 180° − 30°","#b07cc6"),(1000,590,210,"Both flipped","210°, a half turn from 30°",RED)]
    for cx,cy,th,t1,t2,col in cells:
        text(cx,cy-145,t1,18,INK,weight="bold"); text(cx,cy-123,t2,15,col)
        L_=120
        # base leaf to the left, extension line to the right
        line(cx-L_,cy,cx,cy,INK,7,cap="round")
        line(cx,cy,cx+L_+20,cy,"#9aa0a6",1.2,"7 5")
        t=math.radians(th); ex,ey=cx+L_*math.cos(t),cy-L_*math.sin(t)
        line(cx,cy,ex,ey,col if th!=30 else INK,7,cap="round")
        a(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#d9dde3" stroke="{INK}" stroke-width="2"/>')
        r_=55; large=1 if abs(th)>180 else 0; sweep=0 if th>0 else 1
        p0=(cx+r_,cy); p1=(cx+r_*math.cos(t),cy-r_*math.sin(t))
        a(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r_},{r_} 0 {large} {sweep} {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{col}" stroke-width="1.6"/>')
        am=t/2 if abs(th)<=180 else math.radians(105)
        text(cx+(r_+26)*math.cos(am),cy-(r_+26)*math.sin(am)+6,f"{th if th>0 else '−'+str(-th)}°",16,col,bg="white",weight="bold")
    line(780,110,780,710,"#e2e4e8",1.2); line(380,110,380,710,"#e2e4e8",1.2); line(390,410,1330,410,"#e2e4e8",1.2)
    caps(670,745,["Flip Dimension mirrors the angle across the reference. Mate Alignment swaps it for 180° minus the angle. Both together turn it half a turn."])
    L.save("asm_mate_flip")


# ------------------------------------------------------------------ copy with mates: quadcopter
def quad_frame():
    plate=box(-24,24,-3,3,-24,24)
    fr=plate
    for k in range(4):
        arm=box(0,78,-3,3,-5,5).rotate((0,0,0),(0,1,0),45+90*k)
        mount=cq.Workplane("XZ").circle(13).extrude(-6).translate((0,-3,0))
        a_=math.radians(45+90*k); mx,mz=75*math.cos(a_),-75*math.sin(a_)
        fr=fr.union(arm).union(mount.translate((mx,0,mz)))
    return fr
def motor_assy(k):
    a_=math.radians(45+90*k); mx,mz=75*math.cos(a_),-75*math.sin(a_)
    can=cq.Workplane("XZ").circle(10).extrude(-18).translate((0,3,0))
    cap=cq.Workplane("XZ").circle(3).extrude(-6).translate((0,21,0))
    ret=box(-12,12,-5,-3,-12,12)
    wire=cq.Workplane("YZ").circle(1.3).extrude(52).translate((-62,4.5,0))
    m=can.union(cap).union(ret).union(wire.rotate((0,0,0),(0,1,0),0))
    # orient the wire inward along the arm
    m=m.rotate((0,0,0),(0,1,0),45+90*k+180-45-90*k) if False else m
    wire=cq.Workplane("YZ").circle(1.3).extrude(50).translate((-62,4.5,0))
    can_ret=can.union(cap).union(ret)
    w=wire.rotate((0,0,0),(0,1,0),0)
    assy=can_ret.translate((mx,0,mz))
    wpath=cq.Workplane("YZ").circle(1.3).extrude(52).translate((12,4.5,0)).rotate((0,0,0),(0,1,0),45+90*k)
    # wire runs from the motor back toward the centre: build along +x from radius 12 to 64, then rotate onto the arm
    return assy, wpath
def fig_asm_copy_with_mates():
    render.setview((0.55,0.75,1.0))
    start(600,div=False)
    title("Copy with Mates","mate one motor assembly, then let SolidWorks repeat the mates")
    fr=quad_frame()
    F.fit(fr.union(box(-95,95,-10,30,-95,95)),360,340,2.2)
    parts=[U(fr)]
    show(fr)
    for k in range(4):
        m,w=motor_assy(k)
        if k==0:
            show(cq.Compound.makeCompound([U(m),U(w)]))
        else:
            show(cq.Compound.makeCompound([U(m),U(w)]),base=(222,240,227),dark=(92,140,108))
    a_=math.radians(45); q=F.T(P((75*math.cos(a_),30,-75*math.sin(a_))))
    text(q[0]-20,q[1]+110,"Motor Assy&lt;1&gt;,",15,INK,weight="bold"); text(q[0]-20,q[1]+130,"mated by hand",15,INK,weight="bold")
    text(330,560,"green: three copies placed by Copy with Mates",15,GRN,weight="bold")
    tree(800,150,[(0,"asm","Quadcopter"),(1,"part","Frame&lt;1&gt;"),(1,"asm","Motor Assy&lt;1&gt;"),(1,"asm","Motor Assy&lt;2&gt;",None,"green"),(1,"asm","Motor Assy&lt;3&gt;",None,"green"),(1,"asm","Motor Assy&lt;4&gt;",None,"green"),
                  (1,"matefolder","Mates"),(2,"mate","Concentric1 (Motor 1, Mount 1)"),(2,"mate","Coincident1 (Motor 1, Mount 1)"),(2,"mate","Parallel1 (Motor 1, Arm 1)"),(2,"mate","... the same 3 for Motors 2 to 4",None,"green")],w=360,size=15,rh=27)
    text(800,470,"Copy with Mates walks through each mate of",15,GREY,anchor="start")
    text(800,492,"the original and asks only for the new mount",15,GREY,anchor="start")
    text(800,514,"and arm. Every copy is fully defined.",15,GREY,anchor="start")
    L.save("asm_copy_with_mates")


# ------------------------------------------------------------------ hover reveals temporary axes
def cursor(x,y,s=1.0):
    pts=[(0,0),(0,22),(6,17),(10,26),(14,24),(10,15),(17,15)]
    a('<polygon points="'+" ".join(f"{x+px*s:.1f},{y+py*s:.1f}" for px,py in pts)+f'" fill="white" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
def fig_asm_hover_axes():
    render.setview((0.7,0.5,1.0))
    start(520,div=False)
    title("Pro tip: hover to find the axis","any round face shows its temporary axis, even a fillet")
    blk1=box(-20,20,-15,15,-10,10).edges("|Y and >X and >Z").fillet(9)
    blk2=box(-20,20,-15,15,-10,10).cut(cq.Workplane("XY").circle(6).extrude(30,both=True))
    sh=(cq.Workplane("YZ").circle(10).extrude(28).union(cq.Workplane("YZ").circle(6.5).extrude(30).translate((28,0,0))))
    sh=sh.cut(box(36,54,3.5,7,-2,2))
    cells=[(225,"Fillet on a block",blk1,"fillet"),(670,"Extruded cut hole",blk2,"hole"),(1115,"Stepped, keyed shaft",sh,"shaft")]
    for k,(xc,lab,shp,kind) in enumerate(cells):
        if k: line(xc-222,110,xc-222,420,"#e2e4e8",1.2)
        text(xc,140,lab,18,INK,weight="bold")
        F.fit(shp if kind!="shaft" else shp.union(box(-8,66,-12,12,-12,12)),xc,300,3.4 if kind!="shaft" else 3.0)
        show(shp)
        cyl=[fc for fc in U(shp).Faces() if fc.geomType()=="CYLINDER"]
        if kind=="fillet": face=cyl[0]; p0,p1=(11,-24,1),(11,24,1)
        elif kind=="hole": face=cyl[0]; p0,p1=(0,0,-30),(0,0,30)
        else:
            face=max(cyl,key=lambda fc: fc.Area()) if False else [fc for fc in cyl if abs(fc.Center().x-14)<1][0]
            p0,p1=(-10,0,0),(70,0,0)
        F.ghost(face,"#f29d38",0.55,edges=False)
        a0=F.T(P(p0)); a1=F.T(P(p1)); line(*a0,*a1,BLUE,2,"18 5 5 5")
        c=face.Center(); q=F.T(P((c.x,c.y,c.z))); cursor(q[0]+4,q[1]+2,1.1)
        e=max((a0,a1),key=lambda p:(p[0]-xc)**2+(p[1]-300)**2) if kind!="fillet" else a1
        text(e[0]+8,e[1]+(14 if kind!="fillet" else -6),"axis",14,BLUE,anchor="start",weight="bold")
    caps(670,460,["Hover over the round face (orange) and the axis appears. Click it to use it in a mate, no menu needed."])
    L.save("asm_hover_axes")


# ------------------------------------------------------------------ Pack and Go
def file_icon(x,y,name,col="#4a6fa5",miss=False,w=150):
    st=RED if miss else "#9aa0a6"
    a(f'<path d="M{x},{y-14} h14 l6,6 v18 h-20 z" fill="white" stroke="{st}" stroke-width="1.4"/>')
    a(f'<rect x="{x+3}" y="{y-2}" width="14" height="5" fill="{col}"/>')
    text(x+28,y+5,name,15,RED if miss else INK,anchor="start")
def folder(x,y,name,w=230):
    a(f'<path d="M{x},{y-12} h16 l4,4 h24 v20 h-44 z" fill="#f1d27a" stroke="#a88a2c" stroke-width="1"/>')
    text(x+54,y+6,name,16,INK,anchor="start",weight="bold")
def gear2d(cx,cy,r=46,n=14,col=INK,dash=None,fill=FILL,w=2.2):
    pts=[]
    for i in range(n*4):
        t=2*math.pi*i/(n*4); rr=r+(7 if (i%4) in (1,2) else 0)
        pts.append((cx+rr*math.cos(t),cy+rr*math.sin(t)))
    d=' stroke-dasharray="%s"'%dash if dash else ''
    a('<polygon points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)+f'" fill="{fill}" stroke="{col}" stroke-width="{w}"{d}/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="8" fill="white" stroke="{col}" stroke-width="{w}"{d}/>')
def fig_asm_pack_and_go():
    start(640,div=False)
    title("Pack and Go, then zip it","an assembly is only as portable as the files it points to")
    cols=[(225,"1. On your computer"),(670,"2. Opened somewhere else"),(1115,"3. Pack and Go, then zip")]
    for k,(xc,t) in enumerate(cols):
        if k: line(xc-222,110,xc-222,560,"#e2e4e8",1.2)
        text(xc,145,t,18,INK,weight="bold")
    # 1: file locations
    x=70
    folder(x,190,"Documents/ME1670/Gearbox"); file_icon(x+30,225,"Gearbox.SLDASM"); file_icon(x+30,255,"Housing.SLDPRT"); file_icon(x+30,285,"Shaft.SLDPRT")
    folder(x,335,"Downloads"); file_icon(x+30,370,"57655K53 gear.SLDPRT",col="#e2a23b")
    text(225,440,"The McMaster gear never left",15,GREY); text(225,460,"the Downloads folder.",15,GREY)
    # 2: assembly with missing gear
    cx,cy=670,300
    a(f'<rect x="{cx-205}" y="{cy-80}" width="170" height="160" rx="4" fill="{FILL}" stroke="{INK}" stroke-width="2.6"/>')
    gear2d(cx-120,cy,r=46,col="#b8bdc4",dash="6 4",fill="none",w=2)
    a(f'<circle cx="{cx-120}" cy="{cy}" r="8" fill="#d9dde3" stroke="{INK}" stroke-width="2"/>')
    text(cx-120,cy-58,"?",26,RED,weight="bold")
    tree(cx-10,cy-70,[(0,"asm","Gearbox"),(1,"part","Housing&lt;1&gt;"),(1,"part","Shaft&lt;1&gt;"),(1,"part","57655K53 gear&lt;1&gt;","err","red")],w=228,size=14,rh=26,box=True)
    text(670,440,"The gear can't be found, and its",15,GREY); text(670,460,"mates fail along with it.",15,GREY)
    # 3: pack and go
    x=890
    folder(x,200,"Gearbox_PackAndGo")
    for i,nm in enumerate(["Gearbox.SLDASM","Housing.SLDPRT","Shaft.SLDPRT","57655K53 gear.SLDPRT"]):
        file_icon(x+30,235+30*i,nm,col="#e2a23b" if "gear" in nm else "#4a6fa5")
    a(f'<path d="M{x+20},{385} h30" stroke="#9aa0a6" stroke-width="4"/>'); arrow(x+58,385,0,"#9aa0a6",L=12,hw=7)
    a(f'<rect x="{x+66}" y="370" width="26" height="30" rx="2" fill="#f1d27a" stroke="#a88a2c" stroke-width="1"/>')
    for i in range(4): line(x+79,372+i*7,x+79,375+i*7,"#a88a2c",2)
    text(x+102,391,"Gearbox.zip",16,INK,anchor="start",weight="bold")
    text(1115,440,"Every file the assembly uses, in one",15,GREY); text(1115,460,"folder, zipped into one file to share.",15,GREY)
    caps(670,525,["Pack and Go (File, Pack and Go) copies the assembly and every part it references into one folder.","Zip that folder before you email it, upload it, or move it to another computer."])
    L.save("asm_pack_and_go")


# ------------------------------------------------------------------ gear mates by pitch diameter
def spur(cx,cy,m,z,s,phase=0.0,fill=FILL,col=INK):
    rp=m*z/2; ro=rp+m; rr=rp-1.25*m; pts=[]
    tp=2*math.pi/z
    for k in range(z):
        a0=phase+k*tp
        for frac,r in ((-0.30,rr),(-0.22,ro),(0.22,ro),(0.30,rr)):
            pass
        seq=[(-0.5,rr),(-0.27,rr),(-0.17,ro),(0.17,ro),(0.27,rr)]
        for frac,r in seq:
            t=a0+frac*tp; pts.append((cx+r*s*math.cos(t),cy-r*s*math.sin(t)))
    a('<polygon points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)+f'" fill="{fill}" stroke="{col}" stroke-width="2"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{4*s:.1f}" fill="white" stroke="{col}" stroke-width="2"/>')
    return rp,ro
def fig_asm_gear_pitch():
    start(680); header("spaced and mated by outside diameter","spaced and mated by pitch diameter")
    m=2; z1,z2=20,30; s=4.3
    for side,X0 in (("a",0),("p",DIV)):
        cy=290; c1=X0+150
        rp1,ro1=m*z1/2,m*z1/2+m; rp2,ro2=m*z2/2,m*z2/2+m
        dist=(ro1+ro2) if side=="a" else (rp1+rp2)
        c2=c1+dist*s
        spur(c1,cy,m,z1,s,phase=0)
        spur(c2,cy,m,z2,s,phase=math.pi/z2 if side=="p" else 0)
        for cc,rp,ro in ((c1,rp1,ro1),(c2,rp2,ro2)):
            if side=="p":
                a(f'<circle cx="{cc:.1f}" cy="{cy}" r="{rp*s:.1f}" fill="none" stroke="{GRN}" stroke-width="2" stroke-dasharray="18 5 5 5"/>')
            else:
                a(f'<circle cx="{cc:.1f}" cy="{cy}" r="{ro*s:.1f}" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="5 4"/>')
        hdim(c1,c2,cy+ro2*s+42,cy+6,cy+6,f"{dist:g}",c=RED if side=="a" else INK,size=22)
        if side=="a":
            redring((c1+c2)/2-2,cy,22,3)
            text((c1+c2)/2,cy-ro2*s-20,"teeth only touch at the tips",16,RED)
            lines=["Selected: outside faces, Ø44 and Ø64","Ratio 44 : 64, center distance 54"]
            caps(330,615,["The gears sit 4 mm too far apart and the ratio is off,","so they slip against each other as they turn."])
        else:
            text((c1+c2)/2,cy-ro2*s-20,"pitch circles tangent (green)",16,GRN)
            lines=["Pitch diameters: 2 × 20 = Ø40, 2 × 30 = Ø60","Ratio 40 : 60 (20 : 30 teeth), center distance 50"]
            caps(1000,615,["Teeth mesh at the pitch circles, which is where","the gear ratio is actually defined."])
        for i,l in enumerate(lines): text(X0+330,cy+ro2*s+88+i*22,l,15,GREY)
    L.save("asm_gear_pitch")


# ------------------------------------------------------------------ extract zips before opening
def zip_icon(x,y,w=150,h=190,files=()):
    a(f'<path d="M{x},{y} h{w-30} l30,30 v{h-30} h{-w} z" fill="#fbf3dc" stroke="#a88a2c" stroke-width="2"/>')
    a(f'<path d="M{x+w-30},{y} v30 h30" fill="none" stroke="#a88a2c" stroke-width="2"/>')
    for i in range(6): a(f'<rect x="{x+w/2-6}" y="{y+6+i*12}" width="12" height="6" fill="#a88a2c"/>')
    text(x+w/2,y+h+24,"Gearbox.zip",16,INK,weight="bold")
    for i,(nm,col) in enumerate(files):
        yy=y+100+i*24
        a(f'<rect x="{x+14}" y="{yy-12}" width="12" height="15" fill="white" stroke="#9aa0a6" stroke-width="1"/>')
        a(f'<rect x="{x+16}" y="{yy-3}" width="8" height="3" fill="{col}"/>')
        text(x+32,yy+1,nm,12.5,INK,anchor="start")
def fig_asm_extract_zip():
    start(510); header("opening files from inside the zip","Extract All, then open from the folder")
    files=[("Gearbox.SLDASM","#4a6fa5"),("Housing.SLDPRT","#4a6fa5"),("Shaft.SLDPRT","#4a6fa5"),("Gear.SLDPRT","#e2a23b")]
    # avoid: double-click straight into the zip
    zip_icon(110,130,files=files)
    cursor(250,300,1.1)
    a(f'<path d="M300,250 h70" stroke="{RED}" stroke-width="3"/>'); arrow(380,250,0,RED,L=14,hw=7)
    a(f'<rect x="395" y="150" width="210" height="190" rx="4" fill="{FILL}" stroke="{INK}" stroke-width="2"/>')
    text(500,176,"Temp folder copy",15,GREY)
    text(500,210,"Gearbox.SLDASM",15,INK)
    for i,nm in enumerate(["Housing ?","Shaft ?","Gear ?"]):
        flag(430,242+i*28,"err"); text(446,242+i*28,nm,15,RED,anchor="start")
    caps(330,440,["Windows hands SolidWorks one temporary copy. It can't","see the other parts, and anything you save is lost."])
    # preferred: right-click, Extract All
    X=DIV
    zip_icon(X+60,130,files=files)
    a(f'<rect x="{X+170}" y="190" width="150" height="74" rx="3" fill="white" stroke="#9aa0a6" stroke-width="1.2"/>')
    text(X+182,214,"Open",14,GREY,anchor="start")
    a(f'<rect x="{X+172}" y="224" width="146" height="26" fill="#dbe8f7"/>')
    text(X+182,242,"Extract All...",14,INK,anchor="start",weight="bold")
    cursor(X+250,236,1.0)
    a(f'<path d="M{X+330},250 h50" stroke="#9aa0a6" stroke-width="3"/>'); arrow(X+390,250,0,"#9aa0a6",L=14,hw=7)
    folder(X+400,170,"Gearbox")
    for i,(nm,col) in enumerate(files): file_icon(X+428,205+i*30,nm,col=col)
    caps(1000,440,["Right-click the zip and choose Extract All. Open the","assembly from the new folder so every part is found."])
    L.save("asm_extract_zip")

# ------------------------------------------------------------------ where the files live: external vs virtual
C_BLU=((220,232,248),(80,110,160)); C_PUR=((236,226,246),(120,90,150)); C_ORA=((250,232,205),(170,120,50)); C_GRN=((222,240,227),(92,140,108))
def gearbox_parts():
    housing=box(-50,50,0,8,-30,30).union(box(-50,-42,0,60,-30,30)).union(box(42,50,0,60,-30,30))
    housing=housing.cut(cq.Workplane("YZ").center(40,0).circle(6).extrude(120).translate((-60,0,0)))
    shaft=cq.Workplane("YZ").center(40,0).circle(5.5).extrude(120).translate((-60,0,0))
    z=18; rp=20; pts=[]
    for k in range(z):
        for frac,r in ((-0.5,rp-2.5),(-0.27,rp-2.5),(-0.17,rp+2),(0.17,rp+2),(0.27,rp-2.5)):
            t=(k+frac)*2*math.pi/z; pts.append((40+r*math.sin(t),r*math.cos(t)))
    gear=cq.Workplane("YZ").polyline(pts).close().extrude(12).translate((-6,0,0)).cut(cq.Workplane("YZ").center(40,0).circle(5.6).extrude(20).translate((-10,0,0)))
    return housing,shaft,gear
def fig_asm_virtual_vs_external():
    render.setview((0.75,0.55,1.0))
    start(720)
    text(52,60,"External parts",26,INK,anchor="start",weight="bold"); text(52+tw("External parts",26,True)+14,60,"Pack and Go gathers them",20,GREY,anchor="start")
    text(DIV+52,60,"Virtual parts",26,INK,anchor="start",weight="bold"); text(DIV+52+tw("Virtual parts",26,True)+14,60,"saved inside the assembly",20,GREY,anchor="start")
    hs,sh,gr=gearbox_parts()
    for side,cx in (("e",330),("v",DIV+330)):
        F.fit(hs.union(sh).union(gr),cx,230,2.3)
        cols=(C_BLU,C_PUR,C_ORA) if side=="e" else (C_GRN,C_GRN,C_GRN)
        comp=cq.Compound.makeCompound([U(hs),U(sh),U(gr)])
        # draw each part in its colour, painter-sorted together
        from render import tris
        g=[]
        allt=[]
        for part,(base,dark) in zip((hs,sh,gr),cols):
            for tri,dep,lam in tris(part): allt.append((dep,tri,lam,base,dark))
        allt.sort(key=lambda r:r[0])
        for dep,tri,lam,base,dark in allt:
            k=0.15+0.85*lam**0.8; col=tuple(int(dark[i]+(base[i]-dark[i])*k) for i in range(3))
            pts=" ".join(f"{x:.2f},{y:.2f}" for x,y in map(F.T,tri))
            g.append(f'<polygon points="{pts}" fill="rgb{col}" stroke="rgb{col}" stroke-width="0.6" stroke-linejoin="round"/>')
        a("<g>"+"".join(g)+"</g>")
        F.lines(comp,INK,1.1,("V","O"),1.8)
    # external: where each file lives
    sw=lambda x,y,c: a(f'<rect x="{x}" y="{y-13}" width="18" height="18" rx="3" fill="rgb{tuple((c[0][i]+c[1][i])//2 for i in range(3))}" stroke="rgb{c[1]}" stroke-width="1.5"/>')
    y=410
    folder(70,y,"Documents/ME1670/Gearbox"); file_icon(100,y+34,"Gearbox.SLDASM"); file_icon(100,y+64,"Housing.SLDPRT"); sw(100+175,y+64,C_BLU)
    folder(70,y+110,"Desktop"); file_icon(100,y+144,"Shaft.SLDPRT"); sw(100+175,y+144,C_PUR)
    folder(370,y+110,"Downloads"); file_icon(400,y+144,"57655K53 gear.SLDPRT",col="#e2a23b"); sw(400+215,y+144,C_ORA)
    caps(330,640,["Each part is its own file, wherever it was saved. Easy to","share and reuse, but only portable after Pack and Go."])
    # virtual: everything in one file
    tree(DIV+70,y,[(0,"asm","Gearbox"),(1,"part","[Housing^Gearbox]"),(1,"part","[Shaft^Gearbox]"),(1,"part","[57655K53 gear^Gearbox]"),(1,"matefolder","Mates")],w=280,size=15,rh=28)
    for i in range(3): sw(DIV+330,y+28*(i+1)-4,C_GRN)
    file_icon(DIV+400,y+40,"Gearbox.SLDASM"); text(DIV+428,y+62,"(everything inside)",14,GREY,anchor="start")
    caps(1000,640,["One file holds every part, so nothing goes missing and","nothing gets out of sync. Harder to share or reuse."])
    L.save("asm_virtual_vs_external")


# ------------------------------------------------------------------ width mate keeps clearance centered
EX=150   # px per mm for gaps (exaggerated); bodies drawn schematically
def slot_block(cx,ytop,slot_px,depth=70,w=320,h=110,fill=FILL,col=INK):
    x0=cx-w/2; s0=cx-slot_px/2; s1=cx+slot_px/2
    pts=[(x0,ytop),(s0,ytop),(s0,ytop+depth),(s1,ytop+depth),(s1,ytop),(x0+w,ytop),(x0+w,ytop+h),(x0,ytop+h)]
    hatch2(pts)
def tab_part(cx,ytop,tab_px,depth=66,fill="#d9dde3",col=INK,op=1.0):
    pts=[(cx-130,ytop-40),(cx+130,ytop-40),(cx+130,ytop-4),(cx+tab_px/2,ytop-4),(cx+tab_px/2,ytop+depth),(cx-tab_px/2,ytop+depth),(cx-tab_px/2,ytop-4),(cx-130,ytop-4)]
    a('<polygon points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)+f'" fill="{fill}" fill-opacity="{op}" stroke="{col}" stroke-width="2.6"/>')
def gap_label(x,y,t,c):
    text(x,y,t,15,c,weight="bold",bg="white")
def fig_asm_width_mate():
    start(760); header("coincident to one wall","Width mate between both pairs of walls")
    TAB=110
    for side,cx in (("a",330),("p",DIV+330)):
        for row,(cl,y0,lab) in enumerate(((0.0,235,"Nominal: tab 10, slot 10"),(0.2,480,"Slot opened to 10.2 for printing"))):
            text(cx-300,y0-80,lab,16,GREY,anchor="start",weight="bold")
            sp=TAB+cl*EX
            slot_block(cx,y0,sp)
            shift=0 if (side=="p" or cl==0) else -cl*EX/2
            tab_part(cx+shift,y0,TAB)
            if cl:
                lg=(cx+shift-TAB/2)-(cx-sp/2); rg=(cx+sp/2)-(cx+shift+TAB/2)
                if side=="a":
                    gap_label(cx-sp/2-24,y0+40,"0",RED); gap_label(cx+sp/2+30,y0+40,"0.2",RED)
                    redring(cx-sp/2+2,y0+35,16,3)
                else:
                    gap_label(cx-sp/2-30,y0+40,"0.1",GRN); gap_label(cx+sp/2+30,y0+40,"0.1",GRN)
            else:
                text(cx+175,y0+40,"line to line",14,GREY,anchor="start")
        if side=="a":
            text(cx,628,"Coincident1 (tab left face, slot left face)",15,INK)
            caps(330,672,["The tab stays against one wall. All 0.2 of clearance","ends up on the other side, and the first wall rubs."])
        else:
            text(cx,628,"Width1 (tab faces, slot faces)",15,INK)
            caps(1000,672,["The Width mate centers the tab between the walls,","so the clearance splits evenly, 0.1 per side."])
    note(40,740,"Gaps drawn much larger than scale.")
    L.save("asm_width_mate")

def fig_asm_clearance_tolerance():
    start(670,div=False)
    title("Pro tip: clearance is not tolerance","a 0.1 gap per side can still interfere once both parts vary")
    TAB=110
    cols=[(225,"1. As designed","tab 10.0, slot 10.2",0.0,0.2,0.0),
          (670,"2. Both parts at MMC","tab 10.1, slot 10.1, gap gone",0.1,0.1,0.0),
          (1115,"3. Plus 0.1 position error","the slot sits 0.1 off center",0.1,0.1,0.1)]
    for k,(xc,t1,t2,tg,sg,pos) in enumerate(cols):
        if k: line(xc-222,110,xc-222,560,"#e2e4e8",1.2)
        text(xc,145,t1,18,INK,weight="bold"); text(xc,168,t2,15,GREY)
        y0=310
        tab_px=TAB+tg*EX; slot_px=TAB+sg*EX
        slot_block(xc+pos*EX,y0,slot_px)
        tab_part(xc,y0,tab_px)
        lg=(xc-tab_px/2)-(xc+pos*EX-slot_px/2); rg=(xc+pos*EX+slot_px/2)-(xc+tab_px/2)
        if k==0:
            gap_label(xc-slot_px/2-30,y0+40,"0.1",GRN); gap_label(xc+slot_px/2+30,y0+40,"0.1",GRN)
        elif k==1:
            gap_label(xc-slot_px/2-26,y0+40,"0",ORG); gap_label(xc+slot_px/2+26,y0+40,"0",ORG)
        else:
            ov=-lg
            x1=xc+pos*EX-slot_px/2; x2=xc-tab_px/2
            a(f'<rect x="{x2:.1f}" y="{y0}" width="{x1-x2:.1f}" height="66" fill="{RED}" fill-opacity="0.55" stroke="{RED}" stroke-width="2"/>')
            redring((x1+x2)/2,y0+33,26,3)
            gap_label(x2-40,y0+40,"−0.1",RED)
            gap_label(xc+pos*EX+slot_px/2+30,y0+40,"0.1",GRN)
    # stack-up
    rows=[("Designed clearance, total","+0.20",GRN),("Tab at MMC (10 + 0.1)","−0.10",ORG),("Slot at MMC (10.2 − 0.1)","−0.10",ORG),("Position error","−0.10",RED),("Worst case","−0.10",RED)]
    y=470
    for i,(lab,v,c) in enumerate(rows):
        yy=y+i*22 if i<4 else y+4*22+8
        if i==4: line(500,yy-17,840,yy-17,INK,1.2)
        text(500,yy,lab,15,INK if i<4 else INK,anchor="start",weight="bold" if i==4 else "normal")
        text(840,yy,v,15,c,anchor="end",weight="bold")
    caps(670,630,["Clearance is the gap you design. Tolerance is how far each part's size and position can vary. The clearance has to cover all of it."])
    note(40,660,"Gaps drawn much larger than scale.")
    L.save("asm_clearance_tolerance")

if __name__=="__main__":
    import sys
    for f in sys.argv[1:] or [n for n in dir() if n.startswith("fig_asm")]:
        globals()[f]()

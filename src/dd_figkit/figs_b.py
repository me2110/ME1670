# Superseded by pm_figs_d.py for: feature_mirror, simple_human, simple_kernel, overlap_combos, dimension_function, overshoot_boss, overshoot_cut, edit_original. Run figs_d last.
from sklib import *
import me1670_figlib as L
from me1670_figlib import _id
import math

def mm(x0,y0,s):
    """mm (y up) -> px helper with origin at px (x0,y0)."""
    return lambda x,y:(x0+x*s,y0-y*s)

def path(pts):
    return "M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)+" Z"

# ------------------------------------------------------------------
def fig_simple_human():
    start(760); header("one sketch does everything","small sketches, one job each")
    # left: monster sketch, origin bottom-left, 4.3 px/mm
    s=4.0; P=mm(170,400,s)
    C=[(0,0),(35,0),(35,15),(45,15),(45,0),(80,0),(80,30),(50,30),(50,50),(10,50),(0,40)]
    spoly([P(*p) for p in C])
    for hx,hy in ((20,25),(65,15)): scirc(*P(hx,hy),4*s)
    origin(*P(0,0),s=20)
    D=dict(size=18)
    hdim(*[P(0,0)[0],P(80,0)[0]],P(0,0)[1]+75,P(0,0)[1],P(80,0)[1],"80",**D)
    hdim(P(0,0)[0],P(35,0)[0],P(0,0)[1]+38,P(0,0)[1],P(35,0)[1],"35",**D)
    hdim(P(35,0)[0],P(45,0)[0],P(0,0)[1]+38,P(35,15)[1],P(45,15)[1],"10",**D)
    hdim(P(0,0)[0],P(50,0)[0],P(0,50)[1]-70,P(0,40)[1],P(50,50)[1],"50",**D)
    hdim(P(0,0)[0],P(10,0)[0],P(0,50)[1]-34,P(0,40)[1],P(10,50)[1],"10",**D)
    vdim(P(0,50)[1],P(0,0)[1],P(0,0)[0]-75,P(10,50)[0],P(0,0)[0],"50",**D)
    vdim(P(0,40)[1],P(0,0)[1],P(0,0)[0]-38,P(0,40)[0],P(0,0)[0],"40",**D)
    vdim(P(0,30)[1],P(0,0)[1],P(80,0)[0]+40,P(80,30)[0],P(80,0)[0],"30",**D)
    vdim(P(0,15)[1],P(0,0)[1],P(45,0)[0]+16,P(45,15)[0],P(45,0)[0],"15",small=True,**D)
    vdim(P(0,25)[1],P(0,0)[1],P(20,0)[0]+28,P(20,25)[0],P(20,0)[0],"25",**D)
    hdim(P(0,0)[0],P(20,0)[0],P(0,25)[1]+0,P(0,25)[1],P(20,25)[1],"20",**D)
    hdim(P(50,0)[0],P(65,0)[0],P(0,15)[1]+2,P(0,15)[1],P(65,15)[1],"15",**D)
    vdim(P(0,15)[1],P(0,0)[1],P(80,0)[0]+80,P(65,15)[0],P(80,0)[0],"15",**D)
    text(*P(20,35),"Ø8",17); text(*P(65,25),"Ø8",17)
    text(330,650,"Sketch1: 13 dimensions, 15 entities",18,GREY)
    caps(330,695,["Hard to read, hard to change, and one wrong","pick hides somewhere in the middle of it."])
    # right: 2x2 minis
    cells=[(DIV+30,130,"Sketch1  Extrude","2 dims"),(DIV+335,130,"Sketch2  Cut, step","2 dims"),
           (DIV+30,365,"Sketch3  Cut, notch","2 dims"),(DIV+335,365,"Sketch4  Cut, holes","3 dims")]
    s2=2.6
    for i,(cx,cy,lab,cnt) in enumerate(cells):
        text(cx+10,cy-4,lab,17,INK,anchor="start",weight="bold"); text(cx+285,cy-4,cnt,15,GREY,anchor="end")
        Q=mm(cx+55,cy+205,s2)
        prev=[(0,0),(80,0),(80,50),(0,50)] if i<2 else [(0,0),(80,0),(80,30),(50,30),(50,50),(0,50)] if i==2 else [(0,0),(35,0),(35,15),(45,15),(45,0),(80,0),(80,30),(50,30),(50,50),(0,50)]
        if i>0: poly([Q(*p) for p in prev],fill="#e6e9ee",w=1.4,c="#8a929e")
        d=dict(size=16)
        if i==0:
            spoly([Q(0,0),Q(80,0),Q(80,50),Q(0,50)]); origin(*Q(0,0),s=14)
            hdim(Q(0,0)[0],Q(80,0)[0],Q(0,50)[1]-22,Q(0,50)[1],Q(80,50)[1],"80",**d)
            vdim(Q(0,50)[1],Q(0,0)[1],Q(0,0)[0]-24,Q(0,50)[0],Q(0,0)[0],"50",**d)
        if i==1:
            spoly([Q(50,30),Q(92,30),Q(92,60),Q(50,60)])
            hdim(Q(50,0)[0],Q(80,0)[0],Q(0,60)[1]-14,Q(50,60)[1],Q(80,50)[1],"30",**d)
            vdim(Q(0,50)[1],Q(0,30)[1],Q(0,0)[0]-24,Q(0,50)[0],Q(50,30)[0],"20",**d)
        if i==2:
            spoly([Q(35,-10),Q(45,-10),Q(45,15),Q(35,15)]); cline(Q(40,-14)[0],Q(40,-14)[1],Q(40,54)[0],Q(40,54)[1])
            hdim(Q(35,0)[0],Q(45,0)[0],Q(0,50)[1]-14,Q(35,50)[1],Q(45,50)[1],"10",**d) if False else None
            text(Q(40,0)[0]-22,Q(0,-10)[1]+2,"10",16,anchor="end"); vdim(Q(0,15)[1],Q(0,0)[1],Q(80,0)[0]+18,Q(45,15)[0],Q(80,0)[0],"15",**d)
            rel(*Q(52,22),"SYM")
        if i==3:
            for hx,hy in ((20,25),(65,15)): scirc(*Q(hx,hy),4*s2)
            text(*Q(20,34),"Ø8",15); rel(*Q(72,22),"EQ")
            text(*Q(20,14),"20, 25",14,GREY); text(*Q(65,5),"15, 15",14,GREY)
    text(DIV+340,650,"Plus Chamfer1, 10 mm, as a feature",18,GREY)
    caps(DIV+340,695,["Each sketch is readable at a glance, and when one","breaks you know exactly which feature to open."])
    save("pm_simple_human")

# ------------------------------------------------------------------
def fig_simple_kernel():
    start(500); header("one change breaks a big sketch","one change breaks one small sketch")
    rowsA=[(0,"part","Bracket"),(1,"origin","Origin"),(1,"boss","Boss-Extrude1","err","red"),(2,"sketch","Sketch1","warn","red"),
           (1,"cut","Cut-Extrude1","err"),(1,"fillet","Fillet1","err"),(1,"mirror","Mirror1","err"),(1,"pattern","LPattern1","err")]
    rowsP=[(0,"part","Bracket"),(1,"origin","Origin"),(1,"boss","Boss-Extrude1"),(1,"cut","Cut-Extrude1"),
           (1,"cut","Cut-Extrude2","err","red"),(2,"sketch","Sketch3","warn","red"),(1,"fillet","Fillet1"),(1,"mirror","Mirror1")]
    tree(70,140,rowsA,w=250); tree(DIV+70,140,rowsP,w=250)
    # left: messy sketch with dangling items
    P=mm(360,360,2.6)
    C=[(0,0),(35,0),(35,15),(45,15),(45,0),(80,0),(80,30),(50,30),(50,50),(10,50),(0,40)]
    spoly([P(*p) for p in C],c=INK)
    DANG="#8a6d00"
    sl(*P(50,30),*P(80,30),c=DANG); sl(*P(35,0),*P(35,15),c=DANG)
    for hx,hy in ((20,25),(65,15)): scirc(*P(hx,hy),4*2.6)
    for x,y,t in ((22,56,"50"),(84,18,"30"),(28,8,"15"),):
        text(*P(x,y),t,17,DANG,bg="white")
    for x,y in ((80,30),(35,15)): redring(*P(x,y),11)
    text(465,P(0,0)[1]+40,"Which of 13 dimensions started it?",16,GREY,style="italic")
    caps(330,440,["One lost relation in a big sketch, and every feature","after it fails. The error list doesn't say where to start."])
    Q=mm(DIV+400,330,2.6)
    poly([Q(0,0),Q(35,0),Q(35,15),Q(45,15),Q(45,0),Q(80,0),Q(80,30),Q(50,30),Q(50,50),Q(0,50)],fill="#e6e9ee",w=1.4,c="#8a929e")
    spoly([Q(35,-10),Q(45,-10),Q(45,15),Q(35,15)],c=INK)
    sl(*Q(45,-10),*Q(45,15),c=DANG); text(*Q(58,4),"10",17,DANG,bg="white"); redring(*Q(45,2),11)
    text(DIV+505,Q(0,-10)[1]+40,"One sketch, one dimension to fix",16,GREY,style="italic")
    caps(1000,440,["The same change flags one small sketch. Open it,","fix one dimension, and everything after it rebuilds."])
    save("pm_simple_kernel")

# ------------------------------------------------------------------
def fig_sketch_priority():
    start(520,div=False)
    title("Define sketches in this order","the higher on the list, the less you have to dimension")
    cols=[(1,"Reference existing geometry","Convert Entities, linked values","0 new dimensions"),
          (2,"Add meaningful relations","horizontal, equal, symmetric, tangent","1 new dimension"),
          (3,"Add named parameters","values reused elsewhere","1 value, used everywhere"),
          (4,"Static dimensions last","values used only here","1 dimension, used once")]
    cw=1340/4
    for i,(n,t1,t2,cost) in enumerate(cols):
        x=i*cw; xc=x+cw/2
        if i: line(x,110,x,470,"#e2e4e8",1.2)
        text(x+28,140,str(n),40,INK,anchor="start",weight="bold")
        text(x+64,124,t1,17,INK,anchor="start",weight="bold"); text(x+64,146,t2,15,GREY,anchor="start")
        cy=300
        if n==1:
            poly([(xc-110,cy-90),(xc+110,cy-90),(xc+110,cy+90),(xc-110,cy+90)],fill="#e6e9ee",w=1.4,c="#8a929e")
            a(f'<circle cx="{xc}" cy="{cy}" r="55" fill="white" stroke="#8a929e" stroke-width="1.4"/>')
            scirc(xc,cy,55,c=INK,w=3); rel(xc+52,cy-56,"COIN")
            text(xc,cy+122,"circle converted from the bore edge",15,GREY)
        if n==2:
            o=(xc,cy); hw=65
            cline(xc-100,cy,xc+100,cy); cline(xc,cy-100,xc,cy+100)
            spoly([(xc-hw,cy-hw),(xc+hw,cy-hw),(xc+hw,cy+hw),(xc-hw,cy+hw)])
            origin(xc,cy,s=16)
            rel(xc,cy-hw-16,"H"); rel(xc+hw+16,cy,"V"); rel(xc-hw-16,cy+30,"EQ"); rel(xc+26,cy+hw+18,"MID")
            hdim(xc-hw,xc+hw,cy+hw+60,cy+hw,cy+hw,"20",size=20)
        if n==3:
            ow,oh,t=90,70,14
            spoly([(xc-ow,cy-oh),(xc-ow+t,cy-oh),(xc-ow+t,cy+oh-t),(xc+ow-t,cy+oh-t),(xc+ow-t,cy-oh),(xc+ow,cy-oh),(xc+ow,cy+oh),(xc-ow,cy+oh)])
            for x1,x2,yy in ((xc-ow,xc-ow+t,cy-oh-30),(xc+ow-t,xc+ow,cy-oh-30)):
                ext_v(x1,cy-oh,yy); ext_v(x2,cy-oh,yy); line(x1-24,yy,x2+24,yy,INK,1.2); arrow(x1,yy,0); arrow(x2,yy,math.pi)
            text(xc-ow+t/2,cy-oh-42,"Σ3",18,PURP,weight="bold"); text(xc+ow-t/2,cy-oh-42,"Σ3",18,PURP,weight="bold")
            vdim(cy+oh-t,cy+oh,xc+ow+24,xc+ow,xc+ow,"",small=True)
            text(xc+ow+38,cy+oh-2,"Σ3",18,PURP,anchor="start",weight="bold")
            a(f'<rect x="{xc-62}" y="{cy+100}" width="124" height="30" rx="4" fill="#f1ebf7" stroke="{PURP}" stroke-width="1.2"/>')
            text(xc,cy+121,'"Wall" = 3',17,PURP,weight="bold")
        if n==4:
            poly([(xc-110,cy-80),(xc+110,cy-80),(xc+110,cy+80),(xc-110,cy+80)],fill="#e6e9ee",w=1.4,c="#8a929e")
            spoly([(xc-110,cy-80),(xc-40,cy-80),(xc-110,cy-10)])
            rel(xc-40,cy-48,"COL") if False else None
            hdim(xc-110,xc-40,cy-122,cy-80,cy-80,"12",size=20)
            text(xc,cy+122,"a one-off corner cut",15,GREY)
        text(xc,452,cost,17,GRN if n<4 else INK,weight="bold")
    caps(670,500,["Each step down the list adds numbers you will have to keep track of later."])
    save("pm_sketch_priority")

# ------------------------------------------------------------------
def fig_equal_vs_repeat():
    start(500); header("the same size typed twice","one size and an Equal relation")
    s=4
    for side,X in (("a",150),("p",DIV+150)):
        P=mm(X,320,s)
        spoly([P(0,0),P(90,0),P(90,40),P(0,40)])
        origin(*P(0,0),s=18)
        for hx in (25,65): scirc(*P(hx,20),5*s)
        if side=="a":
            for hx in (25,65): text(P(hx,0)[0]+34,P(0,20)[1]-30,"Ø10",20,RED,anchor="start")
            caps(330,410,["Change one to 12 and the other stays 10. Nothing","tells you they were supposed to match."])
        else:
            text(P(25,0)[0]+34,P(0,20)[1]-30,"Ø10",20,INK,anchor="start")
            rel(P(65,0)[0]+34,P(0,20)[1]-34,"EQ")
            caps(1000,410,["One number to change. The Equal relation says","these holes match, and it keeps saying it."])
    save("pm_equal_vs_repeat")

# ------------------------------------------------------------------
def fig_overlap_combos():
    start(470,div=False)
    title("One sketch, seven possible solids","a square and a circle that overlap")
    BLU="#9bb6de"
    def shapes(cx,cy,k,sel=None,big=False):
        sq=(cx-60*k,cy-50*k,100*k,100*k); cc=(cx+40*k,cy,42*k)
        _id[0]+=1; i=_id[0]
        a(f'<defs><clipPath id="sq{i}"><rect x="{sq[0]}" y="{sq[1]}" width="{sq[2]}" height="{sq[3]}"/></clipPath>'
          f'<clipPath id="cc{i}"><circle cx="{cc[0]}" cy="{cc[1]}" r="{cc[2]}"/></clipPath>'
          f'<mask id="nsq{i}"><rect x="0" y="0" width="1340" height="600" fill="white"/><rect x="{sq[0]}" y="{sq[1]}" width="{sq[2]}" height="{sq[3]}" fill="black"/></mask>'
          f'<mask id="ncc{i}"><rect x="0" y="0" width="1340" height="600" fill="white"/><circle cx="{cc[0]}" cy="{cc[1]}" r="{cc[2]}" fill="black"/></mask></defs>')
        if sel:
            if "A" in sel: a(f'<rect x="{sq[0]}" y="{sq[1]}" width="{sq[2]}" height="{sq[3]}" fill="{BLU}" mask="url(#ncc{i})"/>')
            if "B" in sel: a(f'<circle cx="{cc[0]}" cy="{cc[1]}" r="{cc[2]}" fill="{BLU}" clip-path="url(#sq{i})"/>')
            if "C" in sel: a(f'<circle cx="{cc[0]}" cy="{cc[1]}" r="{cc[2]}" fill="{BLU}" mask="url(#nsq{i})"/>')
        w=2.6 if big else 1.8
        a(f'<rect x="{sq[0]}" y="{sq[1]}" width="{sq[2]}" height="{sq[3]}" fill="none" stroke="{INK}" stroke-width="{w}"/>')
        a(f'<circle cx="{cc[0]}" cy="{cc[1]}" r="{cc[2]}" fill="none" stroke="{INK}" stroke-width="{w}"/>')
        if big:
            text(cx-32*k,cy+8,"A",24,GREY,weight="bold"); text(cx+19*k,cy+8,"B",24,GREY,weight="bold"); text(cx+62*k,cy+8,"C",24,GREY,weight="bold")
    shapes(170,230,1.45,big=True)
    text(170,360,"3 regions",19,GREY)
    combos=["A","B","C","AB","BC","AC","ABC"]
    x0=480; dx=124
    for i,c in enumerate(combos):
        xc=x0+i*dx
        shapes(xc,230,0.9,sel=c)
        text(xc,320,"+".join(c),18,INK,weight="bold")
        if c=="AC": text(xc,342,"two separate bodies",13,GREY)
    line(410,130,410,370,"#e2e4e8",1.2)
    caps(670,410,["Which one did you mean? Edit the sketch later and the regions renumber,","so the feature can grab a different one or lose its selection completely."])
    save("pm_overlap_combos")

# ------------------------------------------------------------------
def fig_dimension_function():
    start(850); header("holes located from the nearest edge","hole spacing dimensioned directly")
    s=4
    for side,X in (("a",90),("p",DIV+90)):
        for row,(Wd,y0,lab) in enumerate(((60,340,"As modeled"),(80,630,"Width changed to 80"))):
            P=mm(X+40,y0,s)
            text(X-30,y0-215,lab,17,GREY,anchor="start",weight="bold")
            spoly([P(0,0),P(Wd,0),P(Wd,30),P(0,30)])
            origin(*P(0,0),s=16)
            h1=10; h2=(Wd-10) if side=="a" else 50
            for hx in (h1,h2): scirc(*P(hx,15),3*s)
            # mating part bolt pattern (40 apart)
            for mx in (10,50):
                a(f'<circle cx="{P(mx,15)[0]}" cy="{P(mx,15)[1]}" r="{3*s+7}" fill="none" stroke="#9aa0a6" stroke-width="1.6" stroke-dasharray="5 4"/>')
            hdim(P(0,0)[0],P(Wd,0)[0],P(0,30)[1]-45,P(0,30)[1],P(Wd,30)[1],str(Wd),size=20)
            if side=="a":
                hdim(P(0,0)[0],P(h1,0)[0],P(0,0)[1]+40,P(0,0)[1],P(h1,15)[1]+12,"10",size=20)
                hdim(P(h2,0)[0],P(Wd,0)[0],P(0,0)[1]+40,P(h2,15)[1]+12,P(0,0)[1],"10",size=20)
                if row==1:
                    redring(*P(h2,15),22,3)
            else:
                hdim(P(0,0)[0],P(h1,0)[0],P(0,0)[1]+40,P(0,0)[1],P(h1,15)[1]+12,"10",size=20)
                hdim(P(h1,0)[0],P(h2,0)[0],P(0,0)[1]+40,P(h1,15)[1]+12,P(h2,15)[1]+12,"40",size=20,c=GRN if row==0 else INK)
    text(620,290,"dashed: the mating part's",14,GREY,anchor="end"); text(620,308,"bolts, 40 apart",14,GREY,anchor="end")
    caps(330,765,["The plate grows and the second hole follows the edge.","The spacing is now 60 and the bolts no longer fit."])
    caps(1000,765,["The 40 the bolts depend on is a real dimension,","so the holes still line up at any plate width."])
    save("pm_dimension_function")

# ------------------------------------------------------------------
def fig_link_values():
    start(560); header("the same wall thickness typed three times","one global variable drives every wall")
    s=4.4
    for side,X in (("a",165),("p",DIV+165)):
        P=mm(X,420,s); tr=4 if side=="a" else 3; t=3
        C=[(0,0),(60,0),(60,40),(60-tr,40),(60-tr,t),(t,t),(t,40),(0,40)]
        spoly([P(*p) for p in C]); origin(*P(0,0),s=18)
        lab=(lambda v,c: (v,c))
        if side=="a":
            vals=[("3",INK),("4",RED),("3",INK)]
        else:
            vals=[("Σ3",PURP),("Σ3",PURP),("Σ3",PURP)]
        # left wall
        y=P(0,40)[1]-34
        for i,(x1,x2) in enumerate(((0,t),(60-tr,60))):
            X1,X2=P(x1,0)[0],P(x2,0)[0]
            ext_v(X1,P(0,40)[1],y); ext_v(X2,P(0,40)[1],y); line(X1-24,y,X2+24,y,INK,1.2); arrow(X1,y,0); arrow(X2,y,math.pi)
            v,c=vals[0 if i==0 else 1]; text((X1+X2)/2,y-14,v,20,c,weight="bold" if c==PURP else "normal")
        # base
        Y1,Y2=P(0,t)[1],P(0,0)[1]; xd=P(60,0)[0]+40
        ext_h(Y1,P(60-tr,t)[0],xd); ext_h(Y2,P(60,0)[0],xd); line(xd,Y1-24,xd,Y2+24,INK,1.2); arrow(xd,Y1,math.pi/2); arrow(xd,Y2,-math.pi/2)
        v,c=vals[2]; text(xd+12,(Y1+Y2)/2+7,v,20,c,anchor="start",weight="bold" if c==PURP else "normal")
        if side=="a":
            redring(P(60-tr/2,20)[0],P(0,20)[1],20,3)
            caps(330,490,["Three numbers that mean the same thing. Change","one and the walls quietly stop matching."])
        else:
            a(f'<rect x="{DIV+40}" y="{110}" width="190" height="62" rx="4" fill="#f1ebf7" stroke="{PURP}" stroke-width="1.2"/>')
            text(DIV+52,134,"Global Variables",14,PURP,anchor="start")
            text(DIV+52,160,'"Wall" = 3',19,PURP,anchor="start",weight="bold")
            caps(1000,490,["Change Wall once and every wall follows. The Σ","marks each dimension driven by the variable."])
    save("pm_link_values")

# ------------------------------------------------------------------
def union(shapes_fill):
    """shapes: list of svg element strings without fill/stroke; draws a clean union with outline."""
    for sh in shapes_fill: a(sh.replace("/>",f' fill="none" stroke="{INK}" stroke-width="6.4" stroke-linejoin="miter"/>'))
    for sh in shapes_fill: a(sh.replace("/>",f' fill="{FILL}" stroke="none"/>'))

def fig_overshoot_boss():
    start(740); header("post stops exactly at the tube","post runs into the tube")
    s=3.2
    for side,X in (("a",330),("p",DIV+330)):
        for row,(D,y0,lab) in enumerate(((40,300,"As modeled, tube Ø40"),(30,560,"Tube changed to Ø30"))):
            text(X-260,y0-170,lab,17,GREY,anchor="start",weight="bold")
            r=D/2*s; cy=y0
            top40=y0-20*s  # top of the original Ø40 tube, where the avoid post stops
            pbot=top40 if side=="a" else cy
            ptop=y0-60*s
            el=[f'<circle cx="{X}" cy="{cy}" r="{r}"/>', f'<rect x="{X-8*s}" y="{ptop}" width="{16*s}" height="{pbot-ptop}"/>']
            union(el)
            # sketch plane line at the top
            line(X-60,ptop,X+60,ptop,"#9aa0a6",1.2,"8 5")
            if side=="a" and row==1:
                a(f'<rect x="{X-8*s}" y="{pbot}" width="{16*s}" height="{cy-r-pbot}" fill="{RED}" opacity="0.18"/>')
                redring(X,(pbot+cy-r)/2,26,3)
                text(X+60,(pbot+cy-r)/2+6,"gap",18,RED,anchor="start")
            if side=="a" and row==0:
                redring(X,pbot,14,2.5)
            if side=="p":
                line(X-r-20,cy,X+r+20,cy,INK,1,"18 5 5 5")
                text(X+r+18,cy+6,"ends at the axis",15,GREY,anchor="start") if row==0 else None
    caps(330,665,["The faces only touch along a line, so the solid is","fragile. Shrink the tube and the post floats away."])
    caps(1000,665,["The post overlaps well into the tube, so it merges","cleanly at Ø40, Ø30, or any size in between."])
    save("pm_overshoot_boss")

def fig_overshoot_cut():
    start(800); header("cut drawn exactly to the edges","cut drawn past the edges")
    s=3.4
    for side,X in (("a",150),("p",DIV+150)):
        for row,(Wd,y0,lab) in enumerate(((60,330,"As modeled"),(70,600,"Block widened to 70"))):
            text(X-80,y0-200,lab,17,GREY,anchor="start",weight="bold")
            P=mm(X,y0,s)
            # cut tool: avoid = x from 40 to 60 fixed (static), y 25..40 ; preferred = from Wd-20 to Wd+10, 25..50
            if side=="a": cx0,cx1,cy1=40,60,40
            else: cx0,cx1,cy1=Wd-20,Wd+10,50
            # resulting part
            res=[(0,0),(Wd,0),(Wd,25),(min(cx1,Wd),25)] if cx1>=Wd else [(0,0),(Wd,0),(Wd,40),(cx1,40),(cx1,25)]
            if cx1>=Wd: res=[(0,0),(Wd,0),(Wd,25),(cx0,25),(cx0,40),(0,40)]
            else: res=[(0,0),(Wd,0),(Wd,40),(cx1,40),(cx1,25),(cx0,25),(cx0,40),(0,40)]
            poly([P(*p) for p in res])
            # tool
            tool=[P(cx0,25),P(cx1,25),P(cx1,cy1),P(cx0,cy1)]
            poly(tool,fill=RED,w=1.6,c=RED,op=None) if False else None
            a(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in tool)}" fill="{RED}" fill-opacity="0.22" stroke="{RED}" stroke-width="1.8"/>')
            hdim(P(0,0)[0],P(Wd,0)[0],P(0,0)[1]+45,P(0,0)[1],P(Wd,0)[1],str(Wd),size=20)
            if side=="a":
                hdim(P(0,0)[0],P(40,0)[0],P(0,40)[1]-40,P(0,40)[1],P(40,40)[1],"40",size=20)
                if row==1: redring(P(65,0)[0],P(0,32)[1],30,3); text(P(70,0)[0]+44,P(0,32)[1]+6,"leftover block",17,RED,anchor="start")
            else:
                x2=P(Wd,0)[0]; hdim(P(Wd-20,0)[0],x2,P(0,50)[1]-30,P(Wd-20,50)[1],P(Wd,40)[1],"20",size=20)
    caps(330,725,["The cut was drawn to the old corner. Widen the","block and a 10 mm chunk is left standing."])
    caps(1000,725,["The cut is 20 from the right edge and runs past","the part, so it always clears the corner."])
    save("pm_overshoot_cut")

# ------------------------------------------------------------------
def fig_edit_original():
    start(560); header("a patch on top of the hole","the hole's own size edited")
    rA=[(0,"part","Bushing Block"),(1,"boss","Boss-Extrude1"),(1,"cut","Cut-Extrude1"),(1,"fillet","Fillet1"),(1,"move","Move Face1",None,"red")]
    rP=[(0,"part","Bushing Block"),(1,"boss","Boss-Extrude1"),(1,"cut","Cut-Extrude1",None,"green"),(1,"fillet","Fillet1")]
    tree(70,150,rA,w=260); tree(DIV+70,150,rP,w=260)
    # left: hole sketch shows 8, Move Face offset 0.05
    cx,cy=480,250
    a(f'<circle cx="{cx}" cy="{cy}" r="60" fill="white" stroke="{INK}" stroke-width="2.6"/>'); plus(cx,cy)
    a(f'<circle cx="{cx}" cy="{cy}" r="66" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 4"/>')
    text(cx,cy-90,"Sketch says Ø8",17,INK)
    a(f'<rect x="{cx-95}" y="{cy+88}" width="190" height="58" rx="4" fill="#f7f8fa" stroke="#c4c9d0" stroke-width="1.2"/>')
    text(cx,cy+111,"Move Face1",15,INK,weight="bold"); text(cx,cy+134,"Offset 0.05 (radius)",15,RED)
    caps(330,465,["The real size lives in two features. The next person","edits the Ø8 and the 0.05 offset stacks on top."])
    cx=DIV+480
    a(f'<circle cx="{cx}" cy="{cy}" r="62" fill="white" stroke="{INK}" stroke-width="2.6"/>'); plus(cx,cy)
    t=math.radians(-40); tx,ty=cx+62*math.cos(t),cy+62*math.sin(t); ex,ey=tx+55,ty-50
    line(cx-62*math.cos(t),cy-62*math.sin(t),ex,ey,INK,1.2); arrow(tx,ty,t,INK); arrow(cx-62*math.cos(t),cy-62*math.sin(t),t+math.pi)
    line(ex,ey,ex+14,ey,INK,1.2); text(ex+20,ey+8,"Ø8.1",22,anchor="start")
    a(f'<rect x="{cx-95}" y="{cy+88}" width="190" height="58" rx="4" fill="#f7f8fa" stroke="#c4c9d0" stroke-width="1.2"/>')
    text(cx,cy+111,"Modify",15,INK,weight="bold"); text(cx,cy+134,"= 8 + 0.1",17,GRN,weight="bold")
    caps(1000,465,["One feature, one size, and the 0.1 clearance is","written into the value where anyone can see it."])
    save("pm_edit_original")

# ------------------------------------------------------------------
def fig_flex_test():
    start(590,div=False)
    title("Flex test","change a key value a lot and watch what the model does")
    s=2.5; cols=[(30,"50%  (30 wide)"),(60,"100%  (60 wide)"),(120,"200%  (120 wide)")]
    xs=[420,640,960]
    for (Wd,lab),xc in zip(cols,xs): text(xc,150,lab,18,INK,weight="bold")
    for r,(y0,side) in enumerate(((265,"a"),(430,"p"))):
        if side=="a":
            line(52,y0-58,76,y0-34,RED,5); line(76,y0-58,52,y0-34,RED,5); text(92,y0-36,"AVOID",24,RED,anchor="start",weight="bold")
            text(52,y0-6,"hole located 30 from",16,GREY,anchor="start"); text(52,y0+16,"the left edge",16,GREY,anchor="start")
        else:
            a(f'<polyline points="52,{y0-46} 62,{y0-34} 82,{y0-60}" fill="none" stroke="{GRN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
            text(92,y0-36,"PREFERRED",24,GRN,anchor="start",weight="bold")
            text(52,y0-6,"hole on the midpoint",16,GREY,anchor="start"); text(52,y0+16,"of the plate",16,GREY,anchor="start")
        for (Wd,lab),xc in zip(cols,xs):
            P=mm(xc-Wd*s/2,y0+40,s)
            hx=30 if side=="a" else Wd/2
            _id[0]+=1; cid=f"fx{_id[0]}"
            a(f'<clipPath id="{cid}"><rect x="{P(0,0)[0]}" y="{P(0,30)[1]}" width="{Wd*s}" height="{30*s}"/></clipPath>')
            a(f'<rect x="{P(0,0)[0]}" y="{P(0,30)[1]}" width="{Wd*s}" height="{30*s}" fill="{FILL}" stroke="{INK}" stroke-width="3.2"/>')
            a(f'<g clip-path="url(#{cid})"><circle cx="{P(hx,15)[0]}" cy="{P(0,15)[1]}" r="{6*s}" fill="white" stroke="{INK}" stroke-width="2.6"/></g>')
            a(f'<rect x="{P(0,0)[0]}" y="{P(0,30)[1]}" width="{Wd*s}" height="{30*s}" fill="none" stroke="{INK}" stroke-width="3.2"/>')
            if side=="a" and Wd!=60: redring(P(hx,15)[0],P(0,15)[1],6*s+10,3)
            if side=="p": cline(P(Wd/2,0)[0],P(0,30)[1]-14,P(Wd/2,0)[0],P(0,0)[1]+14)
    caps(670,550,["The avoid model rebuilds without an error at every size, but it is only right at 60. A flex test shows it in seconds."])
    save("pm_flex_test")

if __name__=="__main__":
    import sys
    for f in sys.argv[1:] or [n for n in dir() if n.startswith("fig_")]:
        globals()[f]()

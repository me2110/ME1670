# Superseded by pm_figs_d.py for: feature_mirror, simple_human, simple_kernel, overlap_combos, dimension_function, overshoot_boss, overshoot_cut, edit_original. Run figs_d last.
from sklib import *
import math

def adim(p1,p2,off,label,c=INK,size=22,tside=1):
    """Aligned dimension between p1 and p2 offset perpendicular by off (px). Text horizontal."""
    (x1,y1),(x2,y2)=p1,p2
    dx,dy=x2-x1,y2-y1; Lg=math.hypot(dx,dy); ux,uy=dx/Lg,dy/Lg; nx,ny=-uy,ux
    s=1 if off>0 else -1
    a1=(x1+nx*off,y1+ny*off); a2=(x2+nx*off,y2+ny*off)
    line(x1+nx*6*s,y1+ny*6*s,a1[0]+nx*9*s,a1[1]+ny*9*s,c,1.2)
    line(x2+nx*6*s,y2+ny*6*s,a2[0]+nx*9*s,a2[1]+ny*9*s,c,1.2)
    line(*a1,*a2,c,1.2)
    ang=math.atan2(uy,ux); arrow(*a1,ang+math.pi,c); arrow(*a2,ang,c)
    text((a1[0]+a2[0])/2,(a1[1]+a2[1])/2+size/3,label,size,c,bg="white")

def rot(p,c,ang):
    x,y=p[0]-c[0],p[1]-c[1]; ca,sa=math.cos(ang),math.sin(ang)
    return (c[0]+x*ca-y*sa, c[1]+x*sa+y*ca)

# ------------------------------------------------------------------
def fig_origin_symmetry():
    start(615); header("origin at a corner","origin at the center")
    s=5; w,h=60*s,30*s; r=4*s
    for side,X in (("a",180),("p",DIV+180)):
        x0,y0=X,180
        cy=y0+h/2
        hx=(x0+10*s,x0+50*s)
        if side=="p":
            cxm=x0+w/2
            cline(cxm,y0-40,cxm,y0+h+40); cline(x0-40,cy,x0+w+40,cy)
        spoly([(x0,y0),(x0+w,y0),(x0+w,y0+h),(x0,y0+h)])
        for hxx in hx: scirc(hxx,cy,r)
        if side=="a":
            origin(x0,y0+h)
            hdim(x0,x0+w,y0-55,y0,y0,"60")
            vdim(y0,y0+h,x0-55,x0,x0,"30")
            hdim(x0,hx[0],y0+h+60,y0+h,cy+r,"10",c=RED)
            hdim(x0,hx[1],y0+h+110,y0+h,cy+r,"50",c=RED)
            vdim(cy,y0+h,x0+w+55,hx[1]+r,x0+w,"15",small=True)
            rel(hx[1]+r+18,cy-r-14,"EQ")
            text(hx[0],cy-r-16,"Ø8",20)
            status(330,y0+h+165,"Fully Defined")
            caps(330,y0+h+215,["Change 60 to 80 and the holes stay at 10 and 50.","The part quietly stops being symmetric."])
        else:
            origin(cxm,cy,s=22)
            hdim(x0,x0+w,y0-55,y0,y0,"60")
            vdim(y0,y0+h,x0-55,x0,x0,"30")
            hdim(hx[0],hx[1],y0+h+60,cy+r,cy+r,"40")
            rel(cxm+16,y0-16,"MID"); rel(x0-16,cy-18,"MID"); rel(cxm+18,cy+22,"SYM")
            rel(hx[1]+r+18,cy-r-14,"EQ")
            text(hx[0],cy-r-16,"Ø8",20)
            status(1000,y0+h+165,"Fully Defined")
            caps(1000,y0+h+215,["Symmetry is built in. The holes stay centered at","any width, and it takes two fewer dimensions."])
    save("pm_origin_symmetry")

# ------------------------------------------------------------------
def ear_path(cx,cy,s,full=True,inner=None):
    """Plate 80x50 with R12 ears on the centerline. Returns SVG path d. mm->px via s, origin at cx,cy (y down)."""
    P=lambda x,y:(cx+x*s,cy-y*s)
    def f(p): return f"{p[0]:.1f},{p[1]:.1f}"
    R=12*s
    if full:
        d=(f"M{f(P(-40,-25))} L{f(P(40,-25))} L{f(P(40,-12))} L{f(P(52,-12))} "
           f"A{R},{R} 0 0 0 {f(P(52,12))} L{f(P(40,12))} L{f(P(40,25))} L{f(P(-40,25))} "
           f"L{f(P(-40,12))} L{f(P(-52,12))} A{R},{R} 0 0 0 {f(P(-52,-12))} L{f(P(-40,-12))} Z")
    return d
def fig_feature_mirror():
    start(600); header("both ears in one sketch","one ear, then a Mirror feature")
    s=3.4; R=12*s
    for side,cx in (("a",330),("p",DIV+340)):
        cy=290
        P=lambda x,y:(cx+x*s,cy-y*s)
        if side=="a":
            cline(cx,cy-25*s-35,cx,cy+25*s+35)
            a(f'<path d="{ear_path(cx,cy,s)}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
            for x,y in ((-40,-25),(40,-25),(40,-12),(52,-12),(52,12),(40,12),(40,25),(-40,25),(-40,12),(-52,12),(-52,-12),(-40,-12)): dot(*P(x,y))
            for hx in (-52,52): scirc(*P(hx,0),5*s)
            origin(cx,cy,s=20)
            hdim(*[P(-40,0)[0],P(40,0)[0]],P(0,25)[1]-50,P(0,25)[1],P(0,25)[1],"80",size=22)
            hdim(P(-52,0)[0],P(52,0)[0],P(0,-25)[1]+55,P(0,-25)[1]+0,P(0,-25)[1]+0,"104",size=22)
            vdim(P(0,25)[1],P(0,-25)[1],P(-64,0)[0]-50,P(-40,0)[0],P(-40,0)[0],"50",size=22)
            vdim(P(0,12)[1],P(0,-12)[1],P(52,0)[0]+R+42,P(52,0)[0],P(52,0)[0],"24",size=22)
            text(P(-52,0)[0],P(0,12)[1]-14,"Ø10",19)
            for (x,y,k) in ((46,-31,"SYM"),(-46,-31,"SYM"),(30,6,"SYM"),(-58,-18,"EQ"),(58,-18,"EQ"),(-30,6,"SYM")): rel(*P(x,y),k)
            text(330,cy+25*s+110,"One sketch: 14 entities, 6 dimensions, 6 relations",18,GREY)
            caps(330,cy+25*s+150,["Every change has to keep both sides in step. One","missed relation and the ears quietly stop matching."])
        else:
            # existing plate (earlier feature) as filled solid face
            poly([P(-40,25),P(40,25),P(40,-25),P(-40,-25)],fill="#e6e9ee",w=1.6,c="#8a929e")
            # mirrored ear ghost
            a(f'<path d="M{P(-30,12)[0]},{P(-30,12)[1]} L{P(-52,12)[0]},{P(-52,12)[1]} A{R},{R} 0 0 0 {P(-52,-12)[0]},{P(-52,-12)[1]} L{P(-30,-12)[0]},{P(-30,-12)[1]}" fill="none" stroke="#9aa0a6" stroke-width="2" stroke-dasharray="7 5"/>')
            a(f'<circle cx="{P(-52,0)[0]}" cy="{P(-52,0)[1]}" r="{5*s}" fill="none" stroke="#9aa0a6" stroke-width="2" stroke-dasharray="6 4"/>')
            text(P(-52,0)[0],P(0,-12)[1]+30,"Mirror1",18,GREY)
            cline(cx,cy-25*s-35,cx,cy+25*s+35)
            # ear sketch, overlapping into the plate
            a(f'<path d="M{P(30,12)[0]},{P(30,12)[1]} L{P(52,12)[0]},{P(52,12)[1]} A{R},{R} 0 0 1 {P(52,-12)[0]},{P(52,-12)[1]} L{P(30,-12)[0]},{P(30,-12)[1]} Z" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
            for x,y in ((30,12),(52,12),(52,-12),(30,-12)): dot(*P(x,y))
            scirc(*P(52,0),5*s)
            origin(cx,cy,s=20)
            hdim(cx,P(52,0)[0],P(0,25)[1]-50,cy-30,P(0,12)[1]-R-6,"52",size=22)
            vdim(P(0,12)[1],P(0,-12)[1],P(52,0)[0]+R+42,P(52,0)[0],P(52,0)[0],"24",size=22)
            text(P(52,0)[0],P(0,12)[1]-14,"Ø10",19)
            rel(*P(58,-16),"CONC")
            text(1000,cy+25*s+110,"One sketch: 5 entities, 3 dimensions. Then Mirror1.",18,GREY)
            caps(1000,cy+25*s+150,["Edit the one ear and Mirror1 copies it exactly.","The sketch stays small and the symmetry can't drift."])
    save("pm_feature_mirror")

# ------------------------------------------------------------------
def fig_fully_define_origin():
    start(600); header("defined only relative to itself","tied to the origin")
    s=5; w,h=40*s,20*s; ang=math.radians(-25)
    for side,X in (("a",0),("p",DIV)):
        if side=="a":
            c0=(X+270,330)
        else:
            c0=(X+250,350)
        base=[(0,0),(w,0),(w,-h),(0,-h)]
        pts=[rot((c0[0]+p[0],c0[1]+p[1]),c0,ang) for p in base]
        if side=="a":
            # ghosts
            for dx,dy,da in ((-110,-60,0),(70,90,math.radians(25))):
                gp=[rot((c0[0]+p[0],c0[1]+p[1]),c0,ang+da) for p in base]
                gp=[(x+dx,y+dy) for x,y in gp]
                spoly(gp,c="#9bb6de",w=2,dots=False)
            # motion arrows
            line(c0[0]-20,c0[1]-20,c0[0]-90,c0[1]-60,"#9bb6de",2); arrow(c0[0]-95,c0[1]-63,math.atan2(-43,-75),"#9bb6de")
            a(f'<path d="M{pts[1][0]+20:.1f},{pts[1][1]+30:.1f} A90,90 0 0 1 {pts[1][0]-30:.1f},{pts[1][1]+95:.1f}" fill="none" stroke="#9bb6de" stroke-width="2"/>')
            arrow(pts[1][0]-34,pts[1][1]+97,math.radians(165),"#9bb6de")
            spoly(pts,c=BLUE)
            adim(pts[3],pts[2],-46,"40")
            adim(pts[1],pts[2],46,"20")
            for i in (0,1,2):
                q=pts[i]; rel(q[0]+(14 if i!=0 else -14),q[1]+20,"PERP")
            origin(150,470)
            status(330,520,"Under Defined")
            caps(330,560,["Every size is set, but the whole sketch can still","slide and spin. It stays blue."])
        else:
            spoly(pts)
            origin(*c0,s=24)
            rel(c0[0]-20,c0[1]+20,"COIN")
            adim(pts[3],pts[2],-46,"40")
            adim(pts[1],pts[2],46,"20")
            for i in (1,2):
                q=pts[i]; rel(q[0]+14,q[1]+20,"PERP")
            # angle dim
            cline(c0[0],c0[1],c0[0]+260,c0[1])
            r_=150; a0=0; a1=ang
            p0=(c0[0]+r_,c0[1]); p1=(c0[0]+r_*math.cos(a1),c0[1]+r_*math.sin(a1))
            a(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r_},{r_} 0 0 0 {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
            arrow(*p0,math.pi/2,INK); arrow(*p1,a1-math.pi/2,INK)
            am=a1/2; text(c0[0]+(r_+30)*math.cos(am),c0[1]+(r_+30)*math.sin(am)+8,"25°",22,bg="white")
            status(1000,520,"Fully Defined")
            caps(1000,560,["A corner on the origin and one angle finish the job.","Now nothing moves unless you change a number."])
    save("pm_fully_define_origin")

# ------------------------------------------------------------------
def fig_smart_dimension():
    start(560); header("size typed in the PropertyManager","size set by a Smart Dimension")
    # left: PM mock
    px,py=50,110
    a(f'<rect x="{px}" y="{py}" width="250" height="250" rx="4" fill="#f7f8fa" stroke="#c4c9d0" stroke-width="1.2"/>')
    text(px+14,py+30,"Circle",19,INK,anchor="start",weight="bold")
    line(px,py+44,px+250,py+44,"#c4c9d0",1)
    text(px+14,py+72,"Parameters",17,INK,anchor="start",weight="bold")
    for i,(lab,val) in enumerate((("Cx","0.00"),("Cy","0.00"),("R","10.00"))):
        yy=py+108+i*44
        text(px+24,yy+6,lab,17,GREY,anchor="start")
        a(f'<rect x="{px+70}" y="{yy-14}" width="150" height="30" rx="2" fill="white" stroke="#aab0b8" stroke-width="1"/>')
        text(px+80,yy+7,val,17,INK,anchor="start")
    a(f'<rect x="{px+64}" y="{py+108+88-20}" width="162" height="42" rx="6" fill="none" stroke="{RED}" stroke-width="3"/>')
    cx,cy,r=470,240,70
    scirc(cx,cy,r,c=BLUE); origin(cx,cy,s=20)
    text(cx,cy+r+40,"(no dimension shown)",17,GREY,style="italic")
    status(330,415,"Under Defined")
    caps(330,465,["The size is set once and drives nothing. There is","no dimension to edit, and the sketch stays blue."])
    # right
    cx,cy=DIV+330,240
    scirc(cx,cy,r); origin(cx,cy,s=20)
    t=math.radians(-40); tx,ty=cx+r*math.cos(t),cy+r*math.sin(t)
    ex,ey=tx+70,ty-60
    line(cx-r*math.cos(t),cy-r*math.sin(t),ex,ey,INK,1.2); arrow(tx,ty,t,INK); arrow(cx-r*math.cos(t),cy-r*math.sin(t),t+math.pi,INK)
    line(ex,ey,ex+16,ey,INK,1.2); text(ex+22,ey+8,"Ø20",24,anchor="start")
    status(1000,415,"Fully Defined")
    caps(1000,465,["A real parameter. Double-click 20 any time to change","it, and other features can link to it."])
    save("pm_smart_dimension")

# ------------------------------------------------------------------
def fig_dim_meaning():
    start(600); header("dimensioned just to turn black","every dimension means something")
    s=5; w,h=60*s,40*s
    for side,X in (("a",170),("p",DIV+190)):
        x0,y0=X,170; ox,oy=x0,y0+h
        spoly([(x0,y0),(x0+w,y0),(x0+w,y0+h),(x0,y0+h)])
        hx,hy=ox+20*s,oy-15*s
        scirc(hx,hy,5*s); origin(ox,oy,s=22)
        hdim(x0,x0+w,y0-50,y0,y0,"60"); vdim(y0,y0+h,x0-50,x0,x0,"40")
        if side=="a":
            cline(ox,oy,hx,hy,c="#9aa0a6")
            # aligned 25 along the construction line, angle 37
            adim((ox,oy),(hx,hy),-0.01+0,"",c=RED) if False else None
            text((ox+hx)/2-8,(oy+hy)/2-14,"25",22,RED,bg="white")
            r_=60; a1=math.atan2(hy-oy,hx-ox)
            p0=(ox+r_,oy); p1=(ox+r_*math.cos(a1),oy+r_*math.sin(a1))
            a(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r_},{r_} 0 0 0 {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{RED}" stroke-width="1.2"/>')
            arrow(*p0,math.pi/2,RED,L=11,hw=4); arrow(*p1,a1-math.pi/2,RED,L=11,hw=4)
            text(ox+r_+32,oy-10,"37°",20,RED,bg="white")
            text(hx+44,hy-24,"Ø10",20)
            status(330,y0+h+110,"Fully Defined")
            caps(330,y0+h+160,["Black, but what does 25 at 37° mean? Raising the","hole 5 mm takes trigonometry and changes both numbers."])
        else:
            hdim(ox,hx,oy+55,oy,hy+5*s,"20")
            vdim(hy,oy,x0+w+55,hx+5*s,x0+w,"15",small=True)
            text(hx+44,hy-24,"Ø10",20)
            status(1000,y0+h+110,"Fully Defined")
            caps(1000,y0+h+160,["How far from the edge? How high? Each number","answers one question, and changing it moves one thing."])
    save("pm_dim_meaning")

if __name__=="__main__":
    import sys
    for f in sys.argv[1:] or [n for n in dir() if n.startswith("fig_")]:
        globals()[f]()

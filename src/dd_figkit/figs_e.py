"""New Part Dos and Don'ts figures (Nov 28, 2026): draw wonky, drag the blue line, rollback bar.
Mouse action markers (green drag arrows, purple pills) are added afterwards by figs_e_markers.py with tut_markers.mark().
Run: python3 figs_e.py && python3 figs_e_markers.py"""
import os; os.environ.setdefault("FONTCONFIG_FILE", os.path.expanduser("~/fonts.conf"))
from sklib import *
from sklib import _icon
import me1670_figlib as L
def mm(x0,y0,s): return lambda x,y:(x0+x*s,y0-y*s)

def angdim(cx,cy,d0,d1,r,label,c=INK,size=20,lab_r=None):
    """Angle dimension arc at (cx,cy) from screen direction d0 to d1 (unit-ish vectors), label at the bisector."""
    a0=math.atan2(d0[1],d0[0]); a1=math.atan2(d1[1],d1[0])
    p0=(cx+r*math.cos(a0),cy+r*math.sin(a0)); p1=(cx+r*math.cos(a1),cy+r*math.sin(a1))
    sweep=1 if ((a1-a0)%(2*math.pi))<math.pi else 0
    a(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 0 {sweep} {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{c}" stroke-width="1.2"/>')
    t0=a0+(math.pi/2 if sweep else -math.pi/2); t1=a1-(math.pi/2 if sweep else -math.pi/2)
    arrow(*p0,t0+math.pi,c,L=12,hw=4); arrow(*p1,t1+math.pi,c,L=12,hw=4)
    am=a0+((a1-a0)%(2*math.pi))/2 if sweep else a0-((a0-a1)%(2*math.pi))/2
    rr=lab_r or r+26
    text(cx+rr*math.cos(am),cy+rr*math.sin(am)+size/3,label,size,c,bg="white")

# ------------------------------------------------------------------ draw wonky
def fig_draw_wonky():
    start(640); header("sketched to look right","drawn wonky on purpose")
    s=4.0; Pm=mm(200,360,s)
    # avoid: right side drawn almost vertical, SolidWorks added Vertical on its own
    q=[Pm(0,0),Pm(60,0),Pm(60,30),Pm(0,30)]
    sl(*q[0],*q[1]); sl(*q[3],*q[0]); sl(*q[2],*q[3]); sl(*q[1],*q[2],c=RED)
    origin(*q[0],s=20)
    rel(*Pm(30,-5),"H"); rel(*Pm(5,15),"V"); rel(*Pm(30,35),"H")
    rel(Pm(60,0)[0]+18,Pm(0,18)[1],"V"); redring(Pm(60,0)[0]+18,Pm(0,18)[1],19,3)
    text(Pm(60,0)[0]+44,Pm(0,22)[1],"Vertical, added",15,RED,anchor="start")
    text(Pm(60,0)[0]+44,Pm(0,22)[1]+20,"automatically",15,RED,anchor="start")
    angdim(*q[1],(-1,0),(0,-1),46,"80°",c=RED,lab_r=72)
    hdim(q[0][0],q[1][0],q[0][1]+52,q[0][1],q[1][1],"60",size=20)
    vdim(q[3][1],q[0][1],q[0][0]-48,q[3][0],q[0][0],"30",size=20)
    status(330,470,"Over Defined")
    caps(330,540,["It looked right, so a nearly vertical side snapped Vertical.","The 80° the design needs now conflicts, and nothing says why."])
    # preferred 1: obviously wrong shape, all blue
    text(DIV+40,150,"1. Draw it clearly wrong",17,INK,anchor="start",weight="bold")
    text(DIV+40,172,"no snaps, no accidental relations",15,GREY,anchor="start")
    k=2.6; Qm=mm(DIV+70,380,k)
    w=[Qm(0,0),Qm(66,12),Qm(48,44),Qm(8,30)]
    for i in range(4): sl(*w[i],*w[(i+1)%4],c=BLUE)
    origin(*Qm(-10,-14),s=18)
    status(DIV+165,470,"Under Defined")
    # arrow between
    line(DIV+290,300,DIV+340,300,"#9aa0a6",4); arrow(DIV+354,300,0,"#9aa0a6",L=16,hw=9)
    # preferred 2: relations and dimensions pull it into shape
    text(DIV+380,150,"2. Relations and dimensions fix it",17,INK,anchor="start",weight="bold")
    text(DIV+380,172,"each one you add visibly moves it",15,GREY,anchor="start")
    k2=3.2; Rm=mm(DIV+420,360,k2); xt=60-30/math.tan(math.radians(80))
    r_=[Rm(0,0),Rm(60,0),Rm(xt,30),Rm(0,30)]
    for i in range(4): sl(*r_[i],*r_[(i+1)%4])
    origin(*r_[0],s=18)
    rel(*Rm(30,-6),"H"); rel(*Rm(6,15),"V"); rel(*Rm(26,36),"H")
    angdim(*r_[1],(-1,0),(r_[2][0]-r_[1][0],r_[2][1]-r_[1][1]),40,"80°",lab_r=64)
    hdim(r_[0][0],r_[1][0],r_[0][1]+46,r_[0][1],r_[1][1],"60",size=20)
    vdim(r_[3][1],r_[0][1],r_[0][0]-40,r_[3][0],r_[0][0],"30",size=20)
    status(DIV+516,470,"Fully Defined")
    caps(1000,540,["Nothing snaps by accident. You choose every relation","and dimension, and you can see each one take hold."])
    L.save("pm_draw_wonky")

# ------------------------------------------------------------------ drag the blue line
def fig_drag_blue():
    start(570,div=False)
    title("Still blue? Drag it.","the way it moves tells you what it still needs")
    line(670,110,670,480,"#e2e4e8",1.2)
    s=4.5
    for col,X in ((0,180),(1,850)):
        Pm=mm(X,360,s)
        if col==0:
            text(335,140,"1. Drag the blue line",18,INK,weight="bold"); text(335,163,"it stretches sideways",15,GREY)
            g=[Pm(0,0),Pm(56,0),Pm(56,20),Pm(0,20)]
            a('<polygon points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in g)+f'" fill="none" stroke="{CONS}" stroke-width="1.6" stroke-dasharray="7 5"/>')
            q=[Pm(0,0),Pm(40,0),Pm(40,20),Pm(0,20)]
            sl(*q[3],*q[0]); sl(*q[0],*q[1],c=BLUE); sl(*q[1],*q[2],c=BLUE); sl(*q[2],*q[3],c=BLUE)
            origin(*q[0],s=18); rel(*Pm(20,25),"H"); rel(*Pm(5,10),"V")
            vdim(q[3][1],q[0][1],q[0][0]-44,q[3][0],q[0][0],"20",size=20)
            status(335,460,"Under Defined")
        else:
            text(1005,140,"2. Add what stops it",18,INK,weight="bold"); text(1005,163,"here, a width",15,GREY)
            q=[Pm(0,0),Pm(40,0),Pm(40,20),Pm(0,20)]
            for i in range(4): sl(*q[i],*q[(i+1)%4])
            origin(*q[0],s=18); rel(*Pm(20,25),"H"); rel(*Pm(5,10),"V")
            vdim(q[3][1],q[0][1],q[0][0]-44,q[3][0],q[0][0],"20",size=20)
            hdim(q[0][0],q[1][0],q[0][1]+52,q[0][1],q[1][1],"40",size=20)
            status(1005,460,"Fully Defined")
    caps(670,520,["Slides means it needs a location, stretches means a size, and turns means an angle or a Horizontal.","Press Ctrl+Z after the test drag so the sketch goes back where it was."])
    L.save("pm_drag_blue")

# ------------------------------------------------------------------ rollback bar
def trow(x,y,ind,ic,name,hl=None,grey=False,w=270,rh=34):
    if hl:
        colr={"red":"#FBEAE8","green":"#e4f2e7"}[hl]
        a(f'<rect x="{x-8}" y="{y-rh+9}" width="{w-8}" height="{rh-2}" fill="{colr}"/>')
    xi=x+ind*22
    if grey: a('<g opacity="0.4">')
    _icon(xi,y,ic)
    text(xi+28,y,name,17,INK,anchor="start")
    if grey: a('</g>')
def tframe(x,y,h,w=270):
    a(f'<rect x="{x-12}" y="{y-26}" width="{w}" height="{h}" rx="4" fill="white" stroke="#c4c9d0" stroke-width="1.2"/>')
BAR="#2f6fd0"
def bar(x,y,w=270,dash=False,c=BAR):
    if dash: line(x-4,y,x+w-24,y,"#9aa0a6",3,"8 6")
    else: a(f'<rect x="{x-4}" y="{y-3}" width="{w-20}" height="6" rx="2" fill="{c}"/>')
def fig_rollback_bar():
    start(600); header("deleting features to add one earlier","dragging the rollback bar up")
    X=70; y0=150; rh=34
    tframe(X,y0,7*rh+14)
    rows=[(0,"part","Bracket",None),(1,"origin","Origin",None),(1,"boss","Boss-Extrude1",None),(1,"cut","Cut-Extrude1",None),
          (1,"cut","Cut-Extrude2","green"),(1,"fillet","Fillet2","red"),(1,"fillet","Chamfer2","red")]
    for i,(ind,ic,nm,hl) in enumerate(rows): trow(X,y0+i*rh,ind,ic,nm,hl)
    bar(X,y0+6*rh+12)
    text(370,y0+5*rh,"Fillet1 and Chamfer1 were",16,RED,anchor="start")
    text(370,y0+5*rh+22,"deleted, then made again",16,RED,anchor="start")
    text(370,y0+5*rh+44,"from memory",16,RED,anchor="start")
    caps(330,470,["Deleting to get a feature in early throws away work.","Old settings, and anything that used them, are gone."])
    X=DIV+70
    tframe(X,y0,8*rh+14)
    for i,(ind,ic,nm,hl) in enumerate(rows[:5]): trow(X,y0+i*rh,ind,ic,nm,hl)
    yb=y0+4*rh+14; bar(X,yb)
    trow(X,y0+5*rh+12,1,"fillet","Fillet1",grey=True); trow(X,y0+6*rh+12,1,"fillet","Chamfer1",grey=True)
    yold=y0+6*rh+26; bar(X,yold,dash=True)
    text(X+280,yb+6,"rollback bar",16,BAR,anchor="start",weight="bold")
    text(X+280,yold+6,"where it was",15,GREY,anchor="start")
    text(X+280,y0+5*rh+12,"rolled back,",15,GREY,anchor="start"); text(X+280,y0+5*rh+32,"not deleted",15,GREY,anchor="start")
    caps(1000,470,["Drag the bar up, add the new cut where it belongs, then","drag the bar back to the end. Nothing is lost or remade."])
    L.save("pm_rollback_bar")
    return dict(yb=yb,yold=yold,X=X)

if __name__=="__main__":
    fig_draw_wonky(); fig_drag_blue(); print(fig_rollback_bar())

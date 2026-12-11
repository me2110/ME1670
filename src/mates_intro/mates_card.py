"""Mate card layout: before / after scenes, a six-tile degrees of freedom strip, and three common uses."""
from mates_kit import *

TILES=[("Slide X",XC),("Slide Y",YC),("Slide Z",ZC),("Turn X",XC),("Turn Y",YC),("Turn Z",ZC)]

def glyph(x,y,kind,col,struck=False):
    if kind=="slide":
        line(x-30,y,x+30,y,col,3); arrow(x+32,y,0,col,12,6); arrow(x-32,y,math.pi,col,12,6)
    else:
        r=17; pts=[(x+r*math.cos(math.radians(t)),y-r*math.sin(math.radians(t))*0.9) for t in range(-30,211,10)]
        a('<path d="M'+" L".join(f"{px:.1f},{py:.1f}" for px,py in pts)+f'" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round"/>')
        arrow(*pts[-1],math.atan2(pts[-1][1]-pts[-3][1],pts[-1][0]-pts[-3][0]),col,12,6)
        arrow(*pts[0],math.atan2(pts[0][1]-pts[2][1],pts[0][0]-pts[2][0]),col,12,6)
    if struck: line(x-34,y+16,x+34,y-16,"#8a9099",3)

def dof_strip(x0,y0,states,labels=None,colors=None,count=None,status=None):
    """states: six bools in the order slide X,Y,Z then turn X,Y,Z. True means removed."""
    n=sum(states) if count is None else count
    text(x0,y0,"What it removes",20,INK,anchor="start",weight="bold")
    yb=y0+38
    for i in range(6):
        cx=x0+12+i*30
        a(f'<circle cx="{cx}" cy="{yb}" r="11" fill="{INK if i<n else "white"}" stroke="{INK}" stroke-width="2"/>')
    text(x0+200,yb+7,f"Removes {n} of 6",22,INK,anchor="start",weight="bold")
    tw_,th_,gap=136,92,11
    for i,(nm,col) in enumerate(TILES):
        if labels: nm=labels[i]
        if colors: col=colors[i]
        r,c=divmod(i,3); x=x0+c*(tw_+gap); y=y0+64+r*(th_+gap)
        rm=states[i]
        if rm: rect(x,y,tw_,th_,"#e9ebee","#b8bdc4",2,6,dash="6 4")
        else: rect(x,y,tw_,th_,"white",col,2.4,6)
        text(x+tw_/2,y+24,nm,16,"#7d848d" if rm else col,weight="bold")
        glyph(x+tw_/2,y+52,"slide" if i<3 else "turn","#a4abb3" if rm else col,struck=rm)
        text(x+tw_/2,y+th_-8,(status[i] if status else ("removed" if rm else "free")),15,"#6b727b" if rm else INK,weight="bold" if rm else "normal")

def card(fname,name,tagline,states,before,after,uses,labels=None,colors=None,count=None,H=760,after_note=None,sel_note=None,legend=True,status=None):
    start(H)
    render.setview((0.75,0.55,1.0))
    title(name,tagline)
    text(40,128,"Before",20,INK,anchor="start",weight="bold")
    text(460,128,"After the mate",20,INK,anchor="start",weight="bold")
    before(235,272,390,262)
    after(655,272,390,262)
    triad2d(480,395,30)
    if after_note: text(530,424,after_note,16,GREY,anchor="start",style="italic")
    if legend:
        x=40; x=chip(x,438,SEL_M,"selection on the moving part"); chip(x,438,SEL_F,"selection on the fixed part")
    dof_strip(880,128,states,labels,colors,count,status)
    line(30,462,W-30,462,LGREY,1.2)
    text(40,498,"Common uses",22,INK,anchor="start",weight="bold")
    xs=[240,670,1100]
    for x,(fn,cap) in zip(xs,uses):
        render.setview((0.75,0.55,1.0))
        fn(x,590,400,168)
        for i,l in enumerate(cap): text(x,704+i*24,l,17)
    save(fname)

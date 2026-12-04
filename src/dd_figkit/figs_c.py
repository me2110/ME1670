import render; from render import *
import cadquery as cq, math, numpy as np
INK="#1a1a1a"; RED="#b3261e"; GRN="#03893d"; GREY="#555"; BLUE="#1f5fbf"; SLATE="#4a5568"

def show(F,s): F.solid(s); F.lines(s,INK,1.1,("V","O"),1.8)
def pill(F,x,y,t,col,size=16):
    w=len(t)*size*0.56+30
    F.raw(f'<rect x="{x-w/2:.1f}" y="{y-size*0.95:.1f}" width="{w:.1f}" height="{size*1.75:.1f}" rx="{size*0.87:.1f}" fill="{col}"/>')
    F.text(x,y+size*0.33,t,size,"white","bold")
def title(F,t,sub):
    F.text(52,60,t,26,INK,"bold","start")
    from PIL import ImageFont
    w=ImageFont.truetype(os.path.expanduser("~/.fonts/roboto/Roboto-Bold.ttf"),26).getlength(t)
    F.text(52+w+14,60,sub,20,GREY,"normal","start")
def caps(F,xc,y,lines):
    for i,l in enumerate(lines): F.text(xc,y+i*26,l,19)
def bigarrow(F,x0,x1,y):
    F.raw(f'<line x1="{x0}" y1="{y}" x2="{x1-18}" y2="{y}" stroke="#9aa0a6" stroke-width="6"/>')
    F.raw(f'<polygon points="{x1},{y} {x1-24},{y-15} {x1-24},{y+15}" fill="#9aa0a6"/>')

# ---------------- rocket ----------------
def rocket():
    body=cq.Workplane("XZ").circle(15).extrude(-160)                       # y 0..160
    nose=(cq.Workplane("XY").moveTo(0,160).lineTo(15,160).threePointArc((11,195),(0,218)).close()
          .revolve(360,(0,0,0),(0,1,0)))
    nozzle=(cq.Workplane("XY").moveTo(0,0).lineTo(10,0).lineTo(13,-20).lineTo(0,-20).close().revolve(360,(0,0,0),(0,1,0)))
    band=cq.Workplane("XZ").workplane(offset=-108).circle(16.5).extrude(-8)
    fin=(cq.Workplane("XY").polyline([(14,4),(44,-14),(44,2),(14,52)]).close().extrude(1.2,both=True))
    fins=fin
    for k in (1,2,3): fins=fins.union(fin.rotate((0,0,0),(0,1,0),90*k))
    lug=cq.Workplane("XY").center(16,90).rect(4,14).extrude(2,both=True)
    others=nose.union(nozzle).union(band).union(fins).union(lug)
    return body, others, body.union(others)

def fig_rocket():
    render.setview((0.5,0.25,1.0))
    body,others,full=rocket()
    F=Fig(1340,700)
    title(F,"Step one. Don't panic!","find the simple shape inside the complex part")
    sc=2.0
    F.fit(full,330,360,sc); show(F,full)
    pill(F,330,655,"The whole part",SLATE)
    bigarrow(F,560,760,360)
    F.fit(full,1000,360,sc)
    F.ghost(others.val(),"#9aa0a6",0.10,edges=False); F.lines(others.val(),"#b8bdc4",1.0,("V","O"))
    show(F,body)
    pill(F,1000,655,"Feature 1, Extruded Boss",GRN)
    F.save("pm_dont_panic_rocket")

# ---------------- elbow ----------------
RB,RP,RI=40,12,8
def rev(r):
    return cq.Workplane("XY").moveTo(RB,0).circle(r).revolve(90,(0,0,0),(0,1,0))
def elbow():
    tor=rev(RP)
    bb=tor.val().BoundingBox(); s=1 if bb.zmax>1 else -1     # sweep side
    fl=cq.Workplane("XY").center(RB,0).circle(24).extrude(-6*s)
    holes=cq.Workplane("XY").workplane(offset=0).center(RB,0).polarArray(18,45,360,4).circle(2.6).extrude(-6*s)
    n=cq.Vector(1,0,-s).normalized()
    fl2=fl.mirror(mirrorPlane=(n.x,n.y,n.z),basePointVector=(0,0,0))
    h2=holes.mirror(mirrorPlane=(n.x,n.y,n.z),basePointVector=(0,0,0))
    bore=rev(RI).union(cq.Workplane("XY").center(RB,0).circle(RI).extrude(-7*s)).union(
        cq.Workplane("XY").center(RB,0).circle(RI).extrude(-7*s).mirror(mirrorPlane=(n.x,n.y,n.z),basePointVector=(0,0,0)))
    flanges=fl.union(fl2)
    s2=tor.union(flanges)
    cuts=holes.union(h2).union(bore)
    s1=s2.cut(cuts)
    return tor,flanges,s2,s1,cuts,s

def fig_elbow():
    render.setview((1.0,0.75,0.55))
    tor,flanges,s2,s1,cuts,sg=elbow()
    F=Fig(1340,560)
    title(F,"Strip the part down","mentally remove the details until one simple feature is left")
    cw=1340/4; sc=3.4; cy=310
    heads=[("1","The whole fitting",""),("2","No holes, no bore","holes and bore (red)"),("3","No flanges","flanges (red)"),("4","Feature 1","a 90° revolve")]
    for i,(n,t,sub) in enumerate(heads):
        x=i*cw; xc=x+cw/2
        if i: F.raw(f'<line x1="{x}" y1="110" x2="{x}" y2="520" stroke="#e2e4e8" stroke-width="1.2"/>')
        F.text(x+28,148,n,34,INK,"bold","start"); F.text(x+62,134,t,18,INK,"bold","start")
        if sub: F.text(x+62,156,sub,15,GREY,"normal","start")
        F.fit(s2,xc,cy+20,sc)
        if i==0: show(F,s1)
        if i==1: show(F,s2); F.ghost(cuts.intersect(s2).val(),RED,0.30)
        if i==2: show(F,tor); F.ghost(flanges.cut(tor).val(),RED,0.22)
        if i==3:
            show(F,tor)
            pts=[(RB+RP*math.cos(t),RP*math.sin(t),0) for t in np.linspace(0,2*math.pi,90)]
            d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in (F.T(P(p)) for p in pts))
            F.raw(f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>')
            a1=F.T(P((0,-30,0))); a2=F.T(P((0,30,0)))
            F.raw(f'<line x1="{a1[0]:.1f}" y1="{a1[1]:.1f}" x2="{a2[0]:.1f}" y2="{a2[1]:.1f}" stroke="{INK}" stroke-width="1" stroke-dasharray="18 5 5 5"/>')
            F.text(a2[0],a2[1]-10,"axis",14,GREY)
        if i==3: pill(F,xc,500,"one circle, one axis",GRN)
    F.save("pm_strip_down_elbow")

if __name__=="__main__":
    import sys
    for f in sys.argv[1:] or ["fig_rocket","fig_elbow"]: globals()[f]()

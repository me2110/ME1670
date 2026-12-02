"""Mates intro figure kit. 2D drawing helpers (from me1670_figlib), 3D scene helpers on top of render.py.
Run scripts from this folder. Needs cadquery, cairosvg, pillow and static Roboto (setup_fonts.sh)."""
import os
os.environ["FONTCONFIG_FILE"]=os.path.expanduser("~/fonts.conf")
import math, numpy as np, cadquery as cq
import render
from render import P,U,tris,Fig
from PIL import ImageFont

FD=os.path.expanduser("~/.fonts/roboto/")
_fc={}
def tw(t,size,bold=False):
    k=(size,bold)
    if k not in _fc: _fc[k]=ImageFont.truetype(FD+("Roboto-Bold.ttf" if bold else "Roboto-Regular.ttf"),size)
    return _fc[k].getlength(t)

W=1340; DIV=660
INK="#1a1a1a"; RED="#b3261e"; GRN="#03893d"; GREY="#555"; FILL="#f3f5f7"; LGREY="#cfcfcf"
XC="#b3261e"; YC="#03893d"; ZC="#2f6fd6"          # axis colors, same as the course triad
SEL_M="#f29d38"; SEL_F="#0f9d9d"                   # selection: moving part orange, fixed part teal
FONT='font-family="Roboto, Arial, Helvetica, sans-serif"'
F=None; H=600
def a(s): F.o.append(s)
def start(h):
    global F,H; H=h; F=Fig(W,h); return F
def save(name): F.save(name)

# ---------------------------------------------------------------- 2D
def line(x1,y1,x2,y2,c=INK,w=1.6,dash=None,cap=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    k=f' stroke-linecap="{cap}"' if cap else ''
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}{k}/>')
def arrow(x,y,ang,c=INK,L=15,hw=4.5):
    bx,by=x-L*math.cos(ang),y-L*math.sin(ang)
    px,py=-math.sin(ang)*hw,math.cos(ang)*hw
    a(f'<polygon points="{x:.1f},{y:.1f} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" fill="{c}"/>')
def text(x,y,t,size=20,c=INK,anchor="middle",weight="normal",bg=None,style=""):
    if bg:
        w=tw(t,size,weight=="bold")+10
        x0={"middle":x-w/2,"start":x-5,"end":x-w+5}[anchor]
        a(f'<rect x="{x0:.1f}" y="{y-size*0.85:.1f}" width="{w:.1f}" height="{size*1.15:.1f}" fill="{bg}"/>')
    st=f' font-style="{style}"' if style else ''
    a(f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}" fill="{c}" text-anchor="{anchor}" font-weight="{weight}"{st}>{t}</text>')
def rect(x,y,w,h,fill="none",stroke=INK,sw=1.5,rx=0,op=None,dash=None):
    o=f' fill-opacity="{op}"' if op is not None else ''
    d=f' stroke-dasharray="{dash}"' if dash else ''
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{o} stroke="{stroke}" stroke-width="{sw}"{d}/>')
def redring(x,y,r=9,w=2.5,c=RED):
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>')
def header(asub,psub):
    line(52,38,76,62,RED,5); line(76,38,52,62,RED,5)
    text(92,60,"AVOID",26,RED,anchor="start",weight="bold")
    text(92+tw("AVOID",26,True)+14,60,asub,20,GREY,anchor="start")
    a(f'<polyline points="{DIV+52},50 {DIV+62},62 {DIV+82},36" fill="none" stroke="{GRN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    text(DIV+96,60,"PREFERRED",26,GRN,anchor="start",weight="bold")
    text(DIV+96+tw("PREFERRED",26,True)+14,60,psub,20,GREY,anchor="start")
    line(DIV,30,DIV,H-30,LGREY,1.5)
def title(t,sub=""):
    text(52,62,t,32,INK,anchor="start",weight="bold")
    if sub: text(52+tw(t,32,True)+18,62,sub,20,GREY,anchor="start")
def caps(xc,y,lines,size=19):
    for i,l in enumerate(lines): text(xc,y+i*(size+7),l,size)
def note(x,y,t,size=16): text(x,y,t,size,GREY,anchor="start",style="italic")
def chip(x,y,col,label,size=16):
    rect(x,y-12,16,16,col,col,1,3,op=0.55); text(x+24,y+1,label,size,GREY,anchor="start")
    return x+24+tw(label,size)+26

# ---------------------------------------------------------------- shapes
def box(x0,x1,y0,y1,z0,z1):
    return cq.Workplane("XY").box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def _cyl(r,L,p,d): return cq.Workplane(obj=cq.Solid.makeCylinder(r,L,cq.Vector(*p),cq.Vector(*d)))
def cylY(r,y0,y1,x=0,z=0): return _cyl(r,y1-y0,(x,y0,z),(0,1,0))
def cylZ(r,z0,z1,x=0,y=0): return _cyl(r,z1-z0,(x,y,z0),(0,0,1))
def cylX(r,x0,x1,y=0,z=0): return _cyl(r,x1-x0,(x0,y,z),(1,0,0))
def pose(obj,yaw=0,rx=0,rz=0,t=(0,0,0),ry_after=0):
    s=U(obj); O=cq.Vector(0,0,0)
    if yaw: s=s.rotate(O,cq.Vector(0,1,0),yaw)
    if rx: s=s.rotate(O,cq.Vector(1,0,0),rx)
    if rz: s=s.rotate(O,cq.Vector(0,0,1),rz)
    return s.translate(cq.Vector(*t))
def about(obj,pt,axis,ang):
    """rotate about an axis through pt"""
    s=U(obj); p=cq.Vector(*pt); d=cq.Vector(*axis)
    return s.rotate(p,p+d,ang)
def pface(shape,n,pick="max"):
    n=np.array(n,float); n/=np.linalg.norm(n); best=None
    for f in U(shape).Faces():
        if f.geomType()!="PLANE": continue
        fn=np.array(f.normalAt().toTuple())
        if fn@n<0.97: continue
        d=np.array(f.Center().toTuple())@n
        if best is None or (d>best[0] if pick=="max" else d<best[0]): best=(d,f)
    return best[1]
def cface(shape,near):
    near=np.array(near,float); best=None
    for f in U(shape).Faces():
        if f.geomType()!="CYLINDER": continue
        d=np.linalg.norm(np.array(f.Center().toTuple())-near)
        if best is None or d<best[0]: best=(d,f)
    return best[1]
def edge_near(shape,pt):
    pt=np.array(pt,float); best=None
    for e in U(shape).Edges():
        d=np.linalg.norm(np.array(e.Center().toTuple())-pt)
        if best is None or d<best[0]: best=(d,e)
    return best[1]

# ---------------------------------------------------------------- 3D drawing
BASE=((243,245,247),(128,136,148)); MOVE=((220,232,248),(80,110,160)); PART3=((236,226,246),(120,90,150)); ERR=((250,218,214),(179,38,30)); GHOSTC=((235,235,235),(170,170,170))
def pt(p): return F.T(P(p))
def ln3(p0,p1,c=INK,w=2,dash=None):
    a0,a1=pt(p0),pt(p1); line(*a0,*a1,c,w,dash)
def arrow3(p0,p1,c=INK,w=3,heads=2,L=14,hw=6):
    a0,a1=pt(p0),pt(p1); line(*a0,*a1,c,w)
    arrow(*a1,math.atan2(a1[1]-a0[1],a1[0]-a0[0]),c,L,hw)
    if heads==2: arrow(*a0,math.atan2(a0[1]-a1[1],a0[0]-a1[0]),c,L,hw)
def arc3(center,axis,r,t0,t1,c=INK,w=3,heads=2,L=14,hw=6):
    ax=np.array(axis,float); ax/=np.linalg.norm(ax)
    ref=np.array([0,1.0,0]) if abs(ax[1])<0.9 else np.array([1.0,0,0])
    u=np.cross(ax,ref); u/=np.linalg.norm(u); v=np.cross(ax,u)
    cc=np.array(center,float)
    pts=[pt(cc+r*(math.cos(t)*u+math.sin(t)*v)) for t in np.linspace(math.radians(t0),math.radians(t1),40)]
    a('<path d="M'+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')
    arrow(*pts[-1],math.atan2(pts[-1][1]-pts[-3][1],pts[-1][0]-pts[-3][0]),c,L,hw)
    if heads==2: arrow(*pts[0],math.atan2(pts[0][1]-pts[2][1],pts[0][0]-pts[2][0]),c,L,hw)
def dim3(p0,p1,label,c=INK,dx=0,dy=0,size=18):
    a0,a1=pt(p0),pt(p1)
    line(*a0,*a1,c,1.4); arrow(*a1,math.atan2(a1[1]-a0[1],a1[0]-a0[0]),c,11,4.5); arrow(*a0,math.atan2(a0[1]-a1[1],a0[0]-a1[0]),c,11,4.5)
    text((a0[0]+a1[0])/2+dx,(a0[1]+a1[1])/2+dy+6,label,size,c,bg="white")
def triad2d(x,y,L=34,size=15):
    for v,c,lab in (((1,0,0),XC,"X"),((0,1,0),YC,"Y"),((0,0,1),ZC,"Z")):
        d=P(v); e=(x+d[0]*L,y-d[1]*L); line(x,y,*e,c,2.4); arrow(*e,math.atan2(e[1]-y,e[0]-x),c,9,3.6)
        text(e[0]+(e[0]-x)*0.30,e[1]+(e[1]-y)*0.30+5,lab,size,c,weight="bold")
    a(f'<circle cx="{x}" cy="{y}" r="3" fill="{INK}"/>')

def _poly_face(f,col,op,cull):
    g=[]
    vs,ts=f.tessellate(0.015,0.08); V=np.array([v.toTuple() for v in vs])
    for t in ts:
        p3=V[list(t)]; n=np.cross(p3[1]-p3[0],p3[2]-p3[0]); ln=np.linalg.norm(n)
        if ln<1e-12: continue
        if cull and (n/ln)@render.VIEW<0: continue
        g.append('<polygon points="'+" ".join(f"{x:.2f},{y:.2f}" for x,y in (pt(q) for q in p3))+f'" fill="{col}" stroke="{col}" stroke-width="0.6"/>')
    return g
def edge_pts(e,n=28):
    return [pt(p.toTuple()) for p in e.positions([i/n for i in range(n+1)])]
def hl_face(face,col,op=0.5,cull=False,dash=None,w=2.2):
    f=U(face); g=[]
    for fc in f.Faces(): g+=_poly_face(fc,col,op,cull)
    a(f'<g opacity="{op}">'+"".join(g)+"</g>")
    for e in f.Edges():
        a('<path d="M'+" L".join(f"{x:.1f},{y:.1f}" for x,y in edge_pts(e))+f'" fill="none" stroke="{col}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+' stroke-linecap="round"/>')
def hl_edge(edge,col,w=5):
    e=U(edge)
    a('<path d="M'+" L".join(f"{x:.1f},{y:.1f}" for x,y in edge_pts(e))+f'" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')

def draw(parts,cx,cy,w,h,hl=(),fit=(),scale=None,edgew=1.4,ghosts=(),after=None):
    """parts: [(shape,style)]. hl: [(kind,shape,color,opts)] drawn after the solids. fit: extra shapes for the bounding box.
    ghosts: [shape] drawn first as dashed outlines. Returns scale used."""
    comp=cq.Compound.makeCompound([U(p) for p,_ in parts])
    allc=cq.Compound.makeCompound([U(p) for p,_ in parts]+[U(s) for s in fit]+[U(s) for s in ghosts])
    x0,x1,y0,y1=render.bbox2d(allc)
    sc=scale or min(w/(x1-x0),h/(y1-y0))
    F.fit(allc,cx,cy,sc)
    for gs in ghosts: F.lines(gs,"#9aa0a6",1.4,("V","O"),None,"6 4")
    items=[]
    for shp,sty in parts:
        base,dark=sty
        for tri,dep,lam in tris(shp): items.append((dep,tri,lam,base,dark))
    items.sort(key=lambda r:r[0]); g=[]
    for dep,tri,lam,base,dark in items:
        k=0.15+0.85*lam**0.8; col=tuple(int(dark[i]+(base[i]-dark[i])*k) for i in range(3))
        g.append('<polygon points="'+" ".join(f"{x:.2f},{y:.2f}" for x,y in map(F.T,tri))+f'" fill="rgb{col}" stroke="rgb{col}" stroke-width="0.6" stroke-linejoin="round"/>')
    a("<g>"+"".join(g)+"</g>")
    F.lines(comp,INK,edgew,("V","O"),edgew*1.5)
    for kind,shp,col,o in hl:
        if kind=="face": hl_face(shp,col,o.get("op",0.5),o.get("cull",False),o.get("dash"))
        elif kind=="edge": hl_edge(shp,col,o.get("w",5))
    return sc

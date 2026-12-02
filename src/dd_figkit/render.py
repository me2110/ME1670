"""Shared renderer from claude/sw_tutorial_render.py, plus setview()."""
import os; os.environ.setdefault("FONTCONFIG_FILE", os.path.expanduser("~/fonts.conf"))
import math, numpy as np, cadquery as cq
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.gp import gp_Ax2, gp_Pnt, gp_Dir
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.GCPnts import GCPnts_QuasiUniformDeflection
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_EDGE
from OCP.TopoDS import TopoDS

LIGHT=np.array([0.3,0.8,0.6]); LIGHT/=np.linalg.norm(LIGHT)
def setview(v,up=(0,1.0,0)):
    global VIEW,UP,XD,YD,AX
    VIEW=np.array(v,float); VIEW/=np.linalg.norm(VIEW); UP=np.array(up,float)
    XD=np.cross(UP,VIEW); XD/=np.linalg.norm(XD); YD=np.cross(VIEW,XD)
    AX=gp_Ax2(gp_Pnt(0,0,0),gp_Dir(*VIEW),gp_Dir(*XD))
setview((0.55,0.42,1.0))
def P(p): p=np.asarray(p); return np.array([p@XD, p@YD])
def depth(p): return np.asarray(p)@VIEW
def U(shape): return shape.val() if hasattr(shape,'val') else shape
def edges2d(shape, kinds=("V","O","R")):
    shape=U(shape)
    algo=HLRBRep_Algo(); algo.Add(shape.wrapped if hasattr(shape,'wrapped') else shape)
    algo.Projector(HLRAlgo_Projector(AX)); algo.Update(); algo.Hide()
    h=HLRBRep_HLRToShape(algo); out=[]
    for k in kinds:
        comp={"V":h.VCompound(),"O":h.OutLineVCompound(),"R":h.Rg1LineVCompound(),"H":h.HCompound(),"HO":h.OutLineHCompound()}[k]
        if comp is None or comp.IsNull(): continue
        ex=TopExp_Explorer(comp,TopAbs_EDGE)
        while ex.More():
            e=TopoDS.Edge_s(ex.Current()); c=BRepAdaptor_Curve(e)
            d=GCPnts_QuasiUniformDeflection(c,0.02)
            pts=[c.Value(d.Parameter(i)) for i in range(1,d.NbPoints()+1)]
            out.append((k,[(p.X(),p.Y()) for p in pts])); ex.Next()
    return out
def tris(shape):
    res=[]
    for f in U(shape).Faces():
        vs,ts=f.tessellate(0.015,0.08)
        V=np.array([v.toTuple() for v in vs])
        for t in ts:
            a,b,c=V[list(t)]
            n=np.cross(b-a,c-a); ln=np.linalg.norm(n)
            if ln<1e-12: continue
            n/=ln
            if n@VIEW<0: continue
            res.append(([P(a),P(b),P(c)], depth((a+b+c)/3), max(0,n@LIGHT)))
    res.sort(key=lambda r:r[1])
    return res
def bbox2d(shape):
    bb=U(shape).BoundingBox()
    pts=[P((x,y,z)) for x in (bb.xmin,bb.xmax) for y in (bb.ymin,bb.ymax) for z in (bb.zmin,bb.zmax)]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    return min(xs),max(xs),min(ys),max(ys)

class Fig:
    def __init__(s,W,Hh): s.W=W; s.H=Hh; s.o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}"><rect width="{W}" height="{Hh}" fill="white"/>']
    def a(s,x): s.o.append(x)
    def panel(s,ox,oy,scale): s.T=lambda q:(ox+q[0]*scale, oy-q[1]*scale)
    def fit(s,shape,cx,cy,scale):
        x0,x1,y0,y1=bbox2d(shape); s.panel(cx-(x0+x1)/2*scale, cy+(y0+y1)/2*scale, scale)
    def solid(s,shape,base=(243,245,247),dark=(128,136,148)):
        g=[]
        for tri,_,lam in tris(shape):
            k=0.15+0.85*lam**0.8
            col=tuple(int(dark[i]+(base[i]-dark[i])*k) for i in range(3))
            pts=" ".join(f"{x:.2f},{y:.2f}" for x,y in map(s.T,tri))
            g.append(f'<polygon points="{pts}" fill="rgb{col}" stroke="rgb{col}" stroke-width="0.6" stroke-linejoin="round"/>')
        s.a("<g>"+"".join(g)+"</g>")
    def ghost(s,shape,col="#b3261e",op=0.28,edges=True):
        g=[]
        for tri,_,lam in tris(shape):
            pts=" ".join(f"{x:.2f},{y:.2f}" for x,y in map(s.T,tri))
            g.append(f'<polygon points="{pts}" fill="{col}" stroke="{col}" stroke-width="0.6"/>')
        s.a(f'<g opacity="{op}">'+"".join(g)+"</g>")
        if edges: s.lines(shape,col,1.1,("V","O"))
    def lines(s,shape,col="#1a1a1a",w=1.4,kinds=("V","O"),wo=None,dash=None):
        da=f' stroke-dasharray="{dash}"' if dash else ''
        for k,pts in edges2d(shape,kinds):
            ww=(wo or w) if k=="O" else w
            d="M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in map(s.T,pts))
            s.a(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{ww}"{da} stroke-linecap="round" stroke-linejoin="round"/>')
    def text(s,x,y,t,size=20,col="#1a1a1a",weight="normal",anchor="middle"):
        s.a(f'<text x="{x}" y="{y}" font-family="Roboto" font-size="{size}" fill="{col}" font-weight="{weight}" text-anchor="{anchor}">{t}</text>')
    def raw(s,x): s.a(x)
    def save(s,name):
        import cairosvg
        s.a("</svg>"); open(name+".svg","w").write("\n".join(s.o))
        cairosvg.svg2png(url=name+".svg",write_to=name+".png",scale=2)

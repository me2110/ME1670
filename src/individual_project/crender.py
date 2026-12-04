"""Z-buffer renderer, copied unchanged from asm_figs_cadquery_bundle.py (crender.py section) so the
Individual Project figures share the coilover figures' look. Edit the original, then recopy."""
import numpy as np, cadquery as cq
from numba import njit
from PIL import Image, ImageFilter

INK=(26,26,26); GHOST_INK=(150,158,168)
LIGHT_CAM=np.array([-0.35,0.65,0.75]); LIGHT_CAM/=np.linalg.norm(LIGHT_CAM)

def camera(vdir=(1.0,0.45,-0.30), up0=(0,1,0)):
    V=np.array(vdir,float); V/=np.linalg.norm(V)
    R=np.cross(up0,V); R/=np.linalg.norm(R)
    U=np.cross(V,R)
    return R,U,V

def tessellate(shape, tol=0.04, ang=0.12):
    """-> list of (verts Nx3, tris Mx3 int, vnormals Nx3, faceid) per face"""
    out=[]
    for fi,f in enumerate(shape.Faces()):
        vs,ts=f.tessellate(tol,ang)
        if not ts: continue
        V=np.array([v.toTuple() for v in vs]); T=np.array(ts,dtype=np.int64)
        a,b,c=V[T[:,0]],V[T[:,1]],V[T[:,2]]
        fn=np.cross(b-a,c-a)
        N=np.zeros_like(V)
        for k in range(3): np.add.at(N,T[:,k],fn)
        ln=np.linalg.norm(N,axis=1,keepdims=True); ln[ln==0]=1; N/=ln
        out.append((V,T,N,fi))
    return out

@njit(cache=True)
def _raster(P,Z,NR,part,face,H,W,zb,pb,fb,nb):
    n=P.shape[0]
    for t in range(n):
        x0,y0=P[t,0,0],P[t,0,1]; x1,y1=P[t,1,0],P[t,1,1]; x2,y2=P[t,2,0],P[t,2,1]
        den=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
        if abs(den)<1e-12: continue
        xmin=int(max(0,np.floor(min(x0,min(x1,x2))))); xmax=int(min(W-1,np.ceil(max(x0,max(x1,x2)))))
        ymin=int(max(0,np.floor(min(y0,min(y1,y2))))); ymax=int(min(H-1,np.ceil(max(y0,max(y1,y2)))))
        for y in range(ymin,ymax+1):
            for x in range(xmin,xmax+1):
                px=x+0.5; py=y+0.5
                l0=((y1-y2)*(px-x2)+(x2-x1)*(py-y2))/den
                l1=((y2-y0)*(px-x2)+(x0-x2)*(py-y2))/den
                l2=1-l0-l1
                if l0<-1e-6 or l1<-1e-6 or l2<-1e-6: continue
                z=l0*Z[t,0]+l1*Z[t,1]+l2*Z[t,2]
                if z>zb[y,x]:
                    zb[y,x]=z; pb[y,x]=part[t]; fb[y,x]=face[t]
                    for k in range(3): nb[y,x,k]=l0*NR[t,0,k]+l1*NR[t,1,k]+l2*NR[t,2,k]

class Scene:
    def __init__(s,vdir=(1.0,0.45,-0.30)):
        s.R,s.U,s.V=camera(vdir); s.items=[]
    def add(s,shape,color,ghost=False,hatch=None,tol=0.04,t=(0,0,0),rot=None,caps=None):
        """shape: a CadQuery shape or a cached tessellation list. t: translation, rot: 3x3 applied before t."""
        te=shape if isinstance(shape,list) else tessellate(shape,tol)
        t=np.array(t,float); out=[]
        for V,T,N,fi in te:
            if rot is not None: V=V@rot.T; N=N@rot.T
            out.append((V+t,T,N,fi))
        s.items.append(dict(color=np.array(color,float),ghost=ghost,tess=out,hatch=hatch,caps=caps))
    def project(s,p): return np.stack([p@s.R,p@s.U],-1)
    def extent(s):
        pts=[]
        for it in s.items:
            for V,T,N,fi in it['tess']: pts.append(s.project(V))
        pts=np.concatenate(pts); return pts.min(0),pts.max(0)
    def render(s,W,H,scale,center2d,SS=3,bg=(255,255,255),cutcolor=None):
        w,h=W*SS,H*SS; sc=scale*SS
        zb=np.full((h,w),-1e9,np.float32); pb=np.full((h,w),-1,np.int32); fb=np.full((h,w),-1,np.int32); nb=np.zeros((h,w,3),np.float32)
        for pi,it in enumerate(s.items):
            Ps=[];Zs=[];Ns=[];Fs=[]
            for V,T,N,fi in it['tess']:
                a,b,c=V[T[:,0]],V[T[:,1]],V[T[:,2]]
                gn=np.cross(b-a,c-a)
                keep=(gn@s.V)>1e-9
                if not keep.any(): continue
                T2=T[keep]
                xy=s.project(V); xy=np.stack([(xy[:,0]-center2d[0])*sc+w/2,h/2-(xy[:,1]-center2d[1])*sc],-1)
                Ps.append(xy[T2]); Zs.append((V@s.V)[T2])
                Nc=np.stack([N@s.R,N@s.U,N@s.V],-1); Ns.append(Nc[T2]); Fs.append(np.full(len(T2),fi,np.int32))
            if not Ps: continue
            P=np.concatenate(Ps); Z=np.concatenate(Zs); NR=np.concatenate(Ns); F=np.concatenate(Fs)
            _raster(P.astype(np.float64),Z.astype(np.float64),NR.astype(np.float64),np.full(len(P),pi,np.int32),F,h,w,zb,pb,fb,nb)
        return s._compose(zb,pb,fb,nb,SS,bg,W,H)
    def _compose(s,zb,pb,fb,nb,SS,bg,W,H):
        h,w=zb.shape
        img=np.empty((h,w,3),np.float32); img[:]=bg
        ln=np.linalg.norm(nb,axis=2,keepdims=True); ln[ln==0]=1; nn=nb/ln
        lam=np.clip(nn@LIGHT_CAM,0,1)
        k=(0.15+0.85*lam**0.8)[...,None]
        for pi,it in enumerate(s.items):
            m=pb==pi
            if not m.any(): continue
            hi=it['color']; lo=hi*0.42+np.array([4,8,16])*(0.5 if not it['ghost'] else 0)
            if it['ghost']: lo=hi*0.80
            img[m]=(lo+(hi-lo)*k[m])
        solid=pb>=0
        yy,xx=np.mgrid[0:h,0:w]
        for pi,it in enumerate(s.items):
            if not it.get('caps'): continue
            m=(pb==pi)&np.isin(fb,list(it['caps']))
            if not m.any(): continue
            img[m]=np.array(it['color'])*0.35+np.array([255,255,255])*0.65
            per=int(9*SS*1.4); th=max(1,int(SS*0.9))
            ang=it['hatch'] or 1
            line=(((xx+ang*yy)%per)<th)&m
            img[line]=np.array(it['color'])*0.45
        # edges
        edge_o=np.zeros((h,w),bool); edge_c=np.zeros((h,w),bool)
        def cmp(a,b,sl_a,sl_b):
            pa,pb_=pb[sl_a],pb[sl_b]; za,zb_=zb[sl_a],zb[sl_b]
            fa,fb_=fb[sl_a],fb[sl_b]; na,nb_=nn[sl_a],nn[sl_b]
            both=(pa>=0)&(pb_>=0)
            bgdiff=(pa>=0)!=(pb_>=0)
            zj=both&(np.abs(za-zb_)>2.5)
            pj=both&(pa!=pb_)
            cr=both&(pa==pb_)&(fa!=fb_)&((na*nb_).sum(-1)<0.70)&(np.abs(za-zb_)<=2.5)
            return (bgdiff|zj|pj),cr
        for (sa,sb) in [((slice(0,h),slice(0,w-1)),(slice(0,h),slice(1,w))),((slice(0,h-1),slice(0,w)),(slice(1,h),slice(0,w)))]:
            o,c=cmp(None,None,sa,sb)
            edge_o[sa]|=o; edge_c[sa]|=c
        def dil(m,r):
            im=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2*r+1)); return np.array(im)>0
        eo=dil(edge_o,SS); ec=dil(edge_c,max(1,SS//2)) & ~eo
        ghost=np.array([it['ghost'] for it in s.items]+[False])
        gmask=ghost[pb]  # pb=-1 -> last
        for m,col in ((ec|eo,None),):
            pass
        for emask in (ec,eo):
            g=emask&gmask; n_=emask&~gmask
            img[n_]=INK; img[g]=GHOST_INK
        out=Image.fromarray(np.clip(img,0,255).astype(np.uint8)).resize((W,H),Image.LANCZOS)
        return out, (zb,pb,fb,nn)

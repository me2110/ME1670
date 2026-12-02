# ===== crender.py =====
"""Z-buffer renderer for the coilover figures. Tessellates CadQuery shapes, rasterizes with numba,
shades Lambert, draws ink edges from the id / depth / normal buffers, downsamples for antialiasing."""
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
# ===== cache.py =====
import cadquery as cq, pickle, time
from crender import tessellate
w=cq.importers.importStep("asm.step"); sol=[s.val() if hasattr(s,'val') else s for s in w.solids().vals()]
names=["cyl","nut","rod","rodend","seat","spring"]
d={}
for n,s in zip(names,sol):
    t=time.time(); d[n]=tessellate(s,0.04,0.12); print(n,len(d[n]),round(time.time()-t,1))
pickle.dump(d,open("tess.pkl","wb"))
import pickle as p
p.dump({n:s for n,s in zip(names,sol)} and None,open("/dev/null","wb"))
# ===== build.py =====
import pickle, numpy as np, cadquery as cq, sys
from PIL import Image, ImageDraw, ImageFont
from crender import *
TESS=pickle.load(open("tess.pkl","rb"))
ORDER=["cyl","rod","rodend","seat","nut","spring"]          # balloon numbers 1..6
NUM={n:i+1 for i,n in enumerate(ORDER)}
NAME={"cyl":"Cylinder","rod":"Rod","rodend":"Rod End","seat":"Spring Seat","nut":"Preload Nut","spring":"Spring"}
COL={"cyl":(31,120,200),"nut":(220,30,30),"rod":(176,172,166),"rodend":(170,180,215),"seat":(70,72,78),"spring":(240,236,226)}
GHOST=(222,226,232); DEFAULT=(205,209,215)
VDIR=(1.0,0.40,0.0)
FP='/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
def font(sz,bold=False):
    f=ImageFont.truetype(FP,sz); f.set_variation_by_axes([700 if bold else 400,100]); return f
NAVY=(0,48,87)

def scene(spec,vdir=VDIR):
    """spec: list of (key,color,ghost,dz,extra) ; dz shifts along world Z"""
    S=Scene(vdir)
    for it in spec:
        key,color,ghost=it[0],it[1],it[2]
        t=it[3] if len(it)>3 else (0,0,0)
        if not isinstance(t,tuple): t=(0,0,t)
        rot=it[4] if len(it)>4 else None
        S.add(TESS[key],color,ghost,t=t,rot=rot)
    return S
def fitscale(S,W,margin=0.96,H=None):
    lo,hi=S.extent(); sc=W*margin/(hi[0]-lo[0])
    if H: sc=min(sc,H*margin/(hi[1]-lo[1]))
    return sc,(lo+hi)/2
def trim(img,pad=16,bg=255):
    a=np.array(img.convert('RGB')); m=(a<250).any(2); ys,xs=np.where(m)
    x0,x1,y0,y1=max(xs.min()-pad,0),min(xs.max()+pad,a.shape[1]),max(ys.min()-pad,0),min(ys.max()+pad,a.shape[0])
    return img.crop((x0,y0,x1,y1))
def balloon(img,pb_info,S,idx,label,ymargin=90):
    """add numbered balloon above part idx with leader to its pixels; returns new image"""
    zb,pb,fb,nn=pb_info; SS=zb.shape[1]//img.size[0]
    ys,xs=np.where(pb==idx)
    cx,cy=xs.mean()/SS,ys.mean()/SS
    m=(pb==idx); d=((xs/SS-cx)**2+(ys/SS-cy)**2); k=d.argmin(); ax,ay=xs[k]/SS,ys[k]/SS
    W,H=img.size; out=Image.new('RGB',(W,H+ymargin),'white'); out.paste(img,(0,ymargin))
    dr=ImageDraw.Draw(out); r=26; bx=min(max(ax,r+4),W-r-4); by=r+8
    dr.line([(bx,by+r),(ax,ay+ymargin)],fill=(26,26,26),width=2)
    dr.ellipse([ax-4,ay+ymargin-4,ax+4,ay+ymargin+4],fill=(26,26,26))
    dr.ellipse([bx-r,by-r,bx+r,by+r],fill='white',outline=(26,26,26),width=3)
    dr.text((bx,by+1),str(label),font=font(30,True),fill=(26,26,26),anchor='mm')
    return out
if __name__=="__main__":
    W,H=1900,640
    # full assembly
    S=scene([(k,COL[k],False) for k in ORDER])
    sc,c=fitscale(S,W)
    img,info=S.render(W,H,sc,c)
    trim(img).save("figs/asm_full.png")
    # headers
    for i,k in enumerate(ORDER):
        spec=[(kk,COL[kk] if kk==k else GHOST,kk!=k) for kk in ORDER]
        S=scene(spec)
        img,info=S.render(W,H,sc,c)
        idx=ORDER.index(k)
        out=balloon(img,info,S,idx,NUM[k])
        trim(out).save(f"figs/hdr_{NUM[k]}_{k}.png")
        print(k,"done")
# ===== stage.py =====
import pickle, numpy as np, cadquery as cq, math, sys
from PIL import Image, ImageDraw
from build import *

ASM=cq.importers.importStep("asm.step"); SOL=[s.val() if hasattr(s,'val') else s for s in ASM.solids().vals()]
SH=dict(zip(["cyl","nut","rod","rodend","seat","spring"],SOL))
W,H=1700,760
FULL=scene([(k,COL[k],False) for k in ORDER])
SC,CEN=fitscale(FULL,W,0.94)

def mapper(S,sc,cen,W,H):
    def f(p):
        q=S.project(np.array(p,float)); return ((q[0]-cen[0])*sc+W/2, H/2-(q[1]-cen[1])*sc)
    return f

def render_blend(spec,hl=None,sc=SC,cen=CEN,W=W,H=H,alpha=0.7):
    """spec list; hl = index of a highlighted item drawn through ghosts at alpha when occluded"""
    S=scene(spec); img,info=S.render(W,H,sc,cen)
    if hl is not None:
        Sh=scene([spec[hl]]); imh,infoh=Sh.render(W,H,sc,cen)
        SS=info[0].shape[1]//W
        vis=(info[1]==hl); anyh=(infoh[1]>=0)
        occ=(anyh&~vis).astype(np.float32)
        occ=occ.reshape(H,SS,W,SS).mean((1,3))[...,None]*alpha
        a=np.array(img,np.float32); b=np.array(imh,np.float32)
        img=Image.fromarray(np.clip(a*(1-occ)+b*occ,0,255).astype(np.uint8))
    return img,info,S

def placed(keys,new=(),col_all=False):
    spec=[]
    for k in ORDER:
        if k in keys or k in new:
            isnew=k in new
            spec.append((k,COL[k] if (isnew or col_all) else GHOST, not (isnew or col_all)))
    return spec
def hlidx(spec,key): return [s[0] for s in spec].index(key)

PUR=(106,61,154)
def dim(img,f,p1,p2,text,off=(0,0)):
    d=ImageDraw.Draw(img); a=f(p1); b=f(p2)
    a=(a[0]+off[0],a[1]+off[1]); b=(b[0]+off[0],b[1]+off[1])
    d.line([a,b],fill=PUR,width=4)
    for q in (a,b): d.line([(q[0],q[1]-16),(q[0],q[1]+16)],fill=PUR,width=4)
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
    ft=font(34,True); tw=d.textlength(text,font=ft)
    d.rounded_rectangle([mx-tw/2-14,my-24,mx+tw/2+14,my+24],8,fill=PUR); d.text((mx,my+1),text,font=ft,fill='white',anchor='mm')
def arrow(img,f,p1,p2,col=(3,137,61),wd=8):
    d=ImageDraw.Draw(img); a=f(p1); b=f(p2)
    d.line([a,b],fill=col,width=wd)
    ang=math.atan2(b[1]-a[1],b[0]-a[0]); L=34
    pts=[b,(b[0]-L*math.cos(ang-0.45),b[1]-L*math.sin(ang-0.45)),(b[0]-L*math.cos(ang+0.45),b[1]-L*math.sin(ang+0.45))]
    d.polygon(pts,fill=col)
def dashline(img,f,p1,p2,col=(31,95,191),wd=5):
    d=ImageDraw.Draw(img); a=np.array(f(p1)); b=np.array(f(p2)); n=int(np.linalg.norm(b-a)//26)
    for i in range(n):
        s=a+(b-a)*i/n; e=a+(b-a)*(i+0.6)/n; d.line([tuple(s),tuple(e)],fill=col,width=wd)
def planequad(img,f,z0,z1,y0,y1,col=(31,95,191),op=0.22):
    ov=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    pts=[f((0,y0,z0)),f((0,y0,z1)),f((0,y1,z1)),f((0,y1,z0))]
    d.polygon(pts,fill=col+(int(255*op),)); d.line(pts+[pts[0]],fill=col+(255,),width=4)
    img.paste(Image.alpha_composite(img.convert('RGBA'),ov).convert('RGB'))

def sect(keys_colors, zlo,zhi):
    """boolean half section (x>0 removed) for the given keys; returns scene items"""
    box=cq.Workplane("XY").box(200,300,700,centered=(False,True,True)).translate((0,0,150)).val()
    items=[]
    for k,c in keys_colors:
        cut=SH[k].cut(box)
        te=tessellate(cut,0.04,0.12)
        caps=set()
        for V,T,N,fi in te:
            if abs(V[:,0]).max()<1e-3: caps.add(fi)
        items.append((te,c,caps,1 if k=="cyl" else -1))
    return items
def render_section(items,sc,cen,W,H):
    S=Scene(VDIR)
    # view from +X looking at the cut face means we need camera on the removed side: x>0 removed so camera at +X sees x=0 caps
    for te,c,caps,h in items: S.add(te,c,False,caps=caps,hatch=h)
    img,info=S.render(W,H,sc,cen); return img,info,S

def trimto(img,pad=18): return trim(img,pad)
OUT="figs/"
def save(img,name): trimto(img).save(OUT+name+".png"); print("saved",name)

def NUT(z): return ("nut",z-15.0)   # helper: nut dz so its back face is at world z
if __name__=="__main__":
    which=sys.argv[1:] 
    f=lambda S_: mapper(S_,SC,CEN,W,H)
    def run(name,fn):
        if which and name not in which: return
        fn()
    # 1 place cylinder
    def s1():
        spec=placed(["cyl"],new=["cyl"]); img,info,S=render_blend(spec); save(img,"asm_pic_01")
    run("1",s1)
    # 2/3 scatter
    def rotabout(c,ax,deg):
        a=math.radians(deg); ca,sa=math.cos(a),math.sin(a)
        R={"x":np.array([[1,0,0],[0,ca,-sa],[0,sa,ca]]),"y":np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]]),"z":np.array([[ca,-sa,0],[sa,ca,0],[0,0,1]])}[ax]
        return R
    CEN_Z={"cyl":59,"rod":209,"rodend":324.5,"seat":292.5,"nut":23,"spring":157}
    LAY={"spring":(0,95,0,"x",0),"cyl":(190,-20,0,"x",-8),"rod":(-190,-25,0,"x",7),"rodend":(120,-105,0,"x",-30),"seat":(-20,-110,0,"y",25),"nut":(-130,-105,0,"x",15)}
    def scatter(colored):
        spec=[]
        for k in ORDER:
            dz,dy,_,ax,deg=LAY[k]; c=np.array([0,0,CEN_Z[k]],float)
            R=rotabout(c,ax,deg); t=c-R@c+np.array([0,dy,dz])
            spec.append((k,COL[k] if colored else DEFAULT,False,tuple(t),R))
        return spec
    def s2():
        S=scene(scatter(False)); sc,cen=fitscale(S,W,0.94,H); img,info=S.render(W,H,sc,cen); save(img,"asm_pic_02")
    def s3():
        S=scene(scatter(True)); sc,cen=fitscale(S,W,0.94,H); img,info=S.render(W,H,sc,cen); save(img,"asm_pic_03")
    run("2",s2); run("3",s3)
    ROD=["cyl","rod"]
    def s4():
        spec=placed(["cyl"],new=["rod"]); img,info,S=render_blend(spec,hlidx(spec,"rod")); save(img,"asm_pic_04")
    def s5():
        spec=placed(["cyl","rod"],new=["rodend"]); img,info,S=render_blend(spec,hlidx(spec,"rodend")); save(img,"asm_pic_05")
    def s6():
        spec=placed(["cyl","rod","rodend"],new=[]); spec=[(k,COL[k] if k in("cyl","rodend") else GHOST,k not in("cyl","rodend")) for k,_,_ in spec]
        img,info,S=render_blend(spec); planequad(img,mapper(S,SC,CEN,W,H),-60,365,-48,48); save(img,"asm_pic_06")
    def s7():
        spec=placed(["cyl","rod","rodend"],new=["seat"]); img,info,S=render_blend(spec,hlidx(spec,"seat")); save(img,"asm_pic_07")
    run("4",s4); run("5",s5); run("6",s6); run("7",s7)
    base=["cyl","rod","rodend","seat"]
    def nutstep(name,z,extra=None):
        def fn():
            spec=placed(base,new=["nut"]); spec=[(k,c,g,(0,0,z-15.0) if k=="nut" else 0) for k,c,g in spec]
            img,info,S=render_blend(spec,hlidx(spec,"nut")); g=mapper(S,SC,CEN,W,H)
            if extra: extra(img,g)
            save(img,name)
        return fn
    run("8",nutstep("asm_pic_08",111))
    run("10",nutstep("asm_pic_10",111,lambda i,g: None))
    run("11",nutstep("asm_pic_11",69,lambda i,g: arrow(i,g,(0,-48,69-20),(0,-48,15+6))))
    run("12",nutstep("asm_pic_12",15,lambda i,g: dim(i,g,(0,-52,165),(0,-52,15),"150",off=(0,10))))
    def s13():
        spec=placed(base+["nut"],new=["spring"]); img,info,S=render_blend(spec,hlidx(spec,"spring"),alpha=0.0)
        dashline(img,mapper(S,SC,CEN,W,H),(0,0,0),(0,0,330)); save(img,"asm_pic_13")
    def s14():
        spec=placed(ORDER,col_all=True); img,info,S=render_blend(spec); save(img,"asm_pic_14")
    run("13",s13); run("14",s14)
# ===== step9.py =====
from stage import *
box=cq.Workplane("XY").box(200,300,700,centered=(False,True,True)).translate((0,0,150)).val()
S=Scene(VDIR)
for k,c,h,t in (("cyl",COL["cyl"],1,(0,0,0)),("nut",COL["nut"],-1,(0,0,96.0))):
    cut=SH[k].cut(box); te=tessellate(cut,0.03,0.1)
    caps={fi for V,T,N,fi in te if abs(V[:,0]).max()<1e-3}
    print(k,len(te),len(caps))
    S.add(te,c,False,caps=caps,hatch=h,t=t)
cen=S.project(np.array([0,0,112.0])); sc=7.0
img,info=S.render(1500,640,sc,cen)
save(img,"asm_pic_09")
# zoom inset of the nut / thread engagement
cen2=S.project(np.array([0,25,108.0])); img2,_=S.render(900,640,sc*2.2,cen2); save(img2,"asm_pic_09_zoom")
# ===== headers.py =====
from stage import *
HW,HH=1900,640
sc,cen=fitscale(FULL,HW,0.96)
img,info=FULL.render(HW,HH,sc,cen); trim(img).save("figs/asm_full.png")
for k in ORDER:
    spec=[(kk,COL[kk] if kk==k else GHOST,kk!=k) for kk in ORDER]
    i=hlidx(spec,k)
    img,info,S=render_blend(spec,i,sc=sc,cen=cen,W=HW,H=HH,alpha=0.6)
    out=balloon(img,info,S,i,NUM[k])
    trim(out).save(f"figs/hdr_{NUM[k]}_{k}.png"); print(k)
# ===== compose.py =====
from PIL import Image, ImageDraw
from build import font, NAVY
GREEN=(3,137,61); GRAY=(95,105,115); RULE=(201,210,220)
W=1880; RH=420; LW=620
STEPS={
1:("Place the Cylinder","Green check, no click in space","add"),
2:("Drag in the parts","Open space, nothing mated yet","add"),
3:("Apply appearances","Color only, nothing else changes","look"),
4:("Rod to Cylinder","Concentric, faces only","mate"),
5:("Rod End to Rod","Concentric and Coincident","mate"),
6:("Stop the twist","Coincident, Right planes","mate"),
7:("Spring Seat to Rod End","Concentric and Coincident","mate"),
8:("Nut on the Cylinder","Concentric, flat side out","mate"),
9:("Clear the threads","Section view, then drag the nut","mate"),
10:("Screw mate","3 mm per revolution","mate"),
11:("Feed the nut","Rotate it and it travels","mate"),
12:("Lock the distance","Distance 150, front to flat back","mate"),
13:("Spring to the rod axis","Coincident, Sketch1 to axis","mate"),
14:("Flats to the seats","2X Tangent","mate"),
}
def pill(d,x,y,txt,fill):
    f=font(26,True); w=d.textlength(txt,font=f)+30
    d.rounded_rectangle([x,y,x+w,y+40],20,fill=fill); d.text((x+w/2,y+21),txt,font=f,fill='white',anchor='mm'); return w
def row(d,im,y,n,title,sub,kind,pics):
    d.text((40,y+RH/2-30),str(n) if n!="Done" else "Done",font=font(120 if n!="Done" else 84,True),fill=NAVY,anchor="lm")
    x0=40 if n!="Done" else 40
    tx=190 if n!="Done" else 40
    ty=y+(RH/2+20 if n!="Done" else RH/2+10)
    if n=="Done":
        d.text((40,y+RH/2+60),title,font=font(34,True),fill=(26,26,26),anchor="lm")
        pill(d,40,y+RH/2+100,sub,NAVY); 
    else:
        label,fill={"add":("+ Add",GREEN),"look":("Looks only",GRAY),"mate":("Mate",GRAY)}[kind]
        pill(d,40,y+RH/2+50,label,fill)
        d.text((40,y+RH/2+120),title,font=font(36,True),fill=(26,26,26),anchor="lm")
        d.text((40,y+RH/2+160),sub,font=font(26),fill=GRAY,anchor="lm")
    # pictures
    area=(LW,y+15,W-30,y+RH-15); aw=area[2]-area[0]; ah=area[3]-area[1]
    ims=[Image.open(p).convert('RGB') for p in pics]
    gap=30; tot=sum(i.size[0] for i in ims)+gap*(len(ims)-1)
    s=min(1.0,(aw-gap*(len(ims)-1))/sum(i.size[0] for i in ims),ah/max(i.size[1] for i in ims))
    ims=[i.resize((max(1,int(i.size[0]*s)),max(1,int(i.size[1]*s))),Image.LANCZOS) for i in ims]
    tw=sum(i.size[0] for i in ims)+gap*(len(ims)-1); x=area[0]+(aw-tw)//2
    for i in ims:
        im.paste(i,(x,area[1]+(ah-i.size[1])//2)); x+=i.size[0]+gap
    d.line([(30,y+RH),(W-30,y+RH)],fill=RULE,width=2)
def phase(name,ns,done=None):
    rows=len(ns)+(1 if done else 0)
    im=Image.new('RGB',(W,RH*rows),'white'); d=ImageDraw.Draw(im); y=0
    for n in ns:
        t,s,k=STEPS[n]; pics=[f"figs/asm_pic_{n:02d}.png"]
        if n==9: pics.append("figs/asm_pic_09_zoom.png")
        row(d,im,y,n,t,s,k,pics); y+=RH
    if done: row(d,im,y,"Done",done[0],done[1],"add",["figs/asm_full.png"])
    im.save(f"figs/asm_phase_{name}.png"); print(name,im.size)
if __name__=="__main__":
    phase("place",[1,2,3]); phase("rod",[4,5,6,7]); phase("nut",[8,9,10,11,12]); phase("spring",[13,14],("Assembly","6 parts, 2454.7 g"))
# ===== spring_gen.py =====
import cadquery as cq, numpy as np, math
R=36.25; RW=4.25
def make_spring(A, rotdeg=0.0, z0=27.25, flat=140.0):
    pitch=A/10.0
    helix=cq.Wire.makeHelix(pitch,A,R)           # right hand, starts at (R,0,0)
    t=np.array([0,2*math.pi*R,pitch]); t/=np.linalg.norm(t)
    pl=cq.Plane(origin=(R,0,0),xDir=(1,0,0),normal=tuple(t))
    prof=cq.Workplane(pl).circle(RW)
    body=prof.sweep(cq.Workplane(obj=helix),isFrenet=True).val()
    # flats: revolve the end faces about the axis, bottom backwards, top forwards
    ax0=cq.Vector(0,0,0); ax1=cq.Vector(0,0,1)
    faces=sorted(body.Faces(),key=lambda f:f.Center().z)
    def cap(zc):
        return [f for f in body.Faces() if f.geomType()=="PLANE"]
    planar=[f for f in body.Faces() if f.geomType()=="PLANE"]
    planar.sort(key=lambda f:f.Center().z)
    bot,top=planar[0],planar[-1]
    def rev(f,ang):
        w=f.outerWire()
        return cq.Solid.revolve(w,[],ang,ax0,ax1)
    out=body
    for f,sgn in ((bot,-1),(top,1)):
        for s in (sgn,-sgn):
            r=rev(f,s*flat)
            # keep the revolve that leaves the helix (no volume overlap)
            ov=body.intersect(r).Volume()
            if ov<1.0:
                out=out.fuse(r); break
    out=out.clean()
    out=out.rotate((0,0,0),(0,0,1),rotdeg).translate((0,0,z0))
    return out
if __name__=="__main__":
    s=make_spring(260)
    bb=s.BoundingBox(); print("vol",round(s.Volume(),1),"bbox z",round(bb.zmin,2),round(bb.zmax,2),"solids",len(s.Solids()))
    import pickle
    from crender import tessellate
    te=tessellate(s,0.04,0.12)
    V=np.concatenate([v for v,t,n,f in te])
    lo=V[V[:,2]<24.0]; hi=V[V[:,2]>291.0]
    print("bottom",len(lo),np.degrees(np.arctan2(lo[:,1].mean(),lo[:,0].mean())),"top",len(hi),np.degrees(np.arctan2(hi[:,1].mean(),hi[:,0].mean())))
# ===== final_cfg.py =====
from stage import *
from spring_gen import make_spring
from PIL import Image, ImageDraw
CFG=[("Compressed",160),("Preloaded",260),("Uncompressed",280)]
SPR={}
for n,A in CFG:
    SPR[A]=tessellate(make_spring(A,rotdeg=73.0),0.04,0.12)
def spec_for(A):
    d=A-260.0; sp=[]
    for k in ORDER:
        if k=="spring": sp.append((k,COL[k],False,(0,0,0)))
        elif k in ("rod","rodend","seat"): sp.append((k,COL[k],False,(0,0,d)))
        else: sp.append((k,COL[k],False,(0,0,0)))
    return sp
def scn(A):
    S=Scene(VDIR)
    for k,c,g,t in spec_for(A):
        S.add(SPR[A] if k=="spring" else TESS[k],c,g,t=t)
    return S
W2,H2=1700,520
S280=scn(280); lo,hi=S280.extent(); sc=1500/(hi[0]-lo[0]); cen=np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2])
rows=[]
for n,A in CFG:
    S=scn(A); img,info=S.render(W2,H2,sc,cen)
    f=mapper(S,sc,cen,W2,H2)
    L=398+(A-260)
    dim(img,f,(0,-60,-47),(0,-60,351+(A-260)),f"{L}")
    img.save(f"figs/asm_pic_15_{n.lower()}.png"); rows.append((n,A,L,img))
    print(n,A,L)
# stacked figure
from compose import W as CW, RH, pill, GRAY, RULE, NAVY
fig=Image.new('RGB',(CW,RH*3),'white'); d=ImageDraw.Draw(fig)
bbs=[np.array(r[3].convert('L'))<250 for r in rows]; m=np.logical_or.reduce(bbs); ys,xs=np.where(m)
box=(max(xs.min()-20,0),max(ys.min()-20,0),min(xs.max()+20,W2),min(ys.max()+20,H2))
for i,(n,A,L,img) in enumerate(rows):
    y=i*RH; d.text((40,y+RH/2-50),n,font=font(48,True),fill=NAVY,anchor="lm")
    d.text((40,y+RH/2),f"Spring length {A}",font=font(30),fill=GRAY,anchor="lm")
    d.text((40,y+RH/2+44),f"Overall {L}",font=font(30),fill=GRAY,anchor="lm")
    c=img.crop(box); s=min(1.0,(CW-620-30)/c.size[0],(RH-30)/c.size[1]); c=c.resize((int(c.size[0]*s),int(c.size[1]*s)),Image.LANCZOS)
    fig.paste(c,(620+(CW-620-30-c.size[0])//2,y+(RH-c.size[1])//2)); d.line([(30,y+RH),(CW-30,y+RH)],fill=RULE,width=2)
fig.save("figs/asm_phase_final.png"); print(fig.size)
fig.resize((940,fig.size[1]//2)).save("pf.png")

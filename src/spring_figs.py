import math, numpy as np
from PIL import Image, ImageDraw
from kit import font
INK=(26,26,26); GRN=(3,137,61); RED=(179,38,30); BLUE=(31,95,191); GREY=(85,85,85)
RC=36.25; RW=4.25
def path(L,segs):
    X=[];A=[];T=[]
    for kind,tag in segs:
        if kind=='helix': th=np.linspace(0,3600,9000); x=L*th/3600
        elif kind=='f0': th=np.linspace(0,140,420); x=np.zeros_like(th)
        else: th=np.linspace(3600,3740,420); x=np.full_like(th,L)
        X.append(x);A.append(np.radians(th));T+= [tag]*len(th)
    return np.concatenate(X),np.concatenate(A),np.array(T)
def render(L,segs,hl=(),scale=2.0,yaw=22,pitch=16,pad=14,pathline=False,SS=3,hlcol=(110,205,150)):
    ya,pb=math.radians(yaw),math.radians(pitch)
    def proj(x,y,z):
        x=x-L/2; X=x*math.cos(ya)+z*math.sin(ya); Z=-x*math.sin(ya)+z*math.cos(ya)
        Y=y*math.cos(pb)-Z*math.sin(pb); Z2=y*math.sin(pb)+Z*math.cos(pb); return X,-Y,Z2
    x,a,tag=path(L,segs); y=RC*np.cos(a); z=RC*np.sin(a)
    X,Y,Z=proj(x,y,z)
    # outward radial normal in view space
    nX,nY,nZ=proj(L/2,y,z)
    nY=-(nY); nvec=np.stack([nX/RC,-nY*0+ (-proj(L/2,y,z)[1])/RC,proj(L/2,y,z)[2]/RC],1)
    order=np.argsort(Z)
    r=RW*scale; X=X*scale; Y=Y*scale
    w=int(X.max()-X.min()+2*r+2*pad); h=int(Y.max()-Y.min()+2*r+2*pad)
    ox=-X.min()+r+pad; oy=-Y.min()+r+pad
    im=Image.new('RGBA',(w*SS,h*SS),(0,0,0,0)); d=ImageDraw.Draw(im)
    dep=Image.new('F',(w*SS,h*SS),-1e3); dd=ImageDraw.Draw(dep)
    light=np.array([-0.45,0.55,0.70]); light/=np.linalg.norm(light)
    zs=Z*scale
    for i in order:
        n=np.array([nvec[i,0]*.5,nvec[i,1]*.5,0.55]); n/=np.linalg.norm(n)
        sh=0.5+0.5*max(0.0,float(n@light))
        base=np.array(hlcol if tag[i] in hl else (206,209,214),float)*(0.6+0.4*sh)
        cx,cy=(X[i]+ox)*SS,(Y[i]+oy)*SS
        d.ellipse([cx-r*SS,cy-r*SS,cx+r*SS,cy+r*SS],fill=tuple(int(v) for v in base)+(255,))
        dd.ellipse([cx-r*SS,cy-r*SS,cx+r*SS,cy+r*SS],fill=float(zs[i]))
    D=np.array(dep); A=np.array(im)[:,:,3]>0
    D=np.where(A,D,D[A].min()-60)
    gy,gx=np.gradient(D); g=np.hypot(gx,gy)
    edge=g>2.2*SS*0.35
    from scipy.ndimage import binary_dilation
    edge=binary_dilation(edge,iterations=max(1,int(0.7*SS)))
    arr=np.array(im); arr[edge&binary_dilation(A,iterations=2)]=(26,26,26,255); im=Image.fromarray(arr)
    d=ImageDraw.Draw(im)
    if pathline:
        p=[proj(0,0,0),proj(L,0,0)]
        d.line([((q[0]*scale+ox)*SS,(q[1]*scale+oy)*SS) for q in p],fill=BLUE,width=int(3*SS))
        for q in p:
            cx,cy=(q[0]*scale+ox)*SS,(q[1]*scale+oy)*SS; d.ellipse([cx-5*SS,cy-5*SS,cx+5*SS,cy+5*SS],fill=BLUE)
    return im.resize((w,h),Image.LANCZOS)
def on_white(im,bg='white'):
    b=Image.new('RGBA',im.size,bg); b.alpha_composite(im); return b.convert('RGB')

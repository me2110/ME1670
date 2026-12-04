"""Nov 29, 2026: Preload Nut Ø51 bore fix, figure side. Drawing crops from the new drawing PNG, plus label patches on the
stage figures and a redraw of the one-shot revolve sketch (27/29 -> 25.5/27.5). Outputs go to out/, then to Layout_Rebuild/nut/.
Text fitting helper (textfit) inline at the top."""
# ---- textfit.py
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FONTS={'r':'/root/.fonts/roboto/Roboto-Regular.ttf','b':'/root/.fonts/roboto/Roboto-Bold.ttf','m':'/root/.fonts/roboto/Roboto-Medium.ttf'}
def render(text,size,w='r'):
    f=ImageFont.truetype(FONTS[w],size); l,t,r,b=f.getbbox(text)
    im=Image.new('L',(r+4,b+4),0); ImageDraw.Draw(im).text((2,2),text,font=f,fill=255); return im,f
def fit(img,box,text,w='r',fg=None,sizes=None):
    """find size and position of `text` inside box (x0,y0,x1,y1) of img. returns (size, x, y) of draw origin."""
    a=np.array(img.convert('RGB')).astype(np.float32)
    x0,y0,x1,y1=box; reg=a[y0:y1,x0:x1]
    bg=np.median(np.concatenate([reg[0],reg[-1]]),axis=0)
    ink=np.abs(reg-bg).sum(-1); ink=(ink/ink.max()*255).astype(np.float32)
    best=None
    for s in (sizes or range(10,48)):
        t,_=render(text,s,w); t=np.array(t).astype(np.float32)
        if t.shape[0]>ink.shape[0] or t.shape[1]>ink.shape[1]: continue
        r=cv2.matchTemplate(ink,t,cv2.TM_CCORR_NORMED); _,mv,_,ml=cv2.minMaxLoc(r)
        if best is None or mv>best[0]: best=(mv,s,x0+ml[0]+2,y0+ml[1]+2)
    return best
def draw(img,text,size,xy,fill,w='r',anchor=None):
    f=ImageFont.truetype(FONTS[w],size); ImageDraw.Draw(img).text(xy,text,font=f,fill=fill,anchor=anchor)
def width(text,size,w='r'):
    f=ImageFont.truetype(FONTS[w],size); return f.getlength(text)

# ---- build_dwg.py (drawing crops)
import numpy as np
from PIL import Image, ImageDraw, ImageChops
I='/mnt/user-data/uploads/QS Coilover/PreloadNut_page/images/'
big=Image.open('/mnt/user-data/uploads/QS Coilover/Rebuild/Preload Nut.PNG').convert('RGB')
W,H=big.size; s=0.278
bs=big.resize((round(W*s),round(H*s)),Image.LANCZOS)
FRONT=(100,746,1172,755); SECT=(1111,631,710,850); NOTES=(100,50,910,850)
def white(im,box):
    ImageDraw.Draw(im).rectangle(box,fill='white')
def dered(im):
    a=np.array(im).astype(int); m=(a[:,:,0]>90)&(a[:,:,0]-a[:,:,1]>40)&(a[:,:,0]-a[:,:,2]>40)
    a[m]=255; return Image.fromarray(a.astype(np.uint8))
def cut(b):
    x,y,w,h=b; return bs.crop((x,y,x+w,y+h))
def front():
    im=cut(FRONT); white(im,(1028,0,1172,178)); white(im,(1136,0,1172,755)); return im
def sect():
    im=dered(cut(SECT)); white(im,(0,290,120,850)); white(im,(420,0,710,120)); return im
def notes():
    im=cut(NOTES); white(im,(0,165,910,850)); return im
def join(*ims,gap=16):
    W_=sum(i.width for i in ims)+gap*(len(ims)-1); H_=max(i.height for i in ims)
    o=Image.new('RGB',(W_,H_),'white'); x=0
    for i in ims: o.paste(i,(x,0)); x+=i.width+gap
    return o
YEL=(241,196,15); PX,PY=13,11
def blue(a): return (a[:,:,2]>110)&(a[:,:,2]-a[:,:,0]>50)
def snap(im,old):
    a=np.array(im).astype(int); x0,y0,x1,y1=old
    bx0,bx1=max(0,x0-90),min(im.width,x1+90); by0,by1=max(0,y0-12),min(im.height,y1+12)
    m=blue(a[by0:by1,bx0:bx1])
    cols=m.sum(0)>0; runs=[];i=0;n=len(cols)
    while i<n:
        if cols[i]:
            j=i
            while j<n:
                k=j
                while k<n and cols[k]: k+=1
                # allow gaps < 9
                g=k
                while g<n and not cols[g] and g-k<9: g+=1
                if g<n and cols[g] and g-k<9: j=g; continue
                j=k; break
            runs.append((i,j)); i=j
        else: i+=1
    cx=(x0+x1)/2-bx0
    runs=[r for r in runs if r[1]-r[0]>6]
    r=min(runs,key=lambda r: 0 if r[0]<=cx<=r[1] else min(abs(r[0]-cx),abs(r[1]-cx)))
    sub=m[:,r[0]:r[1]]; rows=np.where(sub.sum(1)>4)[0]
    return (bx0+r[0]-PX, by0+rows.min()-PY, bx0+r[1]-1+PX, by0+rows.max()+PY)
def highlight(im,boxes):
    lay=Image.new('RGB',im.size,'white'); d=ImageDraw.Draw(lay)
    for b in boxes: d.rounded_rectangle(b,radius=7,fill=YEL)
    return ImageChops.multiply(im,lay)
OLD={'bore':[(207,372,302,427)],'hub':[(1351,129,1396,174),(113,372,206,427)],'pattern':[(999,348,1168,443)],
     'boss1':[(1471,17,1528,64),(1351,129,1396,174),(17,372,110,427)],'chamfer':[(9,239,192,288)],'r6':[(137,191,200,238)],
     'thread':[(789,117,1628,160),(467,415,676,466)]}

def bbox(im,win):
    import numpy as np
    a=np.array(im).astype(int)[win[1]:win[3],win[0]:win[2]]; m=blue(a); ys,xs=np.where(m)
    return (win[0]+xs.min()-PX, win[1]+ys.min()-PY, win[0]+xs.max()+PX, win[1]+ys.max()+PY)
F=front()
B51=snap(F,(207,372,302,427)); B64=snap(F,(113,372,206,427)); B80=snap(F,(17,372,110,427))
PAT=bbox(F,(975,335,1135,428))
O=1172+16  # section offset in joined images
S16=(1471-O,17,1528-O,64); S8=(1351-O,129,1396-O,174)
def sh(b,dx): return (b[0]+dx,b[1],b[2]+dx,b[3])
BOX={'bore':(F,[B51]),'pattern':(F,[PAT]),'hub':(join(F,sect()),[sh(S8,O),B64]),'boss1':(join(F,sect()),[sh(S16,O),sh(S8,O),B80]),
     'chamfer':(sect(),[(9,239,192,288)]),'r6':(sect(),[(137,191,200,238)]),'thread':(join(sect(),notes()),[(789,117,1628,160),(467,415,676,466)])}
import os; os.makedirs('out',exist_ok=True)
for k,(im,bx) in BOX.items():
    print(k,bx); highlight(im,bx).save(f'out/nut_dwg_{k}.png')
full=big.resize((round(W*0.134),round(H*0.134)),Image.LANCZOS).crop((0,0,1060,819)); full.save('out/nut_dwg_full.png')

# ---- oneshot.py
import numpy as np, math
from PIL import Image, ImageDraw
from scipy import ndimage

SRC='/mnt/user-data/uploads/QS Coilover/nut_oneshot_sketch.png'
O=Image.open(SRC).convert('RGB'); a=np.array(O).astype(int)
RED=(179,38,30); BLK=(26,26,26); BLU=(31,61,130)
blue=(a[:,:,2]-a[:,:,0]>40); white_px=(a.min(-1)>245)
DX=-14; X0,X1,Y0,Y1=698,747,150,403
b=a.copy()
S=np.zeros(a.shape[:2],bool); S[Y0:Y1,X0:X1]=True
move=S & ~blue & ~white_px
b[move]=255; ys,xs=np.where(move); b[ys,xs+DX]=np.minimum(b[ys,xs+DX],a[ys,xs])
# erase leaders incl. faint AA (outside the text)
for x0,y0,x1,y1 in ((684,227,734,253),(687,385,734,413)):
    reg=b[y0:y1,x0:x1]; m=(reg[:,:,2]-reg[:,:,0]>8)|(reg.min(-1)<235); reg[m]=255
# dim lines: re-line from 470 to arrow base with a clean column profile
for yl,xr in ((163,710),(202,729)):
    pass
# clear the chamfer corners (old shifted pixels) and restore ext lines after redraw
ext27=b[200:230,710].copy(); ext29=b[170:230,729].copy()
b[234:262,703:736]=255; b[377:403,703:736]=255
b[234:262,709:712]=255
im=Image.fromarray(b.astype(np.uint8))
SS=4; ov=Image.new('RGBA',(im.width*SS,im.height*SS),(0,0,0,0)); d=ImageDraw.Draw(ov)
P=lambda x,y:(x*SS,y*SS)
def arrow(p,q,col):
    (x0,y0),(x1,y1)=p,q; L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L
    hl,hw=12,4.5; bx,by=x1-ux*hl,y1-uy*hl
    d.line([P(x0,y0),P(bx,by)],fill=col+(255,),width=int(1.6*SS))
    d.polygon([P(x1,y1),P(bx-uy*hw,by+ux*hw),P(bx+uy*hw,by-ux*hw)],fill=col+(255,))
arrow((698,230.5),(717.5,250),BLU); arrow((690.5,411.5),(717.5,388.5),BLU)
w=int(3.2*SS)
d.line([P(710.5,262),P(710.5,380)],fill=BLK+(255,),width=w); d.line([P(710.5,263),P(729.5,241)],fill=BLK+(255,),width=w); d.line([P(728,241),P(750,241)],fill=BLK+(255,),width=w)
d.line([P(711,376),P(729.5,396)],fill=BLK+(255,),width=w); d.line([P(728,396),P(750,396)],fill=BLK+(255,),width=w)
ov=ov.resize(im.size,Image.LANCZOS); im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
dd=ImageDraw.Draw(im)
# extension lines down to the profile
c=np.array(im)
for x,y0,y1 in ((710,234,261),(730,234,240)):
    c[y0:y1,x]=(185,56,49)
im=Image.fromarray(c); dd=ImageDraw.Draw(im)
# re-line dim rows and relabel
for yl,xr,old,new,box in ((202,710,'27','25.5',(560,188,630,216)),(163,730,'29','27.5',(580,150,650,176))):
    prof=a[yl-2:yl+3,520].astype(np.uint8)
    c=np.array(im)
    for x in range(470,xr-16): c[yl-2:yl+3,x]=np.minimum(c[yl-2:yl+3,x],prof) if False else prof
    im=Image.fromarray(c); dd=ImageDraw.Draw(im)
    sc,s,x,y=fit(O,box,old,sizes=[18])
    dd.rectangle((box[0],box[1],box[2],yl-3),fill='white'); dd.rectangle((box[0],yl+3,box[2],box[3]),fill='white')
    c=np.array(im); c[yl-2:yl+3,box[0]:box[2]]=prof[:,None,:]; im=Image.fromarray(c); dd=ImageDraw.Draw(im)
    f=ImageFont.truetype(FONTS['r'],18); l,t,r,bb=f.getbbox(new)
    cx=(465+xr)/2; nx=cx-(l+r)/2
    dd.rectangle((nx+l-3,yl-2,nx+r+3,yl+2),fill='white')
    dd.text((nx,y),new,font=f,fill=RED)
# left column
ref=[fit(O,(30,y0,260,y0+26),t,sizes=[18]) for y0,t in ((131,'40 = 80 ÷ 2'),(158,'32 = 64 ÷ 2'),(212,'30 = 32 − 2'))]
print('ref',ref)
RX=min(r[2] for r in ref); RY=ref[0][3]; PITCH=(ref[2][3]-ref[0][3])/3
for k,box,new in ((-1,(30,104,260,130),'25.5 = 51 ÷ 2'),(2,(30,185,260,211),'27.5 = 25.5 + 2')):
    dd.rectangle(box,fill='white'); dd.text((RX,RY+k*PITCH),new,font=ImageFont.truetype(FONTS['r'],18),fill=RED)
im.save('out/nut_oneshot_sketch.png')

# ---- phase.py
import numpy as np
from PIL import Image, ImageDraw, ImageFont

D='/mnt/user-data/uploads/QS Coilover/'
def sample_ink(im,box):
    a=np.array(im.crop(box)).reshape(-1,3); s=a.sum(1); return tuple(int(v) for v in a[s.argmin()])
def replace_line(im,box,old,new,w='r'):
    sc,s,x,y=fit(im,box,old,w=w); col=sample_ink(im,box); print(old,'->',new,round(sc,3),s,x,y,col)
    d=ImageDraw.Draw(im); d.rectangle(box,fill='white'); d.text((x,y),new,font=ImageFont.truetype(FONTS[w],s),fill=col)
# body phase
im=Image.open(D+'nut_phase_body.png').convert('RGB')
replace_line(im,(40,728,700,778),'Ø54 circle, Through All,','Ø51 circle, Through All,')
# pill
box=(903,996,1096,1045); a=np.array(im)
sc,s,x,y=fit(im,(915,1000,1085,1042),'Ø54 THRU',w='b'); print('pill',sc,s,x,y)
f=ImageFont.truetype(FONTS['b'],s); l,t,r,b=f.getbbox('Ø54 THRU'); cx=x+(l+r)/2
d=ImageDraw.Draw(im)
# repaint pill interior text area with pill red, keeping rounded ends
d.rectangle((x+l-2,y+t-3,x+r+2,y+b+3),fill=(179,38,30))
l2,t2,r2,b2=f.getbbox('Ø51 THRU'); d.text((cx-(l2+r2)/2,y),'Ø51 THRU',font=f,fill='white')
im.save('out/nut_phase_body.png')
im2=Image.open(D+'nut_phase_slots.png').convert('RGB')
replace_line(im2,(40,2872,500,2912),'about 72 g','about 83 g')
im2.save('out/nut_phase_slots.png')

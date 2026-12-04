"""Spring seat tutorial figures (same pipeline as rod end v3): Greenshot PNGs (1920x1080), SW window physical (236,96)-(1502,888).
Coordinates below are logical (computer-use 1456-wide frame); P() converts. Callouts drawn at 4x and downsampled (antialiased)."""
import os, math
from PIL import Image, ImageDraw, ImageFont
F=os.path.expanduser('~/.fonts/roboto/')
RED=(179,38,30,255); WHITE=(255,255,255,255)
K=1920/1456; WIN=(236,96,1502,888); SS=4
OUT='fig'; os.makedirs(OUT,exist_ok=True)
def P(x,y): return (x*K, y*K)
def shot(n): return Image.open(f'raw/s{n:02d}.png').convert('RGB')

def measure_label(im,x,y,band=7,gap=9,maxlen=220):
    """Extent of an icon+label control around seed (physical). Background sampled left of seed run."""
    x,y=int(x),int(y)
    def col_busy(cx,bg):
        for yy in range(y-band,y+band+1):
            p=im.getpixel((cx,yy)); 
            if sum(abs(p[i]-bg[i]) for i in range(3))>90: return True
        return False
    from collections import Counter
    cnt=Counter(im.getpixel((xx,yy)) for xx in range(x-120,x+160,2) for yy in (y-band-2,y+band+2))
    bg=cnt.most_common(1)[0][0]
    # rightwards
    r=x; g=0; cx=x
    while cx<x+maxlen:
        if col_busy(cx,bg): r=cx; g=0
        else:
            g+=1
            if g>gap: break
        cx+=1
    l=x; g=0; cx=x
    while cx>x-maxlen:
        if col_busy(cx,bg): l=cx; g=0
        else:
            g+=1
            if g>gap: break
        cx-=1
    # vertical extent
    t=y; b=y
    for yy in range(y,y-30,-1):
        if any(sum(abs(im.getpixel((xx,yy))[i]-bg[i]) for i in range(3))>90 for xx in range(l,r+1,2)): t=yy
        else: break
    for yy in range(y,y+30):
        if any(sum(abs(im.getpixel((xx,yy))[i]-bg[i]) for i in range(3))>90 for xx in range(l,r+1,2)): b=yy
        else: break
    return (l-5,t-4,r+6,b+4)

FB=ImageFont.truetype(F+'Roboto-Bold.ttf',17*SS)
PURPLE=(106,61,154,255)
FPB=ImageFont.truetype(F+'Roboto-Bold.ttf',16*SS)
FMOD=ImageFont.truetype(F+'Roboto-Regular.ttf',13)
def modify_box(val):
    m=Image.open('/mnt/user-data/uploads/fc4c76f2-image.png').convert('RGBA')
    m=m.resize((201,134),Image.LANCZOS)
    d=ImageDraw.Draw(m); d.text((14,84),val,font=FMOD,fill=(20,20,20,255)); return m
def pill(ov,x,y,text,angle=0,minw=0):
    """purple rounded label centered at crop-local (x,y), rotated by angle (deg, counterclockwise)."""
    tb=ImageDraw.Draw(ov).textbbox((0,0),text,font=FPB)
    tw,th=tb[2]-tb[0],tb[3]-tb[1]
    w=max(tw+14*SS,minw*SS); h=th+10*SS
    im=Image.new('RGBA',(int(w)+4,int(h)+4),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((2,2,w+1,h+1),radius=h/2,fill=PURPLE,outline=WHITE,width=int(1.5*SS))
    d.text((2+w/2-(tb[0]+tb[2])/2,2+h/2-(tb[1]+tb[3])/2),text,font=FPB,fill=WHITE)
    im=im.rotate(angle,resample=Image.BICUBIC,expand=True)
    ov.alpha_composite(im,(int(x*SS-im.size[0]/2),int(y*SS-im.size[1]/2)))
def render(name,n,crop,targets,note=None,pills=(),paste=None):
    """crop: 'full' | (x0,y0,x1,y1) logical | ('c',cx,cy,w,h) centered physical size
    targets: list of ('ring',x,y) | ('label',x,y) | ('box',x0,y0,x1,y1) logical | ('sq',x,y,s) square box logical size s"""
    im=shot(n)
    if crop=='full': c=WIN
    elif crop[0]=='c':
        _,cx,cy,w,h=crop; cx,cy=P(cx,cy)
        G=(516,250,1470,804); x0=min(max(G[0],cx-w/2),G[2]-w); y0=min(max(G[1],cy-h/2),G[3]-h); c=(int(x0),int(y0),int(x0)+w,int(y0)+h)
    else:
        a=P(crop[0],crop[1]); b=P(crop[2],crop[3]); c=(int(a[0]),int(a[1]),int(b[0]),int(b[1]))
    out=im.crop(c); W,H=out.size
    ov=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0)); d=ImageDraw.Draw(ov)
    shapes=[]; bover={}
    for i,t in enumerate(targets):
        if isinstance(t[-1],dict) and 'b' in t[-1]:
            bx,by=P(*t[-1]['b']); bover[i]=(bx-c[0],by-c[1])
    targets=[t[:-1] if isinstance(t[-1],dict) else t for t in targets]
    if paste:
        mb,(qx,qy)=paste; out.paste(mb,(qx,qy),mb)
    for t in targets:
        k=t[0]
        if k=='ring':
            x,y=P(t[1],t[2]); x-=c[0]; y-=c[1]; r=19
            shapes.append(('e',x-r,y-r,x+r,y+r))
        elif k=='label':
            x,y=P(t[1],t[2]); l,tp,rr,b=measure_label(im,x,y)
            shapes.append(('r',l-c[0],tp-c[1],rr-c[0],b-c[1]))
        elif k=='box':
            a=P(t[1],t[2]); b=P(t[3],t[4]); shapes.append(('r',a[0]-c[0],a[1]-c[1],b[0]-c[0],b[1]-c[1]))
        elif k=='local':
            shapes.append(('r',)+tuple(t[1:5]))
        elif k=='sq':
            x,y=P(t[1],t[2]); s=t[3]*K/2; shapes.append(('r',x-s-c[0],y-s-c[1],x+s-c[0],y+s-c[1]))
    for s in shapes:
        box=[v*SS for v in s[1:]]
        if s[0]=='e': d.ellipse(box,outline=RED,width=3*SS)
        else: d.rounded_rectangle(box,radius=5*SS,outline=RED,width=3*SS)
    for pl in pills:
        px,py,txt,ang,mw=pl[:5]
        if len(pl)>5 and pl[5]=='L': px,py=P(px,py); px-=c[0]; py-=c[1]
        pill(ov,px,py,txt,ang,mw)
    d=ImageDraw.Draw(ov)
    if len(shapes)>1:
        R=14; placed=[]
        for i,s in enumerate(shapes,1):
            x0,y0,x1,y1=s[1:]
            cands=[(x1+R-2,y0-R+2),(x0-R+2,y0-R+2),(x1+R-2,y1+R-2),(x0-R+2,y1+R-2),(x1+R+3,(y0+y1)/2),(x0-R-3,(y0+y1)/2),((x0+x1)/2,y0-R-3),((x0+x1)/2,y1+R+3)]
            best=bover.get(i-1)
            for bx,by in ([] if best else cands):
                if bx-R<1 or by-R<1 or bx+R>W-1 or by+R>H-1: continue
                if any(math.hypot(bx-px,by-py)<2*R+4 for px,py in placed): continue
                best=(bx,by); break
            if best is None: best=(min(max(cands[0][0],R+1),W-R-1),min(max(cands[0][1],R+1),H-R-1))
            bx,by=best; placed.append(best)
            d.ellipse([(bx-R)*SS,(by-R)*SS,(bx+R)*SS,(by+R)*SS],fill=RED,outline=WHITE,width=2*SS)
            txt=str(i); gb=d.textbbox((0,0),txt,font=FB)
            gx=bx*SS-(gb[0]+gb[2])/2; gy=by*SS-(gb[1]+gb[3])/2
            d.text((gx,gy),txt,font=FB,fill=WHITE)
    ov=ov.resize((W,H),Image.LANCZOS)
    out=Image.alpha_composite(out.convert('RGBA'),ov).convert('RGB')
    ImageDraw.Draw(out).rectangle((0,0,W-1,H-1),outline=(190,190,190))
    out.save(f'{OUT}/{name}.png',optimize=True)
    return out.size

def ctr(x,y,w=620,h=460): return ('c',x,y,w,h)
CHECK=('sq',226,254,20); STAT=lambda x0,x1:('box',x0,661,x1,675)
CUTBTN=('box',394,108,427,148)
FIGS=[
 ('seat_s01_material_menu',1,(215,230,480,520),[('box',320,320,381,334)]),
 ('seat_s02_material_dialog',2,(352,147,967,598),[('box',358,177,588,193),('box',414,244,476,260),('box',812,578,851,594)]),
 ('seat_f1_01_top_plane',3,(215,230,470,420),[('box',237,342,298,358,{'b':(311,350)}),('sq',290,328,22,{'b':(290,304)})]),
 ('seat_f1_02_circle',4,ctr(780,400),[('ring',764,394),('ring',868,430)]),
 ('seat_f1_03_under',5,'full',[STAT(814,878)]),
 ('seat_f1_04_dim82',6,ctr(830,330),[('ring',855,340),('ring',905,245)],None,[(897,239,'Ø82',45,70,'L')]),
 ('seat_f1_05_modify',7,ctr(860,330),[('box',831,255,978,268),('sq',839,224,16)]),
 ('seat_f1_06_defined',8,'full',[STAT(808,866)]),
 ('seat_f1_07_boss',9,'full',[('box',186,108,229,148),('box',246,338,378,353),('box',246,392,378,407),CHECK]),
 ('seat_f2_01_chamfer_menu',10,(560,100,720,210),[('sq',607,156,14),('box',598,185,676,200)]),
 ('seat_f2_02_chamfer',11,'full',[('box',258,277,286,303),('ring',711,418),('box',242,555,362,569),('box',242,580,362,594),CHECK]),
 ('seat_f3_01_hole_type',12,'full',[('box',433,108,465,148),('sq',240,409,36),('box',222,530,362,545),('box',222,564,362,579)]),
 ('seat_f3_02_hole_specs',13,'full',[('box',222,340,362,354),('box',222,394,315,408),('box',246,414,358,472),('box',246,531,362,546)]),
 ('seat_f3_03_positions',14,'full',[('box',275,273,337,289),('ring',765,392)]),
 ('seat_f3_04_defined',15,'full',[STAT(850,910),CHECK]),
 ('seat_mass_button',16,(180,100,420,170),[('box',282,108,316,148)]),
 ('seat_mass_hole',17,(1037,121,1404,470),[('box',1069,349,1155,361)]),
 ('seat_f4_01_bottom_sketch',18,'full',[('ring',640,300),('sq',711,255,20)]),
 ('seat_f4_02_offset',19,'full',[('box',459,108,491,148),('box',246,291,362,306),('box',245,324,290,338),('ring',949,394),CHECK]),
 ('seat_f4_03_defined',20,'full',[STAT(808,866)]),
 ('seat_f4_04_cut',21,'full',[CUTBTN,('box',246,392,378,407),('box',245,413,318,427),CHECK]),
 ('seat_f4_05_measure',22,(560,195,1210,515),[('ring',606,345),('ring',700,487),('box',906,389,1012,400)]),
 ('seat_f5_01_sketch',23,'full',[('ring',655,394),('sq',722,348,20)]),
 ('seat_f5_02_circle',24,ctr(790,380),[('ring',765,394),('ring',836,323)]),
 ('seat_f5_03_dim49',25,ctr(880,300),[('ring',836,323),('ring',975,225)],None,[(971,220,'Ø49',38,66,'L')]),
 ('seat_f5_04_defined',26,'full',[STAT(808,866)]),
 ('seat_f5_05_cut',27,'full',[CUTBTN,('box',246,392,378,407),CHECK]),
 ('seat_f6_01_fillet',28,'full',[('box',594,108,620,148),('ring',669,400),('box',242,555,358,569),CHECK]),
 ('seat_mass_fillet',29,(1037,121,1404,470),[('box',1069,349,1155,361)]),
 ('seat_f7_01_top_plane',30,(215,230,470,420),[('box',237,359,298,374,{'b':(311,367)}),('sq',290,343,22,{'b':(290,319)})]),
 ('seat_f7_02_rectangle',31,ctr(880,400),[('ring',764,355),('ring',1000,432)]),
 ('seat_f7_03_midpoint',32,'full',[('ring',764,428),('ring',764,390),('box',222,491,290,505)]),
 ('seat_f7_04_dim17',33,ctr(940,400),[('ring',1000,415),('ring',1060,405)],None,[(1051,403,'17',90,52,'L')]),
 ('seat_f7_05_dim60',34,(645,250,1115,618),[('ring',880,357),('ring',880,598)],None,[(879,590,'60',0,52,'L')]),
 ('seat_f7_06_defined',35,'full',[STAT(808,866)]),
 ('seat_f7_07_cut',36,'full',[CUTBTN,('box',246,338,378,353),CHECK]),
 ('seat_f8_01_fillet',37,'full',[('box',594,108,620,148),('ring',750,304),('box',242,555,358,569),CHECK]),
 ('seat_mass_final',38,(1037,121,1404,470),[('box',1069,349,1155,361)]),
 ('seat_final_iso',39,(555,255,975,535),[]),
 ('seat_final_below',40,(505,235,1025,555),[]),
]
ICONS={'extruded_boss':(10,207,117),'hole_wizard':(10,448,117),'chamfer':(10,606,192),'offset':(20,474,117),'measure':(16,332,115),'fillet':(10,606,117)}
def icons():
    for n,(s,x,y) in ICONS.items():
        im=shot(s); px,py=P(x,y); im.crop((int(px-13),int(py-13),int(px+13),int(py+13))).save(f'{OUT}/icon_{n}.png')
if __name__=='__main__':
    import sys
    only=sys.argv[1:]
    for f in FIGS:
        if not only or any(o in f[0] for o in only): print(f[0], render(*f))
    icons()

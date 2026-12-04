"""Rod end tutorial figures v2: Greenshot PNGs (1920x1080), SW window physical (236,96)-(1502,888).
Coordinates below are logical (computer-use 1456-wide frame); P() converts. Callouts drawn at 4x and downsampled (antialiased)."""
import os, math
from PIL import Image, ImageDraw, ImageFont
F=os.path.expanduser('~/.fonts/roboto/')
RED=(179,38,30,255); WHITE=(255,255,255,255)
K=1920/1456; WIN=(236,96,1502,888); SS=4
OUT='fig3'; os.makedirs(OUT,exist_ok=True)
def P(x,y): return (x*K, y*K)
def shot(n): return Image.open(f'raw2/t{n:02d}.png').convert('RGB')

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
    shapes=[]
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
    for (px,py,txt,ang,mw) in pills: pill(ov,px,py,txt,ang,mw)
    d=ImageDraw.Draw(ov)
    if len(shapes)>1:
        R=14; placed=[]
        for i,s in enumerate(shapes,1):
            x0,y0,x1,y1=s[1:]
            cands=[(x1+R-2,y0-R+2),(x0-R+2,y0-R+2),(x1+R-2,y1+R-2),(x0-R+2,y1+R-2),(x1+R+3,(y0+y1)/2),(x0-R-3,(y0+y1)/2),((x0+x1)/2,y0-R-3),((x0+x1)/2,y1+R+3)]
            best=None
            for bx,by in cands:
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

B=('c',0,0,620,460)
def ctr(x,y,w=620,h=460): return ('c',x,y,w,h)
FIGS=[
 ('rodend_s01_material_menu',1,(215,230,480,520),[('box',309,319,381,334)]),
 ('rodend_s02_material_dialog',2,(352,147,967,598),[('box',358,175,588,191),('box',410,243,475,257),('box',812,577,851,593)]),
 ('rodend_f1_01_front_plane',3,(215,230,470,420),[('box',234,325,302,341),('sq',293,309,22)]),
 ('rodend_f1_02_axis_line',4,ctr(763,395),[('ring',763,554),('ring',763,236)]),
 ('rodend_f1_03_circle',5,ctr(763,395),[('ring',763,344),('ring',763,236)]),
 ('rodend_f1_04_outline',6,ctr(800,420),[('ring',763,554),('ring',892,554),('ring',892,530),('ring',856,530),('ring',856,400)]),
 ('rodend_f1_05_trim',7,'full',[('box',219,520,320,559),('box',222,563,332,585),('ring',655,330),('ring',810,441)]),
 ('rodend_f1_06_trimmed',8,ctr(770,395),[]),
 ('rodend_f1_07_dim_53',9,ctr(730,395),[('ring',763,490),('ring',695,392),('local',18,316,223,454)],None,[(255,222,'53',90,62)],(modify_box('53'),(20,320))),
 ('rodend_f1_08_arc',11,ctr(860,330),[('ring',839,268),('ring',985,245)],None,[(470,66,'R18',24,64)]),
 ('rodend_f1_09_diameter',12,(215,225,390,420),[('box',252,274,286,288),('sq',278,380,20)]),
 ('rodend_f1_10_dim_neck',17,ctr(760,440),[('ring',701,470),('ring',781,450),('ring',742,545)],None,[(287,366,'15.5',0,58)]),
 ('rodend_f1_11_dim_flange',19,ctr(760,440),[('ring',701,470),('ring',813,503),('ring',757,570)],None,[(305,398,'21.5',0,58)]),
 ('rodend_f1_12_dim_thick',20,ctr(790,440),[('ring',813,503),('ring',855,500)],None,[(388,312,'4',90,48)]),
 ('rodend_f1_13_defined',21,ctr(740,400),[]),
 ('rodend_f1_14_revolve',22,'full',[('ring',750,440)]),
 ('rodend_mass_button',23,(180,100,420,170),[('box',282,108,316,148)]),
 ('rodend_mass_revolve',24,(1037,121,1404,470),[('box',1069,349,1155,361)]),
 ('rodend_f2_01_rectangle',25,ctr(800,400),[('ring',805,455),('ring',890,235)]),
 ('rodend_f2_02_dim_8',27,ctr(800,430),[('ring',806,300),('ring',763,522),('ring',785,550)],None,[(290,378,'8',0,48)]),
 ('rodend_f2_03_chamfer_menu',28,(180,100,480,210),[('sq',354,154,14),('box',334,184,424,200)]),
 ('rodend_f2_04_chamfer',29,'full',[('box',242,289,318,303),('box',244,343,362,357),('box',244,363,362,377),('ring',801,380),('ring',855,460)]),
 ('rodend_f2_05_coincident',30,'full',[('ring',840,460),('ring',839,488),('box',224,509,292,525)]),
 ('rodend_f2_06_dim_angle',31,ctr(830,430),[('ring',820,450),('ring',801,380),('ring',814,488)],None,[(287,298,'62°',18,62)]),
 ('rodend_f2_07_defined',32,ctr(850,400),[]),
 ('rodend_f2_08_cut',33,'full',[('box',246,338,378,353)]),
 ('rodend_f2_09_mirror_tree',34,'full',[('sq',396,195,16)]),
 ('rodend_f2_10_mirror_plane',35,(215,180,560,480),[('box',424,321,491,337)]),
 ('rodend_f2_11_mirrored',36,ctr(760,395),[]),
 ('rodend_f3_01_sketch',37,'full',[('ring',785,330),('box',186,108,215,148)]),
 ('rodend_f3_02_concentric',38,'full',[('ring',775,265),('ring',763,222),('box',224,527,290,543)]),
 ('rodend_f3_03_dim_26',39,ctr(860,320),[('ring',811,285),('ring',955,232)],None,[(428,42,'Ø26',27,70)]),
 ('rodend_f3_04_defined',40,ctr(800,380),[]),
 ('rodend_f3_05_cut',41,'full',[('box',246,338,378,353)]),
 ('rodend_f3_06_done',42,ctr(760,395),[]),
 ('rodend_f4_01_edges',43,'full',[('ring',713,492),('ring',700,396),('box',242,554,360,569)]),
 ('rodend_f4_02_back_edge',44,'full',[('ring',690,342),('box',245,370,360,407)]),
 ('rodend_f4_03_done',45,ctr(760,410),[]),
 ('rodend_f5_01_dim',46,ctr(860,320),[('ring',831,264),('ring',962,232)],None,[(436,42,'Ø27.2',27,70)]),
 ('rodend_f5_02_defined',47,ctr(800,380),[]),
 ('rodend_f5_03_cut',48,'full',[('box',246,293,378,308),('box',246,316,378,331),('box',246,362,378,377),('box',246,416,378,431),('box',222,503,285,519)]),
 ('rodend_f5_04_mirror',49,'full',[('sq',396,195,16),('box',424,321,491,337)]),
 ('rodend_f6_01_circle',51,ctr(800,380),[('ring',762,393)]),
 ('rodend_f6_02_dim_15',52,ctr(860,340),[('ring',808,349),('ring',1000,245)],None,[(483,62,'Ø15',30,70)]),
 ('rodend_f6_03_defined',53,ctr(800,380),[]),
 ('rodend_f6_04_cut',54,'full',[('box',246,392,378,407)]),
 ('rodend_f6_05_final',55,ctr(760,410),[]),
 ('rodend_mass_final',56,(1037,121,1404,470),[('box',1069,349,1153,361)]),
]
if __name__=='__main__':
    for f in FIGS: print(f[0], render(*f))

# ===== layout.py =====
import re,os
from PIL import Image
NAVY='#003057'; LINE='#c9d2dc'; PANEL='#f5f7fa'; GRAY='#5b6470'
NOTE={'tip':('#E8F0FB','#1f5fbf'),'help':('#FDF6D8','#DDBD1D'),'hint':('#FBEAE8','#b3261e'),'check':('#eef7f1','#03893d')}
def img(src,alt,w=None,border=True):
    wh=f' width="{w}"' if w else ''
    b=' border: 1px solid #d0d0d0;' if border else ''
    return f'<img src="images/{src}" alt="{alt}"{wh} style="max-width: 100%; height: auto;{b}" />'
def nat(src,alt,border=True,div=1):
    w=Image.open(f'images/{src}').size[0]//div; return img(src,alt,w,border)
def badge(k): return f'<img src="images/badge_{k}.png" alt="{k}" width="22" height="22" style="vertical-align: middle; margin-right: 6px;" />'
def pill(sign):
    if not sign: return ''
    t,bg={'+':('+ Add','#03893d'),'m':('Mate',GRAY),'o':('Looks only',GRAY)}[sign]
    return f'<span style="background-color: {bg}; color: #ffffff; font-size: 13px; font-weight: bold; padding: 3px 10px; margin-left: 10px; vertical-align: middle;">{t}</span>'
def val(t): return f'<span style="background-color: #6A3D9A; color: #ffffff; font-weight: bold; padding: 1px 8px;">{t}</span>'
def band(name,rng=''):
    r=f' <span style="color: {GRAY}; font-size: 14px;">· {rng}</span>' if rng else ''
    return f'<p style="margin: 34px 0 10px 0; padding: 6px 14px; background-color: #e8edf3; border-left: 6px solid {NAVY}; font-size: 18px;"><strong style="color: {NAVY};">{name}</strong>{r}</p>'
CAP=f'style="margin: 0 0 6px 0; font-size: 12px; font-weight: bold; color: {GRAY};"'
class Box:
    def __init__(s,title,crumb='',sign=None):
        s.rows=[f'<tr><td colspan="2" style="background-color: {NAVY}; color: #ffffff; padding: 10px 14px; border: none;">'+(f'<span style="font-size: 12px; color: #c9d6e6;">{crumb}</span><br />' if crumb else '')+f'<span style="font-size: 22px; font-weight: bold; vertical-align: middle;">{title}</span>{pill(sign)}</td></tr>']
    def pair(s,result,drawing,line):
        cells=''
        if result: cells+=f'<td style="padding: 12px 14px; vertical-align: top; border: none;"><p {CAP}>RESULT</p>{result}</td>'
        if drawing: cells+=f'<td style="padding: 12px 14px; vertical-align: top; border: none;"><p {CAP}>PICK THESE</p>{drawing}</td>'
        if cells: s.rows.append(f'<tr><td colspan="2" style="padding: 0; border: none; background-color: {PANEL};"><table style="width: 100%; border-collapse: collapse;"><tbody><tr>{cells}</tr></tbody></table></td></tr>')
        if line: s.rows.append(f'<tr><td colspan="2" style="padding: 10px 14px; border: none; background-color: {PANEL}; border-top: 1px solid {LINE};"><p style="margin: 0;">{line}</p></td></tr>')
        return s
    def step(s,label,lines,pic='',nb=None):
        nb=len(lines) if nb is None else nb
        num=f'<td style="width: 44px; padding: 12px 0 0 14px; vertical-align: top; border: none; border-top: 1px solid {LINE};"><span style="font-size: 18px; font-weight: bold; color: {NAVY};">{label}</span></td>'
        body=f'<div style="margin-bottom: 8px;">{pic}</div>' if pic else ''
        body+=''.join(f'<p style="margin: 0 0 6px 0;">{badge(i+1) if (pic and i<nb) else ""}{t}</p>' for i,t in enumerate(lines))
        s.rows.append(f'<tr>{num}<td style="padding: 12px 14px 8px 8px; vertical-align: top; border: none; border-top: 1px solid {LINE};">{body}</td></tr>')
        return s
    def note(s,kind,inner):
        bg,bc=NOTE[kind]
        s.rows.append(f'<tr><td style="border: none;"></td><td style="padding: 0 14px 10px 8px; border: none;"><div style="padding: 6px 12px; background-color: {bg}; border-left: 5px solid {bc};">{inner}</div></td></tr>')
        return s
    def html(s): return f'<table style="width: 100%; border-collapse: collapse; border: 1px solid {LINE}; margin-bottom: 28px;"><tbody>'+'\n'.join(s.rows)+'</tbody></table>'
def make_badges(n=6):
    from PIL import ImageDraw,ImageFont
    f0='/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
    for k in range(1,n+1):
        S=176; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
        d.ellipse((8,8,S-8,S-8),fill=(179,38,30),outline=(255,255,255),width=14)
        f=ImageFont.truetype(f0,int(S*.52)); f.set_variation_by_name('Bold'); b=d.textbbox((0,0),str(k),font=f)
        d.text(((S-(b[2]-b[0]))/2-b[0],(S-(b[3]-b[1]))/2-b[1]),str(k),font=f,fill='white')
        im.resize((44,44),Image.LANCZOS).save(f'images/badge_{k}.png')
# ===== kit.py =====
import os, math
from PIL import Image, ImageDraw, ImageFont
VF='/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
def font(sz,bold=True):
    f=ImageFont.truetype(VF,int(sz))
    try: f.set_variation_by_name('Bold' if bold else 'Regular')
    except Exception: pass
    return f
RED=(179,38,30);GRN=(3,137,61);ORG=(255,140,26);PUR=(106,61,154);WHITE=(255,255,255)
SS=4
def _bez(a,c,b,n=60): return [((1-t)**2*a[0]+2*(1-t)*t*c[0]+t*t*b[0],(1-t)**2*a[1]+2*(1-t)*t*c[1]+t*t*b[1]) for t in [i/n for i in range(n+1)]]
def _head(d,tip,frm,size,col,grow=0):
    ang=math.atan2(tip[1]-frm[1],tip[0]-frm[0]); a,b=ang+math.radians(150),ang-math.radians(150)
    pts=[tip,(tip[0]+size*math.cos(a),tip[1]+size*math.sin(a)),(tip[0]+size*math.cos(b),tip[1]+size*math.sin(b))]
    if grow:
        cx=sum(p[0] for p in pts)/3;cy=sum(p[1] for p in pts)/3;k=1+grow/(size*0.2)
        pts=[(cx+(p[0]-cx)*k,cy+(p[1]-cy)*k) for p in pts]
    d.polygon(pts,fill=col)
def arrow(d,a,b,bend,col,lw,dot=True):
    L=math.hypot(b[0]-a[0],b[1]-a[1]);nx,ny=-(b[1]-a[1])/L,(b[0]-a[0])/L
    c=((a[0]+b[0])/2+nx*bend*L,(a[1]+b[1])/2+ny*bend*L);hs=lw*SS*6
    pts=_bez(a,c,b);body=[q for q in pts if math.hypot(q[0]-pts[-1][0],q[1]-pts[-1][1])>hs*0.8]
    d.line(body,fill=WHITE,width=int(lw*SS*2.4),joint='curve');d.line(body,fill=col,width=int(lw*SS*1.4),joint='curve')
    _head(d,pts[-1],body[-1],hs,WHITE,2*SS);_head(d,pts[-1],body[-1],hs,col)
    if dot:
        r=lw*SS*1.6;d.ellipse([a[0]-r-2*SS,a[1]-r-2*SS,a[0]+r+2*SS,a[1]+r+2*SS],fill=WHITE);d.ellipse([a[0]-r,a[1]-r,a[0]+r,a[1]+r],fill=col)
def shot(name,src,box,items,scale=1.0,R=None):
    im=Image.open(src).convert('RGB').crop(box)
    if scale!=1: im=im.resize((int(im.width*scale),int(im.height*scale)),Image.LANCZOS)
    W,H=im.size; R=R or int(min(max(W*0.016,11),26)); lw=max(3,R//5)
    ov=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0));d=ImageDraw.Draw(ov)
    def P(x,y): return ((x-box[0])*scale*SS,(y-box[1])*scale*SS)
    for it in items:
        if it[0] in('a','v','ra'):
            bend=it[5] if len(it)>5 else .15
            arrow(d,P(it[1],it[2]),P(it[3],it[4]),bend,{'a':GRN,'v':ORG,'ra':RED}[it[0]],lw,it[0]=='a')
    badges=[]
    for it in items:
        if it[0]=='r':
            n=it[1];x0,y0=P(it[2],it[3]);x1,y1=P(it[4],it[5]);anc=it[6] if len(it)>6 else 'tl'
            d.rectangle([x0,y0,x1,y1],outline=RED,width=lw*SS)
            c={'tl':(x0,y0),'tr':(x1,y0),'bl':(x0,y1),'br':(x1,y1),'l':(x0,(y0+y1)/2),'r':(x1,(y0+y1)/2),'t':((x0+x1)/2,y0),'b':((x0+x1)/2,y1)}[anc]
            if n: badges.append((n,)+c)
        elif it[0]=='c':
            n,cx,cy,rad=it[1:5];dx,dy=(it[5],it[6]) if len(it)>6 else (0,-1);px,py=P(cx,cy);rr=rad*scale*SS
            d.ellipse([px-rr,py-rr,px+rr,py+rr],outline=RED,width=lw*SS);k=math.hypot(dx,dy) or 1
            far=it[7] if len(it)>7 else 0
            bx,by=px+dx/k*(rr+far*R*SS),py+dy/k*(rr+far*R*SS)
            if far: d.line([(px+dx/k*rr,py+dy/k*rr),(bx,by)],fill=RED,width=lw*SS)
            if n: badges.append((n,bx,by))
    fp=font(max(14,R*0.95)*SS)
    for it in items:
        if it[0] not in ('t','w'): continue
        txt,x,y=it[1:4]; col=PUR if it[0]=='t' else RED; cx,cy=P(x,y); bb=d.textbbox((0,0),txt,font=fp); tw,th=bb[2]-bb[0],bb[3]-bb[1]
        px,py=10*SS,6*SS; bx=[cx-tw/2-px,cy-th/2-py,cx+tw/2+px,cy+th/2+py]
        d.rounded_rectangle([bx[0]-2*SS,bx[1]-2*SS,bx[2]+2*SS,bx[3]+2*SS],radius=th/2+py+2*SS,fill=WHITE)
        d.rounded_rectangle(bx,radius=th/2+py,fill=col)
        d.text((cx-(bb[0]+bb[2])/2,cy-(bb[1]+bb[3])/2),txt,font=fp,fill=WHITE)
    f=font(R*1.15*SS)
    for n,cx,cy in badges:
        d.ellipse([cx-R*SS,cy-R*SS,cx+R*SS,cy+R*SS],fill=RED,outline=WHITE,width=2*SS)
        bb=d.textbbox((0,0),str(n),font=f);d.text((cx-(bb[0]+bb[2])/2,cy-(bb[1]+bb[3])/2),str(n),font=f,fill=WHITE)
    out=Image.alpha_composite(im.convert('RGBA'),ov.resize((W,H),Image.LANCZOS)).convert('RGB')
    for it in items:
        if it[0]!='z': continue
        # ('z', n, tx,ty, hw,hh, ox,oy, mag, dx,dy): zoom inset of native region around (tx,ty)
        n,tx,ty,rz,hw,hh,ox,oy,mag=it[1:10]; dx,dy=(it[10],it[11]) if len(it)>11 else (1,1)
        zb=(int(tx-hw),int(ty-hh),int(tx+hw),int(ty+hh)); zs=scale*mag
        zi=shot(None,src,zb,[('c',n,tx,ty,rz,dx,dy,1.2)],zs,R=R)
        d2=ImageDraw.Draw(out); a0=((zb[0]-box[0])*scale,(zb[1]-box[1])*scale); a1=((zb[2]-box[0])*scale,(zb[3]-box[1])*scale)
        cx0,cy0=(a0[0]+a1[0])/2,(a0[1]+a1[1])/2; cx1,cy1=ox+zi.width/2,oy+zi.height/2
        vx,vy=cx1-cx0,cy1-cy0; t=min(((a1[0]-a0[0])/2)/abs(vx) if vx else 1e9,((a1[1]-a0[1])/2)/abs(vy) if vy else 1e9); cx0,cy0=cx0+vx*t,cy0+vy*t
        d2.line([(cx0,cy0),(cx1,cy1)],fill=WHITE,width=lw+3); d2.line([(cx0,cy0),(cx1,cy1)],fill=RED,width=max(2,lw-1))
        d2.rectangle([a0,a1],outline=RED,width=max(2,lw-1))
        d2.rectangle([ox-5,oy-5,ox+zi.width+4,oy+zi.height+4],fill=WHITE); d2.rectangle([ox-3,oy-3,ox+zi.width+2,oy+zi.height+2],fill=RED)
        out.paste(zi,(int(ox),int(oy)))
    if name: out.save(f'images/{name}.png',optimize=True)
    return out if name is None else out.size
# ===== shots.py =====
from kit import shot
K=1920/1456
D='/mnt/user-data/uploads/Rebuild/claude/2026-%s-Greenshot.png'
BOX=(200,75,1810,945); S=0.6
def f(*v): return [x*K for x in v]
def R(n,x0,y0,x1,y1,anc='tl'): return ('r',n,*f(x0,y0,x1,y1),anc)
def C(n,x,y,r=14,dx=0,dy=-1): return ('c',n,*f(x,y,r),dx,dy)
def A(x0,y0,x1,y1,b=.15): return ('a',*f(x0,y0,x1,y1),b)
SEL=lambda n: R(n,190,322,337,355)
TY={'coinc':400,'tan':473,'conc':498}
TYP=lambda n,t: R(n,190,TY[t]-11,300,TY[t]+11)
OK=lambda n: ('c',n,*f(197,234,13),1,-1,1.1)
def TN(x,y): return (200+x/0.4969, 75+y/0.4969)
def CN(n,x,y,r=12,dx=0,dy=-1): X,Y=TN(x,y); return ('c',n,X,Y,r/0.4969,dx,dy)
def AN(x0,y0,x1,y1,b=.15,kind='a'): a=TN(x0,y0); c=TN(x1,y1); return (kind,a[0],a[1],c[0],c[1],b)
def RN(n,x0,y0,x1,y1,anc='l'): a=TN(x0,y0); b=TN(x1,y1); return ('r',n,a[0],a[1],b[0],b[1],anc)
def PN(t,x,y): X,Y=TN(x,y); return ('t',t,X,Y)
MATE=lambda n: ('c',n,*f(277,106,20),0.5,1,1.1)
SH={
'a01_insert':('12-01 08_32_37',[R(1,192,396,335,410,'l'),R(2,192,499,335,513,'l'),C(3,197,234,22,-1,0),('ra',*TN(205,178),*TN(47,118),-.15),('w','Do not click in the graphics area to place it',*TN(345,170))]),
'a01_placed':('12-01 08_33_00',[R(1,200,357,365,372,'r')]),
'a01_appear':('12-01 08_33_28',[R(1,1200,253,1290,270,'r'),A(1197,533,843,457,-.2)]),
'a01_popup':('12-01 08_33_53',[('z',1,1140,603,18,110,55,560,40,2.6,0,1)]),
'a01_colored':('12-01 08_34_14',[]),
'a02_rod_in':('12-01 12_55_33',[]),
'a02_pick1':('12-01 12_57_06',[MATE(1),C(2,449,424,16,-1,0),SEL(3),C(4,1030,500,16,0,1)]),
'a02_conc':('12-01 12_57_24',[SEL(1),TYP(2,'conc'),OK(3)]),
'a02_done':('12-01 12_57_49',[]),
'a03_placed':('12-01 13_12_40',[AN(520,330,700,320,.35,'v'),PN('Wheel drag',610,375)]),
'a03_pick1':('12-01 13_13_25',[MATE(1),CN(2,610,245,14,-1,0),SEL(3),CN(4,330,285,14,0,1)]),
'a03_conc':('12-01 13_13_42',[SEL(1),TYP(2,'conc'),OK(3)]),
'a03_pulled':('12-01 13_14_29',[AN(560,215,660,150,.1),PN('Drag',690,125)]),
'a03_bottom':('12-01 13_16_01',[MATE(1),CN(2,468,250,14,1,1),SEL(3)]),
'a03_tip':('12-01 13_16_36',[AN(560,350,710,300,.3,'v'),PN('Wheel drag',640,385),CN(1,338,285,14,0,-1)]),
'a03_coinc':('12-01 13_16_55',[SEL(1),TYP(2,'coinc'),OK(3)]),
'a03_seated':('12-01 13_17_20',[]),
'a03_planes':('11-30 20_40_52',[SEL(1),R(2,430,436,520,450,'r'),OK(3)]),
'a03_aligned':('11-30 20_41_34',[]),
'a04_edge':('11-30 20_44_26',[C(0,818,560,26)]),
'a04_conc':('11-30 20_46_05',[SEL(1),TYP(2,'conc'),OK(3)]),
'a04_coinc':('11-30 22_38_46',[SEL(1),TYP(2,'coinc'),OK(3)]),
'a05_placed':('11-30 20_55_21',[]),
'a05_axes':('11-30 21_03_43',[SEL(1),TYP(2,'coinc'),OK(3)]),
'a05_section':('12-01 13_48_25',[('c',1,*f(808,160,13),0,1,1.2),RN(2,42,291,116,315,'r'),RN(3,42,317,112,329,'r'),AN(495,255,575,305,.1),PN('Drag',600,320),OK(4)]),
'a05_clash':('11-30 22_13_15',[]),
'a05_clear':('11-30 22_14_45',[]),
'a05_screw':('11-30 22_17_26',[R(1,280,273,335,290,'r'),R(2,190,507,300,527,'r'),SEL(3),R(4,240,563,330,577,'r'),OK(5)]),
'a05_distance':('11-30 22_22_38',[SEL(1),R(2,190,537,335,557,'r'),OK(3)]),
'a06_placed':('12-01 07_15_54',[]),
'a06_conc':('12-01 07_23_56',[SEL(1),TYP(2,'conc'),OK(3)]),
'a06_pulled':('12-01 07_33_22',[]),
'a06_tan_seat':('12-01 07_50_32',[SEL(1),TYP(2,'tan'),OK(3)]),
'a06_tan_pick':('12-01 13_36_00',[SEL(1),AN(560,110,680,95,.3,'v'),PN('Wheel drag',620,135),CN(2,352,250,16,-1,0)]),
'a06_tan_nut':('12-01 13_36_26',[SEL(1),TYP(2,'tan'),OK(3)]),
'a06_hide':('12-01 13_42_12',[('z',1,380,825,18,70,50,200,300,3.0,1,1)]),
'a06_axes':('12-01 13_42_56',[RN(1,104,91,214,104,'l'),RN(2,217,108,332,120,'r')]),
'a06_done':('12-01 13_43_29',[]),
'a07_picker':('12-01 13_43_58',[RN(1,499,106,655,118,'t')]),
'a07_comp':('12-01 13_44_48',[]),
'a07_unc':('12-01 13_45_34',[]),
'a07_pre':('12-01 13_47_17',[]),
}
if __name__=='__main__':
    for k,(t,it) in SH.items(): print(k,shot(k,D%t,BOX,it,S))
# fly-out tree inset for step 4.1 (native 1:1 crop)
FLY=('a03_flyout','12-01 13_13_25',(200,180,820,320),[('c',1,200+141/0.4969+2,75+78/0.4969,14,-0.3,1,1.3),('t','Click',200+141/0.4969+102,75+78/0.4969+50)])
if __name__=='__main__': print(shot(FLY[0],D%FLY[1],FLY[2],FLY[3],1.0,R=14))

# face insets, picked outside the Mate command (Dec 1)
INSETS=[('a06_seatface','12-01 13_40_36',(844,296,1528,880)),('a06_nutface','12-01 13_34_27',(604,330,1226,880))]
if __name__=='__main__':
    for n,t,b in INSETS: print(n,shot(n,D%t,b,[],S))

# Dec 1 pm: Marty's own captures for step 5 (1872x1033 and a 778x566 crop)
U='/mnt/user-data/uploads/'
if __name__=='__main__':
    print(shot('a04_pick',U+'7d5bf58b-image.png',(335,168,1840,950),[('z',1,912,455,20,50,50,720,15,2.8,-1,0),('c',2,900,705,24,0,1,0.6)],0.642))
    print(shot('a04_floor',U+'a9c94de0-image.png',(0,0,778,566),[],1.0))

# Dec 1 evening: Pack and Go (Greenshot captures)
PG=[('a08_menu','12-01 19_20_51',(f(150)[0],f(60)[0],f(700)[0],f(612)[0]),[('c',1,*f(265,74,13),-1,0.4,1.2),R(2,258,420,478,436,'r')],0.8),
    ('a08_dialog','12-01 19_21_19',(f(217)[0],f(40)[0],f(1239)[0],f(738)[0]),[R(1,232,187,1218,295,'tr'),('z',2,*f(560,540),20,*f(110,18),330,330,2.6,1,0)],0.72),
    ('a08_zip','12-01 19_22_40',(f(217)[0],f(40)[0],f(1239)[0],f(738)[0]),[('c',1,*f(236,593,10),0,1,1.3),('z',2,*f(745,566),26,*f(190,16),120,300,2.2,1,0),('c',3,*f(1041,566,16),0,-1,1.2),('c',4,*f(1076,716,16),-1,0,1.3)],0.72)]
if __name__=='__main__':
    for n,t,b,it,sc in PG: print(n,shot(n,D%t,tuple(int(v) for v in b),it,sc))

# Dec 7: Marty's capture for 6.3, axes picked in the Mate command (1513x957)
AX63=('a05_axes2','/mnt/user-data/uploads/e9d39b7d-image.png',(0,0,1513,957),
      [('z',1,620,808,22,70,40,175,125,2.3,1,0),('r',2,36,347,225,392,'r'),('z',3,1242,489,20,60,40,430,125,2.3,1,0)],0.638)
if __name__=='__main__':
    n,src,b,it,sc=AX63; print(n,shot(n,src,b,it,sc))
# ===== build.py =====
from layout import *
V=val
out=[]; alt=[]
def P(src,a,div=1,border=True):
    alt.append(f'{src}|{a}'); return nat(src,a,border,div)
def DD(src,a): alt.append(f'{src}|{a}'); return f'<p style="margin: 8px 0 0 0;">{img(src,a,900)}</p>'
def R(n,a): return P(f'asm_pic_{n:02d}.png',a,2,False)
HINT='When applying mates, select faces, planes or axes, never edges. An edge mate breaks as soon as a chamfer or fillet on that edge changes. Press X to turn on the {{selection_filter__filter_faces}}Faces filter so only faces can be picked.<br />Filters stay on until you turn them off. Press X again, or press F5 to open the Selection Filter toolbar and click {{selection_filter__clear_all_filters}}Clear All Filters. If you suddenly cannot pick something, check the filters first.'

out.append('<p>An <strong>assembly</strong> puts finished parts together and tells SolidWorks how they touch. Each <strong>mate</strong> removes some of a part\'s freedom to slide or turn, until it can only move the way the real part moves. Read the <a href="/courses/593354/pages/assembly-dos-and-donts">Assembly Dos and Don\'ts</a> before you start.</p>')
out.append(P('QS_Coilover_Assembly_BOM.png','Assembly drawing of the QS Coilover with balloons 1 to 6 and the bill of materials: 1 Cylinder, 2 Rod, 3 Rod End, 4 Spring Seat, 5 Preload Nut, 6 Spring.',1,False))
out.append('<h2>The Build</h2>')
for f,a in [('asm_phase2_place.png','Phase 1, Place. Step 1, place the Cylinder with the green check and give it a color.'),
            ('asm_phase2_rod.png','Phase 2, Rod group. Step 2 Rod to Cylinder, Concentric. Step 3 Rod End to Rod, Concentric and Coincident. Step 4 stop the twist, Coincident Right planes. Step 5 Spring Seat to Rod End, Concentric and Coincident.'),
            ('asm_phase2_nut.png','Phase 3, Preload nut. Step 6 nut on the Cylinder with temporary axes Coincident. Step 7 clear the threads in a section view. Step 8 Screw mate, 3 mm per revolution. Step 9 Distance 150 from the cylinder front to the flat back of the nut.'),
            ('asm_phase2_spring.png','Phase 4, Spring. Step 10 spring Sketch1 Concentric to the rod. Step 11 two Tangent mates, flats to the seats. Done, 6 parts, 2454.7 g.')]:
    out.append(f'<p style="margin: 0 0 6px 0;">{P(f,a,2,False)}</p>')

# 1
out.append(band('Place','Step 1'))
b=Box('1. Place the Cylinder','Place · Step 1 of 12','+')
b.pair(R(1,'Result. The Cylinder alone, fixed at the assembly origin.'),'','<strong>Fixed base part.</strong> The largest part goes in first and stays put. Every other part is mated to it.')
b.step('1.1',['{{standard__new}}File > New > Assembly. {{assembly__insert_components}}Insert Components opens on its own.','Click Browse, pick Cylinder.SLDPRT, click Open. Leave the configuration on Default.'])
b.step('1.2',['Cylinder is now in the list.','Configuration Default.','Click {{standard__ok}}the green check. Do not click in the graphics area. This is the only part placed this way.'],P('a01_insert.png','Insert Component PropertyManager with Cylinder in the list, configuration Default, and the gray Cylinder preview. The green check is circled, and a red flag in the empty graphics area reads Do not click in the graphics area to place it, with a red arrow pointing to the green check.'))
b.note('hint','The green check puts the part origin on the assembly origin and lines up its planes with the assembly planes. A click in empty space drops it wherever you clicked, at an angle the rest of the build inherits.'+DD('asm_anchor.png','Avoid, a base plate Fixed at an angle, its own origin and planes shown in orange well away from the assembly origin and planes shown in blue, with an empty Mates folder. Preferred, the part origin and planes coincide with the assembly origin and planes, held by three Coincident mates to the Front, Top and Right planes.'))
b.step('1.3',['The tree shows (f) in front of Cylinder. It is fixed.'],P('a01_placed.png','The Cylinder placed, with (f) Cylinder in the FeatureManager tree marked.'))
b.step('1.4',['Open the {{view__edit_appearance}}Appearances, Scenes and Decals tab on the right. Expand Appearances > Metal > Aluminum.','Drag blue anodized aluminum onto the Cylinder.'],P('a01_appear.png','Appearances tab with the Aluminum folder marked and a green arrow dragging blue anodized aluminum onto the gray Cylinder.'))
b.step('1.5',['Choose the part icon (Cylinder) in the pop-up so the color is saved in the part. It is the yellow block, fourth from the left.'],P('a01_popup.png','Appearance target pop-up over the highlighted Cylinder. A zoomed inset shows the pop-up icons with the yellow part icon, labeled Cylinder, circled.'))
b.note('help','No Appearances tab on the right? Turn off Simplified Interface. It hides the Task Pane tabs.')
b.step('1.6',['The Cylinder is blue.'],P('a01_colored.png','The Cylinder in blue anodized aluminum.'),nb=0)
b.note('tip','<strong>Try it.</strong> Color each part the same way as you bring it in. Pick any colors you like, as long as neighboring parts look different.')
b.step('1.7',['{{standard__save}}Save as QS Coilover Assembly.SLDASM in the same folder as your parts.'])
out.append(b.html())

# Rod group
out.append(band('Rod group','Steps 2 to 5'))
b=Box('2. Rod to Cylinder','Rod group · Step 2 of 12','m')
b.pair(R(4,'Result. The Rod inside the Cylinder bore.'),'','{{mates__concentric}}<strong>Concentric.</strong> Two round faces share one axis. The rod can still slide and turn.')
b.step('2.1',['{{assembly__insert_components}}Insert Components on the Assembly tab. Click Browse, pick Rod.SLDPRT, click Open.','Click in an open spot in the graphics area to drop it. The first part used the green check, every part after it is placed with a click. Put the Rod beside the Cylinder, not on top of it.','Color it the way you did in 1.4 and 1.5.'],P('a02_rod_in.png','The blue Cylinder with the Rod dropped beside it, not mated yet. Rod is listed in the tree with a minus sign because it can still move.'),nb=0)
b.step('2.2',['{{assembly__mate}}Mate on the Assembly tab. The Mate PropertyManager opens on the left.','Click the bore face inside the Cylinder. The Cylinder turns see-through so you can see the bore.','It shows up in Mate Selections.','Click the round face of the Rod.'],P('a02_pick1.png','Mate PropertyManager open with the Cylinder bore face in Mate Selections. The Cylinder is see-through with the bore highlighted, and the Rod still sits beside it. The Mate tool, the bore face, Mate Selections and the Rod face are marked 1 to 4.'))
b.step('2.3',['Both faces are listed. The Rod jumps into the bore as a preview.','{{mates__concentric}}Concentric is picked for you.','{{standard__ok}}Green check.'],P('a02_conc.png','Mate PropertyManager with the bore face and the Rod face in Mate Selections and Concentric marked, with the Rod previewed inside the see-through Cylinder.'))
b.note('tip','{{mates__concentric}}<strong>New mate: Concentric.</strong> What it does and what it removes. More in Introduction to Mates.'+DD('mates_concentric.png',"Concentric card. Before, a bolt floats beside and tilted from a hole in a block. After, the bolt is lined up on the hole's axis, a blue dash-dot line. Slide X, Slide Z, Turn X and Turn Z are removed, so 4 of 6. Slide Y and Turn Y stay free. Uses shown, a bolt in a hole, a shaft through a bearing, and a wheel on an axle, each removing 4."))
b.note('hint',HINT+DD('asm_edge_face.png','Two views of a stepped ring like the Spring Seat. Avoid, the circular edge of its hole is selected for a mate, shown as a thin blue line and circled in red, and Mate Selections lists Edge&lt;1&gt;@Spring Seat-1 in red. Preferred, the round face of the hole is selected, shaded blue, and Mate Selections lists Face&lt;1&gt;@Spring Seat-1 in green.'))
b.step('2.4',['The Rod sits in the bore.'],P('a02_done.png','The Rod concentric with the Cylinder bore.'),nb=0)
out.append(b.html())

b=Box('3. Rod End to Rod','Rod group · Step 3 of 12','m')
b.pair(R(5,'Result. The Rod End on the end of the Rod.'),'','{{mates__concentric}}{{mates__coincident}}<strong>Concentric and Coincident.</strong> The Rod End slides on until the rod tip touches the bottom of its bore.')
b.step('3.1',['{{assembly__insert_components}}Insert Components on the Assembly tab. Click Browse, pick RodEnd.SLDPRT, click Open.','Click in an open spot beside the Rod to drop it, not on top of it. Color it.','Rotate the view (hold the scroll wheel and drag) until you can see into the Rod End bore and the round face of the Rod at the same time. You can only click faces you can see.'],P('a03_placed.png','The gray Rod End sits off to the side of the Rod, its flange and bore facing the viewer. An orange curved arrow labeled Wheel drag shows rotating the view.'),nb=0)
b.step('3.2',['{{assembly__mate}}Mate.','Click the round wall inside the Rod End bore. When you hover over it, the whole bore lights up. The Rod End turns see-through.','Mate Selections shows Face, not Edge.','Click the round face of the Rod.'],P('a03_pick1.png','Mate PropertyManager with the Rod End bore face in Mate Selections. The Rod End is see-through with the bore wall highlighted in blue and circled. The Rod round face, still apart from the Rod End, is circled as the next pick.'))
b.step('3.3',['Both faces are listed. The Rod End jumps onto the Rod as a preview.','{{mates__concentric}}Concentric is picked for you.','{{standard__ok}}Green check.'],P('a03_conc.png','Mate PropertyManager with the Rod End bore face and the Rod face in Mate Selections and Concentric marked. The see-through Rod End is previewed on the end of the Rod.'))
b.note('help','Rod End facing the wrong way? Right-click the mate in the Mates folder and choose Flip Mate Alignment. Try the flip toggles before you add or delete mates.'+DD('asm_mate_flip.png','An isometric hinge whose two leaves have knuckles side by side on the pin, with an Angle mate between the leaf faces, and four side views looking along the pin. As mated, the leaf is at 30 degrees. Flip Dimension mirrors it to minus 30 degrees. Flipping Mate Alignment gives 150 degrees, which is 180 minus 30. Both flipped gives 210 degrees, a half turn from 30.'))
b.step('3.4',['Drag the Rod End back along the Rod so there is a gap between the rod tip and the Rod End. Concentric lets it slide, and now you can see both faces for the next mate.'],P('a03_pulled.png','The Rod End on the Rod axis, pulled back to leave a gap past the rod tip. A green arrow labeled Drag shows the Rod End being dragged away along the Rod.'),nb=0)
b.step('3.5',['{{assembly__mate}}Mate again for the second mate.','Look into the bore and click its flat bottom face. When you hover over it, only a circle lights up. If the whole bore lights up you are on the wall.','Mate Selections shows Face.'],P('a03_bottom.png','Mate PropertyManager open with one face in Mate Selections. Looking into the see-through Rod End, the flat bottom of the bore is highlighted in blue and circled.'))
b.step('3.6',['Rotate the view until you can see the flat end of the Rod, then click it.'],P('a03_tip.png','The view rotated so the flat end of the Rod faces the viewer through the gap, with the end face circled and a tooltip naming Boss-Extrude1 of Rod. An orange curved arrow labeled Wheel drag shows rotating the view.'))
b.note('help','Face hidden? Hover over the part in the way and press Tab to hide it, or right-click and use Select Other. Shift+Tab shows it again.')
b.step('3.7',['Both faces are listed. The Rod End snaps onto the Rod.','{{mates__coincident}}Coincident is picked for you.','{{standard__ok}}Green check.'],P('a03_coinc.png','Mate PropertyManager with the bore bottom and the Rod end face in Mate Selections and Coincident marked, with the Rod End previewed seated on the Rod.'))
b.note('tip','{{mates__coincident}}<strong>New mate: Coincident.</strong> What it does and what it removes. More in Introduction to Mates.'+DD('mates_coincident.png',"Coincident card. Before, a tilted block floats above a plate with the block's bottom face and the plate's top face selected. After, the block sits flat on the plate, still at its old position and turn. Six tiles show Slide Y, Turn X and Turn Z removed, so 3 of 6. Uses shown, face to face on a bracket and plate (removes 3), axis to axis on a bolt and hole (removes 4), and origin to origin on a block and plate (removes 3)."))
b.step('3.8',['The Rod End is seated on the Rod.'],P('a03_seated.png','The Rod End seated on the end of the Rod.'),nb=0)
b.note('tip','<strong>Why two mates.</strong> Concentric alone lets the Rod End slide right off the rod, like the hinge leaf below. Coincident takes away the slide. Give each part only the motion the real part has.'+DD('asm_dof.png','A hinge with two leaves whose knuckles sit side by side on the pin. Avoid, held only by a Concentric mate, with a green arrow showing it rotates and red arrows showing the moving leaf can also slide along the pin, shown slid apart. Preferred, Concentric plus Coincident between the knuckle ends, with only the rotation arrow.'))
out.append(b.html())

b=Box('4. Stop the Twist','Rod group · Step 4 of 12','m')
b.pair(R(6,'Result. Both eyes line up.'),'','{{mates__coincident}}<strong>Coincident planes.</strong> The Right planes of the two parts line up, so the eyes stay parallel. The rod still slides.')
b.step('4.1',['{{assembly__mate}}Mate. Then click the small arrow at the top left of the graphics area. The FeatureManager tree flies out over the model.'],P('a03_flyout.png','Close-up of the top left of the graphics area with the Mate PropertyManager open. The small arrow in front of Assem3 is circled and labeled Click.'))
b.step('4.2',['In the fly-out tree, click the arrow beside Cylinder to expand it and click Right Plane. Then expand RodEnd and click its Right Plane. Both land in Mate Selections.','Each Right Plane is in its own part\'s list, like this one under Cylinder.','{{mates__coincident}}Coincident, {{standard__ok}}green check.'],P('a03_planes.png','Mate with the fly-out FeatureManager tree open, the Cylinder Right Plane marked, and the Coincident preview.'))
b.step('4.3',['The eyes are lined up.'],P('a03_aligned.png','The Rod End eye lined up with the Cylinder eye.'),nb=0)
b.note('tip','<strong>Planes first.</strong> Every part has Front, Top and Right planes, and a feature edit can never delete them. Faces can disappear when a feature is remade. These parts were modeled with their origins on the axis, so plane mates line them up.'+DD('asm_plane_mates.png',"Both panels show each part's origin, orange for the bracket and purple for the shaft. Avoid, a bracket and a shaft whose Concentric and Coincident mates show red errors after the hole was remade with Hole Wizard, with the shaft and its origin left out of position. Preferred, both origins sit on the hole axis and three Coincident mates between the parts' Right, Top and Front planes hold the shaft in place."))
out.append(b.html())

b=Box('5. Spring Seat to Rod End','Rod group · Step 5 of 12','m')
b.pair(R(7,'Result. The Spring Seat against the back of the Rod End.'),'','{{mates__concentric}}{{mates__coincident}}<strong>Concentric and Coincident.</strong> The seat slides over the rod until its floor sits on the back face of the Rod End. The dished side faces the spring.')
b.step('5.1',['{{assembly__insert_components}}Insert Components on the Assembly tab. Click Browse, pick Spring Seat.SLDPRT, click Open.','Click in an open spot beside the Rod End to drop it. Color it.'])
b.step('5.2',['{{assembly__mate}}Mate. Rotate the view so you can see the outer rim of the Spring Seat and the side of the Rod. Click the round outer rim of the seat. It lights up blue, shown enlarged in the inset.','Click the round face of the Rod.','{{mates__concentric}}Concentric is picked for you. {{standard__ok}}Green check.'],P('a04_pick.png','Graphics area with the dark Spring Seat floating above the Rod, its C shaped opening facing left, and the Rod End and blue Cylinder below. The round outer rim of the seat, highlighted blue, is outlined and shown enlarged in an inset where it is circled and marked 1, and the round face of the Rod is circled and marked 2.'),nb=2)
b.step('5.3',['If the seat landed on top of the Rod End, drag it along the Rod so you can see both faces.','Before you start the next Mate, click the flat floor inside the seat. It is the ring highlighted in blue here, on the side facing the Rod End.','{{assembly__mate}}Mate. The seat floor is already in Mate Selections.','Rotate the view until you can see the flat back face of the Rod End (the face toward the Cylinder), then click it.'],P('a04_floor.png','The Spring Seat slid onto the Rod beside the Rod End, with the flat floor inside the seat, a narrow ring around the hole, highlighted in blue.'),nb=0)
b.step('5.4',['Both faces are in Mate Selections.','{{mates__coincident}}Coincident is picked for you.','{{standard__ok}}Green check.'],P('a04_coinc.png','Mate PropertyManager with Coincident marked between the seat floor and the back of the Rod End, seen through the transparent seat.'))
b.note('help','Seat facing the wrong way? Flip Mate Alignment on its Concentric mate.')
out.append(b.html())

# Nut
out.append(band('Preload nut','Steps 6 to 9'))
b=Box('6. Nut on the Cylinder','Preload nut · Step 6 of 12','m')
b.pair(R(8,'Result. The Preload Nut on the Cylinder.'),'','{{mates__coincident}}<strong>Coincident axes, temporary.</strong> Lines the nut up with the cylinder so you can see the threads. You delete it in step 8.')
b.step('6.1',['{{assembly__insert_components}}Insert Components on the Assembly tab. Click Browse, pick Preload Nut.SLDPRT, click Open.','Leave Configuration on Default.','Click in an open spot beside the Cylinder to drop it. Color it.'],P('a05_placed.png','The red Preload Nut dropped near the assembly.'),nb=0)
b.step('6.2',['View > Hide/Show > {{view__view_temporary_axes}}Temporary Axes turns on the axis of every round face.'],DD('asm_temp_axes.png','A bracket with a shaft through its hole and a dashed temporary axis running through both. The mates list shows Coincident1 between Axis1 of the hole and Axis2 of the shaft, and Coincident2 between their Front planes.'),nb=0)
b.step('6.3',['{{assembly__mate}}Mate. Click the dashed blue axis line that runs through the middle of the Cylinder. Press X first if the Faces filter is on, or the axes cannot be picked.','Mate Selections shows Axis&lt;1&gt;@Cylinder&lt;1&gt;. If it says Face or Edge, right-click it, choose Clear Selections and click the line again.','Click the dashed axis line through the middle of the nut.','{{mates__coincident}}Coincident.','{{standard__ok}}Green check.'],P('a05_axes2.png','Mate PropertyManager open with Axis&lt;1&gt;@Cylinder&lt;1&gt; in Mate Selections, marked 2. The Cylinder is see-through with its temporary axis shown as a blue dash-dot line down the middle, and the red Preload Nut sits off to the side with its own axis showing through the bore. Zoomed insets circle the Cylinder axis, marked 1, and the nut axis, marked 3.'),nb=3)
b.note('tip','<strong>Pro tip.</strong> You can skip the menu. Hover over any round face and its axis appears. Click it to use it in a mate.'+DD('asm_hover_axes.png','Three parts, each with the pointer hovering over a round face shaded orange and its temporary axis shown as a blue dash-dot line: a block with a rounded corner fillet, a block with an extruded cut hole, and a stepped shaft with a keyway. Each cursor is labeled Hover.'))
b.note('tip','The threaded Cylinder is slow to redraw. Right-click it and switch to the nothread configuration while you rotate. Switch back to Default for the thread steps.')
out.append(b.html())

b=Box('7. Clear the Threads','Preload nut · Step 7 of 12','m')
b.pair(R(9,'Result. Section view, nut threads sitting in the Cylinder threads.'),'','{{view__section_view}}<strong>Section View.</strong> Cuts the view, not the parts, so you can see the threads.')
b.step('7.1',['{{view__section_view}}Section View on the heads-up toolbar.','Under Section 1, pick the plane to cut on. Front, Top and Right are the three buttons, and the plane name shows below them. Right Plane cuts this coilover down its middle, through the threads.','Offset distance slides the cut parallel to that plane. Leave it at 0 here. You can also drag the arrow on the cutting plane to slide it, or drag the rings to tilt it.','{{standard__ok}}Green check.'],P('a05_section.png','Section View PropertyManager with the Section 1 plane buttons and Right Plane marked, the offset distance marked, and the green check marked. In the graphics area the assembly is cut along the Right Plane, and a green arrow labeled Drag shows dragging the orange arrow handle to slide the cut.'))
b.step('7.2',['Zoom in on the nut. The threads overlap.'],P('a05_clear.png','Section close-up, the red nut threads overlapping the blue Cylinder threads, with the overlap shaded dark.'),nb=0)
b.step('7.3',['Drag the nut along the axis until the threads sit in each other\'s grooves. It slides and turns because only the axes are mated. Then click {{view__section_view}}Section View again to turn the cut off.'],P('a05_clash.png','Section close-up after moving the nut, the threads nest with no overlap.'),nb=0)
out.append(b.html())

b=Box('8. Screw Mate','Preload nut · Step 8 of 12','m')
b.pair(R(10,'Result. The nut threaded onto the Cylinder.'),'','{{mates__screw}}<strong>Screw.</strong> Turning the nut moves it along the axis, 3 mm per turn, like the real thread.')
b.step('8.1',['{{assembly__mate}}Mate. Open the Mechanical tab at the top of the Mate PropertyManager.','Click {{mates__screw}}Screw.','Mate Selections: the outer round face of the nut and the smooth outer face of the Cylinder.',f'Distance/revolution {V("3")} mm.','{{standard__ok}}Green check.'],P('a05_screw.png','Mate PropertyManager Mechanical tab with Screw, two faces, and 3.00 mm per revolution marked.'))
b.step('8.2',['At the bottom of the FeatureManager tree, expand the Mates folder. Right-click the {{mates__coincident}}Coincident from step 6 (the one between the two axes) and choose Delete, then Yes. Screw already keeps the nut on the axis.'])
b.note('hint','Never leave two mates doing the same job. The repeat makes the assembly over defined and fragile.'+DD('asm_redundant.png','Avoid, a Mates folder with three Coincident mates plus a Parallel1 mate in red, and the assembly Over Defined. Preferred, the same three Coincident mates only, Fully Defined.'))
b.note('check','Drag the nut. It turns and travels along the Cylinder.')
out.append(b.html())

b=Box('9. Lock the Distance','Preload nut · Step 9 of 12','m')
b.pair(R(12,'Result. The nut 150 mm from the front of the Cylinder.'),'','{{mates__distance}}<strong>Distance.</strong> Fixes the nut so it sets the overall length when the spring changes.')
b.step('9.1',['{{assembly__mate}}Mate. The front face of the Cylinder (next to the thread chamfer) and the flat back face of the nut.',f'Click {{{{mates__distance}}}}Distance and type {V("150")} mm in the box.','{{standard__ok}}Green check.'],P('a05_distance.png','Mate PropertyManager with two faces and Distance 150 marked.'))
b.note('tip','{{mates__distance}}<strong>New mate: Distance.</strong> What it does and what it removes. More in Introduction to Mates.'+DD('mates_distance.png',"Distance card. Before, a tilted block floats high above a plate with the block's bottom face and the plate's top face selected. After, the block is level with a 12 gap. Slide Y, Turn X and Turn Z are removed, so 3 of 6. Uses shown, a 0.3 clearance gap, a part placed 25 from an edge, and two plates spaced 20 apart on standoffs, each removing 3."))
b.note('help','Nut on the wrong side? Click Flip Dimension in the Distance mate.')
out.append(b.html())

# Spring
out.append(band('Spring','Steps 10 and 11'))
b=Box('10. Spring on the Rod','Spring · Step 10 of 12','m')
b.pair(R(13,'Result. The spring centered on the rod.'),'','{{mates__concentric}}<strong>Concentric with a sketch line.</strong> Sketch1 is the path the coils were swept along, so it is the true center of the spring.')
b.step('10.1',['{{assembly__insert_components}}Insert Components on the Assembly tab. Click Browse, pick Spring.SLDPRT, click Open.','Set Configuration to Preloaded.','Click in an open spot beside the assembly to drop it. Color it.'],P('a06_placed.png','The Spring dropped beside the assembly.'),nb=0)
b.step('10.2',['Drag the Rod End out so the whole spring fits between the nut and the seat, like you would with real parts.'],P('a06_pulled.png','The Rod End pulled out, leaving room for the spring.'),nb=0)
b.step('10.3',['In the tree, expand Spring, then Sweep1. Click Sketch1 and choose Show on the context toolbar. A straight line appears down the center of the spring.'])
b.step('10.4',['Press F5 for the Selection Filter toolbar. Turn on {{selection_filter__filter_sketch_segments}}Sketch Segments and {{selection_filter__filter_faces}}Faces, so you can pick both the sketch line and the Rod face. The Faces filter alone will not pick a sketch line.','{{assembly__mate}}Mate. Click the Sketch1 line, then the round face of the Rod.','{{mates__concentric}}Concentric.','{{standard__ok}}Green check.','Click {{selection_filter__clear_all_filters}}Clear All Filters.'],P('a06_conc.png','Mate PropertyManager with Concentric between the spring Sketch1 line and the Rod.'))
out.append(b.html())

b=Box('11. Flats to the Seats','Spring · Step 11 of 12','m')
b.pair(R(14,'Result. Both spring flats seated, one on the Spring Seat and one on the nut.'),'','{{mates__tangent}}<strong>Tangent.</strong> A round end of the spring touches a flat face. Either end works.')
b.step('11.1',['Find the face first. On the Spring Seat it is the narrow flat ring around the outside of the dished side, shown here in blue with the other parts hidden. Inside the Mate command the seat turns see-through, so know where it is before you start.'],P('a06_seatface.png','Close-up of the Spring Seat dished side with only the narrow flat outer ring highlighted in blue. The Rod passes through the center.'),nb=0)
b.step('11.2',['{{assembly__mate}}Mate. Click that flat ring on the Spring Seat. Rotate the view until you can see the round end coil of the spring next to it, then click the coil.','{{mates__tangent}}Tangent.','{{standard__ok}}Green check.'],P('a06_tan_seat.png','Mate PropertyManager with Tangent between the seat flat and the spring end.'))
b.note('tip','{{mates__tangent}}<strong>New mate: Tangent.</strong> What it does and what it removes. More in Introduction to Mates.'+DD('mates_tangent.png','Tangent card. Before, a cylinder floats above a plate with its axis pitched up. After, it rests on the plate with a line of contact. Slide Y and Turn X are removed, so 2 of 6. Uses shown, a wheel on a track (removes 2), a ball on a surface (removes 1), and two touching rollers (removes 2).'))
b.note('help','Spring cutting through the seat? Right-click the Tangent and choose Flip Mate Alignment.')
b.step('11.3',['Now the nut. Before you start the Mate, click the flat face of the nut that faces the spring. It is the narrow ring between the slots, highlighted in blue here. Not the curved face inside it, and not the outside of the nut. The status bar shows no radius when you have the flat face.'],P('a06_nutface.png','Close-up of the red Preload Nut with only the narrow flat ring between the slots highlighted in blue, on the side facing the spring.'),nb=0)
b.step('11.4',['{{assembly__mate}}Mate. The nut face you picked is already in Mate Selections.','Rotate the view until you can see the round end coil of the spring next to the nut, then click it.'],P('a06_tan_pick.png','Mate PropertyManager with the nut face in Mate Selections. The view is rotated to show the spring end coil next to the see-through nut, with the coil highlighted and circled, a tooltip naming Revolve1 of Spring, and an orange arrow labeled Wheel drag.'))
b.step('11.5',['Both faces are listed. The spring end coil moves onto the nut face, and the Rod End pulls back in.','{{mates__tangent}}Tangent.','{{standard__ok}}Green check.'],P('a06_tan_nut.png','Mate PropertyManager with the nut face and the spring end coil in Mate Selections and Tangent marked. The end coil, highlighted, sits against the spring side of the nut.'))
b.note('help','Coil inside the nut? Flip the alignment with {{mates__aligned}}Aligned or {{mates__anti_aligned}}Anti-Aligned so the coil sits on the outside of the nut face.')
b.step('11.6',['Clean up. In the tree, under Spring > Sweep1, click Sketch1 and choose {{assembly__hide_show_components}}Hide.'],P('a06_hide.png','Context toolbar on Sketch1. A zoomed inset shows the toolbar with the Hide icon, an eye with a slash, circled.'))
b.step('11.7',['View > Hide/Show.','{{view__view_temporary_axes}}Temporary Axes off.'],P('a06_axes.png','View menu, Hide/Show submenu with Temporary Axes marked.'))
b.note('tip','A pro turns off sketches and temporary axes as soon as they are used. Nothing extra on the screen.')
b.step('11.8',['The assembly is done.'],P('a06_done.png','The finished coilover with no sketches or axes showing.'),nb=0)
out.append(b.html())

# Final check
b=Box('Final Check')
b.step('1',['Click the Spring in the graphics area. Open the configuration list on the context toolbar that pops up.'],P('a07_picker.png','Context toolbar on the Spring with the configuration list open, Compressed, Preloaded and Uncompressed.'))
b.step('2',['Compressed. The rod slides in and the whole coilover gets shorter.'],P('a07_comp.png','Right view, Compressed spring, the coilover at its shortest.'),nb=0)
b.step('3',['Uncompressed. The coilover is at its longest. The nut stays at 150, so only the Rod End moves.'],P('a07_unc.png','Right view, Uncompressed spring, the coilover at its longest.'),nb=0)
b.step('4',['Set it back to Preloaded. {{standard__save}}Save.'],P('a07_pre.png','Right view, Preloaded spring.'),nb=0)
b.note('check','Mates folder: 4 {{mates__concentric}}Concentric, 3 {{mates__coincident}}Coincident, 1 {{mates__screw}}Screw, 1 {{mates__distance}}Distance, 2 {{mates__tangent}}Tangent. Eleven mates in all.')
out.append(b.html())

# Pack and Go (Dec 1)
out.append(band('Submit','Step 12'))
b=Box('12. Pack and Go','Submit · Step 12 of 12')
b.pair('','','<strong>Pack and Go.</strong> Collects the assembly and every part it uses into one zip file, wherever those parts are saved.')
b.step('12.1',['{{standard__save}}Save the assembly. Pack and Go packs the files saved on disk, so unsaved changes are left out.'])
b.note('hint','<strong>An assembly file does not contain its parts.</strong> The .SLDASM file only stores links to each .SLDPRT file. Send the assembly alone and it opens with every part missing: an empty tree full of errors, and no credit. Every assembly you hand off, in this class or at a job, goes out as a complete package of the assembly and all of its parts.')
b.step('12.2',['Open the File menu.','Click Pack and Go.'],P('a08_menu.png','The SolidWorks File menu open over the coilover assembly, with File marked 1 and Pack and Go marked 2.'))
b.step('12.3',['The list shows the assembly and all six parts, each checked.','Check the count. Total must be 7: 1 assembly and 6 parts.'],P('a08_dialog.png','Pack and Go dialog listing QS Coilover Assembly-Tutorial.SLDASM and its six parts, Cylinder, Preload Nut, Rod, RodEnd, Spring Seat and Spring, all checked, marked 1. A zoomed inset shows Total: 7, marked 2.'))
b.note('hint','<strong>Total not 7, or a part missing from the list?</strong> Stop. Close Pack and Go, open the assembly and fix the missing part first. Pack and Go can only pack what the assembly can find.')
b.step('12.4',['Check Save as zip file.','The zip takes the name of your assembly and ends in .zip.','Click Browse and pick a folder you can find again, like your Desktop, then click Select Folder.','Click Save.'],P('a08_zip.png','Pack and Go dialog with Save as zip file checked, marked 1. A zoomed inset of the path shows the file name QS Coilover Assembly-Tutorial.zip, marked 2. The Browse button is marked 3 and the Save button is marked 4.'))
b.note('help','Leave Flatten to single folder on, so all seven files sit together in the zip. Leave the other options as they are.')
b.step('12.5',['Check the zip. Open it in File Explorer and count seven files: one .SLDASM and six .SLDPRT.'])
b.note('tip','<strong>Pro check.</strong> Extract the zip to a new, empty folder and open the .SLDASM from there. If it opens with no missing file messages and all six parts in the tree, the package is complete. This is exactly what the person who receives your files will do.')
b.step('12.6',['Upload the zip to QS Coilover: Submit All Files Here.'])
b.note('hint','<strong>Do not zip the folder yourself.</strong> A zip made in File Explorer holds only what is in that one folder. If a part was saved in Downloads or OneDrive, it is left behind and you will not notice until the grader opens your assembly. Do not rename or move part files in File Explorer either, or the assembly loses its links. Pack and Go follows the links, so it finds every part.')
out.append(b.html())

th='style="border: 1px solid #c9d2dc; padding: 6px 10px; text-align: left; background-color: #e8edf3;"'; td='style="border: 1px solid #c9d2dc; padding: 6px 10px;"'
out.append('<h2>Another Way</h2>')
aw=[('Mate the Cylinder to the assembly origin and planes','Works, and it is the cleanest base. The green check does the same in one click.'),
    ('Mate the Spring Seat to the Cylinder','The seat moves with the Rod End in real life, so it is mated to the Rod End.'),
    ('Concentric for the nut in step 6','Same result as the axes. Either one is deleted after the Screw mate.')]
out.append(f'<table style="width: 100%; border-collapse: collapse;"><tbody><tr><th {th}>Instead of</th><th {th}>Why we did not</th></tr>'+''.join(f'<tr><td {td}><strong>{a}</strong></td><td {td}>{c}</td></tr>' for a,c in aw)+'</tbody></table>')
import re as _re
from PIL import Image as _Im
def _ico(m):
    fn=f'swi_{m.group(1)}.png'; w,h=_Im.open('images/'+fn).size
    return f'<img src="images/{fn}" alt="" width="{w}" height="{h}" style="vertical-align: middle; margin-right: 4px;" />'
body='\n'.join(out).replace('—','').replace('–','')
body=_re.sub(r'\{\{(\w+)\}\}',_ico,body)
assert '{{' not in body
open('body.html','w').write(body)
open('index.html','w').write('<!DOCTYPE html><html><head><meta charset="utf-8"><title>QS Coilover: Assembly</title></head><body style="font-family: Roboto, Arial, sans-serif; max-width: 980px; margin: 24px auto; padding: 0 16px; color: #222;"><h1>QS Coilover: Assembly</h1>'+body+'</body></html>')
open('alt.txt','w').write('\n'.join(dict.fromkeys(alt)))
import re; print(len(body), re.findall(r'[—–]',body))
# ===== compose2.py =====
from compose import *
import compose
NEW=[(1,1,"Place the Cylinder","Green check, then give it a color","add"),
(2,4,"Rod to Cylinder","Concentric, faces only","mate"),
(3,5,"Rod End to Rod","Concentric and Coincident","mate"),
(4,6,"Stop the twist","Coincident, Right planes","mate"),
(5,7,"Spring Seat to Rod End","Concentric and Coincident","mate"),
(6,8,"Nut on the Cylinder","Temporary axes, Coincident","mate"),
(7,9,"Clear the threads","Section view, then move the nut","mate"),
(8,10,"Screw mate","3 mm per revolution","mate"),
(9,12,"Lock the distance","Distance 150, front to flat back","mate"),
(10,13,"Spring to the rod","Concentric, Sketch1 to rod face","mate"),
(11,14,"Flats to the seats","2X Tangent","mate")]
def ph(name,ns,done=None):
    rows=len(ns)+(1 if done else 0)
    im=Image.new('RGB',(W,RH*rows),'white'); d=ImageDraw.Draw(im); y=0
    for n in ns:
        disp,p,t,s,k=[r for r in NEW if r[0]==n][0]
        pics=[f"figs/asm_pic_{p:02d}.png"]+(["figs/asm_pic_09_zoom.png"] if p==9 else [])
        row(d,im,y,disp,t,s,k,pics); y+=RH
    if done: row(d,im,y,"Done",done[0],done[1],"add",["figs/asm_full.png"])
    im.save(f"figs/asm_phase2_{name}.png"); print(name,im.size)
ph("place",[1]); ph("rod",[2,3,4,5]); ph("nut",[6,7,8,9]); ph("spring",[10,11],("Assembly","6 parts, 2454.7 g"))
# ===== ddk/figs_asm.py =====
"""The Assembly Dos and Don'ts figures reused on the QS Coilover Assembly page. Functions copied unchanged from claude/dd_figkit/figs_asm.py."""
from figs_d import *
import math

def planes3(size=55,labels=True):
    s=size
    for pts,lab in (([(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],"Front"),
                    ([(-s,0,-s),(s,0,-s),(s,0,s),(-s,0,s)],"Top"),
                    ([(0,-s,-s),(0,s,-s),(0,s,s),(0,-s,s)],"Right")):
        q=[F.T(P(p)) for p in pts]
        a('<polygon points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in q)+f'" fill="#cfe0f5" fill-opacity="0.22" stroke="{BLUE}" stroke-width="1.1" stroke-dasharray="6 4"/>')
        if labels: text(q[2][0]+4,q[2][1]-6,lab,13,BLUE,anchor="start")
def triad(o=(0,0,0),L=22):
    for d,c in (((L,0,0),RED),((0,L,0),GRN),((0,0,L),BLUE)):
        p0=F.T(P(o)); p1=F.T(P((o[0]+d[0],o[1]+d[1],o[2]+d[2])))
        line(*p0,*p1,c,2.4); arrow(*p1,math.atan2(p1[1]-p0[1],p1[0]-p0[0]),c,L=9,hw=4)
ORG="#c06a00"
def xf(p,ang,t):
    c,s_=math.cos(math.radians(ang)),math.sin(math.radians(ang)); x,y,z=p
    return (x*c+z*s_+t[0], y+t[1], -x*s_+z*c+t[2])
def part_planes(ang,t,size=30):
    s=size
    for pts in ([(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],[(-s,0,-s),(s,0,-s),(s,0,s),(-s,0,s)],[(0,-s,-s),(0,s,-s),(0,s,s),(0,-s,s)]):
        q=[F.T(P(xf(p,ang,t))) for p in pts]
        a('<polygon points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in q)+f'" fill="#f6dcb8" fill-opacity="0.30" stroke="{ORG}" stroke-width="1.2" stroke-dasharray="4 3"/>')
def part_triad(ang,t,L=16,c=None):
    c=c or ORG
    o=F.T(P(xf((0,0,0),ang,t)))
    for d in ((L,0,0),(0,L,0),(0,0,L)):
        p1=F.T(P(xf(d,ang,t))); line(*o,*p1,c,2.4); arrow(*p1,math.atan2(p1[1]-o[1],p1[0]-o[0]),c,L=8,hw=3.5)
    a(f'<circle cx="{o[0]:.1f}" cy="{o[1]:.1f}" r="4" fill="white" stroke="{c}" stroke-width="2"/>')
    return o
def fig_asm_anchor():
    render.setview((0.7,0.55,1.0))
    start(580); header("Fixed wherever it landed","part planes mated to assembly planes")
    plate=box(-40,40,-5,5,-25,25)
    for side,cx in (("a",430),("p",DIV+430)):
        F.fit(box(-70,90,-60,60,-60,60),cx,280,1.75)
        planes3(); triad()
        ang,t=((24,(40,30,-30)) if side=="a" else (0,(0,0,0)))
        show(plate.rotate((0,0,0),(0,1,0),ang).translate(t))
        part_planes(ang,t)
        if side=="p": triad(L=30)
        o=part_triad(ang,t)
        ao=F.T(P((0,0,0)))
        if side=="a":
            text(o[0]+30,o[1]-62,"part origin and planes",14,ORG,anchor="start",weight="bold")
            text(ao[0],ao[1]+135,"assembly origin and planes",14,BLUE,weight="bold")
            tree(50,150,[(0,"asm","Suspension"),(1,"plane","Front Plane"),(1,"plane","Top Plane"),(1,"plane","Right Plane"),
                          (1,"part","(f) Base Plate&lt;1&gt;",None,"red"),(1,"matefolder","Mates (empty)")],w=230,size=15,rh=27)
            caps(330,510,["The part's origin is wherever the first click put it.","Moving it means unfixing it and dragging by eye."])
        else:
            text(ao[0],ao[1]+150,"part and assembly origins",14,INK,weight="bold")
            text(ao[0],ao[1]+170,"and planes coincide",14,INK,weight="bold")
            tree(DIV+50,150,[(0,"asm","Suspension"),(1,"part","Base Plate&lt;1&gt;"),(1,"matefolder","Mates"),
                          (2,"mate","Coincident1 (Front)",None,"green"),(2,"mate","Coincident2 (Top)",None,"green"),(2,"mate","Coincident3 (Right)",None,"green")],w=230,size=15,rh=27)
            caps(1000,510,["Three plane mates put the part's planes on the","assembly's. Edit a mate to move it."])
    L.save("asm_anchor")

def bracket_hole():
    b=box(-30,30,-25,15,-10,10)
    return b.cut(cq.Workplane("XY").circle(6).extrude(30,both=True))
def shaft(): return cq.Workplane("XY").circle(5.7).extrude(28,both=True)
SHC="#6A3D9A"
def fig_asm_plane_mates():
    render.setview((0.75,0.45,1.0))
    start(580); header("mated to faces that a feature edit replaced","mated to the parts' own planes")
    b=bracket_hole()
    for side,cx in (("a",470),("p",DIV+470)):
        F.fit(b.union(box(-30,30,-25,15,-30,30)),cx,270,3.0)
        if side=="a":
            t=(48,-14,10)
            show(cq.Compound.makeCompound([U(b),U(shaft().translate(t))]))
            part_triad(0,(0,0,0),L=24); part_triad(0,t,L=18,c=SHC)
            q=F.T(P((48,-14,38))); text(q[0],q[1]+46,"shaft left behind",16,RED)
            tree(50,150,[(0,"asm","Pivot"),(1,"part","Bracket&lt;1&gt;"),(1,"part","(-) Shaft&lt;1&gt;"),(1,"matefolder","Mates"),
                          (2,"mate","Concentric1","err","red"),(2,"mate","Coincident1","err","red")],w=220,size=15,rh=27)
            caps(330,490,["The hole was remade with Hole Wizard. The faces the","mates pointed at are gone, so both mates fail."])
        else:
            show(cq.Compound.makeCompound([U(b),U(shaft())]))
            part_triad(0,(0,0,0),L=26); part_triad(0,(0,0,0),L=16,c=SHC)
            tree(DIV+50,150,[(0,"asm","Pivot"),(1,"part","Bracket&lt;1&gt;"),(1,"part","Shaft&lt;1&gt;"),(1,"matefolder","Mates"),
                          (2,"mate","Coincident1 (Right, Right)"),(2,"mate","Coincident2 (Top, Top)"),(2,"mate","Coincident3 (Front, Front)")],w=245,size=15,rh=27)
            q=F.T(P((0,-25,10))); text(q[0],q[1]+40,"both origins on the hole axis",15,INK,weight="bold")
            caps(1000,490,["Both parts were built with the origin on the axis,","so planes line them up and survive any feature edit."])
    for xx,col,lab in ((52,ORG,"bracket origin"),(200,SHC,"shaft origin")):
        line(xx,545,xx+22,545,col,3); text(xx+30,550,lab,14,col,anchor="start")
    L.save("asm_plane_mates")

def hinge_leaf(ang=-50,dx=0):
    leaf=box(20,40,-2,2,4,46).union(box(0,40,-2,2,10,46)).union(cq.Workplane("YZ").circle(5).extrude(20).translate((20,0,0)))
    return leaf.rotate((0,0,0),(1,0,0),ang).translate((dx,0,0))
def fig_asm_dof():
    render.setview((0.65,0.5,1.0))
    start(580); header("only Concentric, leaf also slides","Concentric plus Coincident, rotate only")
    base=box(0,20,-2,2,-46,-4).union(box(0,40,-2,2,-46,-10)).union(cq.Workplane("YZ").circle(5).extrude(20))
    for side,cx in (("a",330),("p",DIV+330)):
        F.fit(base.union(hinge_leaf(-68)).union(box(-30,70,-5,5,-5,5)),cx,290,3.2)
        lf=hinge_leaf(-68,14 if side=="a" else 0)
        show(cq.Compound.makeCompound([U(base),U(lf)]))
        pts=[F.T(P((20+(14 if side=="a" else 0),56*math.sin(math.radians(t)),56*math.cos(math.radians(t))))) for t in range(40,112,3)]
        d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)
        a(f'<path d="{d}" fill="none" stroke="{GRN}" stroke-width="3"/>')
        arrow(*pts[-1],math.atan2(pts[-1][1]-pts[-2][1],pts[-1][0]-pts[-2][0]),GRN,L=14,hw=7)
        q=pts[-1]; text(q[0]+16,q[1]-6,"rotates (wanted)",15,GRN,anchor="start")
        if side=="a":
            for x0,x1 in ((58,80),(-4,-26)):
                p0=F.T(P((x0,0,0))); p1=F.T(P((x1,0,0)))
                line(*p0,*p1,RED,3); arrow(*p1,math.atan2(p1[1]-p0[1],p1[0]-p0[0]),RED,L=14,hw=7)
            p1=F.T(P((80,0,0))); text(p1[0]+10,p1[1]+20,"also slides",15,RED,anchor="start"); text(p1[0]+10,p1[1]+40,"along the pin",15,RED,anchor="start")
            caps(330,500,["One mate left a degree of freedom the real hinge","doesn't have. The leaf can slide right off the pin."])
        else:
            q=F.T(P((40,0,0)))
            text(q[0]+16,q[1]+30,"ends coincident",15,GREY,anchor="start")
            caps(1000,500,["Exactly the motion the mechanism needs. Drag it","and it swings like the real part, nothing more."])
    L.save("asm_dof")

def fig_asm_redundant():
    start(520); header("a mate that repeats another","the minimum set")
    tree(80,150,[(0,"asm","(+) Pivot"),(1,"part","Bracket&lt;1&gt;"),(1,"part","Shaft&lt;1&gt;"),(1,"matefolder","Mates"),
                 (2,"mate","Coincident1 (Right, Right)"),(2,"mate","Coincident2 (Top, Top)"),(2,"mate","Coincident3 (Front, Front)"),
                 (2,"mate","Parallel1 (Top, Top)","err","red")],w=290,size=15,rh=28)
    text(400,256,"(+) Over Defined",17,RED,anchor="start",weight="bold")
    text(400,284,"Parallel1 says what",15,GREY,anchor="start"); text(400,304,"Coincident2 already says.",15,GREY,anchor="start")
    caps(330,440,["Duplicate mates fight each other the moment","anything changes, and the error hides the real cause."])
    tree(DIV+80,150,[(0,"asm","Pivot"),(1,"part","Bracket&lt;1&gt;"),(1,"part","Shaft&lt;1&gt;"),(1,"matefolder","Mates"),
                 (2,"mate","Coincident1 (Right, Right)"),(2,"mate","Coincident2 (Top, Top)"),(2,"mate","Coincident3 (Front, Front)")],w=290,size=15,rh=28)
    text(DIV+400,256,"Fully Defined",17,INK,anchor="start",weight="bold")
    text(DIV+400,284,"Each mate removes",15,GREY,anchor="start"); text(DIV+400,304,"different freedoms, once.",15,GREY,anchor="start")
    caps(1000,440,["Three mates, six degrees of freedom removed, no","overlap. Nothing to argue about when parts change."])
    L.save("asm_redundant")

def fig_asm_temp_axes():
    render.setview((0.75,0.45,1.0))
    start(600,div=False)
    title("Temporary axes","every cylindrical face has one. Turn them on with View, Hide/Show, Temporary Axes")
    br=box(-30,30,0,40,-14,14).cut(cq.Workplane("XY").center(0,25).circle(6).extrude(30,both=True))
    sh=cq.Workplane("XY").center(0,25).circle(5.7).extrude(70).translate((0,0,-35))
    F.fit(br.union(box(-30,30,0,40,-40,40)),360,320,3.4)
    show(cq.Compound.makeCompound([U(br),U(sh)]))
    p0=F.T(P((0,25,-50))); p1=F.T(P((0,25,50)))
    line(*p0,*p1,"#b07cc6",1.8,"18 5 5 5")
    q=F.T(P((0,25,50))); line(q[0],q[1],q[0]-10,q[1]+60,INK,1.2)
    text(q[0]-10,q[1]+80,"Axis1 (hole) and Axis2 (shaft)",15,INK)
    text(q[0]-10,q[1]+102,"Coincident, axis to axis",15,GRN,weight="bold")
    tree(780,180,[(0,"asm","Pivot"),(1,"part","Bracket&lt;1&gt;"),(1,"part","Shaft&lt;1&gt;"),(1,"matefolder","Mates"),
                   (2,"mate","Coincident1 (Axis1, Axis2)",None,"green"),(2,"mate","Coincident2 (Front@Shaft, Front@Bracket)")],w=400,size=15,rh=28)
    text(780,400,"An axis's direction can flip after an edit, which",15,GREY,anchor="start")
    text(780,422,"can turn a part around. The mate itself rarely",15,GREY,anchor="start")
    text(780,444,"breaks, because the axis still exists.",15,GREY,anchor="start")
    caps(670,540,["Axis mates hold through common changes, such as a new shaft diameter or a step or key added to the shaft.","Remaking the feature itself can still break them, so build those features on planes where you can."])
    L.save("asm_temp_axes")

def fig_asm_mate_flip():
    render.setview((1.0,0.7,0.45))
    start(780,div=False)
    title("Four ways one Angle mate can land","the same 30° mate, with Flip Dimension and Mate Alignment toggled")
    base=box(0,20,-2,2,-46,-4).union(box(0,40,-2,2,-46,-10)).union(cq.Workplane("YZ").circle(5).extrude(20))
    leaf=(box(20,40,-2,2,4,46).union(box(0,40,-2,2,10,46)).union(cq.Workplane("YZ").circle(5).extrude(20).translate((20,0,0)))).rotate((0,0,0),(1,0,0),-30)
    F.fit(base.union(leaf),190,330,3.4)
    show(cq.Compound.makeCompound([U(base),U(leaf)]))
    text(190,520,"Angle mate between the",15,GREY); text(190,540,"two leaf faces. Side views",15,GREY); text(190,560,"look along the pin.",15,GREY)
    cells=[(560,280,30,"As mated","30°",INK),(1000,280,-30,"Flip Dimension","−30°, mirrored across the base",BLUE),
           (560,590,150,"Mate Alignment flipped","150°, which is 180° − 30°","#b07cc6"),(1000,590,210,"Both flipped","210°, a half turn from 30°",RED)]
    for cx,cy,th,t1,t2,col in cells:
        text(cx,cy-145,t1,18,INK,weight="bold"); text(cx,cy-123,t2,15,col)
        L_=120
        line(cx-L_,cy,cx,cy,INK,7,cap="round")
        line(cx,cy,cx+L_+20,cy,"#9aa0a6",1.2,"7 5")
        t=math.radians(th); ex,ey=cx+L_*math.cos(t),cy-L_*math.sin(t)
        line(cx,cy,ex,ey,col if th!=30 else INK,7,cap="round")
        a(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#d9dde3" stroke="{INK}" stroke-width="2"/>')
        r_=55; large=1 if abs(th)>180 else 0; sweep=0 if th>0 else 1
        p0=(cx+r_,cy); p1=(cx+r_*math.cos(t),cy-r_*math.sin(t))
        a(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r_},{r_} 0 {large} {sweep} {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{col}" stroke-width="1.6"/>')
        am=t/2 if abs(th)<=180 else math.radians(105)
        text(cx+(r_+26)*math.cos(am),cy-(r_+26)*math.sin(am)+6,f"{th if th>0 else '−'+str(-th)}°",16,col,bg="white",weight="bold")
    line(780,110,780,710,"#e2e4e8",1.2); line(380,110,380,710,"#e2e4e8",1.2); line(390,410,1330,410,"#e2e4e8",1.2)
    caps(670,745,["Flip Dimension mirrors the angle across the reference. Mate Alignment swaps it for 180° minus the angle. Both together turn it half a turn."])
    L.save("asm_mate_flip")

def cursor(x,y,s=1.0):
    pts=[(0,0),(0,22),(6,17),(10,26),(14,24),(10,15),(17,15)]
    a('<polygon points="'+" ".join(f"{x+px*s:.1f},{y+py*s:.1f}" for px,py in pts)+f'" fill="white" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
def fig_asm_hover_axes():
    render.setview((0.7,0.5,1.0))
    start(520,div=False)
    title("Pro tip: hover to find the axis","any round face shows its temporary axis, even a fillet")
    blk1=box(-20,20,-15,15,-10,10).edges("|Y and >X and >Z").fillet(9)
    blk2=box(-20,20,-15,15,-10,10).cut(cq.Workplane("XY").circle(6).extrude(30,both=True))
    sh=(cq.Workplane("YZ").circle(10).extrude(28).union(cq.Workplane("YZ").circle(6.5).extrude(30).translate((28,0,0))))
    sh=sh.cut(box(36,54,3.5,7,-2,2))
    cells=[(225,"Fillet on a block",blk1,"fillet"),(670,"Extruded cut hole",blk2,"hole"),(1115,"Stepped, keyed shaft",sh,"shaft")]
    for k,(xc,lab,shp,kind) in enumerate(cells):
        if k: line(xc-222,110,xc-222,420,"#e2e4e8",1.2)
        text(xc,140,lab,18,INK,weight="bold")
        F.fit(shp if kind!="shaft" else shp.union(box(-8,66,-12,12,-12,12)),xc,300,3.4 if kind!="shaft" else 3.0)
        show(shp)
        cyl=[fc for fc in U(shp).Faces() if fc.geomType()=="CYLINDER"]
        if kind=="fillet": face=cyl[0]; p0,p1=(11,-24,1),(11,24,1)
        elif kind=="hole": face=cyl[0]; p0,p1=(0,0,-30),(0,0,30)
        else:
            face=[fc for fc in cyl if abs(fc.Center().x-14)<1][0]
            p0,p1=(-10,0,0),(70,0,0)
        F.ghost(face,"#f29d38",0.55,edges=False)
        a0=F.T(P(p0)); a1=F.T(P(p1)); line(*a0,*a1,BLUE,2,"18 5 5 5")
        c=face.Center(); q=F.T(P((c.x,c.y,c.z))); cursor(q[0]+4,q[1]+2,1.1)
        e=max((a0,a1),key=lambda p:(p[0]-xc)**2+(p[1]-300)**2) if kind!="fillet" else a1
        text(e[0]+8,e[1]+(14 if kind!="fillet" else -6),"axis",14,BLUE,anchor="start",weight="bold")
    caps(670,460,["Hover over the round face (orange) and the axis appears. Click it to use it in a mate, no menu needed."])
    L.save("asm_hover_axes")

if __name__=="__main__":
    import sys
    for f in sys.argv[1:] or [n for n in dir() if n.startswith("fig_asm")]:
        globals()[f]()
# ===== ddk/hover_mark.py =====
"""Hover pills on asm_hover_axes, same as claude/dd_figkit/dd_markers_run.py (pill drawing from tut_markers.py)."""
import os
from PIL import Image, ImageDraw, ImageFont
PUR=(106,61,154); WHITE=(255,255,255); SS=4
FB=os.path.expanduser('~/.fonts/roboto/Roboto-Bold.ttf')
def mark(src,dst,pills,R=40):
    im=Image.open(src).convert('RGBA'); W,H=im.size
    ov=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0)); d=ImageDraw.Draw(ov)
    fp=ImageFont.truetype(FB,int(max(14,R*0.95)*SS))
    for txt,x,y in pills:
        cx,cy=x*SS,y*SS; bb=d.textbbox((0,0),txt,font=fp); tw,th=bb[2]-bb[0],bb[3]-bb[1]
        px,py=10*SS,6*SS; box=[cx-tw/2-px,cy-th/2-py,cx+tw/2+px,cy+th/2+py]
        d.rounded_rectangle([box[0]-2*SS,box[1]-2*SS,box[2]+2*SS,box[3]+2*SS],radius=th/2+py+2*SS,fill=WHITE)
        d.rounded_rectangle(box,radius=th/2+py,fill=PUR)
        d.text((cx-(bb[0]+bb[2])/2,cy-(bb[1]+bb[3])/2),txt,font=fp,fill=WHITE)
    Image.alpha_composite(im,ov.resize((W,H),Image.LANCZOS)).convert('RGB').save(dst,optimize=True)
mark('asm_hover_axes.png','asm_hover_axes.png',[('Hover',650,804),('Hover',1400,804),('Hover',2180,744)])
# ===== make_build.py =====
"""Write the QS Coilover Assembly build folder (Dec 1, 2026). Run after build.py.
Output: /mnt/user-data/outputs/qs-coilover-assembly/{canvas_body.html, images/, alt_text.md}
Page images get the qsasm_ prefix (asm_ belongs to Assembly Dos and Don'ts). Library icons keep swi_ names (shared SW Icons folder)."""
import re, os, shutil
OUT='/mnt/user-data/outputs/qs-coilover-assembly'
os.makedirs(OUT+'/images', exist_ok=True)
for _f in os.listdir(OUT+'/images'):
    try: os.remove(OUT+'/images/'+_f)
    except OSError: pass
body=open('body.html').read()
used=sorted(set(re.findall(r'src="images/([^"]+)"',body)))
ren={f:(f if f.startswith('swi_') else 'qsasm_'+f) for f in used}
for f,n in ren.items(): shutil.copy('images/'+f, f'{OUT}/images/{n}')
body=re.sub(r'src="images/([^"]+)"',lambda m:f'src="images/{ren[m.group(1)]}"',body)
assert '—' not in body and '–' not in body
for im in re.findall(r'<img[^>]*>',body): assert 'alt="' in im
open(f'{OUT}/canvas_body.html','w').write(body)
alt=[l.split('|',1) for l in open('alt.txt').read().splitlines() if '|' in l]
md='# QS Coilover: Assembly, alt text\n\nLibrary icons (swi_) use alt="" because the tool name follows them. Badges use their number as alt.\n\n'+'\n'.join(f'- `{ren.get(f,"qsasm_"+f)}`: {a}' for f,a in alt if f in ren)+'\n'
open(f'{OUT}/alt_text.md','w').write(md)
print(len(used),'images,',sum(1 for f in used if f.startswith('swi_')),'icons')

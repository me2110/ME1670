import os, math, glob
from PIL import Image, ImageDraw, ImageFont
VF='/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
def font(sz,bold=True):
    f=ImageFont.truetype(VF,int(sz)); 
    try: f.set_variation_by_name('Bold' if bold else 'Regular')
    except Exception: pass
    return f
RED=(179,38,30);GRN=(3,137,61);ORG=(255,140,26);PUR=(106,61,154);WHITE=(255,255,255)
SS=4
CAP='/mnt/user-data/uploads/Rebuild/claude/2026-11-30 %s-Greenshot.png'
def cap(t): return CAP%t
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
    """box in native 1920x1080 coords; items use native coords:
    ('r',n,x0,y0,x1,y1,anc) ('c',n,cx,cy,rad,dx,dy) ('a',x1,y1,x2,y2,bend) ('v',...) ('t',text,x,y)"""
    im0=Image.open(src if os.path.exists(src) else cap(src)).convert('RGB')
    boxes=box if isinstance(box[0],(list,tuple)) else [box]
    crops=[im0.crop(b) for b in boxes]; G=10
    im=Image.new('RGB',(sum(c.width for c in crops)+G*(len(crops)-1),max(c.height for c in crops)),'white'); offs=[];x=0
    for b,c in zip(boxes,crops): im.paste(c,(x,0)); offs.append((x-b[0],-b[1])); x+=c.width+G
    if scale!=1: im=im.resize((int(im.width*scale),int(im.height*scale)),Image.LANCZOS)
    W,H=im.size; R=R or int(min(max(W*0.016,11),26)); lw=max(3,R//5)
    ov=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0));d=ImageDraw.Draw(ov)
    def P(x,y):
        for b,o in zip(boxes,offs):
            if b[0]<=x<=b[2] and b[1]<=y<=b[3]: return ((x+o[0])*scale*SS,(y+o[1])*scale*SS)
        o=offs[0]; return ((x+o[0])*scale*SS,(y+o[1])*scale*SS)
    for it in items:
        if it[0] in('a','v'):
            bend=it[5] if len(it)>5 else .15
            arrow(d,P(it[1],it[2]),P(it[3],it[4]),bend,GRN if it[0]=='a' else ORG,lw,it[0]=='a')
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
            if n: badges.append((n,px+dx/k*rr,py+dy/k*rr))
    fp=font(max(14,R*.95)*SS)
    for it in items:
        if it[0]=='t':
            cx,cy=P(it[2],it[3]);bb=d.textbbox((0,0),it[1],font=fp);tw,th=bb[2]-bb[0],bb[3]-bb[1];px,py=10*SS,6*SS
            box2=[cx-tw/2-px,cy-th/2-py,cx+tw/2+px,cy+th/2+py]
            d.rounded_rectangle([box2[0]-2*SS,box2[1]-2*SS,box2[2]+2*SS,box2[3]+2*SS],radius=th/2+py+2*SS,fill=WHITE)
            d.rounded_rectangle(box2,radius=th/2+py,fill=PUR);d.text((cx-(bb[0]+bb[2])/2,cy-(bb[1]+bb[3])/2),it[1],font=fp,fill=WHITE)
    f=font(R*1.15*SS)
    for n,cx,cy in badges:
        d.ellipse([cx-R*SS,cy-R*SS,cx+R*SS,cy+R*SS],fill=RED,outline=WHITE,width=2*SS)
        bb=d.textbbox((0,0),str(n),font=f);d.text((cx-(bb[0]+bb[2])/2,cy-(bb[1]+bb[3])/2),str(n),font=f,fill=WHITE)
    out=Image.alpha_composite(im.convert('RGBA'),ov.resize((W,H),Image.LANCZOS)).convert('RGB')
    out.save(f'fig/{name}.png',optimize=True);return out.size

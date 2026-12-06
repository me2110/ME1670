# Callout engine for SOLIDWORKS tutorial screenshots (A1 V-Block and Yoke pages, Dec 2026).
# Started from the kit.py section of asm_page_bundle.py. Changes since:
#  - Dec 6: inset leaders are drawn on a 4x supersampled layer, so they are antialiased like the markers.
#  - Dec 6: a 'z' inset can take its picture from another capture (item[12], a screenshot path) or from a
#    separate close-up image (item[13] = (path, circle x, circle y, circle r, scale)).
# Items use native 1920x1080 pixels: ('r',n,x0,y0,x1,y1,anc) rect, ('c',n,cx,cy,r,dx,dy,far) circle,
# ('a',x0,y0,x1,y1,bend) drag arrow, ('t',text,x,y) purple entered-text pill, ('w',text,x,y) red label,
# ('z',n,cx,cy,r,hw,hh,ox,oy,mag,dx,dy[,src][,img]) zoomed inset.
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
        n,tx,ty,rz,hw,hh,ox,oy,mag=it[1:10]; dx,dy=(it[10],it[11]) if len(it)>11 else (1,1)
        zb=(int(tx-hw),int(ty-hh),int(tx+hw),int(ty+hh)); zs=scale*mag
        if len(it)>13 and it[13]:   # inset is a separate close-up image: (path, circle x, circle y, circle r, scale)
            fp,fx,fy,fr,fs=it[13]; fw,fh=Image.open(fp).size
            zi=shot(None,fp,(0,0,fw,fh),[('c',n,fx,fy,fr,dx,dy,1.2)],fs,R=R)
        else:
            zi=shot(None,it[12] if len(it)>12 and it[12] else src,zb,[('c',n,tx,ty,rz,dx,dy,1.2)] if rz>0 else [],zs,R=R)   # r = 0: plain inset, no circle   # optional source: inset taken from another capture
        d2=ImageDraw.Draw(out); a0=((zb[0]-box[0])*scale,(zb[1]-box[1])*scale); a1=((zb[2]-box[0])*scale,(zb[3]-box[1])*scale)
        cx0,cy0=(a0[0]+a1[0])/2,(a0[1]+a1[1])/2; cx1,cy1=ox+zi.width/2,oy+zi.height/2
        vx,vy=cx1-cx0,cy1-cy0; t=min(((a1[0]-a0[0])/2)/abs(vx) if vx else 1e9,((a1[1]-a0[1])/2)/abs(vy) if vy else 1e9); cx0,cy0=cx0+vx*t,cy0+vy*t
        lo=Image.new('RGBA',(out.width*SS,out.height*SS),(0,0,0,0)); ld=ImageDraw.Draw(lo); q=[(cx0*SS,cy0*SS),(cx1*SS,cy1*SS)]   # leader drawn supersampled so it is antialiased
        ld.line(q,fill=WHITE,width=(lw+3)*SS); ld.line(q,fill=RED,width=max(2,lw-1)*SS)
        out=Image.alpha_composite(out.convert('RGBA'),lo.resize(out.size,Image.LANCZOS)).convert('RGB'); d2=ImageDraw.Draw(out)
        d2.rectangle([a0,a1],outline=RED,width=max(2,lw-1))
        d2.rectangle([ox-5,oy-5,ox+zi.width+4,oy+zi.height+4],fill=WHITE); d2.rectangle([ox-3,oy-3,ox+zi.width+2,oy+zi.height+2],fill=RED)
        out.paste(zi,(int(ox),int(oy)))
    if name: out.save(f'images/{name}.png',optimize=True)
    return out if name is None else out.size

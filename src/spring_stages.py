from figs import *
from kit import font
Z=2  # PNG scale
W=940; LABW=230
def fit(im,box_w,box_h):
    return im
def row(num,sign,col,title,sub,pic,h):
    R=Image.new('RGB',(W*Z,h*Z),'white'); d=ImageDraw.Draw(R)
    d.text((26*Z,24*Z),num,font=font(26*Z),fill=INK)
    x=58*Z
    if sign: d.text((x,24*Z),sign,font=font(26*Z),fill=col); x+=24*Z
    d.text((x,26*Z),title[0],font=font(20*Z),fill=INK)
    for i,t in enumerate(title[1:]): d.text((58*Z,(54+i*26)*Z),t,font=font(20*Z),fill=INK)
    y=(54+26*(len(title)-1))+6
    for i,t in enumerate(sub): d.text((58*Z,(y+i*22)*Z),t,font=font(15*Z,False),fill=GREY)
    px=LABW*Z+ ((W-LABW)*Z-pic.width)//2; py=(h*Z-pic.height)//2
    R.paste(pic.convert('RGB'),(px,py),pic.split()[3] if pic.mode=='RGBA' else None)
    return R
def sp(L,segs,hl=(),scale=1.9,**k): return render(L,segs,hl=hl,scale=scale*Z/1.0*1.0,**k)
ALL=[('helix','a'),('f0','b'),('f1','c')]
v=dict(yaw=22,pitch=16)
p1=sp(280,[('helix','a')],pathline=True,**v)
p2=sp(280,[('helix','a'),('f0','b')],hl=('b',),**v)
p3=sp(280,ALL,hl=('c',),**v)
# configs
def cfg(L,name,scale=1.4):
    im=sp(L,ALL,scale=scale,yaw=12,pitch=10); return im
pics4=[(cfg(280,'a'),'Uncompressed','280'),(cfg(260,'b'),'Preloaded','260'),(cfg(160,'c'),'Compressed','160')]
h4=sum(p.height for p,_,_ in pics4)//Z+10
big=Image.new("RGBA",(700*Z,h4*Z),(0,0,0,0)); y=0
d=ImageDraw.Draw(big)
for im,n,l in pics4:
    big.alpha_composite(im,(0,y))
    d.text((im.width+16*Z,y+im.height//2-20*Z),n,font=font(17*Z),fill=INK)
    d.text((im.width+16*Z,y+im.height//2+2*Z),l+' mm path',font=font(15*Z,False),fill=GREY)
    y+=im.height
big=big.crop((0,0,big.width,y))
rows=[(1,'1','+',GRN,['Sweep the coils'],['Circle along a line,','twisted 10 turns.'],p1,270),
 (2,'2','+',GRN,['Revolve the','bottom flat'],['140° arc that seats','on the Spring Seat.'],p2,270),
 (3,'3','+',GRN,['Revolve the','top flat'],['Same 140° at','the far end.'],p3,270),
 (4,'4',None,None,['Make three','configurations'],['Only the path length','changes.'],big,y//Z+30)]
R=[row(n,s,c,t,sb,p,h) for _,n,s,c,t,sb,p,h in rows]
tot=Image.new('RGB',(W*Z,sum(r.height for r in R)),'white'); yy=0; d=ImageDraw.Draw(tot)
for i,r in enumerate(R):
    tot.paste(r,(0,yy)); yy+=r.height
    if i<len(R)-1: d.line([(30*Z,yy-1),((W-30)*Z,yy-1)],fill=(207,207,207),width=2)
tot.save('images/spring_stages.png'); print(tot.size)
# picture-only results
def trim(im):
    from PIL import ImageChops
    bg=Image.new('RGBA',im.size,(255,255,255,0)); 
    b=Image.new('RGB',im.size,'white'); b.paste(im.convert('RGB'),(0,0),im.split()[3]); bb=ImageChops.difference(b,Image.new('RGB',im.size,'white')).getbbox()
    return b.crop((max(bb[0]-16,0),max(bb[1]-16,0),min(bb[2]+16,im.width),min(bb[3]+16,im.height)))
for n,p in [(1,p1),(2,p2),(3,p3),(4,big)]: trim(p).save(f'images/spring_pic_{n}.png')

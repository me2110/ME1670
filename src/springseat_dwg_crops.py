"""Spring seat drawing crops with yellow highlights (drawing scaled to 2200 x 1700)."""
from PIL import Image, ImageDraw, ImageChops
import os
OUT='fig'; os.makedirs(OUT,exist_ok=True)
YEL=(241,196,15)
dwg=Image.open('dwg_small.png').convert('RGB')
full=dwg.crop((90,60,2120,1640)); full.resize((1060,round(full.size[1]*1060/full.size[0])),Image.LANCZOS).save(f'{OUT}/seat_dwg_full.png')
H={'17':(627,988,662,1021),'82':(600,1050,671,1089),'62':(165,1130,220,1164),'8':(205,1251,228,1285),
   '19':(125,1292,163,1328),'49':(610,1463,680,1498),'cb1':(962,308,1223,343),'cb2':(990,346,1194,385),
   '10':(1043,1358,1082,1395),'R10':(1210,1358,1272,1393),'R6':(1801,1358,1843,1393),'8.5':(2029,1358,2081,1393),
   '9.5':(1787,1555,1859,1591)}
BLANK=[(1380,1560,1600,1640)]
d0=ImageDraw.Draw(dwg)
for b in BLANK: d0.rectangle(b,fill='white')
def dcrop(name,box,keys,width=None,blank=()):
    ov=Image.new('RGB',dwg.size,(255,255,255)); d=ImageDraw.Draw(ov)
    for b in blank: d.rectangle(b,fill=(255,255,255))
    for k in keys:
        x0,y0,x1,y1=H[k]; d.rounded_rectangle((x0-5,y0-3,x1+5,y1+3),6,fill=YEL)
    src=dwg.copy(); dd=ImageDraw.Draw(src)
    for b in blank: dd.rectangle(b,fill='white')
    im=ImageChops.multiply(src,ov).crop(box)
    if width: im=im.resize((width,round(im.size[1]*width/im.size[0])),Image.LANCZOS)
    im.save(f'{OUT}/{name}.png'); return im.size
TOP=(200,250,1240,1110); SEC=(95,880,1005,1520); SECT=(95,1100,1005,1520); DET=(1010,880,2100,1605); BOT=(95,1100,2100,1610)

print(dcrop('seat_dwg_boss',SEC,['82','19']))
print(dcrop('seat_dwg_chamfer',SECT,['62','8']))
print(dcrop('seat_dwg_hole',TOP,['cb1','cb2'],blank=[(1012,880,1250,1120)]))
print(dcrop('seat_dwg_undercut',DET,['8.5','9.5']))
a=Image.open(f"{OUT}/seat_dwg_chamfer.png") if False else None
dcrop('_r1',SECT,['49']); dcrop('_r2',DET,['10'],910)
a=Image.open(f'{OUT}/_r1.png'); b=Image.open(f'{OUT}/_r2.png')
c=Image.new('RGB',(910,a.size[1]+b.size[1]+10),'white'); c.paste(a,(0,0)); c.paste(b,(0,a.size[1]+10)); c.save(f'{OUT}/seat_dwg_recess.png')
os.remove(f'{OUT}/_r1.png'); os.remove(f'{OUT}/_r2.png')
print(dcrop('seat_dwg_r10',DET,['R10']))
print(dcrop('seat_dwg_notch',TOP,['17'],blank=[(1012,880,1250,1120)]))
print(dcrop('seat_dwg_r6',DET,['R6']))

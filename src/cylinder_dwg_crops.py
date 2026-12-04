"""Cylinder drawing crops with yellow highlights. Source: Cylinder.PNG (rev with 2X R4 and (157)) scaled to 2200 x 1700 (dwg_small.png)."""
from PIL import Image, ImageDraw, ImageChops
import os
OUT='fig'; os.makedirs(OUT,exist_ok=True)
YEL=(241,196,15)
dwg=Image.open('dwg_small.png').convert('RGB')
dwg.resize((1060,round(dwg.size[1]*1060/dwg.size[0])),Image.LANCZOS).save(f'{OUT}/cyl_dwg_full.png')
H={'n2':(170,100,580,127),'n4':(168,172,942,204),'n5':(170,207,878,235),
   'bore':(150,476,320,512),'m54':(510,474,698,512),
   '37s':(1388,505,1435,540),'R2':(1370,584,1466,620),'16':(1580,706,1622,740),
   '10.5':(1958,705,2028,740),'1.3':(1990,849,2090,882),'27.2':(1988,882,2146,922),
   '165':(712,1004,774,1040),'10':(1238,1006,1280,1040),'37f':(1362,1006,1408,1040),'19':(1446,1052,1486,1086),
   'R4':(1072,1052,1166,1086),'SR18':(1648,1070,1730,1108),'26':(1336,1408,1420,1494),'40':(1200,1488,1262,1526),
   '2x45':(26,1476,138,1512),'157':(690,1486,790,1524),'54':(1730,1530,1815,1572)}
SECL=(90,440,1010,960); SECR=(1080,440,1640,960); DET=(1630,560,2200,1010)
FRONT=(0,985,1560,1630); FR_R=(1050,990,1740,1560); FR_L=(0,985,820,1630); END=(1580,1080,2200,1630); NOTES=(150,50,960,250)
def dcrop(name,box,keys,width=None):
    ov=Image.new('RGB',dwg.size,(255,255,255)); d=ImageDraw.Draw(ov)
    for k in keys:
        x0,y0,x1,y1=H[k]; d.rounded_rectangle((x0-5,y0-3,x1+5,y1+3),6,fill=YEL)
    src=dwg.copy()
    if box in (FR_R,): ImageDraw.Draw(src).rectangle((1640,1112,1800,1600),fill='white')   # hide the end view sliver
    im=ImageChops.multiply(src,ov).crop(box)
    if width and im.size[0]>width: im=im.resize((width,round(im.size[1]*width/im.size[0])),Image.LANCZOS)
    im.save(f'{OUT}/{name}.png'); return im.size
def join(name,parts,gap=16):
    ims=[Image.open(f'{OUT}/{p}.png') for p in parts]
    h=max(i.size[1] for i in ims); W=sum(i.size[0] for i in ims)+gap*(len(ims)-1)
    c=Image.new('RGB',(W,h),'white'); x=0
    for i in ims: c.paste(i,(x,0)); x+=i.size[0]+gap
    c.save(f'{OUT}/{name}.png')
    for p in parts: os.remove(f'{OUT}/{p}.png')
    return c.size
dcrop('_a',FRONT,['165']); dcrop('_b',END,['54']); print('boss1',join('cyl_dwg_boss1',['_a','_b']))
print(dcrop('cyl_dwg_taper',FR_R,['10','40']))
print(dcrop('cyl_dwg_stub',FR_R,['37f']))
print(dcrop('cyl_dwg_dome',FR_R,['SR18']))
print(dcrop('cyl_dwg_r4',FR_R,['R4']))
print(dcrop('cyl_dwg_flats',SECR,['16','37s']))
print(dcrop('cyl_dwg_r2',SECR,['R2']))
print(dcrop('cyl_dwg_eye',FR_R,['26','19']))
print(dcrop('cyl_dwg_grooves',DET,['10.5','1.3','27.2']))
print(dcrop('cyl_dwg_bore',SECL,['bore']))
print(dcrop('cyl_dwg_chamfer',FR_L,['2x45']))
dcrop('_c',SECL,['m54']); dcrop('_d',FR_L,['157']); print('thread',join('cyl_dwg_thread',['_c','_d']))
print(dcrop('cyl_dwg_notes',NOTES,['n2']))

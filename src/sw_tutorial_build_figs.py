"""Rod end tutorial figures: drawing crops with highlights, step screenshots with callouts, inline icons.
Screenshots: Greenshot PNGs (1920x1080 physical). SW window = physical (8,0)-(1272,793).
Logical (1456-wide computer-use frame) -> physical: *1920/1456."""
import os
from PIL import Image, ImageDraw, ImageFont
F=os.path.expanduser('~/.fonts/roboto/')
FB=ImageFont.truetype(F+'Roboto-Bold.ttf',17)
RED=(179,38,30); YEL=(241,196,15)
K=1920/1456
OUT='fig2'; os.makedirs(OUT,exist_ok=True)
def P(x,y): return (round(x*K),round(y*K))
WIN=(8,0,1272,793)

# ---------- drawing crops ----------
dwg=Image.open('/tmp/dwg_small.png').convert('RGB')
H={'53':(78,1255,118,1285),'35':(150,1245,222,1285),'S36':(640,990,740,1025),'26':(660,1043,815,1078),
   'R10':(680,1293,788,1325),'4':(193,1465,220,1500),'31':(410,1520,478,1558),'43':(410,1583,482,1620),
   '16':(980,922,1018,955),'62':(1288,1340,1388,1375),'13':(1415,1340,1455,1375),'15':(733,1460,890,1500),
   '10.5':(945,415,1015,445),'27.2':(1200,608,1360,642),'1.3':(1145,778,1248,810)}
def dcrop(name,box,keys,blank=()):
    im=dwg.copy(); bd=ImageDraw.Draw(im)
    for b in blank: bd.rectangle(b,fill='white')
    ov=Image.new('RGB',im.size,(255,255,255)); d=ImageDraw.Draw(ov)
    for k in keys:
        x0,y0,x1,y1=H[k]; d.rounded_rectangle((x0-5,y0-3,x1+5,y1+3),6,fill=YEL)
    im=Image.composite(Image.blend(im,ImageChopsMul(im,ov),1.0),im,Image.new('L',im.size,255))
    im.crop(box).save(f'{OUT}/{name}.png')
def ImageChopsMul(a,b):
    from PIL import ImageChops; return ImageChops.multiply(a,b)
FRONT=(55,900,835,1640); BF=[(700,1100,835,1640),(730,1380,835,1640)]; SECT=(722,890,1470,1525); BL=[(722,1035,835,1085),(722,1285,835,1335),(722,880,760,1260)]; DET=(800,380,1400,885)
dcrop('rodend_dwg_full',(40,60,2160,1680),[])
dcrop('rodend_dwg_revolve',FRONT,['53','35','S36','31','43','4'],[(712,1380,835,1640),(820,1100,835,1380)])
dcrop('rodend_dwg_flats',SECT,['16','62','13'],BL)
dcrop('rodend_dwg_bore',FRONT,['26'],[(712,1380,835,1640),(820,1100,835,1380)])
dcrop('rodend_dwg_fillet',FRONT,['R10'],[(712,1380,835,1640),(820,1100,835,1380)])
dcrop('rodend_dwg_grooves',DET,['10.5','27.2','1.3'])
dcrop('rodend_dwg_rodhole',SECT,['15'],BL)
# shrink full drawing to 1060 wide
im=Image.open(f'{OUT}/rodend_dwg_full.png'); im.resize((1060,round(im.size[1]*1060/im.size[0])),Image.LANCZOS).save(f'{OUT}/rodend_dwg_full.png')

# ---------- screenshots ----------
def shot(n): return Image.open(f'raw/s{n:02d}.png').convert('RGB')
def badge(d,x,y,num):
    r=13; d.ellipse((x-r,y-r,x+r,y+r),fill=RED,outline=(255,255,255),width=2)
    t=str(num); w=d.textlength(t,font=FB); d.text((x-w/2,y-11),t,font=FB,fill=(255,255,255))
def callouts(im,pts,offset):
    d=ImageDraw.Draw(im); ox,oy=offset
    for i,(x,y,*rest) in enumerate(pts,1):
        px,py=P(x,y); px-=ox; py-=oy
        kind=rest[0] if rest else 'ring'
        if kind=='ring':
            R=19; d.ellipse((px-R,py-R,px+R,py+R),outline=RED,width=3); bx,by=px+R+4,py-R-4
        else:  # box: rest[0] is ('box',w,h) in logical px
            _,w,h=kind; w*=K; h*=K
            d.rounded_rectangle((px-w/2,py-h/2,px+w/2,py+h/2),5,outline=RED,width=3); bx,by=px+w/2+6,py-h/2-6
        if len(pts)>1 or (rest and len(rest)>1): badge(d,bx,by,i)
def fig(name,n,crop=None,pts=(),center=None,size=(620,460)):
    im=shot(n)
    if crop is None and center is None: crop=WIN
    if crop is None:
        cx,cy=P(*center); w,h=size
        x0=min(max(WIN[0],cx-w//2),WIN[2]-w); y0=min(max(WIN[1],cy-h//2),WIN[3]-h)
        crop=(x0,y0,x0+w,y0+h)
    elif crop!=WIN and crop[0]<20 and False: pass
    callouts(im,pts,(0,0))
    out=im.crop(crop)
    d=ImageDraw.Draw(out); d.rectangle((0,0,out.size[0]-1,out.size[1]-1),outline=(190,190,190))
    out.save(f'{OUT}/{name}.png')
def L(x0,y0,x1,y1): a=P(x0,y0); b=P(x1,y1); return (a[0],a[1],b[0],b[1])
BOX=lambda w,h:('box',w,h)

# Setup
fig('rodend_s01_material_menu',1,crop=L(0,150,470,500),pts=[(178,254,BOX(150,16))])
fig('rodend_s02_material_dialog',2,crop=L(178,66,800,530),pts=[(292,112,BOX(230,16)),(277,179,BOX(80,14)),(658,512,BOX(40,16))])
# Feature 1
fig('rodend_f1_01_front_plane',3,crop=L(0,150,470,500),pts=[(102,261,BOX(60,16)),(121,238,BOX(22,22))])
fig('rodend_f1_02_axis_line',4,center=(589,320),pts=[(589,482),(589,164)])
fig('rodend_f1_03_circle',5,center=(589,320),pts=[(589,272),(589,164)])
fig('rodend_f1_04_outline',6,center=(640,330),pts=[(589,482),(718,482),(718,458),(682,458),(682,329)])
fig('rodend_f1_05_trim',8,pts=[(67,467,BOX(140,28)),(54,497,BOX(14,14)),(482,255),(643,366)])
fig('rodend_f1_06_trimmed',9,center=(600,320))
fig('rodend_f1_07_dim_53',10,center=(560,320),pts=[(589,420)])
fig('rodend_f1_08_diameter',11,crop=L(8,150,330,520),pts=[(93,209,BOX(36,16)),(105,308,BOX(20,20))])
fig('rodend_f1_09_defined',13,center=(620,330))
fig('rodend_f1_10_revolve',14,pts=[(530,370)])
# Feature 2
fig('rodend_f2_01_rectangle',16,center=(660,320),pts=[(640,405),(745,145)])
fig('rodend_f2_02_chamfer_menu',17,crop=L(90,30,400,190),pts=[(213,120,BOX(110,16))])
fig('rodend_f2_03_chamfer',18,pts=[(130,278,BOX(120,16)),(130,298,BOX(120,16)),(636,300),(710,400)])
fig('rodend_f2_04_coincident',19,pts=[(680,400),(680,435),(91,445,BOX(70,16))])
fig('rodend_f2_05_defined',20,center=(640,330))
fig('rodend_f2_06_cut',21,pts=[(137,273,BOX(130,18))])
fig('rodend_f2_07_mirror',22,pts=[(290,257,BOX(60,16))])
fig('rodend_f2_08_mirrored',23,center=(560,300))
# Feature 3
fig('rodend_f3_01_concentric',24,pts=[(600,185),(589,150),(92,463,BOX(70,16))])
fig('rodend_f3_02_defined',25,center=(620,300))
fig('rodend_f3_03_cut',26)
fig('rodend_f3_04_done',27,center=(560,300))
# Feature 4
fig('rodend_f4_01_edges',28,pts=[(500,431),(500,332)])
fig('rodend_f4_02_back_edge',29,pts=[(480,258)])
fig('rodend_f4_03_done',31,center=(589,310))
# Feature 5
fig('rodend_f5_01_sketch',32,center=(620,290))
fig('rodend_f5_02_cut',33,pts=[(130,228,BOX(130,16)),(130,251,BOX(130,16)),(137,297,BOX(130,16)),(57,297,BOX(20,20)),(130,351,BOX(130,16))])
# Feature 6
fig('rodend_f6_01_sketch',34,center=(620,321))
fig('rodend_f6_02_cut',35)
fig('rodend_f6_03_final',36,center=(589,320))
# mass dialogs (outside window)
def mass(name,n):
    im=shot(n); a=P(1040,120); b=P(1403,470); im.crop((a[0],a[1],b[0],b[1])).save(f'{OUT}/{name}.png')
mass('rodend_mass_revolve',15); mass('rodend_mass_final',37)

# ---------- icons (glyph crops at 1:1, 34x34 physical) ----------
def icon(name,n,x,y,s=26):
    im=shot(n); cx,cy=P(x,y); h=round(s*K/2); im.crop((cx-h,cy-h,cx+h,cy+h)).save(f'{OUT}/icon_{name}.png')
icon('sketch',3,121,238,20)
icon('line',4,104,43,18); icon('circle',4,134,43,18); icon('rectangle',13,104,62,18); icon('sketch_fillet',13,168,80,18)
icon('trim',13,226,42,20); icon('smart_dimension',13,68,42,20)
icon('exit_sketch',13,27,42,20)
icon('revolve',15,81,47,22) if False else None
icon('revolve',23,81,42,20); icon('extruded_cut',23,237,42,20); icon('fillet',23,432,42,20)
icon('mirror',23,541,82,16); icon('mass_properties',15,125,42,20)
icon('sketch_chamfer',17,168,120,18)

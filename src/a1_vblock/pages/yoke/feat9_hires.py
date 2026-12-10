"""Dec 10 (Marty): Yoke Feature 9 figure at full resolution. The DRAWING side is cut from the drawkit PDF
(Yoke_Multiview, rendered at 600 dpi) instead of the 3400 px PNG, so the callout stays sharp; RESULT and DRAWING
sit side by side at 2152 x 746 like the other yk_feat figures.
Usage: python3 feat9_hires.py <Yoke_Multiview 600 dpi png> <yk_pic_9.png> <out png>"""
import sys
from PIL import Image, ImageDraw, ImageChops, ImageFont
dw, pic, out = sys.argv[1:4]
im = Image.open(dw).convert('RGB'); S = im.width / 431.8
ov = Image.new('RGB', im.size, 'white'); d = ImageDraw.Draw(ov)
for cx, cy, bw, bh in [(78, 31.6, 64, 9), (90, 39.9, 42, 9), (180.3, 66.4, 10, 9)]:
    d.rounded_rectangle(((cx - bw/2)*S, (cy - bh/2)*S, (cx + bw/2)*S, (cy + bh/2)*S), int(1.6*S), fill=(241, 196, 15))
TV = (25, 18, 215, 100)
dwg = ImageChops.multiply(im, ov).crop(tuple(int(v*S) for v in TV))
W, H, BG = 2152, 746, (245, 247, 250)
C = Image.new('RGB', (W, H), BG); dr = ImageDraw.Draw(C)
f = ImageFont.truetype('/root/.fonts/roboto/Roboto-Bold.ttf', 38)
RX0, RX1, DX0, DX1, Y0, Y1 = 30, 700, 730, 2122, 76, 716
dr.text((RX0, 34), 'RESULT', font=f, fill=(52, 64, 84)); dr.text((DX0, 34), 'DRAWING', font=f, fill=(52, 64, 84))
dr.rectangle((RX0, Y0, RX1, Y1), fill='white'); dr.rectangle((DX0, Y0, DX1, Y1), fill='white')
def fit(img, box, pad=24):
    bb = ImageChops.difference(img, Image.new('RGB', img.size, 'white')).getbbox(); img = img.crop(bb) if bb else img
    x0, y0, x1, y1 = box; w, h = x1 - x0 - 2*pad, y1 - y0 - 2*pad
    k = min(w / img.width, h / img.height); r = img.resize((int(img.width*k), int(img.height*k)), Image.LANCZOS)
    C.paste(r, (x0 + (x1 - x0 - r.width)//2, y0 + (y1 - y0 - r.height)//2))
p = Image.open(pic).convert('RGBA'); bgp = Image.new('RGBA', p.size, 'white'); bgp.alpha_composite(p)
fit(bgp.convert('RGB'), (RX0, Y0, RX1, Y1), 70); fit(dwg, (DX0, Y0, DX1, Y1), 40)
C.save(out, optimize=True); print(out, C.size, 'drawing crop', dwg.size)

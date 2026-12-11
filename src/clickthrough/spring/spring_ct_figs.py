"""QS Coilover: Spring click-through explainers. Drawing at 2400 wide, Result/Drawing feature figures at 2152 x 746
(Yoke shape), build plan rows. Inputs: Spring.PNG (Marty's drawing export, 7920 x 6120), images/spring_pic_1..4.png and
images/spring_stages.png from spring_stages.py. Run in the figure work folder; writes to ../img."""
import sys
from PIL import Image, ImageDraw, ImageFont
VF = '/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
def font(sz, bold=True):
    f = ImageFont.truetype(VF, int(sz))
    try: f.set_variation_by_name('Bold' if bold else 'Regular')
    except Exception: pass
    return f
OUT = sys.argv[1] if len(sys.argv) > 1 else '../img'
BG, INK, HL = (244, 245, 247), (52, 64, 78), (245, 197, 24)
D = Image.open('Spring.PNG').convert('RGB')            # 7920 x 6120, preview coords below are x6
K = 6

def hl(im, boxes, off=(0, 0)):
    """Yellow highlight behind dimension text (multiply, so the black text stays on top)."""
    ov = Image.new('RGB', im.size, 'white'); d = ImageDraw.Draw(ov)
    for b in boxes:
        x0, y0, x1, y1 = [v * K for v in b]
        d.rounded_rectangle([x0 - off[0] - 18, y0 - off[1] - 12, x1 - off[0] + 18, y1 - off[1] + 12], radius=24, fill=HL)
    from PIL import ImageChops
    return ImageChops.multiply(im, ov)

def crop(box, marks):
    x0, y0, x1, y1 = [v * K for v in box]
    return hl(D.crop((x0, y0, x1, y1)), marks, (x0, y0))

def row(ims, gap=120):
    H = max(i.height for i in ims); W = sum(i.width for i in ims) + gap * (len(ims) - 1)
    c = Image.new('RGB', (W, H), 'white'); x = 0
    for i in ims: c.paste(i, (x, (H - i.height) // 2)); x += i.width + gap
    return c

def col(ims, gap=80):
    W = max(i.width for i in ims); H = sum(i.height for i in ims) + gap * (len(ims) - 1)
    c = Image.new('RGB', (W, H), 'white'); y = 0
    for i in ims: c.paste(i, ((W - i.width) // 2, y)); y += i.height + gap
    return c

def fitin(im, w, h, pad=24):
    s = min((w - 2 * pad) / im.width, (h - 2 * pad) / im.height)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)

def feature(name, result, dwg):
    C = Image.new('RGB', (2152, 746), BG); d = ImageDraw.Draw(C)
    d.text((30, 30), 'RESULT', font=font(36), fill=INK); d.text((1404, 30), 'DRAWING', font=font(36), fill=INK)
    for (x0, y0, x1, y1), im in (((30, 76, 1374, 716), result), ((1404, 76, 2122, 716), dwg)):
        d.rectangle([x0, y0, x1, y1], fill='white')
        im = im.convert('RGBA'); f = fitin(im, x1 - x0, y1 - y0)
        C.paste(f, (x0 + (x1 - x0 - f.width) // 2, y0 + (y1 - y0 - f.height) // 2), f)
    C.save(f'{OUT}/{name}.png', optimize=True)

# full drawing, 2400 wide
dw = D.resize((2400, round(D.height * 2400 / D.width)), Image.LANCZOS); dw.save(f'{OUT}/sp_dwg_full.png', optimize=True)
print('drawing', dw.size)

pic = lambda n: Image.open(f'images/spring_pic_{n}.png')
sect = crop((120, 225, 290, 330), [(221, 234, 273, 255)])
endv = crop((870, 575, 1240, 860), [(1186, 616, 1230, 638)])
feature('sp_feat1', pic(1), row([sect, endv], gap=60))
end140 = crop((870, 575, 1240, 860), [(885, 624, 960, 646)])
feature('sp_feat2', pic(2), end140)
feature('sp_feat3', pic(3), end140)
ab = crop((120, 535, 775, 600), [(450, 565, 466, 585)])
tab = crop((60, 870, 840, 952), [(65, 900, 835, 924)])
feature('sp_feat4', pic(4), col([ab, tab], gap=40))
print('features done')

# build plan rows, split at the grey rules of spring_stages.png
st = Image.open('images/spring_stages.png').convert('RGB')
cuts = [0, 539, 1079, 1619, st.height]
for k in range(4):
    st.crop((0, cuts[k] + (3 if k else 0), st.width, cuts[k + 1] - 2)).save(f'{OUT}/sp_plan_s{k + 1}.png', optimize=True)
print('plan rows done')

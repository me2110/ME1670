"""Drawing crops from the drawkit PNGs (3400 px wide, ANSI B), regions and highlights in sheet mm.
Highlight entries are (cx, cy, w, h) around the text, sheet mm, y down."""
from PIL import Image, ImageDraw, ImageChops
def load(p): im = Image.open(p).convert('RGB'); return im, im.width / 431.8
def crop(src, region, boxes, w, out):
    im, S = load(src); ov = Image.new('RGB', im.size, 'white'); d = ImageDraw.Draw(ov)
    for cx, cy, bw, bh in boxes:
        d.rounded_rectangle(((cx - bw/2)*S, (cy - bh/2)*S, (cx + bw/2)*S, (cy + bh/2)*S), int(1.6*S), fill=(241, 196, 15))
    im = ImageChops.multiply(im, ov).crop(tuple(int(v*S) for v in region))
    im = im.resize((w, int(im.height*w/im.width)), Image.LANCZOS); im.save(out, optimize=True); return im.size
def full(src, out, w=940):
    im, S = load(src); im = im.crop((int(8*S), int(8*S), int(424*S), int(272*S)))
    im = im.resize((w, int(im.height*w/im.width)), Image.LANCZOS); im.save(out, optimize=True); return im.size

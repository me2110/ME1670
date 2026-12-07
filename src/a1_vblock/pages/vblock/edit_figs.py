"""V-block Modeling Checks: Edit Feature / Edit Sketch figures from Marty's Dec 6 captures in lib/."""
from PIL import Image, ImageDraw
from kit import shot, RED, WHITE, SS
def pair(name, src, scale, icons, zone, pos, pad=0):
    """Main capture with a red box on the context toolbar icons, plus a close-up with Edit Feature as 1 and Edit Sketch as 2."""
    W, H = Image.open(src).size
    shot(name, src, (0, 0, W, H), [('r', 0, *zone)], scale)
    out = Image.open(f'images/{name}.png').convert('RGB')
    if pad: c = Image.new('RGB', (out.width + pad, out.height), WHITE); c.paste(out, (0, 0)); out = c
    zi = shot(None, src, zone, [('c', i + 1, x, y, 12, (-1, 1)[i], -1, .6) for i, (x, y) in enumerate(icons)], 5, R=13)
    ox, oy = pos; a0 = (zone[0] * scale, zone[1] * scale); a1 = (zone[2] * scale, zone[3] * scale)
    lo = Image.new('RGBA', (out.width * SS, out.height * SS), (0, 0, 0, 0)); ld = ImageDraw.Draw(lo)
    q = [(a1[0] * SS, (a0[1] + a1[1]) / 2 * SS), (ox * SS, (oy + zi.height / 2) * SS)]
    ld.line(q, fill=WHITE, width=7 * SS); ld.line(q, fill=RED, width=3 * SS)
    out = Image.alpha_composite(out.convert('RGBA'), lo.resize(out.size, Image.LANCZOS)).convert('RGB'); d = ImageDraw.Draw(out)
    d.rectangle([ox - 5, oy - 5, ox + zi.width + 4, oy + zi.height + 4], fill=WHITE); d.rectangle([ox - 3, oy - 3, ox + zi.width + 2, oy + zi.height + 2], fill=RED)
    out.paste(zi, (int(ox), int(oy))); out.save(f'images/{name}.png', optimize=True); return out.size
print(pair('vb_ed_tree', 'lib/vb_ed_tree_src.png', 2.2, [(110, 37), (140, 37)], (94, 20, 156, 54), (690, 40), 380))
print(pair('vb_ed_view', 'lib/vb_ed_view_src.png', 1.6, [(142, 75), (172, 75)], (126, 58, 188, 92), (810, 40), 380))
Image.open('lib/vb_ed_expand_src.png').crop((0, 264, 70, 294)).save('lib/vb_ed_expand_zoom.png')
print(shot('vb_ed_expand', 'lib/vb_ed_expand_src.png', (0, 0, 243, 415), [('z', 1, 9, 279, 9, 9, 12, 170, 150, 2.6, 1, -1, None, ('lib/vb_ed_expand_zoom.png', 9, 15, 8, 4.2))], 1.6))
print(shot('vb_ed_sketch', 'lib/vb_ed_sketch_src.png', (0, 0, 319, 462), [('c', 1, 82, 275, 16, -1, 1, 1), ('c', 2, 107, 215, 12, 0, -1, 1)], 1.6))

"""Cut SolidWorks mate type icons from native Mate PropertyManager screenshots Marty supplied (Nov 30, 2026)
into 20 px library icons, swi_mates__<name>.png (the 20 x 20 glyph inside each 24 px button, white made transparent).
Usage: mate_icons.py standard.png mechanical.png advanced.png alignment.png out_dir"""
import sys, os
import numpy as np
from PIL import Image
std, mech, adv, aln, O = sys.argv[1:6]; os.makedirs(O, exist_ok=True)
# (file, [(name, button top-left x, y)])   buttons are 24 x 24 with a 1 px frame
CUTS = [
 (std, [('coincident', 6, 22), ('parallel', 6, 54), ('perpendicular', 6, 87), ('tangent', 6, 119), ('concentric', 6, 152),
        ('lock', 6, 184), ('distance', 6, 216), ('angle', 6, 248)]),
 (mech, [('cam', 4, 104), ('slot', 4, 136), ('hinge', 4, 168), ('gear', 4, 201), ('rack_pinion', 4, 233), ('screw', 4, 265),
         ('universal_joint', 4, 297)]),
 (adv, [('profile_center', 7, 106), ('symmetric', 7, 138), ('width', 7, 171), ('path_mate', 7, 203), ('linear_coupler', 7, 235),
        ('limit_distance', 7, 267), ('limit_angle', 7, 299)]),
 (aln, [('aligned', 17, 26), ('anti_aligned', 47, 26)]),
]
for f, items in CUTS:
    im = Image.open(f).convert('RGB')
    for n, x, y in items:
        a = np.array(im.crop((x + 2, y + 2, x + 22, y + 22))).astype(int)
        bg = np.median(np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]), axis=0)   # white, or gray when the button is pressed
        if bg.min() < 235:   # pressed button: distance from its gray, then lift the gray to white
            alpha = np.clip(np.abs(a - bg).max(2) * 4, 0, 255).astype('uint8')
        else:
            alpha = np.clip((255 - a.min(2)) * 3, 0, 255).astype('uint8')
        Image.fromarray(np.dstack([a.astype('uint8'), alpha]), 'RGBA').save(f'{O}/swi_mates__{n}.png')
print('done')

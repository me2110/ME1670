"""Fit a full-screen screenshot Marty pasted into chat to a tutorial's main frame (spec Section 7, pasted screenshots).
Crop above the taskbar (1858 x 1032 keeps the 1606:892 aspect), then scale to the frame.
python3 fit_pasted.py <raw.png> <out.png> [W H]   (default 1606 892)"""
import sys
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1606, 892)
im = Image.open(src).convert('RGB')
w = round(1032 * W / H)
im.crop((0, 0, w, 1032)).resize((W, H), Image.LANCZOS).save(out)

"""Crop windowed SolidWorks captures to the SolidWorks window, at one frame for the whole tutorial.
The window can sit a few pixels off between captures, so each capture's window origin is found by matching
the title bar (SOLIDWORKS logo) of a reference capture."""
import numpy as np
from PIL import Image

def find_origin(im, ref, ref_xy, search=120):
    """Top left of the SolidWorks window in `im`, from the logo patch of `ref` at window origin ref_xy."""
    rx, ry = ref_xy
    R = np.asarray(ref.convert('L'), float)[ry + 4:ry + 30, rx + 4:rx + 120]
    A = np.asarray(im.convert('L'), float)
    best = None
    for dy in range(-search, search + 1, 1):
        y = ry + 4 + dy
        if y < 0 or y + R.shape[0] > A.shape[0]: continue
        row = A[y:y + R.shape[0]]
        for dx in range(-search, search + 1, 2):
            x = rx + 4 + dx
            if x < 0 or x + R.shape[1] > A.shape[1]: continue
            e = np.abs(row[:, x:x + R.shape[1]] - R).mean()
            if best is None or e < best[0]: best = (e, dx, dy)
    e, dx, dy = best
    # refine the odd column
    for ddx in (dx - 1, dx + 1):
        x = rx + 4 + ddx
        if 0 <= x and x + R.shape[1] <= A.shape[1]:
            e2 = np.abs(A[ry + 4 + dy:ry + 4 + dy + R.shape[0], x:x + R.shape[1]] - R).mean()
            if e2 < e: e, dx = e2, ddx
    return rx + dx, ry + dy, e

def window_rect(im):
    """SolidWorks window in a full-screen capture: the dark frame against the desktop. Returns x0, y0, x1, y1."""
    a = np.asarray(im.convert('RGB')).astype(int)
    H, W = a.shape[:2]
    dark = (a.sum(2) < 200)            # title bar and frame are near black
    rows = np.where(dark[:, W // 2])[0]
    cols = np.where(dark[H // 3])[0]
    return cols.min(), rows.min(), cols.max() + 1, rows.max() + 1

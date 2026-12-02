"""Remove stale SolidWorks tooltips from Greenshot frames.
Tooltip = border 229 / fill 249 box plus a soft drop shadow. Panel columns are patched row by row from a clean
reference frame with the same PropertyManager layout; graphics columns are filled from a same-camera reference
frame if given, otherwise from the plain background pixel above the box."""
from PIL import Image
import numpy as np, glob
def find_box(a):
    m=(a==[229,229,229]).all(axis=2)
    for y in range(150,a.shape[0]-30):
        xs=np.where(m[y])[0]
        if len(xs)<150: continue
        runs=np.split(xs,np.where(np.diff(xs)!=1)[0]+1)
        for r in runs:
            if len(r)<150: continue
            for y2 in range(y+12,y+45):
                if m[y2,r[0]:r[-1]+1].mean()>0.95: return r[0]-4,y-1,r[-1]+4,y2+1
def silhouette_fill(a,xa,y0,xb,y2):
    """Columns xa..xb, rows y0..y2 hide background above a straight part edge and part below it.
    Fit the edge from clean columns just right of the box, then fill each column with the pixel above (background)
    or below (part) the fitted edge."""
    bg=a[y0-1,xb+5]
    def edge(x):
        col=a[y0-25:y2+40,x]; d=np.abs(col-bg).sum(axis=1)>30
        idx=np.where(d)[0]; return y0-25+idx[0] if len(idx) else None
    pts=[(x,edge(x)) for x in range(xb+2,xb+60)]; pts=[(x,y) for x,y in pts if y is not None and y<y2+35]
    line=np.polyfit([p[0] for p in pts],[p[1] for p in pts],1) if len(pts)>8 else None
    for x in range(xa,xb+1):
        top=a[y0-1,x].copy(); bot=a[y2+1,x].copy()
        ye=np.polyval(line,x) if line is not None else 1e9
        for y in range(y0,y2+1):
            a[y,x]=top if y<ye else (a[min(int(ye)+1 if ye>y0 else y2+1, a.shape[0]-1),x] if False else bot)
        if line is not None and y0<=ye<=y2:   # redraw the 1 px silhouette edge
            a[int(round(ye)),x]=(a[int(round(np.polyval(line,xb+8))),xb+8])
def fix(src,dst,pm_ref,gfx_ref=None,pm_right=338,shadow=8):
    a=np.array(Image.open(src).convert('RGB')).astype(int)
    x0,y0,x1,y2=find_box(a); x1+=shadow; y2+=shadow
    r=np.array(Image.open(pm_ref).convert('RGB')).astype(int)
    g=np.array(Image.open(gfx_ref).convert('RGB')).astype(int) if gfx_ref else None
    left=slice(max(108,x0-30),x0)
    for y in range(y0,y2+1):
        if np.abs(r[y,left]-a[y,left]).max()<=6: a[y,x0:pm_right]=r[y,x0:pm_right]
        else: a[y,x0:pm_right]=a[y,x0-3]   # row not in ref: extend the clean pixel just left of the box
        if g is not None: a[y,pm_right:x1+1]=g[y,pm_right:x1+1]
    if g is None: silhouette_fill(a,pm_right,y0,x1,y2)
    Image.fromarray(a.astype('uint8')).save(dst); return x0,y0,x1,y2
if __name__=='__main__':
    G=lambda n: glob.glob(f'gs/orig/{n}_*')[0]; C=lambda n: glob.glob(f'gs/all/{n}_*')[0]
    print(fix(G('02'),C('02'),C('14')))
    print(fix(G('05'),C('05'),C('14'),C('03')))
    print(fix(G('06'),C('06'),C('14'),C('03')))
    print(fix(G('21'),C('21'),C('14')))
    print(fix(G('19'),C('19'),C('14')))

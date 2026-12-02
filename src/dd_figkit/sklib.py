"""SolidWorks sketch look on top of me1670_figlib. Blue = under defined, black = fully defined."""
from me1670_figlib import *
import me1670_figlib as L
BLUE="#1f5fbf"; CONS="#6f8fbf"; YEL="#DDBD1D"; GHOST="#c9ced6"; PURP="#6A3D9A"

def sl(x1,y1,x2,y2,c=INK,w=2.6,dots=True,dash=None):
    line(x1,y1,x2,y2,c,w,dash,cap="round")
    if dots and not dash:
        for x,y in ((x1,y1),(x2,y2)): dot(x,y,c)
def dot(x,y,c=INK,r=3.6):
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>')
def spoly(pts,c=INK,w=2.6,closed=True,fill="none",op=None,dots=True):
    P=pts+([pts[0]] if closed else [])
    d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in P)
    o=f' fill-opacity="{op}"' if op is not None else ''
    a(f'<path d="{d}" fill="{fill}"{o} stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
    if dots:
        for x,y in pts: dot(x,y,c)
def scirc(cx,cy,r,c=INK,w=2.6,fill="none",dash=None,ctr=True):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{c}" stroke-width="{w}"{d}/>')
    if ctr: plus(cx,cy,c)
def plus(x,y,c=INK,s=6):
    line(x-s,y,x+s,y,c,1.6); line(x,y-s,x,y+s,c,1.6)
def cline(x1,y1,x2,y2,c=CONS,w=1.6):
    line(x1,y1,x2,y2,c,w,"16 5 4 5")
def origin(x,y,s=28,c=INK):
    """Sketch origin: point with short X and Y arrows."""
    line(x,y,x+s,y,c,2); arrow(x+s+6,y,0,c,L=10,hw=4)
    line(x,y,x,y-s,c,2); arrow(x,y-s-6,-math.pi/2,c,L=10,hw=4)
    a(f'<circle cx="{x}" cy="{y}" r="4.5" fill="white" stroke="{c}" stroke-width="2"/>')
def rel(x,y,kind,s=24):
    """Relation tile centered at x,y."""
    a(f'<rect x="{x-s/2:.1f}" y="{y-s/2:.1f}" width="{s}" height="{s}" rx="3" fill="#e4f2e7" stroke="#6f9c7a" stroke-width="1.2"/>')
    k=s*0.3; c="#1d4d2a"
    if kind=="H": line(x-k,y,x+k,y,c,2.4)
    elif kind=="V": line(x,y-k,x,y+k,c,2.4)
    elif kind=="EQ": line(x-k,y-3,x+k,y-3,c,2); line(x-k,y+3,x+k,y+3,c,2)
    elif kind=="PERP": line(x-k,y+k,x+k,y+k,c,2); line(x,y+k,x,y-k,c,2)
    elif kind=="PAR": line(x-k+2,y+k,x-2,y-k,c,2); line(x+2,y+k,x+k+2-2,y-k,c,2)
    elif kind=="COIN": a(f'<circle cx="{x}" cy="{y}" r="{k}" fill="none" stroke="{c}" stroke-width="1.8"/>'); dot(x,y,c,2.2)
    elif kind=="MID": line(x-k,y,x+k,y,c,2); a(f'<circle cx="{x}" cy="{y}" r="3.2" fill="white" stroke="{c}" stroke-width="1.8"/>')
    elif kind=="SYM": line(x,y-k-2,x,y+k+2,c,1.4,"3 2"); line(x-k,y-3,x-3,y-3,c,2); line(x+3,y-3,x+k,y-3,c,2); line(x-k,y+4,x-3,y+4,c,2); line(x+3,y+4,x+k,y+4,c,2)
    elif kind=="CONC":
        for r in (k,k*0.45): a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="1.8"/>')
    elif kind=="TAN": a(f'<circle cx="{x}" cy="{y+2}" r="{k*0.8}" fill="none" stroke="{c}" stroke-width="1.8"/>'); line(x-k,y-k*0.8+2,x+k,y-k*0.8+2,c,2)
    elif kind=="COL": line(x-k,y+k,x+k,y-k,c,2); dot(x-k*0.3,y+k*0.3,c,2); dot(x+k*0.3,y-k*0.3,c,2)
    elif kind=="FIX":
        a(f'<rect x="{x-k*0.75}" y="{y-1}" width="{k*1.5}" height="{k}" fill="{c}"/>')
        a(f'<path d="M{x-k*0.5},{y-1} L{x-k*0.5},{y-k*0.6} A{k*0.5},{k*0.5} 0 0 1 {x+k*0.5},{y-k*0.6} L{x+k*0.5},{y-1}" fill="none" stroke="{c}" stroke-width="1.8"/>')
def status(x,y,state,anchor="middle"):
    """Status bar pill: 'Fully Defined' or 'Under Defined' or 'Over Defined'."""
    col={"Fully Defined":INK,"Under Defined":BLUE,"Over Defined":RED}[state]
    w=tw(state,17)+24
    x0={"middle":x-w/2,"start":x,"end":x-w}[anchor]
    a(f'<rect x="{x0:.1f}" y="{y-17}" width="{w:.1f}" height="26" rx="4" fill="#eef0f3" stroke="#c4c9d0" stroke-width="1"/>')
    text(x0+w/2,y+1,state,17,col)
def sdim_label(x,y,t,c=INK,size=22):
    text(x,y,t,size,c,bg="white")
def gtag(x,y,t,size=20,anchor="start"):
    """Global variable / linked value label with Σ."""
    text(x,y,"Σ "+t,size,PURP,anchor=anchor,weight="bold")
def title(t,sub=None,x=52,y=60):
    text(x,y,t,26,INK,anchor="start",weight="bold")
    if sub: text(x+tw(t,26,True)+14,y,sub,20,GREY,anchor="start")
def label(x,y,t,size=19,c=GREY,anchor="middle",weight="normal"):
    text(x,y,t,size,c,anchor=anchor,weight=weight)

# ---------- feature tree ----------
def _icon(x,y,kind):
    s=16
    if kind=="sketch":
        a(f'<rect x="{x}" y="{y-s+3}" width="{s}" height="{s}" fill="white" stroke="{BLUE}" stroke-width="1.6"/>')
        line(x+3,y,x+s-3,y-s+6,BLUE,1.8)
    elif kind in ("boss","cut","pattern","mirror","move","fillet","hole"):
        top=f"{x},{y-s+8} {x+8},{y-s+3} {x+s+2},{y-s+8} {x+s-6},{y-s+13}"
        col={"boss":"#e2a23b","cut":"#8a96a8","pattern":"#e2a23b","mirror":"#e2a23b","move":"#b07cc6","fillet":"#e2a23b","hole":"#8a96a8"}[kind]
        a(f'<polygon points="{x},{y-s+8} {x+s-6},{y-s+13} {x+s-6},{y+3} {x},{y-2}" fill="{col}" stroke="#555" stroke-width="0.8"/>')
        a(f'<polygon points="{x+s-6},{y-s+13} {x+s+2},{y-s+8} {x+s+2},{y-2} {x+s-6},{y+3}" fill="{col}" opacity="0.75" stroke="#555" stroke-width="0.8"/>')
        a(f'<polygon points="{top}" fill="white" stroke="#555" stroke-width="0.8"/>')
        if kind=="cut" or kind=="hole": a(f'<ellipse cx="{x+9}" cy="{y-s+8}" rx="4" ry="2" fill="#555"/>')
        if kind=="move": arrow(x+s+4,y-s+1,-0.6,"#6a2c86",L=8,hw=3)
    elif kind=="plane":
        a(f'<polygon points="{x},{y-3} {x+6},{y-s+3} {x+s+2},{y-s+3} {x+s-4},{y-3}" fill="#dde6f3" stroke="#555" stroke-width="0.8"/>')
    elif kind=="origin":
        line(x+3,y-2,x+s,y-2,RED,1.6); line(x+3,y-2,x+3,y-s+1,"#2e7d32",1.6)
    elif kind=="folder":
        a(f'<path d="M{x},{y-s+5} h6 l2,2 h{s-6} v{s-5} h-{s+2} z" fill="#f1d27a" stroke="#a88a2c" stroke-width="0.8"/>')
    elif kind=="asm":
        for dx,dy in ((0,0),(6,-5)):
            a(f'<rect x="{x+dx}" y="{y-s+6+dy}" width="{s-6}" height="{s-6}" fill="#e2a23b" stroke="#555" stroke-width="0.8"/>')
    elif kind=="mate":
        a(f'<circle cx="{x+6}" cy="{y-6}" r="5" fill="none" stroke="#4a6fa5" stroke-width="2"/>')
        a(f'<circle cx="{x+12}" cy="{y-6}" r="5" fill="none" stroke="#4a6fa5" stroke-width="2"/>')
    elif kind=="matefolder":
        a(f'<path d="M{x},{y-s+5} h6 l2,2 h{s-6} v{s-5} h-{s+2} z" fill="#f1d27a" stroke="#a88a2c" stroke-width="0.8"/>')
        a(f'<circle cx="{x+6}" cy="{y-5}" r="3.5" fill="none" stroke="#4a6fa5" stroke-width="1.5"/>'); a(f'<circle cx="{x+11}" cy="{y-5}" r="3.5" fill="none" stroke="#4a6fa5" stroke-width="1.5"/>')
    elif kind=="part":
        a(f'<rect x="{x}" y="{y-s+3}" width="{s}" height="{s}" fill="#e2a23b" stroke="#555" stroke-width="0.8"/>')
def flag(x,y,kind):
    if kind=="err":
        a(f'<circle cx="{x}" cy="{y-6}" r="8" fill="{RED}"/>'); line(x-3.5,y-9.5,x+3.5,y-2.5,"white",2); line(x+3.5,y-9.5,x-3.5,y-2.5,"white",2)
    elif kind=="warn":
        a(f'<polygon points="{x},{y-15} {x+9},{y+2} {x-9},{y+2}" fill="#f2c200" stroke="#a07f00" stroke-width="0.8"/>')
        text(x,y-0.5,"!",13,INK,weight="bold")
def tree(x,y,rows,w=300,rh=30,size=17,box=True):
    """rows: (indent, icon, name, flag, highlight) ; flag in None/'err'/'warn'; highlight None/'red'/'green'"""
    if box:
        a(f'<rect x="{x-12}" y="{y-24}" width="{w}" height="{rh*len(rows)+14}" rx="4" fill="white" stroke="#c4c9d0" stroke-width="1.2"/>')
    for i,r in enumerate(rows):
        ind,ic,name,fl,hl=(list(r)+[None,None,None])[:5]
        yy=y+i*rh
        if hl:
            col={"red":"#FBEAE8","green":"#e4f2e7","grey":"#eef0f3"}[hl]
            a(f'<rect x="{x-8}" y="{yy-rh+9}" width="{w-8}" height="{rh-2}" fill="{col}"/>')
        xi=x+ind*22
        _icon(xi,yy,ic)
        nc=GREY if name.startswith("(") else INK
        text(xi+28,yy,name,size,nc,anchor="start")
        if fl: flag(xi+28+tw(name,size)+16,yy,fl)

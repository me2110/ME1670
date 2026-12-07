"""ME1670 figure library. Avoid/preferred drafting figures as SVG, rendered to PNG at 2x.
See ME1670_figure_style_guide.md. Requires: pip install cairosvg pillow, and the Roboto font (Regular, Bold, Italic, BoldItalic) in ~/.fonts/roboto."""
import math, os
os.environ.setdefault("FONTCONFIG_FILE", os.path.expanduser("~/fonts.conf"))  # dd_figkit/setup_fonts.sh
from PIL import ImageFont
import cairosvg
FONT_DIR=os.path.expanduser("~/.fonts/roboto/")   # install ONLY Regular, Bold, Italic, BoldItalic here
FP=FONT_DIR+"Roboto-Regular.ttf"; FPB=FONT_DIR+"Roboto-Bold.ttf"
_fc={}
def tw(t,size,bold=False):
    k=(size,bold)
    if k not in _fc: _fc[k]=ImageFont.truetype(FPB if bold else FP,size)
    return _fc[k].getlength(t)
W=1340; DIV=660
INK="#1a1a1a"; RED="#b3261e"; GRN="#03893d"; GREY="#555"; FILL="#f3f5f7"
FONT='font-family="Roboto, Arial, Helvetica, sans-serif"'
S=[]; H=600; _id=[0]
def a(s): S.append(s)
def start(h):
    global H; H=h; S.clear()
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    a(f'<rect width="{W}" height="{H}" fill="white"/>')
    line(DIV,30,DIV,H-30,"#cfcfcf",1.5)
def save(name):
    a('</svg>'); open(name+".svg","w").write("\n".join(S))
    cairosvg.svg2png(url=name+".svg",write_to=name+".png",scale=2)
def line(x1,y1,x2,y2,c=INK,w=1.6,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}/>')
def arrow(x,y,ang,c=INK,L=15,hw=4.5):
    bx,by=x-L*math.cos(ang),y-L*math.sin(ang)
    px,py=-math.sin(ang)*hw,math.cos(ang)*hw
    a(f'<polygon points="{x:.1f},{y:.1f} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" fill="{c}"/>')
def text(x,y,t,size=22,c=INK,anchor="middle",weight="normal",bg=None,style=""):
    if bg:
        w=tw(t,size,weight=="bold")+10
        x0={"middle":x-w/2,"start":x-5,"end":x-w+5}[anchor]
        a(f'<rect x="{x0:.1f}" y="{y-size*0.85:.1f}" width="{w:.1f}" height="{size*1.15:.1f}" fill="{bg}"/>')
    st=f' font-style="{style}"' if style else ''
    a(f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}" fill="{c}" text-anchor="{anchor}" font-weight="{weight}"{st}>{t}</text>')
# rich text with drawn ASME symbols: tokens are strings, or "CB" (counterbore), "DP" (depth)
def rich_w(tokens,size):
    w=0
    for t in tokens:
        w+= size*0.95 if t in ("CB","DP") else tw(t,size)
    return w
def rich(x,y,tokens,size=24,c=INK,anchor="start"):
    w=rich_w(tokens,size)
    cx={"start":x,"middle":x-w/2,"end":x-w}[anchor]
    for t in tokens:
        if t=="CB":
            sw=size*0.62; h=size*0.6; x0=cx+size*0.08
            a(f'<path d="M{x0:.1f},{y-h:.1f} L{x0:.1f},{y:.1f} L{x0+sw:.1f},{y:.1f} L{x0+sw:.1f},{y-h:.1f}" fill="none" stroke="{c}" stroke-width="2"/>')
            cx+=size*0.95
        elif t=="DP":
            sw=size*0.5; h=size*0.72; x0=cx+size*0.14; xm=x0+sw/2
            line(x0,y-h,x0+sw,y-h,c,2); line(xm,y-h,xm,y-6,c,2); arrow(xm,y+1,math.pi/2,c,L=10,hw=4.5)
            cx+=size*0.95
        else:
            text(cx,y,t,size,c,anchor="start"); cx+=tw(t,size)
def ext_v(x,yf,yd,c=INK):
    if yd<yf: line(x,yf-6,x,yd-9,c,1.2)
    else: line(x,yf+6,x,yd+9,c,1.2)
def ext_h(y,xf,xd,c=INK):
    if xd<xf: line(xf-6,y,xd-9,y,c,1.2)
    else: line(xf+6,y,xd+9,y,c,1.2)
def hdim(x1,x2,yd,yf1,yf2,label,c=INK,bg="white",weight="normal"):
    ext_v(x1,yf1,yd,c); ext_v(x2,yf2,yd,c)
    line(x1,yd,x2,yd,c,1.2); arrow(x1,yd,math.pi,c); arrow(x2,yd,0,c)
    text((x1+x2)/2,yd+8,label,24,c,bg=bg,weight=weight)
def vdim(y1,y2,xd,xf1,xf2,label,c=INK,bg="white",small=False,weight="normal"):
    ext_h(y1,xf1,xd,c); ext_h(y2,xf2,xd,c)
    if small:
        line(xd,y1-26,xd,y2+26,c,1.2); arrow(xd,y1,math.pi/2,c); arrow(xd,y2,-math.pi/2,c)
        text(xd+12,(y1+y2)/2+8,label,24,c,anchor="start",weight=weight)
    else:
        line(xd,y1,xd,y2,c,1.2); arrow(xd,y1,-math.pi/2,c); arrow(xd,y2,math.pi/2,c)
        text(xd,(y1+y2)/2+8,label,24,c,bg=bg,weight=weight)
def part(x,y,w,h,r=0,fill=FILL):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" ry="{r}" fill="{fill}" stroke="{INK}" stroke-width="3.2"/>')
def cmark(cx,cy,r,e=10):
    for dx,dy in ((1,0),(0,1)):
        line(cx-5*dx,cy-5*dy,cx+5*dx,cy+5*dy,INK,1)
        for s in (1,-1):
            line(cx+s*9*dx,cy+s*9*dy,cx+s*(r+e)*dx,cy+s*(r+e)*dy,INK,1)
def hole(cx,cy,r,mark=True,w=2.6):
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="white" stroke="{INK}" stroke-width="{w}"/>')
    if mark: cmark(cx,cy,r)
def chain(x1,y1,x2,y2):
    line(x1,y1,x2,y2,INK,1,"18 5 5 5")
def circ_tip(cx,cy,r,ex,ey):
    d=math.hypot(ex-cx,ey-cy); return cx+r*(ex-cx)/d, cy+r*(ey-cy)/d
def leader(tx,ty,ex,ey,lines,side=1,c=INK,size=24):
    line(tx,ty,ex,ey,c,1.2); arrow(tx,ty,math.atan2(ty-ey,tx-ex),c)
    line(ex,ey,ex+side*16,ey,c,1.2)
    for i,toks in enumerate(lines):
        rich(ex+side*22,ey+8+i*size*1.35,toks,size,c,anchor="start" if side>0 else "end")
def redring(x,y,r=9):
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
def header(asub,psub):
    line(52,38,76,62,RED,5); line(76,38,52,62,RED,5)
    text(92,60,"AVOID",26,RED,anchor="start",weight="bold")
    text(92+tw("AVOID",26,True)+14,60,asub,20,GREY,anchor="start")
    a(f'<polyline points="{DIV+52},50 {DIV+62},62 {DIV+82},36" fill="none" stroke="{GRN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    text(DIV+96,60,"PREFERRED",26,GRN,anchor="start",weight="bold")
    text(DIV+96+tw("PREFERRED",26,True)+14,60,psub,20,GREY,anchor="start")
def caps(xc,y,lines):
    for i,l in enumerate(lines): text(xc,y+i*26,l,19)
def note(x,y,t="Other dimensions omitted."):
    text(x,y,t,16,GREY,anchor="start",style="italic")
def hatch(points,spacing=10):
    _id[0]+=1; cid=f"h{_id[0]}"
    pts=" ".join(f"{px:.1f},{py:.1f}" for px,py in points)
    a(f'<polygon points="{pts}" fill="{FILL}" stroke="none"/>')
    a(f'<clipPath id="{cid}"><polygon points="{pts}"/></clipPath><g clip-path="url(#{cid})">')
    xs=[p[0] for p in points]; ys=[p[1] for p in points]
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys); hgt=y1-y0
    t=x0-hgt
    while t<x1:
        line(t,y1,t+hgt,y0,INK,0.9); t+=spacing
    a('</g>')
    a(f'<polygon points="{pts}" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linejoin="miter"/>')

def poly(pts,fill=FILL,w=3.2,dash=None,c=INK):
    p=" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    d=f' stroke-dasharray="{dash}"' if dash else ''
    a(f'<polygon points="{p}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="miter"{d}/>')
def hdim_s(x1,x2,yd,yf1,yf2,label,c=INK):
    """Horizontal dimension too short to hold its text: arrows outside, value to the right."""
    ext_v(x1,yf1,yd,c); ext_v(x2,yf2,yd,c)
    line(x1-26,yd,x2+26,yd,c,1.2); arrow(x1,yd,0,c); arrow(x2,yd,math.pi,c)
    text(x2+32,yd+8,label,24,c,anchor="start")
def vlabel(xc,y,t,c=GREY):
    """Small view label under a view (FRONT, TOP, RIGHT SIDE)."""
    text(xc,y,t,15,c)

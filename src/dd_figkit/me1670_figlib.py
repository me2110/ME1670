"""ME1670 figure library. Avoid/preferred drafting figures as SVG, rendered to PNG at 2x.
See ME1670_figure_style_guide.md. Requires: pip install cairosvg pillow, and the Roboto font (Regular, Bold, Italic, BoldItalic) in ~/.fonts/roboto."""
import math, os
os.environ.setdefault("FONTCONFIG_FILE", os.path.expanduser("~/fonts.conf"))
from PIL import ImageFont
import cairosvg
FONT_DIR=os.path.expanduser("~/.fonts/roboto/")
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
def start(h,div=True,w=None):
    global H,W; H=h; S.clear()
    if w: W=w
    else: W=1340
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    a(f'<rect width="{W}" height="{H}" fill="white"/>')
    if div: line(DIV,30,DIV,H-30,"#cfcfcf",1.5)
def save(name):
    a('</svg>'); open(name+".svg","w").write("\n".join(S))
    cairosvg.svg2png(url=name+".svg",write_to=name+".png",scale=2)
def line(x1,y1,x2,y2,c=INK,w=1.6,dash=None,cap=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    cp=f' stroke-linecap="{cap}"' if cap else ''
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}{cp}/>')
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
def ext_v(x,yf,yd,c=INK):
    if yd<yf: line(x,yf-6,x,yd-9,c,1.2)
    else: line(x,yf+6,x,yd+9,c,1.2)
def ext_h(y,xf,xd,c=INK):
    if xd<xf: line(xf-6,y,xd-9,y,c,1.2)
    else: line(xf+6,y,xd+9,y,c,1.2)
def hdim(x1,x2,yd,yf1,yf2,label,c=INK,bg="white",weight="normal",size=24):
    ext_v(x1,yf1,yd,c); ext_v(x2,yf2,yd,c)
    line(x1,yd,x2,yd,c,1.2); arrow(x1,yd,math.pi,c); arrow(x2,yd,0,c)
    text((x1+x2)/2,yd+size/3,label,size,c,bg=bg,weight=weight)
def vdim(y1,y2,xd,xf1,xf2,label,c=INK,bg="white",small=False,weight="normal",size=24):
    ext_h(y1,xf1,xd,c); ext_h(y2,xf2,xd,c)
    if small:
        line(xd,y1-26,xd,y2+26,c,1.2); arrow(xd,y1,math.pi/2,c); arrow(xd,y2,-math.pi/2,c)
        text(xd+12,(y1+y2)/2+8,label,size,c,anchor="start",weight=weight)
    else:
        line(xd,y1,xd,y2,c,1.2); arrow(xd,y1,-math.pi/2,c); arrow(xd,y2,math.pi/2,c)
        text(xd,(y1+y2)/2+size/3,label,size,c,bg=bg,weight=weight)
def part(x,y,w,h,r=0,fill=FILL):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" ry="{r}" fill="{fill}" stroke="{INK}" stroke-width="3.2"/>')
def poly(pts,fill=FILL,w=3.2,dash=None,c=INK,op=None):
    p=" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o=f' opacity="{op}"' if op is not None else ''
    a(f'<polygon points="{p}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="miter"{d}{o}/>')
def cmark(cx,cy,r,e=10,c=INK):
    for dx,dy in ((1,0),(0,1)):
        line(cx-5*dx,cy-5*dy,cx+5*dx,cy+5*dy,c,1)
        for s in (1,-1):
            line(cx+s*9*dx,cy+s*9*dy,cx+s*(r+e)*dx,cy+s*(r+e)*dy,c,1)
def chain(x1,y1,x2,y2,c=INK):
    line(x1,y1,x2,y2,c,1,"18 5 5 5")
def redring(x,y,r=9,w=2.5):
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{RED}" stroke-width="{w}"/>')
def header(asub,psub):
    line(52,38,76,62,RED,5); line(76,38,52,62,RED,5)
    text(92,60,"AVOID",26,RED,anchor="start",weight="bold")
    text(92+tw("AVOID",26,True)+14,60,asub,20,GREY,anchor="start")
    a(f'<polyline points="{DIV+52},50 {DIV+62},62 {DIV+82},36" fill="none" stroke="{GRN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    text(DIV+96,60,"PREFERRED",26,GRN,anchor="start",weight="bold")
    text(DIV+96+tw("PREFERRED",26,True)+14,60,psub,20,GREY,anchor="start")
def caps(xc,y,lines,size=19):
    for i,l in enumerate(lines): text(xc,y+i*26,l,size)
def note(x,y,t="Other dimensions omitted.",anchor="start"):
    text(x,y,t,16,GREY,anchor=anchor,style="italic")
def hdim_s(x1,x2,yd,yf1,yf2,label="10",c=INK,size=20):
    ext_v(x1,yf1,yd,c); ext_v(x2,yf2,yd,c)
    line(x1-26,yd,x2+26,yd,c,1.2); arrow(x1,yd,0,c); arrow(x2,yd,math.pi,c)
    text(x2+32,yd+7,label,size,c,anchor="start")

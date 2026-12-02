"""'Why not one revolve sketch?' figure: the spring seat half profile as a single revolve sketch with every dimension it needs.
Derived values that are not on the drawing are red."""
import math, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in ['Roboto-Regular.ttf','Roboto-Bold.ttf','Roboto-Italic.ttf']: fm.fontManager.addfont('/root/.fonts/roboto/'+f)
plt.rcParams['font.family']='Roboto'
INK='#1a1a1a'; DIM='#1f3f9f'; RED='#b3261e'; GRN='#03893d'
H=19; R=41; RB=15.75; RC=21.5; DC=4; CH=8; CX=CH*math.tan(math.radians(62))
RU=31.5; HU=8.5; RR=24.5; RF=10; R6=6
c10=(RR-RF,0.0); yb=math.sqrt(RF**2-(RB-c10[0])**2)            # R10 meets the bore at y=9.92
c6=(RU+R6,HU-R6)
def arc(c,r,a0,a1,n=60):
    t=np.radians(np.linspace(a0,a1,n)); return list(zip(c[0]+r*np.cos(t),c[1]+r*np.sin(t)))
a_end=math.degrees(math.atan2(yb-c10[1],RB-c10[0]))
P=[(RB,yb),(RB,H-DC),(RC,H-DC),(RC,H),(R-CX,H),(R,H-CH),(R,HU),(RU+R6,HU)]
P+=arc(c6,R6,90,180)[1:]+[(RU,0),(RR,0)]+arc(c10,RF,0,a_end)[1:]
fig,ax=plt.subplots(figsize=(11.6,7.2),dpi=110); ax.set_aspect('equal'); ax.axis('off')
xs,ys=zip(*P); ax.plot(xs+(xs[0],),ys+(ys[0],),color=INK,lw=2.2,solid_joinstyle='round')
ax.plot([0,0],[-11,H+11.5],color=INK,lw=1,dashes=(12,3,3,3))                         # axis of revolution
for c in (c10,c6): ax.plot(*c,marker='+',color=INK,ms=7,mew=1)
fs=11.5
def tx(x,y,s,col=DIM,rot=0,ha='center',va='center'):
    ax.text(x,y,s,color=col,fontsize=fs,rotation=rot,ha=ha,va=va,bbox=dict(fc='white',ec='none',pad=0.6))
def arrow(a,b,col): ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='<|-|>',color=col,lw=0.9,shrinkA=0,shrinkB=0,mutation_scale=9))
def hdim(x,yref,y,s,col=DIM):
    """diameter dimension from the axis to x (doubled across the centerline like SolidWorks shows it)"""
    ax.plot([x,x],[yref,y+(0.8 if y>yref else -0.8)],color=col,lw=0.6)
    arrow((0,y),(x,y),col); tx(x/2,y,s,col)
def vdim(x,y0,y1,xref,s,col=DIM,tside='r'):
    for yy in (y0,y1): ax.plot([xref,x+(0.8 if x>xref else -0.8)],[yy,yy],color=col,lw=0.6)
    arrow((x,y0),(x,y1),col); tx(x+(2.2 if tside=='r' else -2.2),(y0+y1)/2,s,col,ha='left' if tside=='r' else 'right')
def lead(p,t,s,col=DIM):
    ax.annotate('',xy=p,xytext=t,arrowprops=dict(arrowstyle='-|>',color=col,lw=0.9,mutation_scale=9)); tx(t[0],t[1],s,col)
# diameters above
hdim(RB,H-DC,H+3,'15.75',RED); hdim(RC,H,H+6,'21.5',RED); hdim(R,H-CH,H+9,'41',RED)
# diameters below
hdim(c10[0],0,-3,'14.5',RED); hdim(RR,0,-6,'24.5',RED); hdim(RU,0,-9,'31.5',RED)
# heights
vdim(R+4,H-CH,H,R,'8'); vdim(R+4,0,HU,RU,'8.5'); vdim(R+10,0,H,R,'19')
vdim(RB-3.5,H-DC,H,RB,'4',tside='l')
# angle
V=(R,H-CH)                      # lower chamfer corner; the 41 extension line above it is the vertical reference
a=arc(V,5.2,90,90+62); ax.plot(*zip(*a),color=DIM,lw=0.9)
ax.annotate('',xy=a[-1],xytext=a[-3],arrowprops=dict(arrowstyle='-|>',color=DIM,lw=0.9,mutation_scale=8))
ax.annotate('',xy=a[0],xytext=a[2],arrowprops=dict(arrowstyle='-|>',color=DIM,lw=0.9,mutation_scale=8))
tx(V[0]-2.3,V[1]+6.8,'62°')
lead((c6[0]-R6*0.7071,c6[1]+R6*0.7071),(c6[0]+2.5,c6[1]-1.6),'R6')
lead((c10[0]+RF*0.7071,c10[1]+RF*0.7071),(c10[0]+2.2,c10[1]+3.2),'R10')
# relations
for p in [(RU,HU-R6),(c6[0],HU)]: ax.plot(*p,marker='s',color=GRN,ms=6)
ax.plot(*c10,marker='s',color=GRN,ms=6)
ax.plot([c10[0],RR],[0,0],color=INK,lw=0.8,dashes=(4,3))
# the math the drawing doesn't give you
ax.text(-44,25,'Red values are not on the drawing.\nYou have to work them out:',color=RED,fontsize=fs,fontweight='bold',va='top')
ax.text(-44,19.2,'15.75 = 31.5 ÷ 2\n21.5 = 43 ÷ 2\n41 = 82 ÷ 2\n24.5 = 49 ÷ 2\n31.5 = 41 − 9.5\n14.5 = 24.5 − 10   (center of R10)',color=RED,fontsize=fs,va='top',linespacing=1.55)
ax.text(-44,0.2,'Plus relations (green): R10 center on\nthe bottom line, R6 tangent to two lines.',color=GRN,fontsize=fs,va='top',linespacing=1.4)
ax.text(0.5,H+12,'Axis of revolution',color=INK,fontsize=10,ha='left')
ax.set_xlim(-46,R+17); ax.set_ylim(-11.5,H+14)
plt.savefig('fig/seat_oneshot_sketch.png',bbox_inches='tight',pad_inches=0.15,facecolor='white'); print('ok')

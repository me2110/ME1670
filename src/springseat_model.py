"""Upper spring seat geometry (Y up, revolve about Y). One function per tool body."""
import cadquery as cq, math
R=41; H=19; CH=8; ANG=62
CX=CH*math.tan(math.radians(ANG))          # chamfer horizontal run 15.05
RB=15.75; RC=21.5; DC=4                     # bore, counterbore
RU=31.5; HU=8.5                             # flange undercut (9.5 offset, 8.5 deep)
RR=24.5; HR=10                              # recess Ø49 x 10
NW=17; NL=60; NDIR=-1                       # notch along NDIR*X
def rev(pts,arc=None):
    w=cq.Workplane("XY").polyline(pts).close()
    return w.revolve(360,(0,0,0),(0,1,0))
def boss(): return cq.Workplane("XZ").circle(R).extrude(-H)
def chamfer_tool(): return rev([(R+0.01,H+0.01),(R+0.01,H-CH),(R-CX,H+0.01)])
def cbore_tool():
    a=cq.Workplane("XZ").workplane(offset=1).circle(RB).extrude(-(H+2))
    b=cq.Workplane("XZ").workplane(offset=-(H-DC)).circle(RC).extrude(-(DC+1))
    return a.union(b)
def undercut_tool(): return rev([(RU,-0.01),(R+1,-0.01),(R+1,HU),(RU,HU)])
def recess_tool(): return cq.Workplane("XZ").workplane(offset=1).circle(RR).extrude(-(HR+1))
def _arcmid(c,r,p,q):
    ux=(p[0]-c[0])+(q[0]-c[0]); uy=(p[1]-c[1])+(q[1]-c[1]); n=math.hypot(ux,uy)
    return (c[0]+r*ux/n,c[1]+r*uy/n)
def fillet1_add():
    c=(RR-10,0); yb=math.sqrt(100-(RB-c[0])**2)
    s=(cq.Workplane("XY").moveTo(RR,0).lineTo(RR,HR).lineTo(RB,HR).lineTo(RB,yb)
       .threePointArc(_arcmid(c,10,(RB,yb),(RR,0)),(RR,0)).close())
    return s.revolve(360,(0,0,0),(0,1,0))
def fillet2_add():
    c=(RU+6,HU-6)
    s=(cq.Workplane("XY").moveTo(RU,HU).lineTo(RU+6,HU)
       .threePointArc(_arcmid(c,6,(RU+6,HU),(RU,HU-6)),(RU,HU-6)).close())
    return s.revolve(360,(0,0,0),(0,1,0))
def notch_tool():
    return cq.Workplane("XY").center(NDIR*NL/2,0).box(NL,40,NW).translate((0,H/2,0))
def stages():
    s1=boss()
    s2=s1.cut(chamfer_tool())
    s3=s2.cut(cbore_tool())
    s4=s3.cut(undercut_tool())
    s5=s4.cut(recess_tool())
    s6=s5.union(fillet1_add())
    s7=s6.cut(notch_tool())
    s8=s7.union(fillet2_add()).cut(notch_tool())
    return s1,s2,s3,s4,s5,s6,s7,s8
if __name__=="__main__":
    for i,s in enumerate(stages()):
        v=s.val().Volume(); print(i+1, round(v,2), "mm3", round(v*0.0027,2),"g")

"""QS Coilover Cylinder geometry. Axis along +Z from the Front Plane (z=0), like the piston rod.
Flats sketch on Top Plane (XZ), so the flats face +-X and the eye bore runs along X. Grooves mirror about Right Plane (x=0)."""
import cadquery as cq, math
OD=54; R=OD/2; L1=165                 # Boss-Extrude1
T=10; DRAFT=40                        # Boss-Extrude2
RS=R-T*math.tan(math.radians(DRAFT))  # stub radius 18.609
L3=37; Z1=L1; Z2=L1+T; Z3=Z2+L3       # 165, 175, 212
RF1=18; RF2=4; RF3=2                  # fillets
FW=60; FG=16                          # flats: 60 overall, 16 tongue
EYE=26; ZE=Z3-RF1                     # eye bore, center 194 (19 from shoulder)
GD=27.2; GO=5.25; GW=1.3              # grooves
BORE=15; BL=165                       # rod bore
CH=2                                  # chamfer 2 x 45
PITCH=3; TL=159                       # thread look

def _mid(c,r,p,q):
    ux=(p[0]-c[0])+(q[0]-c[0]); uy=(p[1]-c[1])+(q[1]-c[1]); n=math.hypot(ux,uy)
    return (c[0]+r*ux/n,c[1]+r*uy/n)
TD=RF2*math.tan(math.radians(DRAFT/2))          # fillet2 tangent distance 1.456
SA,CA=math.sin(math.radians(DRAFT)),math.cos(math.radians(DRAFT))
F2A=dict(c=(R-RF2,Z1-TD),p=(R,Z1-TD),q=(R-TD*SA,Z1+TD*CA))          # convex OD to taper
F2B=dict(c=(RS+RF2,Z2+TD),p=(RS+TD*SA,Z2-TD*CA),q=(RS,Z2+TD))        # concave taper to stub
F1=dict(c=(RS-RF1,Z3-RF1),p=(RS,Z3-RF1),q=(RS-RF1,Z3))               # dome
def prof(f1=False,f2=False,stub=True,taper=True):
    w=cq.Workplane("XZ").moveTo(0,0).lineTo(R,0)
    if not taper: return w.lineTo(R,Z1).lineTo(0,Z1).close()
    if f2: w=w.lineTo(*F2A['p']).threePointArc(_mid(F2A['c'],RF2,F2A['p'],F2A['q']),F2A['q']).lineTo(*F2B['p']).threePointArc(_mid(F2B['c'],RF2,F2B['p'],F2B['q']),F2B['q'])
    else: w=w.lineTo(R,Z1).lineTo(RS,Z2)
    if not stub: return w.lineTo(0,Z2).close()
    if f1: w=w.lineTo(*F1['p']).threePointArc(_mid(F1['c'],RF1,F1['p'],F1['q']),F1['q'])
    else: w=w.lineTo(RS,Z3)
    return w.lineTo(0,Z3).close()
def rv(w): return w.revolve(360,(0,0,0),(0,1,0))
def boss1(): return cq.Workplane("XY").circle(R).extrude(L1)
def boss2(s): return rv(prof(stub=False))
def boss3(s): return rv(prof())
def fillet1(s): return rv(prof(f1=True))
def fillet2(s): return rv(prof(f1=True,f2=True))
def flats_tool():
    w=(FW-FG)/2; xc=FG/2+w/2
    a=cq.Workplane("XY").box(w,200,L3+20,centered=(True,True,False)).translate((xc,0,Z2))
    return a.union(a.mirror("YZ"))
def flats(s): return s.cut(flats_tool())
def fillet3_add():
    r=RF3; x0=FG/2
    prof=(cq.Workplane("XZ").moveTo(x0,Z2).lineTo(x0+r,Z2)
          .threePointArc((x0+r-r*math.cos(math.pi/4),Z2+r-r*math.sin(math.pi/4)),(x0,Z2+r)).close())
    a=prof.extrude(-60).translate((0,-30,0))
    a=a.union(a.mirror("YZ"))
    return a.intersect(fillet2(None))
def fillet3(s): return s.union(fillet3_add())
def eye_tool(): return cq.Workplane("YZ").workplane(offset=-50).center(0,ZE).circle(EYE/2).extrude(100)
def groove_tool(side=1):
    x0=GO if side>0 else -GO-GW
    return cq.Workplane("YZ").workplane(offset=x0).center(0,ZE).circle(GD/2).extrude(GW)
def grooves_tool(): return groove_tool(1).union(groove_tool(-1))
def bore_tool(): return cq.Workplane("XY").workplane(offset=-1).circle(BORE/2).extrude(BL+1)
def chamfer(s): return s.edges(cq.selectors.NearestToPointSelector((R,0,0))).chamfer(CH)
def chamfer_tool():
    return (cq.Workplane("XZ").polyline([(R-CH,-0.01),(R+0.01,-0.01),(R+0.01,CH)]).close()
            .revolve(360,(0,0,0),(0,1,0)))
def helix(r=R+0.05,z0=0.0,z1=TL,n=24):
    pts=[]; steps=int((z1-z0)/PITCH*n)
    for i in range(steps+1):
        t=2*math.pi*i/n; pts.append((r*math.cos(t),r*math.sin(t),z0+PITCH*i/n))
    return pts

def stages():
    s=[]; x=boss1(); s.append(x)               # 0 Boss-Extrude1
    x=boss2(x); s.append(x)                    # 1 Boss-Extrude2
    x=boss3(x); s.append(x)                    # 2 Boss-Extrude3
    x=fillet1(x); s.append(x)                  # 3 Fillet1
    x=fillet2(x); s.append(x)                  # 4 Fillet2
    x=flats(x); s.append(x)                    # 5 Cut-Extrude1
    x=fillet3(x); s.append(x)                  # 6 Fillet3
    x=x.cut(eye_tool()); s.append(x)           # 7 Cut-Extrude2
    x=x.cut(grooves_tool()); s.append(x)       # 8 Cut-Extrude3 + Mirror
    x=x.cut(bore_tool()); s.append(x)          # 9 Cut-Extrude4
    x=chamfer(x); s.append(x)                  # 10 Chamfer1
    return s
NAMES=["Boss-Extrude1","Boss-Extrude2","Boss-Extrude3","Fillet1","Fillet2","Cut-Extrude1","Fillet3",
       "Cut-Extrude2","Cut-Extrude3 + Mirror1","Cut-Extrude4","Chamfer1"]
if __name__=="__main__":
    print("stub dia", round(2*RS,3))
    for n,x in zip(NAMES,stages()):
        v=x.val().Volume(); print(f"{n:24s} {v:12.2f} mm3  {v*0.0027:8.2f} g (6061, 2.70)")

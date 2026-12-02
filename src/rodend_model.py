import cadquery as cq, math
R_BALL=18; H=53; CY=H-R_BALL; R_SH=15.5; R_FL=21.5; T_FL=4
yi=CY-math.sqrt(R_BALL**2-R_SH**2)
def revolve():
    s=(cq.Workplane("XY").moveTo(0,0).lineTo(R_FL,0).lineTo(R_FL,T_FL).lineTo(R_SH,T_FL)
       .lineTo(R_SH,yi).threePointArc((R_BALL,CY),(0,H)).close())
    return s.revolve(360,(0,0,0),(0,1,0))
def flat_tool(sign=1):
    vy=13+7.5/math.tan(math.radians(62))
    pts=[(8,60),(25,60),(25,13),(15.5,13),(8,vy)]
    pts=[(sign*x,y) for x,y in pts]
    return cq.Workplane("XY").polyline(pts).close().extrude(30,both=True)
def bore_tool():
    return cq.Workplane("YZ").workplane(offset=-30).center(CY,0).circle(13).extrude(60)
def groove_tool(sign=1):
    x0=5.25 if sign>0 else -6.55
    return (cq.Workplane("YZ").workplane(offset=x0).center(CY,0).circle(13.6).circle(12.9).extrude(1.3))
def rod_tool():
    return cq.Workplane("XZ").circle(7.5).extrude(-15)
def revolve_f():
    yc=CY-math.sqrt(28**2-25.5**2); tp=(R_BALL*25.5/28, CY+R_BALL*(yc-CY)/28)
    a1=(25.5-10*math.cos(math.radians(30)),yc+10*math.sin(math.radians(30)))
    yb=14-math.sqrt(100-16)
    mid_b=(25.5-10*math.cos(math.radians(-30)),14-10*math.sin(math.radians(30)))
    # midpoints on concave arcs
    import numpy as np
    def mid(c,p,q):
        ux=(p[0]-c[0])+(q[0]-c[0]); uy=(p[1]-c[1])+(q[1]-c[1]); n=math.hypot(ux,uy)
        return (c[0]+10*ux/n,c[1]+10*uy/n)
    m1=mid((25.5,14),(R_FL,yb),(R_SH,14)); m2=mid((25.5,yc),(R_SH,yc),tp)
    s=(cq.Workplane("XY").moveTo(0,0).lineTo(R_FL,0).lineTo(R_FL,yb).threePointArc(m1,(R_SH,14))
       .lineTo(R_SH,yc).threePointArc(m2,tp).threePointArc((R_BALL,CY),(0,H)).close())
    return s.revolve(360,(0,0,0),(0,1,0))
def stages():
    s1=revolve()
    s2=s1.cut(flat_tool(1)).cut(flat_tool(-1))
    s3=s2.cut(bore_tool())
    s4=revolve_f().cut(flat_tool(1)).cut(flat_tool(-1)).cut(bore_tool())
    s5=s4.cut(groove_tool(1)).cut(groove_tool(-1))
    s6=s5.cut(rod_tool())
    return s1,s2,s3,s4,s5,s6
if __name__=="__main__":
    for i,s in enumerate(stages()):
        v=s.val().Volume(); print(i+1, round(v,2), round(v*0.0027,2))

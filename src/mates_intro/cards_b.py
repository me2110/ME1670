"""Mate cards: Concentric, Lock, Distance, Angle, Width."""
from mates_card import *
PLATE=lambda: box(-40,40,-8,0,-30,30)
O=lambda **k: k
AX="#2f6fd6"

# ---------------------------------------------------------------- Concentric
def con_main(state,cx,cy,w,h):
    base=box(-34,34,-14,0,-30,30).cut(cylY(7.5,-20,5))
    bolt=cylY(6,-4,26).union(cylY(10,26,33)); 
    p0=dict(rx=12,rz=-10,t=(26,14,-14)); p1=dict(t=(0,12,0)); p=p0 if state=="before" else p1
    m0,m1=pose(bolt,**p0),pose(bolt,**p1); m=pose(bolt,**p)
    hole=cface(base,(0,-7,0)); shaft=cface(bolt,(0,11,0)) if False else cface(cylY(6,-4,26),(0,11,0))
    draw([(base,BASE),(m,MOVE)],cx,cy,w,h,fit=[m0,m1],
         hl=[("face",hole,SEL_F,O(op=0.5,dash="6 4")),("face",pose(shaft,**p),SEL_M,O(op=0.5))])
    if state=="after": ln3((0,-20,0),(0,52,0),AX,2.2,"14 4 4 4")
def con_u1(cx,cy,w,h):
    base=box(-30,30,-12,0,-30,30).cut(cylY(7,-20,5)); b=cylY(6.4,-12,22).union(cylY(10.5,22,29))
    draw([(base,BASE),(pose(b,t=(0,16,0)),MOVE)],cx,cy,w,h)
def con_u2(cx,cy,w,h):
    brg=cylZ(16,-6,6).cut(cylZ(8,-8,8)); sh=cylZ(7.6,-30,30)
    draw([(brg,BASE),(sh,MOVE)],cx,cy,w,h)
    ln3((0,0,-36),(0,0,36),AX,2.2,"14 4 4 4")
def con_u3(cx,cy,w,h):
    ax=cylZ(5,-26,26); wh=cylZ(18,-6,6).cut(cylZ(5.2,-8,8))
    draw([(ax,BASE),(pose(wh,t=(0,0,14)),MOVE)],cx,cy,w,h)
def fig_concentric():
    card("mates_concentric","Concentric","lines up the axes of two round faces",
         [True,False,True,True,False,True],lambda *a: con_main("before",*a),lambda *a: con_main("after",*a),
         [(con_u1,["A bolt or pin in a hole.","Removes 4."]),
          (con_u2,["A shaft through a bearing.","Removes 4."]),
          (con_u3,["A wheel or gear on an axle.","Removes 4."])],
         after_note="it can still slide along the axis and spin")

# ---------------------------------------------------------------- Lock
def lock_main(state,cx,cy,w,h):
    base=box(-30,30,-8,0,-24,24); blk=box(-12,12,0,16,-10,10)
    mb=lambda d: pose(blk,yaw=25,rz=12,t=(4+d[0],22+d[1],-2+d[2]))
    d=(34,0,-16)
    if state=="before":
        parts=[(base,BASE),(mb(d),MOVE)]; g=[mb((0,0,0))]
        draw(parts,cx,cy,w,h,fit=[pose(base,t=(d[0],0,d[2])),mb(d),base],ghosts=g)
        a0=pt((4,40,-2)); a1=pt((4+d[0],40+d[1],-2+d[2])); line(*a0,*a1,GRN,4); arrow(*a1,math.atan2(a1[1]-a0[1],a1[0]-a0[0]),GRN,18,9)
        text(a0[0]-10,a0[1]-14,"drag",17,GRN,weight="bold",bg="white")
    else:
        b2=pose(base,t=d); g=[base,mb((0,0,0))]
        draw([(b2,BASE),(mb(d),MOVE)],cx,cy,w,h,fit=[pose(base,t=(d[0],0,d[2])),mb(d),base],ghosts=g)
        a0=pt((4,40,-2)); a1=pt((4+d[0],40+d[1],-2+d[2])); line(*a0,*a1,GRN,4); arrow(*a1,math.atan2(a1[1]-a0[1],a1[0]-a0[0]),GRN,18,9)
        text(a0[0]-10,a0[1]-14,"drag",17,GRN,weight="bold",bg="white")
def lock_u1(cx,cy,w,h):
    h_=box(-26,26,-8,0,-22,22); m=cylX(10,-14,14,y=10,z=0).union(box(-14,14,0,3,-10,10))
    draw([(h_,BASE),(m,MOVE)],cx,cy,w,h)
def lock_u2(cx,cy,w,h):
    h_=box(-30,30,-14,0,-24,24).cut(cylY(8,-20,5)); p=cylY(8.2,-14,9)
    draw([(h_,BASE),(pose(p,t=(0,0,0)),MOVE)],cx,cy,w,h)
def lock_u3(cx,cy,w,h):
    a1=box(-30,0,0,12,-12,12); a2=box(0,30,0,12,-12,12)
    draw([(a1,BASE),(a2,MOVE)],cx,cy,w,h)
def fig_lock():
    card("mates_lock","Lock","freezes two parts in their current position and orientation",
         [True,True,True,True,True,True],lambda *a: lock_main("before",*a),lambda *a: lock_main("after",*a),
         [(lock_u1,["A motor held to its bracket, always as one.","Removes 6."]),
          (lock_u2,["A pressed or glued pin that never moves in a part.","Removes 6."]),
          (lock_u3,["Parts that only ride together. Not the same as Fix.","The pair can still move."])],
         after_note="the pair moves as one, nothing changes between them",legend=False)

# ---------------------------------------------------------------- Distance
def dis_main(state,cx,cy,w,h):
    base=PLATE(); blk=box(-18,18,0,10,-12,12); bot=pface(blk,(0,-1,0),"min")
    p0=dict(yaw=20,rx=12,rz=-14,t=(4,40,4)); p1=dict(yaw=20,t=(4,12,4)); p=p0 if state=="before" else p1
    m0,m1=pose(blk,**p0),pose(blk,**p1)
    draw([(base,BASE),(pose(blk,**p),MOVE)],cx,cy,w,h,fit=[m0,m1],
         hl=[("face",pface(base,(0,1,0)),SEL_F,O(op=0.26)),("face",pose(bot,**p),SEL_M,O(op=0.55,dash="6 4"))])
    if state=="after": dim3((38,0,28),(38,12,28),"12",dx=18)
def dis_u1(cx,cy,w,h):
    a1=box(-30,0,0,14,-14,14); a2=box(0.3,30,0,14,-14,14)
    draw([(a1,BASE),(pose(a2,t=(10,0,0)),MOVE)],cx,cy,w,h)
    dim3((0,15,-16),(10,15,-16),"0.3",dy=-22)
def dis_u2(cx,cy,w,h):
    base=box(-44,44,-6,0,-18,18); b=box(-12,12,0,16,-12,12)
    draw([(base,BASE),(pose(b,t=(-4,0,0)),MOVE)],cx,cy,w,h)
    dim3((-44,0,22),(-16,0,22),"25",dy=18)
def dis_u3(cx,cy,w,h):
    p1=box(-30,30,0,4,-20,20); p2=box(-30,30,0,4,-20,20)
    sp=[cylY(3.5,4,24,x=sx,z=sz) for sx in (-22,22) for sz in (-12,12)]
    parts=[(p1,BASE),(pose(p2,t=(0,24,0)),MOVE)]+[(s,PART3) for s in sp]
    draw(parts,cx,cy,w,h)
    dim3((36,4,-24),(36,24,-24),"20",dx=16)
def fig_distance():
    card("mates_distance","Distance","holds two faces apart by a value you choose",
         [False,True,False,True,False,True],lambda *a: dis_main("before",*a),lambda *a: dis_main("after",*a),
         [(dis_u1,["Set a clearance gap, such as 0.3 for a moving fit.","Removes 3."]),
          (dis_u2,["Place a part a set distance from an edge.","Removes 3."]),
          (dis_u3,["Space plates apart, such as a stack height.","Removes 3."])],
         after_note="like Coincident, but with a gap you can edit")

# ---------------------------------------------------------------- Angle
def ang_main(state,cx,cy,w,h):
    base=PLATE(); leaf=box(-30,30,0,3,-36,0)
    th=70 if state=="before" else 30
    def L(t): return about(leaf,(0,0,0),(1,0,0),t).translate(cq.Vector(0,0,-30))
    m=L(th); top=about(pface(leaf,(0,1,0)),(0,0,0),(1,0,0),th).translate(cq.Vector(0,0,-30))
    draw([(base,BASE),(m,MOVE)],cx,cy,w,h,fit=[L(70),L(30)],
         hl=[("face",pface(base,(0,1,0)),SEL_F,O(op=0.26)),("face",top,SEL_M,O(op=0.55))])
    arc3((0,0,-30),(1,0,0),30,90,90+(-th) if False else 90-th,INK,2.2,2,11,4.5) if False else None
    # angle arc in the YZ plane about the hinge line, from the plate (-Z direction) up to the leaf
    arc3((18,0,-30),(1,0,0),34,-90-th+180 if False else 180-90+0,0,INK,0.1,1) if False else None
    import math as _m
    pts=[pt((18,34*_m.sin(_m.radians(t))*(-1)*(-1) if False else 34*_m.sin(_m.radians(t)),-30-34*_m.cos(_m.radians(t)))) for t in range(0,th+1,3)]
    a('<path d="M'+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)+f'" fill="none" stroke="{INK}" stroke-width="2"/>')
    q=pt((18,52*_m.sin(_m.radians(th/2)),-30-52*_m.cos(_m.radians(th/2))))
    text(q[0],q[1]+6,f"{th}°",20,INK,weight="bold",bg="white")
def ang_u1(cx,cy,w,h):
    base=box(-30,30,-12,0,-24,24); lid=box(-30,30,0,3,-24,0)
    draw([(base,BASE),(about(lid,(0,0,0),(1,0,0),30).translate(cq.Vector(0,0,-24)) if False else about(lid,(0,0,0),(1,0,0),35),MOVE)],cx,cy,w,h)
def ang_u2(cx,cy,w,h):
    l1=box(-10,34,0,6,-6,6); l2=about(box(0,44,0,6,-6,6),(0,0,0),(0,1,0),-30).translate(cq.Vector(34,0,0))
    draw([(l1,BASE),(l2,MOVE)],cx,cy,w,h)
def ang_u3(cx,cy,w,h):
    base=box(-40,40,-6,0,-20,20); ramp=about(box(-30,30,0,3,-18,18),(0,0,0),(0,0,1),0) 
    ramp=about(box(0,48,0,4,-18,18),(0,0,0),(0,0,1),20).translate(cq.Vector(-30,0,0))
    draw([(base,BASE),(ramp,MOVE)],cx,cy,w,h)
def fig_angle():
    lab=["Slide X","Slide Y","Slide Z","Tilt (the angle)","Swing about Y","Spin on the leaf"]
    card("mates_angle","Angle","holds two faces at an angle you choose",
         [False,False,False,True,False,False],lambda *a: ang_main("before",*a),lambda *a: ang_main("after",*a),
         [(ang_u1,["A lid or flap opened to a set angle.","Removes 1."]),
          (ang_u2,["A jog or bend between two links.","Removes 1."]),
          (ang_u3,["A ramp or tilted table.","Removes 1."])],
         labels=lab,colors=[XC,YC,ZC,XC,YC,"#6a3d9a"],
         after_note="it only changed the tilt, so it is still free to slide and swing")

# ---------------------------------------------------------------- Width
def wid_main(state,cx,cy,w,h):
    base=box(-40,40,-26,0,-30,30).cut(box(-10,10,-14,1,-31,31)); tab=box(-7,7,-12,8,-12,12)
    p0=dict(yaw=12,t=(2.6,0,2)); p1=dict(t=(0,0,2)); p=p0 if state=="before" else p1
    m0,m1=pose(tab,**p0),pose(tab,**p1)
    hl=[("face",pface(base,(1,0,0),"min"),SEL_F,O(op=0.3,dash="6 4")),("face",pface(base,(-1,0,0),"min"),SEL_F,O(op=0.3,dash="6 4")),
        ("face",pose(pface(tab,(1,0,0)),**p),SEL_M,O(op=0.5)),("face",pose(pface(tab,(-1,0,0),"min"),**p),SEL_M,O(op=0.5,dash="6 4"))]
    draw([(base,BASE),(pose(tab,**p),MOVE)],cx,cy,w,h,fit=[m0,m1],hl=hl)
def wid_u1(cx,cy,w,h):
    base=box(-34,34,-18,0,-24,24).cut(box(-9,9,-10,1,-25,25)); tab=box(-6,6,-9,8,-10,10)
    draw([(base,BASE),(tab,MOVE)],cx,cy,w,h)
def wid_u2(cx,cy,w,h):
    b1=box(-34,-20,0,26,-16,16); b2=box(20,34,0,26,-16,16); pl=box(-18,18,3,23,-12,12)
    base=box(-34,34,-5,0,-16,16)
    draw([(base,BASE),(b1,BASE),(b2,BASE),(pl,MOVE)],cx,cy,w,h)
def wid_u3(cx,cy,w,h):
    r1=box(-40,40,0,6,-16,-10); r2=box(-40,40,0,6,10,16); rod=cylX(4.5,-36,36,y=8,z=0)
    base=box(-40,40,-5,0,-16,16)
    draw([(base,BASE),(r1,BASE),(r2,BASE),(rod,MOVE)],cx,cy,w,h)
def fig_width():
    card("mates_width","Width","centers a tab between the two walls of a slot",
         [True,False,False,False,True,True],lambda *a: wid_main("before",*a),lambda *a: wid_main("after",*a),
         [(wid_u1,["A tab centered in a slot, so clearance splits evenly.","Removes 3."]),
          (wid_u2,["A plate centered between two brackets.","Removes 3."]),
          (wid_u3,["A rod centered between two guide rails.","Removes 3."])],
         after_note="equal gaps on both sides, it can still slide along and spin")

if __name__=="__main__":
    import sys
    for n in sys.argv[1:] or ["fig_concentric","fig_lock","fig_distance","fig_angle","fig_width"]: globals()[n]()

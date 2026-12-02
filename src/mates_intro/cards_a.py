"""Mate cards: Coincident, Parallel, Perpendicular, Tangent."""
from mates_card import *

PLATE=lambda: box(-40,40,-8,0,-30,30)
O=lambda **k: k

# ---------------------------------------------------------------- Coincident
def coin_main(state,cx,cy,w,h):
    base=PLATE(); blk=box(-14,14,0,18,-12,12)
    bot=pface(blk,(0,-1,0),"min")
    p0=dict(yaw=25,rx=14,rz=-10,t=(-8,34,8)); p1=dict(yaw=25,t=(-8,0,8))
    m0,m1=pose(blk,**p0),pose(blk,**p1); p=p0 if state=="before" else p1
    m=pose(blk,**p); f=pose(bot,**p)
    draw([(base,BASE),(m,MOVE)],cx,cy,w,h,fit=[m0,m1],
         hl=[("face",pface(base,(0,1,0)),SEL_F,O(op=0.28)),("face",f,SEL_M,O(op=0.6,dash="6 4"))])
def coin_u1(cx,cy,w,h):
    base=PLATE(); br=box(-20,20,0,4,-14,14).union(box(-20,20,0,24,-14,-10))
    m=pose(br,yaw=-12,t=(6,0,6)); bot=pose(pface(br,(0,-1,0),"min"),yaw=-12,t=(6,0,6))
    draw([(base,BASE),(m,MOVE)],cx,cy,w,h,hl=[("face",pface(base,(0,1,0)),SEL_F,O(op=0.26)),("face",bot,SEL_M,O(op=0.55,dash="6 4"))])
def coin_u2(cx,cy,w,h):
    base=box(-30,30,-14,0,-30,30).cut(cylY(7,-20,5)); pin=cylY(6.4,-14,30).union(cylY(11,30,38))
    pin=pose(pin,t=(0,16,0))
    draw([(base,BASE),(pin,MOVE)],cx,cy,w,h,fit=[box(-30,30,-14,56,-30,30)])
    ln3((0,-22,0),(0,58,0),"#2f6fd6",2.2,"14 4 4 4")
    x,y=pt((0,58,0)); text(x+30,y+10,"axis",17,"#2f6fd6",anchor="start",weight="bold")
def coin_u3(cx,cy,w,h):
    base=PLATE(); blk=box(-14,14,0,18,-12,12)
    m=pose(blk,yaw=30,rz=14,t=(0,0,0))
    draw([(base,BASE),(m,MOVE)],cx,cy,w,h,fit=[box(-40,40,-8,40,-30,30)])
    x,y=pt((0,0,0)); a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{SEL_F}" stroke="{SEL_M}" stroke-width="3"/>')
    text(x-10,y-34,"origin to origin",17,INK,anchor="start",weight="bold",bg="white")
def fig_coincident():
    card("mates_coincident","Coincident","makes two entities share the same place",
         [False,True,False,True,False,True],coin_main and (lambda *a: coin_main("before",*a)),(lambda *a: coin_main("after",*a)),
         [(coin_u1,["Face to face sits a part flat on another.","Removes 3."]),
          (coin_u2,["Axis to axis lines up a shaft and a hole.","Removes 4."]),
          (coin_u3,["Point or origin to origin sets position only.","Removes 3."])],
         after_note="the block keeps its slide and spin")

# ---------------------------------------------------------------- Parallel
def par_main(state,cx,cy,w,h):
    base=PLATE(); blk=box(-20,20,0,10,-13,13)
    top=pface(blk,(0,1,0))
    p0=dict(yaw=20,rz=22,t=(6,30,-4)); p1=dict(yaw=20,t=(6,30,-4)); p=p0 if state=="before" else p1
    m0,m1=pose(blk,**p0),pose(blk,**p1)
    draw([(base,BASE),(pose(blk,**p),MOVE)],cx,cy,w,h,fit=[m0,m1],
         hl=[("face",pface(base,(0,1,0)),SEL_F,O(op=0.26)),("face",pose(top,**p),SEL_M,O(op=0.55))])
def par_u1(cx,cy,w,h):
    base=PLATE(); lid=box(-34,34,0,5,-24,24)
    draw([(base,BASE),(pose(lid,yaw=0,t=(0,26,0)),MOVE)],cx,cy,w,h)
    dim3((46,0,-30),(46,26,-30),"gap")
def par_u2(cx,cy,w,h):
    rail=box(-44,44,-8,0,-8,8).union(box(-44,44,-8,6,-8,-4)) if False else box(-46,46,-8,10,-6,6)
    sl=box(-14,14,0,12,0,12)
    m=pose(sl,t=(10,10,6))
    draw([(rail,BASE),(m,MOVE)],cx,cy,w,h,hl=[("face",pface(rail,(0,0,1)),SEL_F,O(op=0.26)),("face",pose(pface(sl,(0,0,-1),"min"),t=(10,10,6)),SEL_M,O(op=0.5,dash="6 4"))])
def par_u3(cx,cy,w,h):
    s1=cylY(5,-4,34,x=-20).union(cylY(9,-4,0,x=-20)); s2=cylY(5,-4,34,x=20)
    plate=box(-40,40,-8,-4,-16,16)
    draw([(plate,BASE),(s1,MOVE),(s2,MOVE)],cx,cy,w,h)
    ln3((-20,-6,0),(-20,40,0),"#2f6fd6",2.2,"14 4 4 4"); ln3((20,-6,0),(20,40,0),"#2f6fd6",2.2,"14 4 4 4")
def fig_parallel():
    card("mates_parallel","Parallel","sets the direction of two entities and nothing else",
         [False,False,False,True,False,True],lambda *a: par_main("before",*a),lambda *a: par_main("after",*a),
         [(par_u1,["Hold a lid's face parallel to a base.","Removes 2."]),
          (par_u2,["Keep a slider square to its guide as it moves.","Removes 2."]),
          (par_u3,["Axis to axis keeps two shafts parallel.","Removes 2."])],
         after_note="same height, same place, now level")

# ---------------------------------------------------------------- Perpendicular
def perp_main(state,cx,cy,w,h):
    base=PLATE(); pan=box(-2,2,0,30,-18,18)
    face=pface(pan,(1,0,0))
    p0=dict(yaw=0,rz=24,t=(4,10,0)); p1=dict(yaw=0,t=(4,10,0)); p=p0 if state=="before" else p1
    m0,m1=pose(pan,**p0),pose(pan,**p1)
    draw([(base,BASE),(pose(pan,**p),MOVE)],cx,cy,w,h,fit=[m0,m1],
         hl=[("face",pface(base,(0,1,0)),SEL_F,O(op=0.26)),("face",pose(face,**p),SEL_M,O(op=0.55))])
def perp_u1(cx,cy,w,h):
    base=PLATE(); rib=box(-3,3,0,26,-20,20)
    draw([(base,BASE),(pose(rib,t=(-4,0,0)),MOVE)],cx,cy,w,h)
def perp_u2(cx,cy,w,h):
    base=PLATE(); sh=cylY(5,0,44)
    draw([(base,BASE),(pose(sh,t=(10,6,-4)),MOVE)],cx,cy,w,h,hl=[("face",pface(base,(0,1,0)),SEL_F,O(op=0.26))])
    ln3((10,0,-4),(10,56,-4),"#2f6fd6",2.2,"14 4 4 4")
def perp_u3(cx,cy,w,h):
    a1=box(0,46,0,6,-6,6); a2=box(-6,0,0,46,-6,6)
    draw([(a1,BASE),(a2,MOVE)],cx,cy,w,h)
def fig_perpendicular():
    card("mates_perpendicular","Perpendicular","holds two entities at a right angle",
         [False,False,False,False,False,True],lambda *a: perp_main("before",*a),lambda *a: perp_main("after",*a),
         [(perp_u1,["A rib or wall stands square to a base.","Removes 1."]),
          (perp_u2,["Axis to face stands a shaft up from a surface.","Removes 2."]),
          (perp_u3,["Two arms or links held at 90 degrees.","Removes 1."])],
         after_note="only the lean is gone, it can still slide and turn")

# ---------------------------------------------------------------- Tangent
def tan_main(state,cx,cy,w,h):
    base=PLATE(); cyl=cylZ(9,-13,13)
    p0=dict(yaw=15,rx=-16,t=(-4,30,0)); p1=dict(yaw=15,t=(-4,9,0)); p=p0 if state=="before" else p1
    m0,m1=pose(cyl,**p0),pose(cyl,**p1); m=pose(cyl,**p)
    cf=cface(cyl,(0,0,0));
    draw([(base,BASE),(m,MOVE)],cx,cy,w,h,fit=[m0,m1],
         hl=[("face",pface(base,(0,1,0)),SEL_F,O(op=0.26)),("face",pose(cf,**p),SEL_M,O(op=0.45))])
    if state=="after":
        c=np.array([-4.0,0,0]); d=np.array([math.sin(math.radians(15)),0,math.cos(math.radians(15))])
        ln3(tuple(c-13*d),tuple(c+13*d),INK,4)
        x,y=pt(tuple(c+13*d)); text(x+14,y+22,"line contact",16,INK,anchor="start",weight="bold",bg="white")
def tan_u1(cx,cy,w,h):
    track=box(-44,44,-6,0,-10,10); wh=cylZ(11,-6,6)
    draw([(track,BASE),(pose(wh,t=(8,11,0)),MOVE)],cx,cy,w,h)
def tan_u2(cx,cy,w,h):
    base=PLATE(); ball=cq.Workplane(obj=cq.Solid.makeSphere(10,cq.Vector(0,0,0)))
    draw([(base,BASE),(pose(ball,t=(6,10,0)),MOVE)],cx,cy,w,h)
def tan_u3(cx,cy,w,h):
    c1=cylZ(14,-8,8); c2=cylZ(10,-8,8)
    draw([(pose(c1,t=(-14,14,0)),BASE),(pose(c2,t=(14.5,10,0)),MOVE)],cx,cy,w,h)
def fig_tangent():
    card("mates_tangent","Tangent","makes a curved face touch a face without crossing it",
         [False,True,False,True,False,False],lambda *a: tan_main("before",*a),lambda *a: tan_main("after",*a),
         [(tan_u1,["A wheel or roller on a flat track.","Cylinder to plane removes 2."]),
          (tan_u2,["A ball resting on a surface.","Sphere to plane removes 1."]),
          (tan_u3,["Two rollers or a cam follower touching.","Cylinder to cylinder removes 2."])],
         after_note="it can still roll, slide along its axis and turn")

if __name__=="__main__":
    import sys
    for n in sys.argv[1:] or ["fig_coincident","fig_parallel","fig_perpendicular","fig_tangent"]: globals()[n]()

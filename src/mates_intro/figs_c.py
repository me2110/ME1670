"""Overview and best practice figures for the mates page."""
from mates_card import *
import mates_kit as K
O=lambda **k: k
PLATE=lambda: box(-40,40,-8,0,-30,30)
AXC={"x":XC,"y":YC,"z":ZC}

# ---------------------------------------------------------------- six ways to move
def fig_dof_six():
    start(600); render.setview((0.75,0.55,1.0))
    title("Six ways a free part can move","before any mates, every part in an assembly has all six")
    blk=box(-18,18,-11,11,-18,18)
    draw([(blk,MOVE)],430,330,520,380,fit=[box(-70,70,-60,60,-70,70)],scale=3.2)
    L=64
    for v,col,nm in (((1,0,0),XC,"X"),((0,1,0),YC,"Y"),((0,0,1),ZC,"Z")):
        p=np.array(v)*L; arrow3(tuple(-p*0.62 if False else -p),tuple(p),col,4,2,16,7)
        q=pt(tuple(p*1.0)); text(q[0]+(14 if v!=(0,0,1) else -22),q[1]+(0 if v!=(0,1,0) else -12),f"{nm}",20,col,weight="bold")
    for ax,col in (((1,0,0),XC),((0,1,0),YC),((0,0,1),ZC)):
        arc3((0,0,0),ax,36,-40,200 if False else 150,col,3,2,13,6)
    rows=[("3 slides","along the X, Y and Z axes","slide"),("3 turns","around the X, Y and Z axes","turn")]
    x0=820; y=190
    for t1,t2,k in rows:
        for i,(nm,col) in enumerate((("X",XC),("Y",YC),("Z",ZC))):
            xx=x0+i*150; yy=y
            rect(xx,yy,136,92,"white",col,2.4,6)
            text(xx+68,yy+24,(f"Slide {nm}" if k=="slide" else f"Turn {nm}"),17,col,weight="bold")
            glyph(xx+68,yy+60,k,col)
        text(x0,y-18,t1,22,INK,anchor="start",weight="bold"); text(x0+tw(t1,22,True)+12,y-18,t2,18,GREY,anchor="start")
        y+=170
    text(x0,y-10,"A mate removes some of these. The goal is to remove all",18,INK,anchor="start")
    text(x0,y+16,"of them except the motion the mechanism needs.",18,INK,anchor="start")
    save("mates_dof_six")

# ---------------------------------------------------------------- the budget: mates remove what is left
def fig_dof_budget():
    start(660); render.setview((0.75,0.55,1.0))
    title("Each mate removes what is left","three Coincident mates take a block from 6 free motions to none")
    floor=box(-32,32,-6,0,-32,32); wa=box(-38,-32,-6,26,-32,32); wb=box(-32,32,-6,26,-38,-32)
    blk=box(-12,12,0,16,-10,10)
    steps=[dict(yaw=25,rx=10,rz=-12,t=(8,30,8)),dict(yaw=25,t=(6,0,8)),dict(t=(-20,0,6)),dict(t=(-20,0,-22))]
    allb=[pose(blk,**s) for s in steps]
    cols=[(165,"1. No mates","6 free"),(500,"2. Block on the floor","3 free"),(835,"3. Block on the wall","1 free"),(1170,"4. Block in the corner","0 free")]
    for i,(cx,t1,t2) in enumerate(cols):
        s=steps[i]; m=pose(blk,**s); hl=[]
        if i==1: hl=[("face",pface(floor,(0,1,0)),SEL_F,O(op=0.3)),("face",pose(pface(blk,(0,-1,0),"min"),**s),SEL_M,O(op=0.55,dash="6 4"))]
        if i==2: hl=[("face",pface(wa,(1,0,0)),SEL_F,O(op=0.3)),("face",pose(pface(blk,(-1,0,0),"min"),**s),SEL_M,O(op=0.55,dash="6 4"))]
        if i==3: hl=[("face",pface(wb,(0,0,1)),SEL_F,O(op=0.3)),("face",pose(pface(blk,(0,0,-1),"min"),**s),SEL_M,O(op=0.55,dash="6 4"))]
        draw([(floor,BASE),(wa,BASE),(wb,BASE),(m,MOVE)],cx,300,310,250,fit=[box(-38,32,-6,40,-38,32)],hl=hl,scale=3.0)
        c=(s["t"][0],8,s["t"][2])
        if i==1:
            arrow3((c[0]-26,8,c[2]),(c[0]+26,8,c[2]),XC,3,2,12,5); arrow3((c[0],8,c[2]-24),(c[0],8,c[2]+24),ZC,3,2,12,5); arc3((c[0],20,c[2]),(0,1,0),20,0,300,YC,3,2,10,5)
        if i==2: arrow3((c[0],8,c[2]-28),(c[0],8,c[2]+28),ZC,3,2,12,5)
        if i==0:
            for ax,col in (((1,0,0),XC),((0,1,0),YC),((0,0,1),ZC)): arrow3(tuple(np.array(c)-np.array(ax)*(0)),tuple(np.array(c)+np.array(ax)*0),col) if False else None
        text(cx,125,t1,19,INK,weight="bold"); text(cx,150,t2,19,GREY)
    notes=[["Block floats, tilted.","Free: all 6"],["Coincident, block bottom to floor.","Removes 3. Free: slide X, slide Z, turn Y"],
           ["Coincident, block side to wall.","Removes only 2 more. Free: slide Z"],["Coincident, block back to wall.","Removes the last one. Fully defined"]]
    for (cx,_,_),n in zip(cols,notes):
        text(cx,455,n[0],17,INK); text(cx,480,n[1],17,GREY)
    # dots
    for (cx,_,_),free in zip(cols,(6,3,1,0)):
        for j in range(6):
            a(f'<circle cx="{cx-75+j*30}" cy="535" r="10" fill="{INK if j>=free else "white"}" stroke="{INK}" stroke-width="2"/>')
        text(cx,575,f"{6-free} removed so far",17,GREY)
    caps(670,680,["A mate only removes motion that is still free. The second face mate here removes 2, because the first already stopped the block from tipping."],17) if False else None
    note(40,625,"Filled dots are degrees of freedom removed. Arrows show the motion still free.")
    save("mates_dof_budget")

# ---------------------------------------------------------------- summary
def fig_summary():
    start(790)
    title("The standard mates at a glance","degrees of freedom removed, face to face unless noted")
    rows=[("Coincident",3,"Axis to axis removes 4. Point to point removes 3."),("Parallel",2,"Face to face or axis to axis."),
          ("Perpendicular",1,"Axis to face removes 2."),("Tangent",2,"Cylinder to plane. A ball on a plane removes 1."),
          ("Concentric",4,"Round face to round face."),("Lock",6,"Keeps the current position and orientation."),
          ("Distance",3,"Face to face with a gap. Also forces parallel."),("Angle",1,"Face to face at an angle."),("Width",3,"Centers a tab in a slot.")]
    y=160; text(60,y-34,"Mate",18,GREY,anchor="start",weight="bold"); text(300,y-34,"Removes",18,GREY,anchor="start",weight="bold"); text(560,y-34,"Notes",18,GREY,anchor="start",weight="bold")
    for i,(nm,n,nt) in enumerate(rows):
        yy=y+i*64
        if i%2==0: rect(40,yy-30,W-80,60,"#f6f7f9","none",0,4)
        text(60,yy+8,nm,24,INK,anchor="start",weight="bold")
        for j in range(6): a(f'<circle cx="{312+j*30}" cy="{yy+1}" r="10" fill="{INK if j<n else "white"}" stroke="{INK}" stroke-width="2"/>')
        text(510,yy+8,str(n),24,INK,anchor="end",weight="bold")
        text(560,yy+8,nt,20,GREY,anchor="start")
    note(60,765,"Width, Distance and the others behave this way for the usual selections. A different selection can change the count.")
    save("mates_summary")

# ---------------------------------------------------------------- face vs edge: tipping
def fig_edge_tip():
    start(640); render.setview((0.75,0.55,1.0))
    header("mated by an edge","mated by a face")
    base=PLATE(); blk=box(-14,14,0,20,-14,14)
    tip=lambda s: about(s,(14,0,0),(0,0,1),-25)
    bt=pface(blk,(0,-1,0),"min"); ed=edge_near(blk,(14,0,0))
    fit=[tip(blk),blk]
    draw([(base,BASE),(tip(blk),MOVE)],330,300,420,300,fit=fit,
         hl=[("face",pface(base,(0,1,0)),SEL_F,O(op=0.26)),("edge",tip(ed),SEL_M,O(w=6))])
    arc3((14,0,14),(0,0,1),34,0,-25,RED,3,2,13,6)
    q=pt((14-40,6,14)); text(q[0]-4,q[1]-34,"can still tip",18,RED,weight="bold",bg="white")
    draw([(base,BASE),(blk,MOVE)],1000,300,420,300,fit=fit,
         hl=[("face",pface(base,(0,1,0)),SEL_F,O(op=0.26)),("face",bt,SEL_M,O(op=0.55,dash="6 4"))])
    caps(330,520,["An edge on a face removes only 2 of the 3 that a face","mate would. The block can still pivot on that edge."])
    caps(1000,520,["Face to face removes 3 in one mate.","The block sits flat and nothing is left to tip."])
    save("mates_edge_tip")

# ---------------------------------------------------------------- face vs edge: the edge goes away
def fig_edge_chamfer():
    start(720); render.setview((0.75,0.55,1.0))
    header("mated to the hole's edge","mated to the hole's face")
    base=box(-30,30,-14,0,-30,30).cut(cylY(7.5,-20,5)); base2=base.faces(">Y").edges("%CIRCLE").chamfer(3)
    bolt=cylY(7.0,-12,0).union(cylY(11,0,7)); bolt=pose(bolt,t=(0,6,0))
    edge=edge_near(base,(7.5,0,0)); hole=cface(base,(0,-7,0)); shaft=cface(cylY(7.0,-12,0),(0,-6,0)); shaft=pose(shaft,t=(0,6,0))
    for side,X0 in (("a",0),("p",DIV)):
        for k,(cx,lab) in enumerate(((X0+170,"1. Mated"),(X0+500,"2. Chamfer added to the hole"))):
            text(cx,115,lab,18,INK,weight="bold")
            b=base if k==0 else base2
            m=bolt
            sty=MOVE if not (side=="a" and k==1) else ERR
            if side=="a":
                hl=[("edge",edge,SEL_F,O(w=6)),("face",shaft,SEL_M,O(op=0.5))] if k==0 else []
            else:
                hl=[("face",hole,SEL_F,O(op=0.5,dash="6 4")),("face",shaft,SEL_M,O(op=0.5))]
            draw([(b,BASE),(m,sty)],cx,270,290,240,fit=[box(-20,20,-14,16,-20,20)],hl=hl,scale=3.6)
        if side=="a":
            text(X0+500,425,"Mate error",20,RED,weight="bold"); text(X0+500,450,"the selected edge no longer exists",17,RED)
        else:
            text(X0+500,425,"Mate holds",20,GRN,weight="bold"); text(X0+500,450,"the hole's face is still there",17,GRN)
        line(X0+335,150,X0+335,400,"#e2e4e8",1.2)
    caps(330,540,["Edges are replaced when a feature touches them. The","chamfer turns the selected edge into new ones."])
    caps(1000,540,["Faces survive edits like this. The chamfer only shortens","the hole's face, so the mate keeps its reference."])
    note(40,640,"Concentric to a circular edge also removes 4, but it depends on that edge.")
    save("mates_edge_chamfer")

# ---------------------------------------------------------------- aligned vs anti-aligned
def nrm(face,L=22,col=INK):
    f=U(face); c=np.array(f.Center().toTuple()); n=np.array(f.normalAt().toTuple())
    arrow3(tuple(c),tuple(c+n*L),col,3,1,12,5)
def fig_alignment():
    start(800); render.setview((0.75,0.55,1.0))
    title("Aligned or Anti-Aligned","the same two faces can land two ways, depending on which way each face points")
    plateA=box(-34,34,-14,0,-26,26); plugA=plateA.cut(box(-15,15,-15,1,-13,13)); B=box(-14,14,0,14,-12,12)
    cols=[(660,"Anti-Aligned","faces point in opposite directions"),(1060,"Aligned","faces point the same way")]
    for cx,t1,t2 in cols: text(cx,128,t1,22,INK,weight="bold"); text(cx,152,t2,17,GREY)
    rows=[(330,"Select B's bottom face","and A's top face",plateA),(620,"Select B's top face","and A's top face",plugA)]
    for (cy,l1,l2,A),_ in zip(rows,range(2)):
        text(40,cy-10,l1,19,INK,anchor="start",weight="bold"); text(40,cy+16,l2,19,INK,anchor="start",weight="bold")
    def cell(cx,cy,A,Bp,Bface,over=False,lab=""):
        sty=MOVE
        draw([(A,BASE),(Bp,sty)],cx,cy,330,200,fit=[box(-34,34,-14,16,-26,26)],scale=3.5,
             hl=[("face",pface(A,(0,1,0)),SEL_F,O(op=0.28)),("face",Bface,SEL_M,O(op=0.5,dash="6 4"))])
        nrm(pface(A,(0,1,0)),22); nrm(Bface,22)
        if over: K.F.lines(Bp,RED,2.4,("V","O"),None,"6 4")
        text(cx,cy+128,lab,17,RED if over else GREY,weight="bold" if over else "normal")
    # row 1
    bb=pface(B,(0,-1,0),"min")
    cell(660,330,plateA,pose(B),pose(bb),lab="B sits on A. Usually what you want.")
    cell(1060,330,plateA,pose(B,rx=180),pose(bb,rx=180),over=True,lab="B flips and lands inside A.")
    bt=pface(B,(0,1,0))
    cell(660,620,plugA,pose(B,rx=180,t=(0,14,0)),pose(bt,rx=180,t=(0,14,0)),lab="B is upside down on top of A.")
    cell(1060,620,plugA,pose(B,t=(0,-14,0)),pose(bt,t=(0,-14,0)),lab="B plugs in flush. Usually what you want.")
    note(40,770,"Black arrows show which way each selected face points, out of its own part.")
    save("mates_alignment")

if __name__=="__main__":
    import sys
    for n in sys.argv[1:] or ["fig_dof_six","fig_dof_budget","fig_summary","fig_edge_tip","fig_edge_chamfer","fig_alignment"]: globals()[n]()

from figs import *
from kit import font
Z=2; W=940; H=490
im=Image.new('RGB',(W*Z,H*Z),'white'); d=ImageDraw.Draw(im)
NAVY=(0,48,87); PUR=(106,61,154); LIGHT=(232,237,243); LINE=(201,210,220)
def T(x,y,t,sz,col=INK,bold=True,anchor='la'): d.text((x*Z,y*Z),t,font=font(sz*Z,bold),fill=col,anchor=anchor)
def box(x0,y0,x1,y1,fill,outline=None,r=10,w=2): d.rounded_rectangle([x0*Z,y0*Z,x1*Z,y1*Z],radius=r*Z,fill=fill,outline=outline,width=w*Z)
def arrow(x0,y0,x1,y1,col=GREY,w=2):
    d.line([(x0*Z,y0*Z),(x1*Z,y1*Z)],fill=col,width=w*Z)
    import math; a=math.atan2(y1-y0,x1-x0); s=9
    d.polygon([(x1*Z,y1*Z),((x1-s*math.cos(a-.45))*Z,(y1-s*math.sin(a-.45))*Z),((x1-s*math.cos(a+.45))*Z,(y1-s*math.sin(a+.45))*Z)],fill=col)
# chain
steps=['Sketch + relations','Dimensions','Features','Configurations']
x=30; wd=[190,150,130,190]
for i,(s,w) in enumerate(zip(steps,wd)):
    last=i==3
    box(x,22,x+w,68,NAVY if last else LIGHT,None if last else LINE)
    T(x+w/2,45,s,17,(255,255,255) if last else NAVY,True,'mm')
    if i<3: arrow(x+w+6,45,x+w+34,45,NAVY,3)
    x+=w+40
T(30,86,'The same features, rebuilt with different parameter values',16,GREY,False)
# tree
box(30,120,290,440,(245,247,250),LINE)
T(46,134,'FeatureManager',14,GREY)
T(52,162,'Spring',18,INK); T(74,204,'Sweep1',18,INK); T(96,246,'Sketch1',18,INK)
box(104,266,276,300,(255,255,255),PUR,6,3)
T(116,283,'D1',16,GREY,True,'lm'); T(146,283,'280',18,PUR,True,'lm'); T(196,283,'mm',15,GREY,False,'lm')
T(74,336,'Revolve1',18,INK); T(74,378,'Revolve2',18,INK)
# table
box(330,120,570,440,(245,247,250),LINE)
T(346,134,'Configuration table',14,GREY)
box(346,164,554,200,NAVY,None,4); T(358,182,'Name',16,(255,255,255),True,'lm'); T(513,182,'D1',16,(255,255,255),True,'mm')
cfg=[('Uncompressed',280),('Preloaded',260),('Compressed',160)]
ys=[238,318,398]
for (n,v),yy in zip(cfg,ys):
    box(346,yy-26,554,yy+26,(255,255,255),LINE,4)
    T(358,yy,n,16,INK,True,'lm'); box(480,yy-15,546,yy+15,PUR,None,8); T(513,yy,str(v),16,(255,255,255),True,'mm')
arrow(280,283,340,182,PUR,3)
# springs
T(610,134,'Same part, three lengths',14,GREY)
for (n,v),yy in zip(cfg,ys):
    sp=render(v,[('helix','a'),('f0','b'),('f1','c')],scale=0.78*Z,yaw=12,pitch=10,pad=4)
    ox=600*Z; im.paste(sp.convert('RGB'),(ox,int(yy*Z-sp.height/2)),sp.split()[3])
    arrow(558,yy,594,yy,PUR,2)
im.save('images/spring_concept.png'); print(im.size)

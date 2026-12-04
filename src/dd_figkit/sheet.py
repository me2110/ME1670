import sys
from PIL import Image
names=sys.argv[2:]; ims=[Image.open(f'{n}.png') for n in names]
W=max(i.width for i in ims); H=sum(i.height for i in ims)+20*len(ims)
c=Image.new('RGB',(W,H),'#888'); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+20
c.resize((W//2,H//2)).save(sys.argv[1])

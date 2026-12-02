"""Build the SW icon PNG library from rows.json + media. Usage: build_lib.py rows.json media_dir out_dir"""
import json, re, sys, os, shutil, collections, hashlib
from PIL import Image, ImageDraw, ImageFont
rows=json.load(open(sys.argv[1])); M=sys.argv[2]; O=sys.argv[3]
os.makedirs(f'{O}/png',exist_ok=True)
def slug(s): return re.sub(r'[^a-z0-9]+','_',s.lower()).strip('_')
SECSLUG=lambda s: slug(re.sub(r'\s+',' ',s.replace('Toolbar','')).strip())
idx=[]; seen=collections.Counter()
for o in rows:
    if not o['images'] or not o['name'] or o['section'] is None: continue
    name=o['name'].strip().rstrip('.').strip()
    src=o['images'][0]
    im=Image.open(f'{M}/{src}').convert('RGBA')
    if im.size[0]>40: continue   # not a toolbar icon
    sec=re.sub(r'\s+',' ',o['section']).strip()
    fn=f"swi_{SECSLUG(sec)}__{slug(name)}"
    seen[fn]+=1
    if seen[fn]>1: fn+=f'_{seen[fn]}'
    im.save(f'{O}/png/{fn}.png')
    idx.append(dict(name=name,section=sec,file=fn+'.png',size=list(im.size),src=src,row=o['row']+1,
                    md5=hashlib.md5(im.tobytes()).hexdigest()))
json.dump(idx,open(f'{O}/sw_icons_index.json','w'),indent=1)
print(len(idx),'icons')
# contact sheets, one per section, icons shown 2x
F=ImageFont.truetype(os.path.expanduser('~/.fonts/roboto/Roboto-Regular.ttf') if os.path.exists(os.path.expanduser('~/.fonts/roboto/Roboto-Regular.ttf')) else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
os.makedirs(f'{O}/sheets',exist_ok=True)
bysec=collections.defaultdict(list)
for e in idx: bysec[e['section']].append(e)
for sec,es in bysec.items():
    cols=3; cw=330; rh=48; H=40+rh*((len(es)+cols-1)//cols)
    sh=Image.new('RGB',(cw*cols,H),'white'); d=ImageDraw.Draw(sh)
    d.text((10,10),sec,fill='black',font=F)
    for i,e in enumerate(es):
        x=(i%cols)*cw+10; y=40+(i//cols)*rh
        ic=Image.open(f"{O}/png/{e['file']}"); ic=ic.resize((ic.size[0]*2,ic.size[1]*2),Image.NEAREST)
        sh.paste(ic,(x,y),ic); d.text((x+52,y+12),e['name'][:36],fill='black',font=F)
    sh.save(f"{O}/sheets/{slug(sec)}.png")

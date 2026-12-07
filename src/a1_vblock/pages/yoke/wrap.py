import sys, re, json, os
title, h1, d = sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv)>3 else '.'
body=open(os.path.join(d,'body.html')).read()
css=':root{color-scheme:light}body{font-family:Roboto,Lato,Arial,sans-serif;max-width:1000px;margin:24px auto;padding:0 16px;color:#222;background:#fff;font-size:16px;line-height:1.5}h1{font-size:30px;margin:0 0 14px}h2{font-size:24px;margin:28px 0 10px}img{max-width:100%;height:auto}'
html=f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title><style>{css}</style></head><body><h1>{h1}</h1>{body}</body></html>'
open(os.path.join(d,'index.html'),'w').write(html)
imgs=sorted(set(re.findall(r'src="(images/[^"]+)"',body)))
for i in imgs: assert os.path.exists(os.path.join(d,i)), i
files=[{'as':'index.html','path':os.path.abspath(os.path.join(d,'index.html'))}]+[{'as':i,'path':os.path.abspath(os.path.join(d,i))} for i in imgs]
json.dump(files,open(os.path.join(d,'files.json'),'w'))
print(len(files))

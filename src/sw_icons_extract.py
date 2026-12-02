import sys, re, json, os, collections
import xml.etree.ElementTree as ET
import openpyxl
base=sys.argv[1]; xlsx=sys.argv[2]
ns={'xdr':'http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing','a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
rels={}
for rel in ET.parse(f'{base}/xl/drawings/_rels/drawing1.xml.rels').getroot():
    rels[rel.get('Id')]=os.path.basename(rel.get('Target'))
root=ET.parse(f'{base}/xl/drawings/drawing1.xml').getroot()
anchors=[]
for anc in root:
    fr=anc.find('xdr:from',ns)
    if fr is None: continue
    row=int(fr.find('xdr:row',ns).text); col=int(fr.find('xdr:col',ns).text)
    roff=int(fr.find('xdr:rowOff',ns).text)
    blip=anc.find('.//a:blip',ns)
    if blip is None: continue
    anchors.append((row,col,roff,rels[blip.get('{%s}embed'%ns['r'])]))
ws=openpyxl.load_workbook(xlsx).active
rows={}
for i,(a,b) in enumerate(ws.iter_rows(values_only=True)):
    rows[i]=(a,b)
out=[]; section=None
byrow=collections.defaultdict(list)
for r,c,o,f in anchors: byrow[r].append((c,f))
for i in range(len(rows)):
    a,b=rows[i]
    if a is not None and b: section=str(b).strip()
    out.append({'row':i,'flag':a,'name':(str(b).strip() if b else None),'section':section,'images':[f for c,f in sorted(byrow.get(i,[]))]})
json.dump(out,open(sys.argv[3],'w'),indent=1,ensure_ascii=False)
print(len(anchors), sum(1 for o in out if o['images']), sum(len(o['images'])>1 for o in out))
print(collections.Counter(c for r,c,o,f in anchors))

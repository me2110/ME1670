"""Builds a pages-only Canvas Course Export Package (.imscc): wiki pages plus their images.
No course_settings.xml, no modules, no assignments, so nothing else in the course is touched."""
import os, re, shutil, uuid, html, zipfile, sys
FOLDER="ME1670 Dos and Donts"
PAGES=[("SolidWorks Part Modeling Dos and Don'ts","/home/claude/pmpage"),
       ("SolidWorks Assembly Dos and Don'ts","/home/claude/asmpage")]
out="pkg"; shutil.rmtree(out,ignore_errors=True)
os.makedirs(f"{out}/wiki_content"); os.makedirs(f"{out}/web_resources/{FOLDER}/images"); os.makedirs(f"{out}/course_settings")
open(f"{out}/course_settings/canvas_export.txt","w").write("Canvas export marker. This package holds only wiki pages and their images.\n")
def gid(): return "g"+uuid.uuid4().hex
res=[]; enc=FOLDER.replace(" ","%20")
for title,src in PAGES:
    body=open(f"{src}/canvas_body.html").read()
    imgs=sorted(set(re.findall(r'src="images/([^"]+)"',body)))
    for im in imgs:
        dst=f"web_resources/{FOLDER}/images/{im}"
        if not os.path.exists(f"{out}/{dst}"):
            shutil.copy(f"{src}/images/{im}",f"{out}/{dst}")
            res.append((gid(),"webcontent",dst,None))
    body=re.sub(r'src="images/',f'src="$IMS-CC-FILEBASE$/{enc}/images/',body)
    slug=re.sub(r'[^a-z0-9]+','-',title.lower().replace("'","")).strip('-')
    pid=gid()
    doc=f'''<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<title>{html.escape(title)}</title>
<meta name="identifier" content="{pid}">
<meta name="editing_roles" content="teachers">
<meta name="workflow_state" content="unpublished">
</head>
<body>
{body}
</body>
</html>'''
    open(f"{out}/wiki_content/{slug}.html","w").write(doc)
    res.append((pid,"webcontent",f"wiki_content/{slug}.html",title))
res.append((gid(),"associatedcontent/imscc_xmlv1p1/learning-application-resource","course_settings/canvas_export.txt",None))
items="\n".join(f'''    <resource identifier="{i}" type="{t}" href="{html.escape(h,quote=True)}">
      <file href="{html.escape(h,quote=True)}"/>
    </resource>''' for i,t,h,_ in res)
man=f'''<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="{gid()}" xmlns="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1" xmlns:lom="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource" xmlns:lomimscc="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/manifest" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1 http://www.imsglobal.org/profile/cc/ccv1p1/ccv1p1_imscp_v1p2_v1p0.xsd http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource http://www.imsglobal.org/profile/cc/ccv1p1/LOM/ccv1p1_lomresource_v1p0.xsd http://ltsc.ieee.org/xsd/imsccv1p1/LOM/manifest http://www.imsglobal.org/profile/cc/ccv1p1/LOM/ccv1p1_lommanifest_v1p0.xsd">
  <metadata>
    <schema>IMS Common Cartridge</schema>
    <schemaversion>1.1.0</schemaversion>
    <lomimscc:lom>
      <lomimscc:general>
        <lomimscc:title>
          <lomimscc:string>ME1670 SolidWorks Dos and Don'ts pages</lomimscc:string>
        </lomimscc:title>
      </lomimscc:general>
    </lomimscc:lom>
  </metadata>
  <organizations>
    <organization identifier="org_1" structure="rooted-hierarchy">
      <item identifier="LearningModules"/>
    </organization>
  </organizations>
  <resources>
{items}
  </resources>
</manifest>
'''
open(f"{out}/imsmanifest.xml","w").write(man)
name="/home/claude/ME1670_DosDonts_pages_v2.imscc"
if os.path.exists(name): os.remove(name)
with zipfile.ZipFile(name,"w",zipfile.ZIP_DEFLATED) as z:
    for root,_,files in os.walk(out):
        for fn in files:
            p=os.path.join(root,fn); z.write(p,os.path.relpath(p,out))
print("pages",sum(1 for r in res if r[3]),"images",sum(1 for r in res if not r[3] and r[2].endswith(".png")))

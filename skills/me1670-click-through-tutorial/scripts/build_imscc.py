"""Package a built player for Canvas: the player files in Course Files plus one unpublished wiki page that iframes it.
Canvas Course Export layout (claude/ME1670_Canvas_IMSCC_Workflow.md). First upload only: a re-import duplicates.

python3 build_imscc.py player_dir "QS Coilover Click Through/Piston Rod" "QS Coilover: Piston Rod" out.imscc [--height 900]"""
import os, sys, shutil, uuid, html, zipfile, re, tempfile, xml.dom.minidom
src, FOLDER, TITLE, name = sys.argv[1:5]
H = int(sys.argv[sys.argv.index('--height') + 1]) if '--height' in sys.argv else 900
slug = re.sub(r'[^a-z0-9]+', '-', TITLE.lower()).strip('-')
out = tempfile.mkdtemp(); os.makedirs(f'{out}/wiki_content'); os.makedirs(f'{out}/course_settings')
open(f'{out}/course_settings/canvas_export.txt', 'w').write('Canvas export marker. This package holds one wiki page and its files.\n')
gid = lambda: 'g' + uuid.uuid4().hex
res = []
h = open(f'{src}/index.html').read()
for ch in ('\u2014', '\u2013'): assert ch not in h, 'en or em dash in the player'
files = ['index.html'] + ['img/' + f for f in sorted(os.listdir(f'{src}/img'))]
for f in files:
    dst = f'web_resources/{FOLDER}/{f}'; os.makedirs(os.path.dirname(f'{out}/{dst}'), exist_ok=True)
    shutil.copy(f'{src}/{f}', f'{out}/{dst}'); res.append((gid(), 'webcontent', dst))
for ref in set(re.findall(r'img/([A-Za-z0-9_.-]+\.png)', h)): assert os.path.exists(f'{src}/img/{ref}'), f'missing {ref}'
url = f'$IMS-CC-FILEBASE$/{FOLDER.replace(" ", "%20")}/index.html'
body = f'''<p><iframe style="width: 100%; min-width: 320px; height: {H}px; border: 0;" title="{html.escape(TITLE)} click-through tutorial" src="{url}" width="100%" height="{H}" allowfullscreen="allowfullscreen"></iframe></p>
<p><a href="{url}" target="_blank" rel="noopener">Open the tutorial in its own tab</a></p>'''
pid = gid()
open(f'{out}/wiki_content/{slug}.html', 'w').write(f'''<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<title>{html.escape(TITLE)}</title>
<meta name="identifier" content="{pid}">
<meta name="editing_roles" content="teachers">
<meta name="workflow_state" content="unpublished">
</head>
<body>
{body}
</body>
</html>''')
res = [(pid, 'webcontent', f'wiki_content/{slug}.html')] + res
res.append((gid(), 'associatedcontent/imscc_xmlv1p1/learning-application-resource', 'course_settings/canvas_export.txt'))
items = '\n'.join(f'    <resource identifier="{i}" type="{t}" href="{html.escape(p, quote=True)}">\n      <file href="{html.escape(p, quote=True)}"/>\n    </resource>' for i, t, p in res)
open(f'{out}/imsmanifest.xml', 'w').write(f'''<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="{gid()}" xmlns="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1" xmlns:lomimscc="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/manifest">
  <metadata>
    <schema>IMS Common Cartridge</schema>
    <schemaversion>1.1.0</schemaversion>
    <lomimscc:lom><lomimscc:general><lomimscc:title><lomimscc:string>{html.escape(TITLE)} click-through</lomimscc:string></lomimscc:title></lomimscc:general></lomimscc:lom>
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
''')
xml.dom.minidom.parse(f'{out}/imsmanifest.xml')
if os.path.exists(name): os.remove(name)
with zipfile.ZipFile(name, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, fs in os.walk(out):
        for fn in fs: p = os.path.join(root, fn); z.write(p, os.path.relpath(p, out))
print(f'{name}: {len(files)} files, {os.path.getsize(name) // 1024} KB, page "{TITLE}" (unpublished), folder {FOLDER}')

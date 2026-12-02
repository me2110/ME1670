"""v4 step: the 2-Point Perspective Trainer as a File item in Rapid Hand Drawing (Dec 2, 2026).

Usage: python3 s05_perspective_trainer.py <unzipped baseline export>

Copies src/Perspective_Trainer_index.html into the course files as
"HD Perspective Trainer/2-Point Perspective Trainer.html" and lists it right after
HD Perspective Construction: Cubes. Canvas opens it in its file viewer (Marty, Dec 2)."""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cclib import Course, gid, esc

X = sys.argv[1]
c = Course(X)
SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'Perspective_Trainer_index.html')
rel = 'web_resources/HD Perspective Trainer/2-Point Perspective Trainer.html'
os.makedirs(os.path.join(X, os.path.dirname(rel)), exist_ok=True)
shutil.copy(SRC, os.path.join(X, rel))
rid = gid()
c.add_resource(f'    <resource type="webcontent" identifier="{rid}" href="{esc(rel)}">\n      <file href="{esc(rel)}"/>\n    </resource>\n')
c.insert_item('Rapid Hand Drawing', c.item_xml('Attachment', '2-Point Perspective Trainer (practice app)', rid),
              after_title='HD Perspective Construction: Cubes')
c.save()
print('s05 done')

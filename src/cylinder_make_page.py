"""QS Coilover Cylinder tutorial page (level 2). Same helpers as springseat_make_page.py, plus tip(), tryit(), refresher.
Every card also records its capture spec, so this script writes capture_list.md and draws gray placeholders for
screenshots that don't exist yet. Run: python3 make_page.py  (needs fig/ from fig_stages.py and dwg_crops.py)."""
from PIL import Image, ImageDraw, ImageFont
import os, shutil, re
I='images/'; PG='page/'; os.makedirs(PG+I,exist_ok=True)
FB=os.path.expanduser('~/.fonts/roboto/Roboto-Bold.ttf'); FR=os.path.expanduser('~/.fonts/roboto/Roboto-Regular.ttf')
CAPS=[]; PENDING=[]
def ph(name,w=620,h=380,label=None):
    """gray placeholder for a screenshot not captured yet"""
    im=Image.new('RGB',(w,h),(236,238,241)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,w-1,h-1),outline=(176,182,190),width=3)
    f1=ImageFont.truetype(FB,22); f2=ImageFont.truetype(FR,17)
    d.text((24,24),'SCREENSHOT PENDING',font=f1,fill=(120,126,136))
    d.text((24,60),name,font=f2,fill=(80,86,96))
    y=96
    for line in (label or '').split('\n'):
        d.text((24,y),line[:70],font=f2,fill=(110,116,126)); y+=26
    im.save(PG+I+name+'.png')
def need(n,w=620,h=380,label=None):
    src='fig/'+n+'.png'
    if os.path.exists(src): shutil.copy(src,PG+I+n+'.png')
    else: ph(n,w,h,label); PENDING.append(n)
def ico(n,alt):
    p=PG+I+f'icon_{n}.png'
    if not os.path.exists(p):
        src=f'fig/icon_{n}.png'
        if os.path.exists(src): shutil.copy(src,p)
        else:
            im=Image.new('RGB',(52,52),(222,226,232)); d=ImageDraw.Draw(im); d.rectangle((0,0,51,51),outline=(150,156,166),width=2)
            d.text((6,16),n[:6],font=ImageFont.truetype(FR,12),fill=(90,96,106)); im.save(p)
    return f'<img src="{I}icon_{n}.png" alt="{alt}" width="26" height="26" style="vertical-align: middle;" />'
IC=dict(sketch=ico('sketch','Sketch'),circle=ico('circle','Circle'),rect=ico('rectangle','Corner Rectangle'),dim=ico('smart_dimension','Smart Dimension'),
 boss=ico('extruded_boss','Extruded Boss/Base'),cut=ico('extruded_cut','Extruded Cut'),fil=ico('fillet','Fillet'),cham=ico('chamfer','Chamfer'),
 mass=ico('mass_properties','Mass Properties'),conv=ico('convert_entities','Convert Entities'),cl=ico('centerline','Centerline'),line=ico('line','Line'),
 mirs=ico('mirror_entities','Mirror Entities'),mir=ico('mirror','Mirror'),thread=ico('thread','Thread'))
ALT={}
if os.path.exists('alt.txt'):
    for line in open('alt.txt'):
        if '|' in line: k,v=line.split('|',1); ALT[k.strip()]=v.strip()
TD='style="border: none; padding: 8px; vertical-align: top;"'
def img(n,w=None):
    W,H=Image.open(f'{PG}{I}{n}.png').size; w=min(w or W,W); h=round(H*w/W)
    return f'<img src="{I}{n}.png" alt="{ALT.get(n,n)}" width="{w}" height="{h}" style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" />'
def fimg(n,w=None):
    """vector figure or drawing crop: PNG is 2x for figures, show at half width"""
    need(n); W,_=Image.open(f'{PG}{I}{n}.png').size
    return img(n,w or (W//2 if n.startswith('cyl_phase') or n.startswith('cyl_stage') else W))
out=[]
def h2(t): out.append(f'<h2>{t}</h2>')
def p(t): out.append(f'<p>{t}</p>')
def card(n,items,cap,w=None,size=(620,380)):
    """cap = 'state to capture | callouts'"""
    CAPS.append((n,cap)); need(n,*size,label=cap.replace(' | ','\n'))
    W,_=Image.open(f'{PG}{I}{n}.png').size; W=w or W
    lst='<ol style="margin: 0; padding-left: 22px;">'+''.join(f'<li style="margin-bottom: 8px;">{s}</li>' for s in items)+'</ol>'
    if W>600:
        out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 18px;"><tbody><tr><td {TD}>{img(n,w)}</td></tr><tr><td {TD}>{lst}</td></tr></tbody></table>')
    else:
        out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 18px;"><tbody><tr><td {TD} width="{W+16}">{img(n,w)}</td><td {TD}>{lst}</td></tr></tbody></table>')
def header(stage,dwg,title,why,dw=None):
    """Feature header. The stage row already sits in the phase figure just above, so the header carries the drawing crop and one line.
    The single-row stage image is still exported (fig/cyl_stage_N) for reuse."""
    need(stage); need(dwg)
    W,_=Image.open(f"{PG}{I}{dwg}.png").size; w=min(W,dw or (900 if W>1000 else 460))
    txt=f'<p style="margin: 0;"><strong>{title}</strong> {why}</p>'
    if w>600:
        out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 12px; background-color: #f5f7fa;"><tbody><tr><td {TD}>{img(dwg,w)}</td></tr><tr><td {TD}>{txt}</td></tr></tbody></table>')
    else:
        out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 12px; background-color: #f5f7fa;"><tbody><tr><td {TD} width="{w+16}">{img(dwg,w)}</td><td {TD}>{txt}</td></tr></tbody></table>')
def check(t): out.append(f'<p style="border-left: 5px solid #03893d; padding: 6px 12px; background-color: #eef7f1;">{t}</p>')
def mass(v,g,note=''):
    check(f'<strong>Mass check</strong> {IC["mass"]} Evaluate &gt; Mass Properties: volume <strong>{v} mm³</strong>, mass <strong>{g} grams</strong> in 6061 Alloy. {note}')
def help_(items):
    out.append('<div style="border-left: 5px solid #DDBD1D; padding: 6px 12px; background-color: #FDF6D8; margin-bottom: 14px;"><p style="margin: 0 0 4px 0;"><strong>In case it didn\'t work</strong></p><ul style="margin: 0; padding-left: 20px;">'
               +''.join(f'<li>{x}</li>' for x in items)+'</ul></div>')
def tip(t):
    out.append(f'<p style="border-left: 5px solid #1f5fbf; padding: 6px 12px; background-color: #E8F0FB;"><strong style="color: #1f5fbf;">Pro tip</strong> {t}</p>')
def hint(title,t):
    out.append(f'<div style="border-left: 6px solid #b3261e; padding: 8px 14px; background-color: #FBEAE8; margin-bottom: 18px;"><p style="margin: 0;"><strong style="color: #b3261e;">{title}</strong> {t}</p></div>')
def tryit(t): return f'<em>Try it:</em> {t}'
def phase(name,fig,line):
    h2(name); p(line); out.append(f'<p>{fimg(fig)}</p>')
TBD='<span style="background-color: #fff3b0;">TBD</span>'

# ------------------------------------------------------------------ intro
p('This is the <strong>damper cylinder</strong>, the body of the coilover. The piston rod slides in the Ø15 bore, the preload nut runs on the M54×3 thread, '
  'and the eye at the far end holds a spherical bearing between two retaining rings. It is the most involved part in the set, so the build is split into four phases. Each phase opens with a step-by-step picture of what it adds or removes.')
out.append(fimg('cyl_dwg_full'))
h2('Quick Refresher')
out.append('<table style="border-collapse: collapse; margin-bottom: 8px;" border="1" cellpadding="6"><tbody>'
  '<tr><td><strong>Ctrl+1</strong> to <strong>Ctrl+6</strong></td><td>Front, Back, Left, Right, Top, Bottom</td></tr>'
  '<tr><td><strong>Ctrl+7</strong></td><td>Isometric</td></tr><tr><td><strong>Ctrl+8</strong></td><td>Normal To (face the selected plane or face)</td></tr>'
  '<tr><td><strong>F</strong></td><td>Zoom to fit</td></tr><tr><td><strong>W</strong> / <strong>D</strong></td><td>Search Commands / OK and Cancel at the pointer</td></tr>'
  '<tr><td><strong>Ctrl+Z</strong></td><td>Undo</td></tr></tbody></table>')
p('Mouse navigation and sketch colors are on the Preload Nut page if you need them again.')

h2('Set Up the Part')
card('cyl_s01_units',['Click the unit system at the bottom right of the status bar.','If <strong>MMGS</strong> isn\'t checked, pick it.'],'Unit menu at the status bar | 1 unit button, 2 MMGS')
p('Set the material to <strong>6061 Alloy</strong> and save as <strong>Cylinder.SLDPRT</strong>.')

# ------------------------------------------------------------------ BODY
phase('Body','cyl_phase_body','Three extrudes make the rough shape. The second and third start from edges of the first, so they follow it if it changes.')
h2('1. Extrude the Body')
header('cyl_stage_1','cyl_dwg_boss1','Extruded Boss/Base.','A Ø54 by 165 cylinder. Everything else is built on its ends.')
card('cyl_f1_01_boss',[f'Sketch a <strong>Ø54</strong> circle on the origin on <strong>Front Plane</strong>, then {IC["boss"]} <strong>Extruded Boss/Base</strong>. Direction 1: <strong>Blind</strong>.','Depth <strong>165</strong>. Green check.'],'Boss-Extrude1 PropertyManager | 1 Blind, 2 165')
card('cyl_f1_02_status',['Click the <strong>near end edge</strong>.','The status bar shows <strong>Diameter: 54mm</strong>.','<strong>Ctrl</strong>+click the <strong>far end edge</strong>.','Now it shows <strong>Distance: 165mm</strong>.'],'Status bar diameter then distance | 1 edge, 2 diameter, 3 far edge, 4 distance')

h2('2. Extrude the Taper')
header('cyl_stage_2','cyl_dwg_taper','Extruded Boss/Base with draft.','Converting the Ø54 edge ties the taper to the body. The draft angle shrinks it as it goes.')
p(f'Sketch on the <strong>far end face</strong> (away from the origin) and {IC["conv"]} <strong>Convert Entities</strong> its edge.')
card('cyl_f2_01_draft',[f'{IC["boss"]} <strong>Extruded Boss/Base</strong>. Blind, depth <strong>10</strong>.','Click the <strong>Draft</strong> button.','Type <strong>40</strong>.','Leave <strong>Draft outward</strong> unchecked so it tapers in. '+tryit('check it and watch the preview flare, then uncheck it.')],'Boss-Extrude2 draft settings | 1 depth, 2 draft, 3 40, 4 outward')

h2('3. Extrude the Stub')
header('cyl_stage_3','cyl_dwg_stub','Extruded Boss/Base.','The same move again on the small end of the taper. This stub becomes the eye.')
card('cyl_f3_01_boss',[f'Sketch on the <strong>small end face</strong> of the taper and Convert Entities its edge. {IC["boss"]} Blind, depth <strong>37</strong>.','No draft this time. Green check.'],'Boss-Extrude3 | 1 depth 37, 2 draft off')
mass('434661.47','1173.59','(after Boss-Extrude3)')

# ------------------------------------------------------------------ SHAPE THE END
phase('Shape the End','cyl_phase_end','Two fillets round the end of the stub and smooth both ends of the taper.')
h2('4. Fillet the Dome')
header('cyl_stage_4','cyl_dwg_dome','Fillet, picking a face.','Picking a face fillets every edge around it. R18 is just under the stub radius, so it rounds the end into a dome with a tiny flat on top.')
card('cyl_f4_01_face',[f'{IC["fil"]} <strong>Fillet</strong>. Click the <strong>end face</strong> of the stub, not its edge. The list shows <strong>Face&lt;1&gt;</strong>.','Radius <strong>18</strong>.','Green check.'],'Fillet1 face pick | 1 Face<1>, 2 radius, 3 check')
help_(['Fillet failed? The radius can\'t be bigger than the stub radius (18.6). Check you typed <strong>18</strong>.',
       'Only a sliver rounded? You picked the side face. Click it again to remove it, then pick the flat end face.'])
h2('5. Fillet the Taper')
header('cyl_stage_5','cyl_dwg_r4','Fillet, two edges.','R4 at both ends of the taper softens the corners. One fillet removes material and the other adds it.')
card('cyl_f5_01_edges',['Press <strong>Enter</strong> to start Fillet again. The list will show <strong>Edge&lt;1&gt;</strong> and <strong>Edge&lt;2&gt;</strong>.','Click the edge where the <strong>body meets the taper</strong>.','Click the edge where the <strong>taper meets the stub</strong>.','Radius <strong>4</strong>. Green check.'],'Fillet2 two edges | 1 list, 2 edge, 3 edge, 4 radius')
tip('<strong>Enter</strong> repeats the last command. Handy when you use the same tool twice in a row.')
mass('428276.15','1156.35','(after Fillet2)')

# ------------------------------------------------------------------ EYE
phase('Eye','cyl_phase_eye','Two flats, a bore, and two ring grooves make the eye that holds the spherical bearing.')
h2('6. Cut the Flats')
header('cyl_stage_6','cyl_dwg_flats','Extruded Cut, Through All - Both.','Two rectangles leave a 16 thick tongue. Draw one, mirror it, and let dimensions set the size.')
card('cyl_f6_01_plane',['Click <strong>Top Plane</strong>, <strong>Sketch</strong>, then <strong>Ctrl+8</strong> to face it. Press <strong>S</strong>: the shortcut bar opens at your pointer.','Its search box finds any command without leaving the graphics area.'],'Shortcut bar | 1 bar, 2 search')
tip('<strong>S</strong> opens the shortcut bar right at your pointer, with a search box, so the mouse barely moves.')
card('cyl_f6_02_lines',[f'<strong>Centerline</strong> (under the Line arrow): click the <strong>origin</strong>.','Click up past the dome. It snaps vertical. Press Esc twice.',f'{IC["line"]} <strong>Line</strong>: start at the <strong>top of the dome</strong>, on the centerline.','Click a short way to the right. It snaps horizontal.','Press Esc, click the line, and check <strong>For construction</strong>. It turns dashed, so it guides the rectangle but is not part of the cut.'],'Centerline and construction line | 1-4 clicks, 5 For construction')
card('cyl_f6_03_rect',[f'{IC["rect"]} <strong>Corner Rectangle</strong>: start <strong>on</strong> the horizontal line.','Drag <strong>big</strong>, down and to the right, past the part. Press <strong>Esc</strong>.'],'Rough rectangle | 1 first corner, 2 second corner')
hint('Draw wonky.','Your sketch should look wrong until it is constrained. SolidWorks is not a sketching app, so don\'t try to draw accurately. Draw roughly, then let relations and dimensions fix the size and position.')
tip('<strong>Esc</strong> drops the active sketch tool so you can select and drag again. In a feature PropertyManager, though, <strong>Esc</strong> means Cancel.')
card('cyl_f6_04_mirror',[f'{IC["mirs"]} <strong>Mirror Entities</strong>. Click the <strong>four rectangle lines</strong>.','Click in <strong>Mirror about</strong>.','Click the <strong>centerline</strong>. The yellow preview shows the copy. Green check.'],'Mirror Entities | 1 entities, 2 mirror about, 3 centerline')
card('cyl_f6_05_dims',[f'{IC["dim"]} <strong>60</strong> between the outside edges.','<strong>16</strong> between the inside edges.','<strong>37</strong> for the height. Place each outside the part.','The status bar says <strong>Fully Defined</strong>. Exit the sketch.'],'Flats sketch dimensioned | 1 60, 2 16, 3 37, 4 Fully Defined')
card('cyl_f6_07_cut',[f'Select the sketch, then {IC["cut"]} <strong>Extruded Cut</strong>. Direction 1: <strong>Through All - Both</strong>.','SolidWorks fills in Direction 2 to match. Green check.'],'Cut-Extrude1 | 1 Through All - Both, 2 Direction 2')
help_(['The cut removed the tongue instead of the sides? Check <strong>Flip side to cut</strong>.',
       'Sketch won\'t fully define? Check the rectangle\'s top corner is <strong>on</strong> the horizontal line and the line starts <strong>on</strong> the centerline.'])
h2('7. Fillet the Flats')
header('cyl_stage_7','cyl_dwg_r2','Fillet.','R2 in the inside corners where the flats meet the shoulder. On an inside corner a fillet adds material.')
card('cyl_f7_01_fillet',[f'{IC["fil"]} <strong>Fillet</strong>. The list will show two edges.','Click the edge where each <strong>flat meets the shoulder</strong>. Rotate to reach the second.','Radius <strong>2</strong>. Green check.'],'Fillet3 | 1 list, 2 edges, 3 radius')
h2('8. Cut the Eye')
header('cyl_stage_8','cyl_dwg_eye','Extruded Cut, Through All - Both.','The Ø26 bore for the spherical bearing, centered on the dome. Making it concentric with the dome keeps it centered if the dome changes.')
card('cyl_f8_01_sketch',[f'Sketch on one <strong>flat face</strong>, <strong>Ctrl+8</strong>. {IC["circle"]} Circle near the dome center. Ctrl+click the circle and the <strong>dome edge</strong> and add <strong>Concentric</strong>. Click the circle: Existing Relations lists it.',f'{IC["dim"]} Dimension it <strong>26</strong>, outside the part.'],'Eye circle | 1 relations, 2 26')
card('cyl_f8_03_cut',[f'{IC["cut"]} <strong>Extruded Cut</strong>, <strong>Through All - Both</strong>.','Direction 2 matches. Green check.'],'Cut-Extrude2 | 1, 2')
help_(['No <strong>Concentric</strong> in the list? You need one sketch circle and one round edge. Press <strong>E</strong> to select edges only, then pick the rounded edge of the flat.'])
h2('9. Cut the Ring Grooves')
header('cyl_stage_9','cyl_dwg_grooves','Extruded Cut with an Offset start, then Mirror.','Each groove starts at its outer wall, 6.55 from the middle, and cuts 1.3 back toward it, ending 5.25 out (half the 10.5 bearing width). Mirror makes the second one.')
card('cyl_f9_01_sketch',[f'Sketch on <strong>Right Plane</strong> (the middle of the eye). {IC["circle"]} Circle, <strong>Concentric</strong> with the eye edge, dimension <strong>27.2</strong>.','<strong>Fully Defined</strong>.'],'Groove sketch | 1 27.2, 2 Fully Defined')
card('cyl_f9_02_cut',[f'{IC["cut"]} <strong>Extruded Cut</strong>. From: <strong>Offset</strong>.','<strong>6.55</strong>, the outer wall of the groove.','Direction 1: <strong>Blind</strong>, cutting back toward the middle.','Depth <strong>1.3</strong>. The groove spans 5.25 to 6.55 from the middle. '+tryit('click <strong>Reverse Direction</strong> beside Offset and watch the ring jump sides, then click it back.')],'Cut-Extrude3 | 1 Offset, 2 6.55, 3 Blind, 4 1.3')
help_(['Preview ring outside the flat face, in thin air? The cut is going outward. Click <strong>Reverse Direction</strong> next to Blind.'])
card('cyl_f9_03_mirror',[f'Features tab &gt; {IC["mir"]} <strong>Mirror</strong>. Open the small tree with the arrow at the top left of the graphics area.','Click in <strong>Mirror Face/Plane</strong>.','Click <strong>Right Plane</strong> in the small tree.','Features to Mirror: <strong>Cut-Extrude3</strong>. Green check.'],'Mirror1 | 1 arrow, 2 face/plane, 3 Right Plane, 4 Cut-Extrude3')
card('cyl_f9_04_status_measure',['Click the <strong>inner edge</strong> of one groove, then <strong>Ctrl</strong>+click the inner edge of the other.','The status bar reads <strong>Distance: 10.5mm</strong>.'],'Status bar 10.5 | none')
check('<strong>Measurement check</strong> The bearing has to fit between the rings: <strong>10.5 mm</strong> between the inner groove walls. Reads 13.1? You picked the outer walls. Reads 13.1 with the inner edges? A groove was cut outward from 6.55. Edit Cut-Extrude3 and reverse it.')
mass('404753.82','1092.84','(after the grooves)')

# ------------------------------------------------------------------ THREADED END
phase('Threaded End','cyl_phase_thread','A bore for the rod, a chamfer to start the thread, and the thread itself.')
h2('10. Bore for the Rod')
header('cyl_stage_10','cyl_dwg_bore','Extruded Cut, Blind.','The piston rod slides in this Ø15 bore. It runs the full 165 of the body.')
card('cyl_f10_01_cut',[f'Sketch a <strong>Ø15</strong> circle on the origin on the <strong>open end face</strong>, then {IC["cut"]} <strong>Extruded Cut</strong>, <strong>Blind</strong>.','Depth <strong>165</strong>.','The Ø15 circle on the end face. Green check.'],'Cut-Extrude4 | 1 Blind, 2 165, 3 circle')
h2('11. Chamfer the Thread Lead')
header('cyl_stage_11','cyl_dwg_chamfer','Chamfer.','A 2 × 45° lead so the preload nut starts straight.')
card('cyl_f11_01_chamfer',[f'{IC["cham"]} <strong>Chamfer</strong>, Angle Distance. Click the <strong>outer edge</strong> of the open end.','Distance <strong>2</strong>.','Angle <strong>45</strong>. Green check.'],'Chamfer1 | 1 edge, 2 distance, 3 angle')
h2('12. Add the Thread')
header('cyl_stage_12','cyl_dwg_thread','Thread.','The outside thread that the preload nut runs on.')
card('cyl_f12_01_thread',[f'{IC["thread"]} <strong>Thread</strong> (W, type thread). Location: the <strong>wide edge of the chamfer</strong>.','Check <strong>Offset</strong>, <strong>10</strong>.','End Condition: <strong>Blind</strong>, <strong>165</strong>.','Type: <strong>Metric Die</strong> (outside thread). Size: <strong>M48x3.0</strong>. Green check.'],'Thread1 | 1 edge, 2 offset, 3 end, 4 spec')
hint('For looks only, like the nut.','The drawing callout <strong>M54×3 - 6g</strong> is what the machinist follows. It fits the preload nut\'s <strong>M54×3 - 6H</strong>.')

h2('Final Check')
card('cyl_mass_final',['<strong>Mass</strong>: 948.75 g.','<strong>Volume</strong>: 351390.61 mm³.','<strong>Center of mass</strong>: Z 74.99, on the axis.'],'Final Mass Properties | 1 mass, 2 volume, 3 COM')
out.append(f'<table style="border-collapse: collapse;" border="1" cellpadding="6"><thead><tr><th scope="col">Property</th><th scope="col">Value</th></tr></thead><tbody>'
 '<tr><td>Mass</td><td>948.75 g</td></tr><tr><td>Volume</td><td>351390.61 mm³</td></tr><tr><td>Surface area</td><td>59502.56 mm²</td></tr><tr><td>Center of mass</td><td>(0, -0.01, 74.99) mm</td></tr></tbody></table>'
 '<p>Off? Drag the rollback bar up to the first feature whose check failed and compare its sketch to the drawing.</p>')
card('cyl_final_iso',['The finished cylinder.'],'Finished part | none')

h2('Another Way')
out.append('<table style="border-collapse: collapse;" border="1" cellpadding="6"><thead><tr><th scope="col">Feature</th><th scope="col">Option</th><th scope="col">Trade-off</th></tr></thead><tbody>'
 '<tr><td>Body, taper, stub</td><td>One Revolve of the half profile</td><td>One feature, but the 40° and the stub diameter must be worked out and dimensioned by hand.</td></tr>'
 '<tr><td>Dome</td><td>Revolve a quarter arc with its end Pierced to the stub edge</td><td>A true sphere that follows the stub diameter, but a harder sketch.</td></tr>'
 '<tr><td>Flats</td><td>Two Extruded Cuts, one rectangle each</td><td>Simpler sketches, but two features to keep in step.</td></tr>'
 '<tr><td>Grooves</td><td>Revolved Cut of two small rectangles</td><td>One feature, but more sketch dimensions.</td></tr>'
 '<tr><td>Thread</td><td>Cosmetic Thread</td><td>Lighter and standard for drawings, but the part looks plain on screen.</td></tr>'
 '<tr><td>Checking sizes</td><td>Evaluate &gt; Measure</td><td>More detail (normal distance, XYZ), but slower than the status bar.</td></tr>'
 '</tbody></table>')

body='\n'.join(out)
assert not re.search('[–—]',body), 'en or em dash in page'
open(PG+'body.html','w').write(body)
open(PG+'index.html','w').write('<!DOCTYPE html><html><head><meta charset="utf-8"><title>QS Coilover: Cylinder</title>'
 '<style>body{font-family:Lato,"Helvetica Neue",Arial,sans-serif;max-width:1000px;margin:24px auto;padding:0 16px;color:#2d3b45;line-height:1.5}h2{border-bottom:2px solid #e3e6e9;padding-bottom:4px;margin-top:36px}</style>'
 '</head><body><h1>QS Coilover: Cylinder</h1>\n'+body+'</body></html>')
NOTES="""
## Capture notes
- Capture part: `Rebuild/claude/Cylinder-Tutorial.SLDPRT`, rebuilt from Marty's Cylinder.SLDPRT tree. Never overwrite his file.
- Greenshot F8, native 1920 x 1080 PNG into `Rebuild/claude`, 5 s between shots. Plain White background, triad off, Instant3D off, MMGS.
- Number captures `NN_name.png` so `rod_shots2.py` picks them up as `SRC[NN]`. Callout coordinates go in `cylinder_run.py` (same pattern as `rod_run2.py`).
- Confirmed by Marty: flats sketch on Top Plane, groove mid plane is Right Plane, Thread1 stays Metric Die M48x3.0 (only the OD and drawing note changed). Still read the exact relations in the flats sketch from his tree.
- Mass checks: read volume and mass after Boss-Extrude3, Fillet2, the grooves, and Thread1, then replace TBD in `cylinder_make_page.py`.

## New icons (36 px crops from native frames)
centerline, line, mirror_entities, mirror. Reuse from the Rod, Nut and Rod End sets: sketch, circle, rectangle, smart_dimension, extruded_boss, extruded_cut, fillet, chamfer, mass_properties, convert_entities, thread.

## Reused figures
None. The refresher on this page is a key table only; mouse and sketch-state figures live on the Preload Nut page.
"""
with open('capture_list.md','w') as f:
    f.write('| # | File | State to capture | Callouts |\n|---|---|---|---|\n')
    for i,(n,c) in enumerate(CAPS,1):
        st,co=(c.split(' | ')+[''])[:2]; f.write(f'| {i} | {n} | {st} | {co} |\n')
    f.write(NOTES)
print(len(CAPS),'cards;',len(PENDING),'placeholders:',' '.join(PENDING))

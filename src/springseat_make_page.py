"""Upper spring seat tutorial page (same layout helpers as the rod end, sw_tutorial_make_page2.py)."""
from PIL import Image
I='images/'
def ico(n,alt): return f'<img src="{I}icon_{n}.png" alt="{alt}" width="26" height="26" style="vertical-align: middle;" />'
IC=dict(sketch=ico('sketch','Sketch'),circle=ico('circle','Circle'),rect=ico('rectangle','Corner Rectangle'),dim=ico('smart_dimension','Smart Dimension'),
 boss=ico('extruded_boss','Extruded Boss/Base'),cut=ico('extruded_cut','Extruded Cut'),fil=ico('fillet','Fillet'),cham=ico('chamfer','Chamfer'),
 hole=ico('hole_wizard','Hole Wizard'),off=ico('offset','Offset Entities'),meas=ico('measure','Measure'),mass=ico('mass_properties','Mass Properties'))
ALT={}
for line in open('alt.txt'):
    if '|' in line: k,v=line.split('|',1); ALT[k.strip()]=v.strip()
TD='style="border: none; padding: 8px; vertical-align: top;"'
def img(n,w=None):
    W,H=Image.open(f'page/{I}{n}.png').size; w=w or W; h=round(H*w/W)
    return f'<img src="{I}{n}.png" alt="{ALT.get(n,n)}" width="{w}" height="{h}" style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" />'
out=[]
def h2(t): out.append(f'<h2>{t}</h2>')
def p(t): out.append(f'<p>{t}</p>')
def card(n,items,w=None):
    W,_=Image.open(f'page/{I}{n}.png').size; W=w or W
    lst='<ol style="margin: 0; padding-left: 22px;">'+''.join(f'<li style="margin-bottom: 8px;">{s}</li>' for s in items)+'</ol>'
    if W>820:
        out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 18px;"><tbody><tr><td {TD}>{img(n,w)}</td></tr><tr><td {TD}>{lst}</td></tr></tbody></table>')
    else:
        out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 18px;"><tbody><tr><td {TD} width="{W+16}">{img(n,w)}</td><td {TD}>{lst}</td></tr></tbody></table>')
def header(stage,dwg,title,why,dw=420):
    out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 12px; background-color: #f5f7fa;"><tbody><tr>'
               f'<td {TD} width="320">{img(stage,300)}</td><td {TD}>{img(dwg,dw)}<p style="margin-top: 6px;"><strong>{title}</strong> {why}</p></td></tr></tbody></table>')
def mass(g,note=''):
    out.append(f'<p style="border-left: 5px solid #03893d; padding: 6px 12px; background-color: #eef7f1;"><strong>Mass check</strong> {IC["mass"]} Evaluate &gt; Mass Properties: <strong>{g} grams</strong>. {note}</p>')
def help_(items):
    out.append('<div style="border-left: 5px solid #DDBD1D; padding: 6px 12px; background-color: #FDF6D8; margin-bottom: 14px;"><p style="margin: 0 0 4px 0;"><strong>In case it didn\'t work</strong></p><ul style="margin: 0; padding-left: 20px;">'
               +''.join(f'<li>{x}</li>' for x in items)+'</ul></div>')
DIMRULE='Place each dimension <strong>outside the part</strong>, the way it would sit on a drawing: smaller dimensions closest to the part, larger ones outside them. Hover where it should go, then click.'
DEFINED=['<strong>Blue</strong> means a line or point can still move. Drag it to see which way, then add the dimension or relation that stops it.',
 'Every sketch must tie back to the <strong>origin</strong>. A sketch that is the right size but floating is still under defined.',
 'Don\'t move on until the status bar says <strong>Fully Defined</strong>. Fixing it later is harder.']

out.append('<div style="border-left: 6px solid #b3261e; padding: 8px 14px; background-color: #FBEAE8; margin-bottom: 18px;">'
 '<p style="margin: 0 0 6px 0;"><strong style="color: #b3261e;">Why not one revolve sketch?</strong> It looks easier to sketch the whole profile and revolve it once. '
 'This is every dimension and relation that sketch needs. The red ones aren\'t on the drawing, so you\'d have to work them out, and one wrong number breaks the sketch. '
 'Building it one feature at a time uses the drawing\'s numbers as they are, and each feature is easy to change later. <strong>SolidWorks is a solid modeling program, not a drafting program.</strong> Build the solid, don\'t draw its outline.</p>'
 +img('seat_oneshot_sketch')+'</div>')
p('This is the <strong>upper spring seat</strong>. It slides over the shaft through the keyhole notch and holds the top of the spring in the R6 cove under the flange. The chamfered top and the counterbore clear the parts above it.')
out.append(img('seat_dwg_full'))
out.append(f'<p>{img("seat_stages_overview",900)}</p>')

h2('Set Up the Part')
card('seat_s01_material_menu',['<strong>File &gt; New &gt; Part</strong>. Check the units at the bottom right say <strong>MMGS</strong>. Right-click <strong>Material</strong> and pick <strong>Edit Material</strong>.'])
card('seat_s02_material_dialog',['Search <strong>6061</strong>.','Pick <strong>6061 Alloy</strong>.','<strong>Apply</strong>, then <strong>Close</strong>. Save as <strong>SpringSeat.SLDPRT</strong>.'],w=560)

h2('1. Extrude the Disk')
header('seat_stage_1','seat_dwg_boss','Extruded Boss/Base.','The seat starts as a plain Ø82 disk, 19 thick. Every other feature cuts into it or rounds it.')
card('seat_f1_01_top_plane',['Click <strong>Top Plane</strong> in the tree.',f'Click {IC["sketch"]} <strong>Sketch</strong> on the toolbar that pops up.'])
card('seat_f1_02_circle',[f'{IC["circle"]} <strong>Circle</strong>: click the <strong>origin</strong> for the center.','Click out to the side. The size doesn\'t matter yet, so ignore the number box.'])
card('seat_f1_03_under',['The circle is <strong>blue</strong> and the status bar says <strong>Under Defined</strong>. Its center is locked to the origin, but its size isn\'t.'])
help_(DEFINED)
card('seat_f1_04_dim82',[f'{IC["dim"]} <strong>Smart Dimension</strong>: click the <strong>circle</strong>.','Move the cursor <strong>outside the part</strong>, up and to the right, and click to place it.'])
p(DIMRULE)
card('seat_f1_05_modify',['The <strong>Modify</strong> box opens. Type <strong>82</strong>.','Press <strong>Enter</strong> or click the green check.'])
card('seat_f1_06_defined',['The circle turns <strong>black</strong> and the status bar says <strong>Fully Defined</strong>.'])
card('seat_f1_07_boss',[f'Features tab &gt; {IC["boss"]} <strong>Extruded Boss/Base</strong>.','Direction 1: <strong>Blind</strong>.','Depth <strong>19</strong>.','Green check.'])
help_(['Extruding the wrong way (down)? Click the <strong>Reverse Direction</strong> arrow beside Blind.'])

h2('2. Chamfer the Top Edge')
header('seat_stage_2','seat_dwg_chamfer','Chamfer.','The cone that the spring perch sits against: 8 tall at 62° from vertical.',420)
card('seat_f2_01_chamfer_menu',['Click the small arrow under <strong>Fillet</strong>.',f'Pick {IC["cham"]} <strong>Chamfer</strong>.'])
card('seat_f2_02_chamfer',['Chamfer Type: <strong>Angle Distance</strong>.','Click the <strong>top outer edge</strong>.','Distance <strong>8</strong>.','Angle <strong>62</strong>.','Check the preview, then the green check.'])
help_(['The chamfer is short and wide instead of tall? The distance went along the top face. Check <strong>Flip direction</strong> so the arrow points down the side.',
 'The list shows <strong>Face&lt;1&gt;</strong>? You clicked the top face. Click it again to remove it, then click the edge itself.'])

h2('3. Add the Counterbored Hole')
header('seat_stage_3','seat_dwg_hole','Hole Wizard, Counterbore.','The basic counterbore type with custom sizing is the easiest way to enter these sizes. The bolt size you pick doesn\'t matter, because custom sizing replaces it.')
card('seat_f3_01_hole_type',[f'{IC["hole"]} <strong>Hole Wizard</strong>.','Hole Type: <strong>Counterbore</strong>.','Standard: <strong>ANSI Metric</strong>.','Type: <strong>Hex Bolt</strong>.'])
card('seat_f3_02_hole_specs',['Size: any, for example <strong>M5</strong>.','Check <strong>Show custom sizing</strong>.','Type <strong>31.5</strong> (through hole), <strong>43</strong> (counterbore diameter), and <strong>4</strong> (counterbore depth). The boxes turn yellow.','End Condition: <strong>Through All</strong>.'])
card('seat_f3_03_positions',['Open the <strong>Positions</strong> tab, then click the <strong>top face</strong>. The view turns to face it.','Click the <strong>origin</strong>. Wait for the coincident icon before you click.'])
card('seat_f3_04_defined',['The status bar says <strong>Fully Defined</strong>.','Green check.'])
help_(['The hole lands off center? Undo, then click exactly on the origin. A point that floats is under defined, and the hole will move if anything changes.'])
card('seat_mass_button',[f'Evaluate tab &gt; {IC["mass"]} <strong>Mass Properties</strong>.'])
card('seat_mass_hole',['Mass reads <strong>186.93 grams</strong>. Close the dialog.'],w=360)
mass('186.93')

h2('4. Cut the Flange Undercut')
header('seat_stage_4','seat_dwg_undercut','Extruded Cut from an offset sketch.','Offsetting the Ø82 edge inward by 9.5 makes the Ø63 boss. If the outside diameter ever changes, the boss follows.')
card('seat_f4_01_bottom_sketch',['<strong>Ctrl+6</strong> (Bottom view). Click the <strong>bottom face</strong>.',f'Click {IC["sketch"]} <strong>Sketch</strong>.'])
card('seat_f4_02_offset',[f'Sketch tab &gt; {IC["off"]} <strong>Offset Entities</strong>.','Distance <strong>9.5</strong>.','Check <strong>Reverse</strong> so the yellow preview goes inside the edge.','Click the <strong>outer edge</strong>.','Green check.'])
card('seat_f4_03_defined',['<strong>Fully Defined</strong>. The offset is tied to the edge, so it needs no other dimensions.'])
card('seat_f4_04_cut',[f'Features tab &gt; {IC["cut"]} <strong>Extruded Cut</strong>. Use the arrow keys to turn the view so you can see the preview.','Blind, depth <strong>8.5</strong>.','Check <strong>Flip side to cut</strong>. The yellow preview is the outer ring, not the middle.','Green check.'])
help_(['The preview is the middle disk? Check <strong>Flip side to cut</strong>. It cuts the side of the sketch the arrow points to.'])
out.append(f'<p style="border-left: 5px solid #03893d; padding: 6px 12px; background-color: #eef7f1;"><strong>Measurement check</strong> {IC["meas"]} Evaluate &gt; <strong>Measure</strong>. Click the flange underside, then the bottom face. Normal Distance should read <strong>8.5 mm</strong>.</p>')
card('seat_f4_05_measure',['Click the <strong>flange underside</strong> (the outer ring).','Click the <strong>bottom face</strong>.','<strong>Normal Distance: 8.5 mm</strong>. Close the Measure box.'])
help_(['Reads 19 or 10.5? One click landed on the top or a side face. Click empty space to clear it and pick the two flat faces again.'])

h2('5. Cut the Recess')
header('seat_stage_5','seat_dwg_recess','Extruded Cut.','A Ø49 pocket 10 deep, cut up from the bottom. The R10 fillet will round it into a cove next.',360)
card('seat_f5_01_sketch',['<strong>Ctrl+6</strong> (Bottom view). Click the <strong>bottom face</strong> (the Ø63 ring).',f'Click {IC["sketch"]} <strong>Sketch</strong>.'])
card('seat_f5_02_circle',[f'{IC["circle"]} <strong>Circle</strong>: click the <strong>origin</strong>.','Click out to the side, between the hole and the edge.'])
card('seat_f5_03_dim49',[f'{IC["dim"]} Click the <strong>circle</strong>.','Place it outside the part, up and to the right. Type <strong>49</strong>, <strong>Enter</strong>.'])
card('seat_f5_04_defined',['<strong>Fully Defined</strong>.'])
card('seat_f5_05_cut',[f'Features tab &gt; {IC["cut"]} <strong>Extruded Cut</strong>.','Blind, depth <strong>10</strong>. The preview should go up into the part.','Green check.'])

h2('6. Fillet the Recess (R10)')
header('seat_stage_6','seat_dwg_r10','Fillet.','R10 on the recess ceiling edge turns the square pocket into a smooth cove. On an inside corner a fillet adds material.')
card('seat_f6_01_fillet',[f'{IC["fil"]} <strong>Fillet</strong>.','Turn the view to look up into the recess. Click the edge where the <strong>recess wall meets the ceiling</strong> (it shows dotted blue).','Radius <strong>10</strong>.','Green check.'])
help_(['Hovering lights up a whole face? Move a little until only a thin edge line highlights, or press <strong>E</strong> to select edges only (press <strong>E</strong> again to turn it off).',
 'Mass went <strong>down</strong> instead of up? You rounded the outside edge at the bottom face. Undo and pick the edge deeper inside the recess.'])
mass('115.26')
out.append(img('seat_mass_fillet',360))

h2('7. Cut the Insertion Notch')
header('seat_stage_7','seat_dwg_notch','Extruded Cut.','The notch lets the seat slide onto the shaft from the side. Draw clearance cuts bigger than they need to be: 60 is longer than any change to this part, so the cut always clears. If you weren\'t sure, 1000 would work just as well.')
card('seat_f7_01_top_plane',['Click <strong>Top Plane</strong>.',f'Click {IC["sketch"]} <strong>Sketch</strong>.'])
card('seat_f7_02_rectangle',[f'{IC["rect"]} <strong>Corner Rectangle</strong>: click above the origin, in line with it.','Click below and to the right, past the edge of the part. The numbers don\'t matter yet.'])
card('seat_f7_03_midpoint',['Click the rectangle\'s <strong>left edge</strong>.','<strong>Ctrl</strong>+click the <strong>origin</strong>.','Add Relations: <strong>Midpoint</strong>. The rectangle centers on the origin.'])
help_(['No <strong>Midpoint</strong> in the list? Check Selected Entities: it needs one <strong>Line</strong> and one <strong>Point</strong>. If it lists an edge of the part, clear the selection and pick the sketch line itself.'])
card('seat_f7_04_dim17',[f'{IC["dim"]} Click the rectangle\'s <strong>right edge</strong>.','Place it to the right, outside the part. Type <strong>17</strong>.'])
card('seat_f7_05_dim60',['Click the rectangle\'s <strong>top edge</strong>.','Place it below the part. Type <strong>60</strong>.'])
card('seat_f7_06_defined',['<strong>Fully Defined</strong>.'])
card('seat_f7_07_cut',[f'Features tab &gt; {IC["cut"]} <strong>Extruded Cut</strong>.','Direction 1: <strong>Through All - Both</strong>. Both ways means it doesn\'t matter which side of the sketch plane the part is on.','Green check.'])

h2('8. Fillet the Spring Cove (R6)')
header('seat_stage_8','seat_dwg_r6','Fillet.','R6 on the edge where the flange meets the boss. This is the surface that holds the top coil of the spring.')
card('seat_f8_01_fillet',[f'{IC["fil"]} <strong>Fillet</strong>.','Turn the view to look up under the flange. Click the edge where the <strong>flange underside meets the boss</strong> (dotted blue).','Radius <strong>6</strong>.','Green check.'])
help_(['Mass went <strong>down</strong>, to 100.01 g? You rounded the bottom edge of the boss instead. Undo and pick the edge at the top of the boss wall, against the flange.'])

h2('Final Check')
out.append(f'<table style="width: 100%; border-collapse: collapse;"><tbody><tr><td {TD} width="380">{img("seat_mass_final",360)}</td><td {TD}>'
 '<table style="border-collapse: collapse;" border="1" cellpadding="6"><thead><tr><th scope="col">Property</th><th scope="col">Value</th></tr></thead><tbody>'
 '<tr><td>Mass</td><td>107.55 g</td></tr><tr><td>Volume</td><td>39833.86 mm³</td></tr><tr><td>Surface area</td><td>12366.32 mm²</td></tr><tr><td>Center of mass</td><td>(-3.01, 10.06, 0) mm</td></tr></tbody></table>'
 '<p>Off? Drag the rollback bar up to the first feature whose check failed and compare its sketch to the drawing. Every sketch should be fully defined, with no <strong>(-)</strong> before its name.</p></td></tr></tbody></table>')
out.append(f'<table style="width: 100%; border-collapse: collapse;"><tbody><tr><td {TD}>{img("seat_final_iso",420)}</td><td {TD}>{img("seat_final_below",420)}</td></tr></tbody></table>')
h2('Another Way')
out.append('<table style="border-collapse: collapse;" border="1" cellpadding="6"><thead><tr><th scope="col">Feature</th><th scope="col">Option</th><th scope="col">Trade-off</th></tr></thead><tbody>'
 '<tr><td>Body</td><td>Revolve one half profile with the chamfer, undercut, recess, and coves all in it</td><td>One feature instead of six, but a big sketch that is hard to define and hard to change.</td></tr>'
 '<tr><td>Chamfer</td><td>Revolved Cut of a triangle</td><td>Every number is visible in a sketch, but more work than one Chamfer feature.</td></tr>'
 '<tr><td>Counterbore</td><td>Two Extruded Cuts (Ø31.5 through, then Ø43 × 4)</td><td>No Hole Wizard settings to learn, but two features and two sketches.</td></tr>'
 '<tr><td>Undercut</td><td>Circle with a Ø63 dimension instead of an offset</td><td>Simple, but the boss won\'t follow if the Ø82 changes.</td></tr>'
 '<tr><td>Notch</td><td>Dimension the notch exactly to the edge of the part</td><td>Breaks or leaves a sliver as soon as the diameter changes. A long clearance cut is more robust.</td></tr>'
 '</tbody></table>')
body='\n'.join(out)
open('page/body.html','w').write(body)
open('page/index.html','w').write('<!DOCTYPE html><html><head><meta charset="utf-8"><title>QS Coilover: Upper Spring Seat</title>'
 '<style>body{font-family:Lato,"Helvetica Neue",Arial,sans-serif;max-width:1000px;margin:24px auto;padding:0 16px;color:#2d3b45;line-height:1.5}h2{border-bottom:2px solid #e3e6e9;padding-bottom:4px;margin-top:36px}</style>'
 '</head><body><h1>QS Coilover: Upper Spring Seat</h1>\n'+body+'</body></html>')

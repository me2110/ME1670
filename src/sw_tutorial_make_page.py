from PIL import Image
I='images/'
def ico(n,alt): return f'<img src="{I}icon_{n}.png" alt="{alt}" width="26" height="26" style="vertical-align: middle;" />'
ICO=dict(sketch=ico('sketch','Sketch'),line=ico('line','Line'),circle=ico('circle','Circle'),rect=ico('rectangle','Corner Rectangle'),
 trim=ico('trim','Trim Entities'),dim=ico('smart_dimension','Smart Dimension'),exit=ico('exit_sketch','Exit Sketch'),
 rev=ico('revolve','Revolved Boss/Base'),cut=ico('extruded_cut','Extruded Cut'),fil=ico('fillet','Fillet'),mir=ico('mirror','Mirror'),
 mass=ico('mass_properties','Mass Properties'),sfil=ico('sketch_fillet','Sketch Fillet'),cham=ico('sketch_chamfer','Sketch Chamfer'))
ALT={}
for line in open('alt.txt'):
    if '|' in line: k,v=line.split('|',1); ALT[k.strip()]=v.strip()
TD='style="border: none; padding: 8px; vertical-align: top;"'
def img(n,w=None):
    W,H=Image.open(f'page/{I}{n}.png').size
    w=w or W; h=round(H*w/W)
    return f'<img src="{I}{n}.png" alt="{ALT.get(n,n)}" width="{w}" height="{h}" style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" />'
out=[]
def h2(t): out.append(f'<h2>{t}</h2>')
def p(t): out.append(f'<p>{t}</p>')
def steps(items):
    return '<ol style="margin: 0; padding-left: 22px;">'+''.join(f'<li style="margin-bottom: 8px;">{s}</li>' for s in items)+'</ol>'
def card(n,items,start=None):
    W,_=Image.open(f'page/{I}{n}.png').size
    st=f' start="{start}"' if start else ''
    lst=steps(items).replace('<ol ',f'<ol{st} ',1)
    if W>820:
        out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 18px;"><tbody><tr><td {TD}>{img(n)}</td></tr><tr><td {TD}>{lst}</td></tr></tbody></table>')
    else:
        out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 18px;"><tbody><tr><td {TD} width="{W+16}">{img(n)}</td><td {TD}>{lst}</td></tr></tbody></table>')
def header(stage,dwg,title,why):
    out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 12px; background-color: #f5f7fa;"><tbody><tr>'
               f'<td {TD} width="320">{img(stage,300)}</td><td {TD}>{img(dwg,420)}<p style="margin-top: 6px;"><strong>{title}</strong> {why}</p></td></tr></tbody></table>')
def mass(g,note=''):
    out.append(f'<p style="border-left: 5px solid #03893d; padding: 6px 12px; background-color: #eef7f1;"><strong>Mass check</strong> {ICO["mass"]} Evaluate &gt; Mass Properties: <strong>{g} grams</strong>. {note}</p>')

# ---------------- page ----------------
p('This is the <strong>rod end</strong>, the eyelet that threads onto the coilover\'s piston rod. The bore holds a 10.5 mm wide spherical bearing (swivel joint), and a retaining ring in each groove keeps it in place.')
p('Build it from the drawing below. The shaded figures show where each feature sits in the build. Red is material a cut removes. Green is material a fillet adds. Numbered red circles on the screenshots match the numbered steps beside them.')
out.append(img('rodend_dwg_full'))
out.append(f'<p>{img("rodend_stages_overview",900)}</p>')
h2('Set Up the Part')
card('rodend_s01_material_menu',['<strong>File &gt; New &gt; Part</strong>. Check the units at the bottom right say <strong>MMGS</strong>.','Right-click <strong>Material</strong> and pick <strong>Edit Material</strong>.'])
card('rodend_s02_material_dialog',['Search <strong>6061</strong>.','Pick <strong>6061 Alloy</strong>.','<strong>Apply</strong>, then <strong>Close</strong>. Save as <strong>RodEnd.SLDPRT</strong>.'])

h2('1. Revolve the Body (Ball, Neck, and Flange)')
header('rodend_stage_2','rodend_dwg_revolve','Revolved Boss/Base.','Most of the mass is round around one axis, so one half profile revolved 360° makes the ball, neck, and flange together.')
card('rodend_f1_01_front_plane',['Click <strong>Front Plane</strong>.',f'Click {ICO["sketch"]} <strong>Sketch</strong>.'])
card('rodend_f1_02_axis_line',[f'{ICO["line"]} <strong>Line</strong>: click the origin.','Click straight up. This line is the axis and the left edge of the profile.'])
card('rodend_f1_03_circle',[f'{ICO["circle"]} <strong>Circle</strong>: click on the axis line for the center.','Click the top of the axis line for the size.'])
card('rodend_f1_04_outline',[f'{ICO["line"]} <strong>Line</strong> from the origin: right (flange bottom),','up (flange edge),','left (flange step),','up to the circle (neck).','Click where the neck line touches the circle, then <strong>Esc</strong>.'])
card('rodend_f1_05_trim',[f'{ICO["trim"]} <strong>Trim Entities</strong>: pick <strong>Trim to closest</strong>.','Check <strong>Keep trimmed entities as construction geometry</strong>.','Click the left half of the circle.','Click the short arc inside the neck. Both turn into dashed construction.'])
card('rodend_f1_06_trimmed',['The profile is one closed region: half a ball, the neck, and the flange. The construction arcs still define the circle\'s center and size.'])
card('rodend_f1_07_dim_53',[f'{ICO["dim"]} <strong>Smart Dimension</strong>: click the axis line, type <strong>53</strong>. Do the biggest dimension first.'])
card('rodend_f1_08_diameter',['Dimension the arc (18). Open the <strong>Leaders</strong> tab.','Click <strong>Diameter</strong> so it reads <strong>Ø36</strong>.'])
card('rodend_f1_09_defined',['Axis line to neck line: <strong>15.5</strong>. Axis line to flange edge: <strong>21.5</strong>. Flange edge: <strong>4</strong>.','The status bar reads <strong>Fully Defined</strong> and every line is black.'])
card('rodend_f1_10_revolve',[f'{ICO["rev"]} <strong>Revolved Boss/Base</strong>.','Click the axis line for <strong>Axis of Revolution</strong>. <strong>Blind, 360°</strong>. Green check.'])
mass('116.17')

h2('2. Cut the Flats')
header('rodend_stage_3','rodend_dwg_flats','Extruded Cut, then Mirror.','The flats are two parallel faces 16 apart (8 each side of center). Cut one with a simple rectangle, then mirror it so both always match.')
card('rodend_f2_01_rectangle',['Sketch on <strong>Front Plane</strong>.',f'{ICO["rect"]} <strong>Corner Rectangle</strong>: click inside the neck, then up and right past the ball.'])
card('rodend_f2_02_chamfer_menu',[f'Dimension the left edge to the origin <strong>8</strong>, and the bottom edge to the origin <strong>13</strong>.',f'Open the arrow next to {ICO["sfil"]} <strong>Sketch Fillet</strong> and pick {ICO["cham"]} <strong>Sketch Chamfer</strong>.'])
card('rodend_f2_03_chamfer',['<strong>Angle-distance</strong>, distance <strong>4</strong>,','angle <strong>62</strong>.','Click the left edge first,','then the bottom edge.'])
card('rodend_f2_04_coincident',['Delete the chamfer\'s 4.00 dimension. Click the chamfer\'s lower endpoint.','<strong>Ctrl</strong>+click the neck\'s right silhouette edge.','<strong>Coincident</strong>. Now the chamfer always lands on the neck, even if the neck changes.'])
card('rodend_f2_05_defined',['Right edge to origin <strong>25</strong>, top edge to origin <strong>60</strong>. Any values that clear the ball work. <strong>Fully Defined</strong>.'])
card('rodend_f2_06_cut',[f'{ICO["cut"]} <strong>Extruded Cut</strong>, <strong>Through All - Both</strong>. Green check.'])
card('rodend_f2_07_mirror',[f'{ICO["mir"]} <strong>Mirror</strong>. Expand the small tree and click <strong>Right Plane</strong>. Cut-Extrude1 is already listed. Green check.'])
card('rodend_f2_08_mirrored',['Both flats, 16 apart.'])
mass('85.84')

h2('3. Cut the Bore')
header('rodend_stage_4','rodend_dwg_bore','Extruded Cut.','A Ø26 through hole across both flats. It is centered on the ball by a relation, not by numbers.')
card('rodend_f3_01_concentric',['Click a flat face, then <strong>Sketch</strong> and <strong>Ctrl+8</strong> (Normal To). Draw a circle.','<strong>Ctrl</strong>+click the round edge of the flat.','<strong>Concentric</strong>.'])
card('rodend_f3_02_defined',['Dimension it <strong>26</strong>. <strong>Fully Defined</strong>.'])
card('rodend_f3_03_cut',[f'{ICO["cut"]} <strong>Extruded Cut</strong>, <strong>Through All - Both</strong>. Green check.'])
card('rodend_f3_04_done',['The eye of the rod end.'])
mass('62.91')

h2('4. Fillet the Inside Corners')
header('rodend_stage_5','rodend_dwg_fillet','Fillet.','Three R10 edges: neck to flange, and neck to ball on each side. Fillets are modifiers, so they come after the shape is done.')
card('rodend_f4_01_edges',[f'{ICO["fil"]} <strong>Fillet</strong>, radius <strong>10</strong>. Click the neck-to-flange edge.','Click the neck-to-ball edge.'])
card('rodend_f4_02_back_edge',['Rotate the view (arrow keys) and click the neck-to-ball edge on the back. The list shows Edge&lt;1&gt; to Edge&lt;3&gt; only. Green check.'])
card('rodend_f4_03_done',['These fillets fill inside corners, so the part gets heavier.'])
mass('67.41')

h2('5. Cut the Retaining Ring Grooves')
header('rodend_stage_6','rodend_dwg_grooves','Extruded Cut with an Offset start, then Mirror.','Each groove starts 5.25 from center (half the 10.5 bearing width) and runs 1.3 outward, so the rings sit just outside the bearing.')
card('rodend_f5_01_sketch',['Sketch on <strong>Right Plane</strong> (the middle of the eye). Circle <strong>Concentric</strong> to the bore, dimension <strong>27.2</strong>.'])
card('rodend_f5_02_cut',[f'{ICO["cut"]} <strong>Extruded Cut</strong>. <strong>From</strong>: <strong>Offset</strong>,','<strong>5.25</strong>.','<strong>Direction 1</strong>: <strong>Blind</strong>.','If the arrow points toward the center, click <strong>Reverse Direction</strong> so it points out toward the flat.','Depth <strong>1.3</strong>. Uncheck Direction 2. Green check.'])
p(f'{ICO["mir"]} <strong>Mirror</strong> the groove (Cut-Extrude3) about <strong>Right Plane</strong>.')
mass('67.05','Each groove removes only about 0.18 g. If the mass did not change from step 4, a groove is missing.')

h2('6. Cut the Rod Hole')
header('rodend_stage_6','rodend_dwg_rodhole','Extruded Cut.','The piston rod threads into a Ø15 hole, 15 deep, centered on the axis. The thread is not modeled.')
card('rodend_f6_01_sketch',['<strong>Ctrl+6</strong> (Bottom view). Click the bottom face, then <strong>Sketch</strong>.','Circle centered on the origin, dimension <strong>15</strong>.'])
card('rodend_f6_02_cut',[f'{ICO["cut"]} <strong>Extruded Cut</strong>, <strong>Blind</strong>, <strong>15</strong>. Green check.'])
card('rodend_f6_03_final',['<strong>Ctrl+7</strong> (Isometric). The finished rod end.'])

h2('Final Check')
out.append(f'<table style="width: 100%; border-collapse: collapse;"><tbody><tr><td {TD} width="500">{img("rodend_mass_final")}</td><td {TD}>'
 '<table style="border-collapse: collapse;" border="1" cellpadding="6"><thead><tr><th scope="col">Property</th><th scope="col">Value</th></tr></thead><tbody>'
 '<tr><td>Mass</td><td>59.90 g</td></tr><tr><td>Volume</td><td>22184.36 mm³</td></tr><tr><td>Surface area</td><td>8326.18 mm²</td></tr><tr><td>Center of mass</td><td>(0, 16.05, 0) mm</td></tr></tbody></table>'
 '<p>Off? Drag the rollback bar up to the first feature whose mass check failed and compare its sketch to the drawing. Every sketch should be fully defined, with no <strong>(-)</strong> in front of its name.</p></td></tr></tbody></table>')

h2('Another Way')
out.append('<table style="border-collapse: collapse;" border="1" cellpadding="6"><thead><tr><th scope="col">Feature</th><th scope="col">Option</th><th scope="col">Trade-off</th></tr></thead><tbody>'
 '<tr><td>Body</td><td>Revolve the ball and the neck/flange as two features</td><td>Simpler sketches, but two features to keep lined up.</td></tr>'
 '<tr><td>Flats</td><td>Sketch both flats in one sketch and cut once</td><td>One fewer feature, twice the geometry to define, and nothing keeps the sides equal.</td></tr>'
 '<tr><td>Bore</td><td>Hole Wizard</td><td>Best for standard drilled and tapped holes. Ø26 is not a standard drill size.</td></tr>'
 '<tr><td>Grooves</td><td>Revolved Cut of two small rectangles on the Front Plane</td><td>Both grooves in one feature with every dimension visible, but a bigger sketch and an axis to draw.</td></tr>'
 '<tr><td>Grooves</td><td>Sketch on the flat face with a 1.45 offset</td><td>Ties the groove to the flat, which is the wrong design intent. The groove belongs to the bearing.</td></tr>'
 '<tr><td>Rod hole</td><td>Include it in the revolve profile</td><td>No extra feature, but a busier first sketch and a hole that is harder to change later.</td></tr>'
 '</tbody></table>')

body='\n'.join(out)
open('page/body.html','w').write(body)
open('page/index.html','w').write('<!DOCTYPE html><html><head><meta charset="utf-8"><title>QS Coilover: Rod End</title>'
 '<style>body{font-family:Lato,"Helvetica Neue",Arial,sans-serif;max-width:1000px;margin:24px auto;padding:0 16px;color:#2d3b45;line-height:1.5}h2{border-bottom:2px solid #e3e6e9;padding-bottom:4px;margin-top:36px}</style>'
 '</head><body><h1>QS Coilover: Rod End</h1>\n'+body+'</body></html>')
print(len(body))

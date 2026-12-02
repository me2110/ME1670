from PIL import Image
I='images/'
def ico(n,alt): return f'<img src="{I}icon_{n}.png" alt="{alt}" width="26" height="26" style="vertical-align: middle;" />'
IC=dict(sketch=ico('sketch','Sketch'),line=ico('line','Line'),circle=ico('circle','Circle'),rect=ico('rectangle','Corner Rectangle'),
 trim=ico('trim','Trim Entities'),dim=ico('smart_dimension','Smart Dimension'),rev=ico('revolve','Revolved Boss/Base'),
 cut=ico('extruded_cut','Extruded Cut'),fil=ico('fillet','Fillet'),mir=ico('mirror','Mirror'),mass=ico('mass_properties','Mass Properties'),
 cham=ico('sketch_chamfer','Sketch Chamfer'),sfil=ico('sketch_fillet','Sketch Fillet'))
ALT={}
for line in open('alt2.txt'):
    if '|' in line: k,v=line.split('|',1); ALT[k.strip()]=v.strip()
TD='style="border: none; padding: 8px; vertical-align: top;"'
def img(n,w=None):
    W,H=Image.open(f'page2/{I}{n}.png').size; w=w or W; h=round(H*w/W)
    return f'<img src="{I}{n}.png" alt="{ALT.get(n,n)}" width="{w}" height="{h}" style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" />'
out=[]
def h2(t): out.append(f'<h2>{t}</h2>')
def p(t): out.append(f'<p>{t}</p>')
def card(n,items,w=None):
    W,_=Image.open(f'page2/{I}{n}.png').size; W=w or W
    lst='<ol style="margin: 0; padding-left: 22px;">'+''.join(f'<li style="margin-bottom: 8px;">{s}</li>' for s in items)+'</ol>'
    if W>820:
        out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 18px;"><tbody><tr><td {TD}>{img(n,w)}</td></tr><tr><td {TD}>{lst}</td></tr></tbody></table>')
    else:
        out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 18px;"><tbody><tr><td {TD} width="{W+16}">{img(n,w)}</td><td {TD}>{lst}</td></tr></tbody></table>')
def header(stage,dwg,title,why):
    out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 12px; background-color: #f5f7fa;"><tbody><tr>'
               f'<td {TD} width="320">{img(stage,300)}</td><td {TD}>{img(dwg,420)}<p style="margin-top: 6px;"><strong>{title}</strong> {why}</p></td></tr></tbody></table>')
def mass(g,note=''):
    out.append(f'<p style="border-left: 5px solid #03893d; padding: 6px 12px; background-color: #eef7f1;"><strong>Mass check</strong> {IC["mass"]} Evaluate &gt; Mass Properties: <strong>{g} grams</strong>. {note}</p>')
def help_(items):
    out.append('<div style="border-left: 5px solid #DDBD1D; padding: 6px 12px; background-color: #FDF6D8; margin-bottom: 14px;"><p style="margin: 0 0 4px 0;"><strong>In case it didn\'t work</strong></p><ul style="margin: 0; padding-left: 20px;">'
               +''.join(f'<li>{x}</li>' for x in items)+'</ul></div>')
DIMRULE='Place each dimension <strong>outside the part</strong>, the way it would sit on a drawing: smaller dimensions closest to the part, larger ones outside them. Hover where it should go, then click.'

p('This is the <strong>rod end</strong>, the eyelet that threads onto the coilover\'s piston rod. The bore holds a 10.5 mm wide spherical bearing (swivel joint), and a retaining ring in each groove keeps it in place.')
p('Build it from the drawing below. The shaded figures show where each feature sits in the build. Red is material a cut removes. Green is material a fillet adds. Numbered red marks on each screenshot match the numbered steps beside it. While you place a dimension, SolidWorks shows the sketch\'s current size, which won\'t match the drawing yet. The <strong>purple label</strong> covers it with the value you will type.')
out.append(img('rodend_dwg_full'))
out.append(f'<p>{img("rodend_stages_overview",900)}</p>')

h2('Set Up the Part')
card('rodend_s01_material_menu',['<strong>File &gt; New &gt; Part</strong>. Check the units at the bottom right say <strong>MMGS</strong>. Right-click <strong>Material</strong> and pick <strong>Edit Material</strong>.'])
card('rodend_s02_material_dialog',['Search <strong>6061</strong>.','Pick <strong>6061 Alloy</strong>.','<strong>Apply</strong>, then <strong>Close</strong>. Save as <strong>RodEnd.SLDPRT</strong>.'],w=560)

h2('1. Revolve the Body (Ball, Neck, and Flange)')
header('rodend_stage_2','rodend_dwg_revolve','Revolved Boss/Base.','Most of the mass is round around one axis, so one half profile revolved 360° makes the ball, neck, and flange together.')
card('rodend_f1_01_front_plane',['Click <strong>Front Plane</strong> in the tree.',f'Click {IC["sketch"]} <strong>Sketch</strong> on the toolbar that pops up.'])
card('rodend_f1_02_axis_line',[f'{IC["line"]} <strong>Line</strong>: click the <strong>origin</strong>.','Click straight up, watching for the vertical icon. Press <strong>Esc</strong>. This line is the axis and the left edge of the profile.'])
card('rodend_f1_03_circle',[f'{IC["circle"]} <strong>Circle</strong>: click <strong>on the axis line</strong> for the center.','Click the <strong>top endpoint</strong> of the axis line for the size.'])
card('rodend_f1_04_outline',[f'{IC["line"]} <strong>Line</strong>: start at the origin.','Right (flange bottom).','Up (flange edge).','Left (flange step).','Up until the line touches the circle (neck). Press <strong>Esc</strong>.'])
card('rodend_f1_05_trim',[f'{IC["trim"]} <strong>Trim Entities</strong>: pick <strong>Trim to closest</strong>.','Check <strong>Keep trimmed entities as construction geometry</strong>.','Click the left half of the circle.','Click the short arc inside the neck. Both turn dashed.'])
help_(['A trimmed arc disappeared instead of turning dashed? Press <strong>Ctrl+Z</strong>, check the box in step 2, and trim again.','Nothing trims? You need <strong>Trim to closest</strong>, not Power trim. Click directly on the arc, not near it.'])
card('rodend_f1_06_trimmed',['The profile is one closed, shaded region. The dashed arcs still hold the circle\'s center and size.'])
card('rodend_f1_07_dim_53',[f'{IC["dim"]} <strong>Smart Dimension</strong>: click the <strong>axis line</strong>.','Move the cursor <strong>outside the part</strong> to the left and click to place it. Do the biggest dimension first.','The <strong>Modify</strong> box opens. Type <strong>53</strong> and press <strong>Enter</strong>.'])
p(DIMRULE)
card('rodend_f1_08_arc',['Click the solid <strong>arc</strong>.','Place it outside the part, up and to the right. Type <strong>18</strong>, <strong>Enter</strong>.'])
card('rodend_f1_09_diameter',['With the dimension still selected, open the <strong>Leaders</strong> tab.','Click <strong>Diameter</strong>. It now reads <strong>Ø36</strong>.'])
card('rodend_f1_10_dim_neck',['Click the <strong>axis line</strong>.','Click the <strong>neck line</strong>.','Place it <strong>below the part</strong>. Type <strong>15.5</strong>, <strong>Enter</strong>.'])
card('rodend_f1_11_dim_flange',['Click the <strong>axis line</strong>.','Click the <strong>flange edge</strong>.','Place it below the 15.5, farther from the part. Type <strong>21.5</strong>, <strong>Enter</strong>.'])
card('rodend_f1_12_dim_thick',['Click the <strong>flange edge</strong>.','Place it to the right of the flange. Type <strong>4</strong>, <strong>Enter</strong>.'])
help_(['The dimension shows a different number than you typed, or the sketch flips? Press <strong>Ctrl+Z</strong>. Selecting two lines measures the distance between them. Selecting one line measures its length.','A dimension turned red and says "over defined"? Delete the last dimension you added. Something already defines that size.'])
card('rodend_f1_13_defined',['Every line is black and the status bar reads <strong>Fully Defined</strong>.'])
help_(['Still blue lines? Drag a blue line or point to see which way it can still move, then add the dimension or relation that stops it.'])
card('rodend_f1_14_revolve',[f'{IC["rev"]} <strong>Revolved Boss/Base</strong>. Click the <strong>axis line</strong> for <strong>Axis of Revolution</strong>. <strong>Blind, 360°</strong>. Green check.'])
card('rodend_mass_button',[f'Evaluate tab &gt; {IC["mass"]} <strong>Mass Properties</strong>.'])
card('rodend_mass_revolve',['Mass reads <strong>116.17 grams</strong>. Close the dialog.'],w=360)
mass('116.17')

h2('2. Cut the Flats')
header('rodend_stage_3','rodend_dwg_flats','Extruded Cut, then Mirror.','The flats are two parallel faces 16 apart (8 each side of center). Cut one with a simple rectangle, then mirror it so both always match.')
card('rodend_f2_01_rectangle',['Sketch on <strong>Front Plane</strong>. '+IC['rect']+' <strong>Corner Rectangle</strong>: click inside the neck,','then up and right, past the ball.'])
card('rodend_f2_02_dim_8',[f'{IC["dim"]} Click the rectangle\'s <strong>left edge</strong>.','Click the <strong>origin</strong>.','Place it below the part. Type <strong>8</strong>. Then dimension the bottom edge to the origin, placed to the right: <strong>13</strong>.'])
card('rodend_f2_03_chamfer_menu',[f'Click the small arrow next to {IC["sfil"]} <strong>Sketch Fillet</strong>.',f'Pick {IC["cham"]} <strong>Sketch Chamfer</strong>.'])
card('rodend_f2_04_chamfer',['<strong>Angle-distance</strong>.','Distance <strong>4</strong>.','Angle <strong>62</strong>.','Click the rectangle\'s <strong>left edge</strong> first. The angle is measured from it.','Then the <strong>bottom edge</strong>. Green check.'])
card('rodend_f2_05_coincident',['Delete the chamfer\'s 4.00 dimension. Click the chamfer\'s lower <strong>endpoint</strong> (a point).','<strong>Ctrl</strong>+click the neck\'s right <strong>silhouette edge</strong> (a line on the part).','<strong>Coincident</strong>. The chamfer now always lands on the neck.'])
help_(['No <strong>Coincident</strong> in the list? Check the Selected Entities box: you need exactly one <strong>Point</strong> and one <strong>Silhouette Edge</strong>. If it lists a <strong>Face</strong>, Ctrl+click empty space and try again on the edge itself.','Relations only offer what fits the selection. A point and a line can be Coincident or Midpoint, never Tangent. Tangent needs two curves.'])
card('rodend_f2_06_dim_angle',[f'{IC["dim"]} Click the <strong>chamfer line</strong>.','Click the rectangle\'s <strong>left edge</strong>.','Place the angle below the chamfer. Type <strong>62</strong>. Then the right edge to the origin <strong>25</strong> (below) and the top edge to the origin <strong>60</strong> (right).'])
card('rodend_f2_07_defined',['<strong>Fully Defined</strong>. The 25 and 60 just need to clear the ball.'])
card('rodend_f2_08_cut',[f'{IC["cut"]} <strong>Extruded Cut</strong>. Set Direction 1 to <strong>Through All - Both</strong>. Green check.'])
card('rodend_f2_09_mirror_tree',[f'{IC["mir"]} <strong>Mirror</strong>. Open the small feature tree by clicking the <strong>arrow</strong> at the top left of the graphics area.'])
card('rodend_f2_10_mirror_plane',['Click <strong>Right Plane</strong> in that tree. Cut-Extrude1 is already listed. Green check.'])
help_(['Can\'t find the small tree? It hides itself. Click the arrow beside the part name at the top left of the graphics area, just right of the PropertyManager.'])
card('rodend_f2_11_mirrored',['Both flats, 16 apart.'])
mass('85.84')

h2('3. Cut the Bore')
header('rodend_stage_4','rodend_dwg_bore','Extruded Cut.','A Ø26 through hole across both flats, centered on the ball by a relation, not by numbers.')
card('rodend_f3_01_sketch',['Click the <strong>flat face</strong> (the face turns blue).',f'{IC["sketch"]} <strong>Sketch</strong>, then <strong>Ctrl+8</strong> (Normal To).'])
card('rodend_f3_02_concentric',['Draw a circle. Click the <strong>circle</strong>.','<strong>Ctrl</strong>+click the round <strong>edge</strong> of the flat (it highlights orange as a thin curve, not a shaded face).','<strong>Concentric</strong>.'])
help_(['Only <strong>Fix</strong> shows up? You picked the face. Hover until only the edge highlights, or press <strong>E</strong> to select edges only, then <strong>E</strong> again to turn it off.'])
card('rodend_f3_03_dim_26',[f'{IC["dim"]} Click the <strong>circle</strong>.','Place it outside the part, up and right. Type <strong>26</strong>.'])
card('rodend_f3_04_defined',['<strong>Fully Defined</strong>.'])
card('rodend_f3_05_cut',[f'{IC["cut"]} <strong>Extruded Cut</strong>, <strong>Through All - Both</strong>. Green check.'])
card('rodend_f3_06_done',['The eye of the rod end.'])
mass('62.91')

h2('4. Fillet the Inside Corners')
header('rodend_stage_5','rodend_dwg_fillet','Fillet.','Three R10 edges: neck to flange, and neck to ball on each side. Fillets are modifiers, so they come after the shape is done.')
card('rodend_f4_01_edges',[f'{IC["fil"]} <strong>Fillet</strong>. Click the neck-to-flange <strong>edge</strong>.','Click the front neck-to-ball <strong>edge</strong>.','Radius <strong>10</strong>.'])
card('rodend_f4_02_back_edge',['Rotate the view (arrow keys) and click the back neck-to-ball <strong>edge</strong>.','The list shows <strong>Edge&lt;1&gt;</strong> to <strong>Edge&lt;3&gt;</strong> and nothing else. Green check.'])
help_(['The list says <strong>Face&lt;1&gt;</strong>? A face fillets every edge around it. Click that face again to remove it, then pick the edge.','Fillet failed? Check you picked three edges, not the edge where the flat meets the ball.'])
card('rodend_f4_03_done',['These fillets fill inside corners, so the part gets heavier.'])
mass('67.41')

h2('5. Cut the Retaining Ring Grooves')
header('rodend_stage_6','rodend_dwg_grooves','Extruded Cut with an Offset start, then Mirror.','Each groove starts 5.25 from center (half the 10.5 bearing width) and runs 1.3 outward, so the rings sit just outside the bearing.')
card('rodend_f5_01_dim',['Sketch on <strong>Right Plane</strong> (the middle of the eye). Draw a circle and make it <strong>Concentric</strong> to the bore edge. '+IC['dim']+' Click the <strong>circle</strong>.','Place it outside the part. Type <strong>27.2</strong>.'])
card('rodend_f5_02_defined',['<strong>Fully Defined</strong>.'])
card('rodend_f5_03_cut',[f'{IC["cut"]} <strong>Extruded Cut</strong>. <strong>From</strong>: <strong>Offset</strong>.','<strong>5.25</strong>.','Direction 1: <strong>Blind</strong>.','Depth <strong>1.3</strong>. The preview ring should be just inside the flat, not at the center.','Uncheck <strong>Direction 2</strong>. Green check.'])
help_(['Preview sits at the center of the part? Click the <strong>Reverse Direction</strong> arrow next to Offset or Blind until the ring moves out toward the flat.'])
card('rodend_f5_04_mirror',[f'{IC["mir"]} <strong>Mirror</strong>. Open the small tree.','Click <strong>Right Plane</strong>. Cut-Extrude3 is listed. Green check.'])
out.append(f'<p style="border-left: 5px solid #03893d; padding: 6px 12px; background-color: #eef7f1;"><strong>Measurement check</strong> The bearing has to fit between the grooves. Evaluate &gt; <strong>Measure</strong>, then click the two inner groove walls (red in the section). Rotate the view to reach the second one. The Measure box should read <strong>10.5 mm</strong>.</p>')
out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 18px;"><tbody><tr><td {TD} width="316">{img("rodend_f5_05_measure_section",300)}</td><td {TD}>{img("rodend_f5_06_measure_result",620)}</td></tr></tbody></table>')
help_(['Reads 13.1? You picked the outer groove walls. Reads 9.2 or 7.9? A groove is cut toward the center. Edit Cut-Extrude3 and reverse its direction.'])

h2('6. Cut the Rod Hole')
header('rodend_stage_6','rodend_dwg_rodhole','Extruded Cut.','The piston rod threads into a Ø15 hole, 15 deep, centered on the axis. The thread is not modeled.')
card('rodend_f6_01_circle',['<strong>Ctrl+6</strong> (Bottom view). Click the bottom face, then <strong>Sketch</strong>. '+IC['circle']+' Click the <strong>origin</strong> for the center (look for the coincident icon), then click outward.'])
card('rodend_f6_02_dim_15',[f'{IC["dim"]} Click the <strong>circle</strong>.','Place it outside the part. Type <strong>15</strong>.'])
card('rodend_f6_03_defined',['<strong>Fully Defined</strong>.'])
card('rodend_f6_04_cut',[f'{IC["cut"]} <strong>Extruded Cut</strong>, <strong>Blind</strong>, depth <strong>15</strong>. Green check.'])
card('rodend_f6_05_final',['<strong>Ctrl+7</strong> (Isometric). The finished rod end.'])

h2('Final Check')
out.append(f'<table style="width: 100%; border-collapse: collapse;"><tbody><tr><td {TD} width="380">{img("rodend_mass_final",360)}</td><td {TD}>'
 '<table style="border-collapse: collapse;" border="1" cellpadding="6"><thead><tr><th scope="col">Property</th><th scope="col">Value</th></tr></thead><tbody>'
 '<tr><td>Mass</td><td>59.90 g</td></tr><tr><td>Volume</td><td>22184.36 mm³</td></tr><tr><td>Surface area</td><td>8326.18 mm²</td></tr><tr><td>Center of mass</td><td>(0, 16.05, 0) mm</td></tr></tbody></table>'
 '<p>Off? Drag the rollback bar up to the first feature whose check failed and compare its sketch to the drawing. Every sketch should be fully defined, with no <strong>(-)</strong> before its name.</p></td></tr></tbody></table>')
h2('Another Way')
out.append('<table style="border-collapse: collapse;" border="1" cellpadding="6"><thead><tr><th scope="col">Feature</th><th scope="col">Option</th><th scope="col">Trade-off</th></tr></thead><tbody>'
 '<tr><td>Body</td><td>Revolve the ball and the neck/flange as two features</td><td>Simpler sketches, but two features to keep lined up.</td></tr>'
 '<tr><td>Flats</td><td>Sketch both flats in one sketch and cut once</td><td>One fewer feature, twice the geometry to define, and nothing keeps the sides equal.</td></tr>'
 '<tr><td>Bore</td><td>Hole Wizard</td><td>Best for standard drilled and tapped holes. Ø26 is not a standard drill size.</td></tr>'
 '<tr><td>Grooves</td><td>Revolved Cut of two small rectangles on the Front Plane</td><td>Both grooves in one feature with every dimension visible, but a bigger sketch and an axis to draw.</td></tr>'
 '<tr><td>Grooves</td><td>Sketch on the flat face with an offset</td><td>Ties the groove to the flat, which is the wrong design intent. The groove belongs to the bearing.</td></tr>'
 '<tr><td>Rod hole</td><td>Include it in the revolve profile</td><td>No extra feature, but a busier first sketch and a hole that is harder to change later.</td></tr>'
 '</tbody></table>')
body='\n'.join(out)
open('page2/body.html','w').write(body)
open('page2/index.html','w').write('<!DOCTYPE html><html><head><meta charset="utf-8"><title>QS Coilover: Rod End</title>'
 '<style>body{font-family:Lato,"Helvetica Neue",Arial,sans-serif;max-width:1000px;margin:24px auto;padding:0 16px;color:#2d3b45;line-height:1.5}h2{border-bottom:2px solid #e3e6e9;padding-bottom:4px;margin-top:36px}</style>'
 '</head><body><h1>QS Coilover: Rod End</h1>\n'+body+'</body></html>')

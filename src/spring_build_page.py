from layout import *
I=ico; V=val
out=[]; alt=[]
def A(name,text): alt.append(f'{name}|{text}')
out.append('<p><strong>Configurations</strong> are the last stage of a parametric model. Sketches, relations, dimensions and features build one part. A configuration table then stores named sets of values for chosen parameters, such as a dimension, a suppressed feature or the material. Each row rebuilds the same feature tree with its own values, so one file holds every version of the part.</p><p>The spring is one sweep for the active coils and two revolves for the flats that seat on the Spring Seat and Preload Nut. The table changes a single value, the path length, to make the Uncompressed, Preloaded and Compressed springs.</p>')
CT='Parametric stages in a row, Sketch and relations, Dimensions, Features, then Configurations highlighted. Below, the feature tree shows Sketch1 with D1 equal to 280. A configuration table lists Uncompressed 280, Preloaded 260 and Compressed 160 for D1, and each row points to the same spring at that length.'
out.append(img('spring_concept.png',CT,940,False)); A('spring_concept.png',CT)
out.append(img('spring_drawing.png','Drawing of the coil spring. Wire Ø8.5, coil ID Ø64, 10 active coils, flats 2X 140 degrees, path length A 280 for Uncompressed, 260 for Preloaded and 160 for Compressed, overall length B 288.5, 268.5 and 168.5.',940,False))
A('spring_drawing.png','Drawing of the coil spring. Wire Ø8.5, coil ID Ø64, 10 active coils, flats 2X 140 degrees, path length A 280, 260 and 160 for Uncompressed, Preloaded and Compressed, overall length B 288.5, 268.5 and 168.5.')
out.append('<h2>The Build</h2>')
out.append(img('spring_stages.png','Build stages. 1 Sweep the coils, a circle along a line twisted 10 turns. 2 Revolve the bottom flat, a 140 degree arc. 3 Revolve the top flat. 4 Three configurations that change only the path length, 280, 260 and 160.',940,False))
A('spring_stages.png','Build stages. 1 Sweep the coils, a circle along a line twisted 10 turns. 2 Revolve the bottom flat, a 140 degree arc. 3 Revolve the top flat. 4 Three configurations that change only the path length, 280, 260 and 160.')
# Set up
b=Box('Set Up the Part')
b.step('1',[f'{I("standard__new")}File > New > Part. Set the units to MMGS.'])
b.step('2',['Right-click Material and choose '+I('standard__edit_material')+'Edit Material.'],nat('s01_material_menu.png','Material right-click menu with Edit Material highlighted.'),nb=2)
b.rows.pop(); b.step('2',['Right-click Material.','Choose '+I('standard__edit_material')+'Edit Material.'],nat('s01_material_menu.png','Right-clicking Material in the FeatureManager opens a menu. Edit Material is the first item.'))
b.step('3',['Pick Alloy Steel in the list.','Click Apply.','Click Close.'],nat('s02_material.png','Material dialog with Alloy Steel selected, Apply and Close buttons marked.'))
b.note('tip','The drawing says SAE 9254. Alloy Steel (7700 kg/m³) is close enough for mass. Set it now so all three configurations share it.')
b.step('4',[f'{I("standard__save")}Save as Spring.SLDPRT.'])
out.append(b.html())
A('s01_material_menu.png','Right-clicking Material in the FeatureManager opens a menu. Edit Material is the first item.')
A('s02_material.png','Material dialog with Alloy Steel selected, Apply and Close buttons marked.')
# F1
b=Box('1. Sweep the Coils','Feature 1 of 4','+')
b.pair(nat('spring_pic_1.png','Result. Ten coils swept along the blue path line.',div=2),nat('dwg_f1.png','Drawing crop with the Ø8.5 wire and the Ø64 coil diameter highlighted.'),f'{I("features__sweep")}<strong>Swept Boss/Base.</strong> A circle swept along a line while it twists makes a helix.')
b.step('1.1',[f'Sketch on the Front Plane. Draw a {I("sketch__line")}Line from the origin along X.',f'{I("relations_and_menus__smart_dimension")}Smart Dimension the line {V("280")}.','Check that the sketch is Fully Defined, then Exit Sketch.'],nat('f1_02_path.png','The path sketch, a horizontal line from the origin with a 280 dimension.'),nb=2)
b.step('1.2',[f'Sketch on the Front Plane again. Draw a {I("sketch__circle")}Circle above the origin and make its center Vertical to the origin.',f'{I("relations_and_menus__smart_dimension")}Smart Dimension the circle {V("8.5")}.',f'Smart Dimension from the origin up to the circle {V("32")}.'],nat('f1_03_profile.png','The profile sketch, a circle with an 8.50 diameter and a 32.00 dimension from the origin.'))
b.step('1.3',['Select the 32 dimension.','Open the Leaders tab.','Under Arc Condition choose Min.'],nat('f1_04_leaders.png','Dimension PropertyManager Leaders tab with Min chosen under Arc Condition, next to the sketch showing the 32 dimension.'))
b.note('tip','Min measures to the nearest edge of the circle, so the coil ID (Ø64) is tied to the wire. Fully Defined, then Exit Sketch.')
b.step('1.4',[f'{I("features__sweep")}Sweep. Profile is Sketch3.','Path is Sketch1.','Profile orientation Follow Path.','Profile Twist Specify Twist Value.','Twist control Degrees.',f'Direction 1 {V("3600")} deg, then OK.'],nat('f1_05_sweep.png','Sweep PropertyManager with Sketch3 as the profile, Sketch1 as the path, Follow Path, Specify Twist Value, Degrees and 3600 degrees.'))
b.note('hint','3600 degrees is exactly 10 turns, so both flats end up lined up. Any other value leaves them offset.')
b.note('help','Sweep fails or looks flat? Check the profile is not touching the path (32 mm off), and that Twist is set to Specify Twist Value.')
out.append(b.html())
for n,t in [('spring_pic_1.png','Result. Ten coils swept along the blue path line.'),('dwg_f1.png','Drawing crop with the Ø8.5 wire and the Ø64 coil diameter highlighted.'),('f1_02_path.png','The path sketch, a horizontal line from the origin with a 280 dimension.'),('f1_03_profile.png','The profile sketch, a circle with an 8.50 diameter and a 32.00 dimension from the origin.'),('f1_04_leaders.png','Dimension PropertyManager Leaders tab with Min chosen under Arc Condition, next to the sketch showing the 32 dimension.'),('f1_05_sweep.png','Sweep PropertyManager with Sketch3 as the profile, Sketch1 as the path, Follow Path, Specify Twist Value, Degrees and 3600 degrees.')]: A(n,t)
# F2
b=Box('2. Revolve the Bottom Flat','Feature 2 of 4','+')
b.pair(nat('spring_pic_2.png','Result. The first 140 degrees of the wire at the start of the coil, shown in green.',div=2),nat('dwg_end140.png','Drawing crop of the end view with 2X 140 degrees highlighted.'),f'{I("features__revolved_boss_base")}<strong>Revolved Boss/Base.</strong> A 140 degree arc of the wire. This flat seats on the Spring Seat.')
b.step('2.1',[f'Sketch on the Front Plane. Select the round edge at the start of the coil and click {I("sketch__convert_entities")}Convert Entities.',f'Draw a {I("sketch__centerline")}Centerline along the X axis for the axis of revolution.'],nat('f2_01_sketch7.png','Sketch with the converted circle at the start of the coil and a centerline along the axis.'))
b.step('2.2',[f'{I("features__revolved_boss_base")}Revolved Boss/Base. Axis of Revolution is Line1.',f'Direction 1 Blind, {V("140")} deg. Keep Merge result checked, then OK.'],nat('f2_02_revolve1.png','Revolve PropertyManager with Line1 as the axis and 140 degrees, next to the preview at the start of the coil.'))
b.note('tip','Convert the edge instead of drawing a new circle so the flat always matches the sweep.')
out.append(b.html())
for n,t in [('spring_pic_2.png','Result. The first 140 degrees of the wire at the start of the coil, shown in green.'),('dwg_end140.png','Drawing crop of the end view with 2X 140 degrees highlighted.'),('f2_01_sketch7.png','Sketch with the converted circle at the start of the coil and a centerline along the axis.'),('f2_02_revolve1.png','Revolve PropertyManager with Line1 as the axis and 140 degrees, next to the preview at the start of the coil.')]: A(n,t)
# F3
b=Box('3. Revolve the Top Flat','Feature 3 of 4','+')
b.pair(nat('spring_pic_3.png','Result. The 140 degree flat at the far end of the coil, shown in green.',div=2),nat('dwg_end140.png','Drawing crop of the end view with 2X 140 degrees highlighted.'),f'{I("features__revolved_boss_base")}<strong>Revolved Boss/Base.</strong> Same method at the far end. It seats on the Preload Nut, and the two flats line up in the end view.')
b.step('3.1',[f'Sketch on the Front Plane. Select the round edge at the far end and click {I("sketch__convert_entities")}Convert Entities.',f'Draw a {I("sketch__centerline")}Centerline along the X axis.'],nat('f3_01_sketch8.png','Sketch with the converted circle at the far end of the coil and a centerline along the axis.'))
b.step('3.2',[f'{I("features__revolved_boss_base")}Revolved Boss/Base. Axis of Revolution is Line1.',f'Direction 1 Blind, {V("140")} deg. Keep Merge result checked, then OK.'],nat('f3_02_revolve2.png','Revolve PropertyManager with Line1 as the axis and 140 degrees, next to the preview at the far end of the coil.'))
out.append(b.html())
for n,t in [('spring_pic_3.png','Result. The 140 degree flat at the far end of the coil, shown in green.'),('f3_01_sketch8.png','Sketch with the converted circle at the far end of the coil and a centerline along the axis.'),('f3_02_revolve2.png','Revolve PropertyManager with Line1 as the axis and 140 degrees, next to the preview at the far end of the coil.')]: A(n,t)
# F4
b=Box('4. Make the Configurations','Feature 4 of 4')
b.pair(nat('spring_pic_4.png','Result. The same spring in three lengths, Uncompressed 280, Preloaded 260 and Compressed 160.',div=2),nat('dwg_table.png','Drawing crop of the length table with the A row highlighted.'),'<strong>Configure Feature.</strong> Each configuration changes only the path length. The twist stays 3600 deg, so the pitch changes and the coil count stays 10.')
b.step('4.1',['Back on the FeatureManager tab, expand Sweep1 to find Sketch1, the path sketch.'],nat('t01_expand_sweep.png','FeatureManager with Sweep1 expanded to show Sketch1.'))
b.step('4.2',['Right-click Sketch1.','Choose Configure Feature.'],nat('t02_configure_feature.png','Right-click menu on Sketch1 with Configure Feature highlighted.'))
b.step('4.3',['Column D1 under Sketch1 is the 280 path length.',f'Set D1 for each row. Uncompressed {V("280")}, Preloaded {V("260")}, Compressed {V("160")}.','To add a configuration, click here, type its name and enter its D1.'],nat('t03_table.png','Modify Configurations table with column D1 under Sketch1 and the Creates a new configuration row marked.'))
b.step('4.4',['Type a name for the table, such as Spring Lengths.','Click Save table view, then OK.'],nat('t04_name_save.png','Modify Configurations with the table named Spring Lengths and the Save table view button marked.'))
b.note('hint','The table must be named and saved with Save table view. If you skip it, the table is gone when the dialog closes.')
b.step('4.5',['Double-click Compressed to see it.'],nat('v1_compressed.png','The Compressed configuration, 160 mm path.'))
b.step('4.6',['Double-click Preloaded.'],nat('v2_preloaded.png','The Preloaded configuration, 260 mm path.'))
b.step('4.7',['Double-click Uncompressed.'],nat('v3_uncompressed.png','The Uncompressed configuration, 280 mm path.'))
out.append(b.html())
for n,t in [('spring_pic_4.png','Result. The same spring in three lengths, Uncompressed 280, Preloaded 260 and Compressed 160.'),('dwg_table.png','Drawing crop of the length table with the A row highlighted.'),('t01_expand_sweep.png','FeatureManager with Sweep1 expanded to show Sketch1.'),('t02_configure_feature.png','Right-click menu on Sketch1 with Configure Feature highlighted.'),('t03_table.png','Modify Configurations table with column D1 under Sketch1 and the Creates a new configuration row marked.'),('t04_name_save.png','Modify Configurations with the table named Spring Lengths and the Save table view button marked.'),('v1_compressed.png','The Compressed configuration, 160 mm path.'),('v2_preloaded.png','The Preloaded configuration, 260 mm path.'),('v3_uncompressed.png','The Uncompressed configuration, 280 mm path.')]: A(n,t)
# Final check
b=Box('Final Check')
b.step('1',[f'{I("tools__mass_properties")}Mass Properties in each configuration. The material is Alloy Steel.'])
th='style="border: 1px solid #c9d2dc; padding: 6px 10px; text-align: left; background-color: #e8edf3;"'; td='style="border: 1px solid #c9d2dc; padding: 6px 10px;"'
rows=[('Uncompressed','280','288.5','139286.22','1072.50 g'),('Preloaded','260','268.5','139286.12','1072.50 g'),('Compressed','160','168.5','139286.72','1072.51 g')]
t='<table style="border-collapse: collapse;"><tbody><tr>'+''.join(f'<th {th}>{h}</th>' for h in ['Configuration','Path A (mm)','Overall B (mm)','Volume (mm³)','Mass'])+'</tr>'+''.join('<tr>'+''.join(f'<td {td}>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table>'
b.full(t)
b.step('2',[f'{I("tools__measure")}Measure the overall length end to end. It is the path plus the wire diameter, 8.5.'])
b.note('check','Overall length B should match the drawing table for each configuration.')
out.append(b.html())
# Another way
out.append('<h2>Another Way</h2>')
aw=[('Global variable and equation','Link the length to a global variable (Tools > Equations). Fine for one value, but the table keeps all three sizes together.'),('Helix and Spiral curve','Gives exact pitch and revolutions, then sweep along it. More inputs, and the flats still need variable pitch.'),('Flats as sweeps along an arc','Works, but a Revolve is one sketch and one angle.'),('Flats drawn from scratch','Works, but the circle will not follow the sweep profile the way Convert Entities does.')]
out.append(f'<table style="width: 100%; border-collapse: collapse;"><tbody><tr><th {th}>Instead of</th><th {th}>Why we did not</th></tr>'+''.join(f'<tr><td {td}><strong>{a}</strong></td><td {td}>{c}</td></tr>' for a,c in aw)+'</tbody></table>')
body='\n'.join(out)
body=body.replace('—','').replace('–','')
open('body.html','w').write(body)
open('index.html','w').write('<!DOCTYPE html><html><head><meta charset="utf-8"><title>QS Coilover: Spring</title></head><body style="font-family: Roboto, Arial, sans-serif; max-width: 980px; margin: 24px auto; padding: 0 16px; color: #222;"><h1>QS Coilover: Spring</h1>'+body+'</body></html>')
open('alt.txt','w').write('\n'.join(alt))
import re
print(len(body), re.findall(r'[—–]',body))

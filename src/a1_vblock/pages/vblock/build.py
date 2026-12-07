"""A1 Lesson 1, V-Block page body (Nov 29 feature-box layout). Run after stages.py, shots.py, dwg.py."""
import re, shutil, os
from PIL import Image
from layout import *
V = val
ICONS = 'lib/SW_Icon_Library/swicons'
out = []; alt = []
def P(src, a, div=1, border=True): alt.append(f'{src}|{a}'); return nat(src, a, border, div)
A_DD = {'pm_one_region': 'Three panels. Avoid, a square and a circle that overlap into three regions, with A and B shaded and picked in a Selected Contours box as Sketch1-Region 1 and Sketch1-Region 2, labeled picked by number. Acceptable, the same shape trimmed to one closed outline with the overlap kept as dashed construction, and nothing to pick in Selected Contours. Preferred, the square and the circle split into separate features, Boss-Extrude1 from Sketch1, the square, and Boss-Extrude2 from Sketch2, the circle, which overshoots into the block.', 'pm_smart_dimension': 'Avoid, the Circle PropertyManager with radius 10 typed into the Parameters box, beside a blue circle with no dimension, Under Defined. Preferred, a black circle with a diameter 20 Smart Dimension, Fully Defined.', 'pm_dont_panic_rocket': 'Two views of a rocket. Left, the whole part with nose cone, band, fins and nozzle. Right, only the plain cylinder of the body is solid, labeled Feature 1, Extruded Boss, with the other features faded behind it.', 'pm_origin_symmetry': 'Avoid, a 60 by 30 plate with the origin at the bottom left corner and two diameter 8 holes located 10 and 50 from the left edge, in red. Preferred, the same plate with the origin at the center, midpoint and symmetric relations, and a single 40 dimension between the holes.', 'pm_draw_wonky': 'Avoid, a rectangle-like sketch whose right side snapped Vertical automatically, with a red 80 degree angle dimension and the status Over Defined. Preferred, a lopsided blue four-sided sketch marked Under Defined, then the same sketch made black and Fully Defined by relations and dimensions added on purpose.', 'pm_overshoot_cut': "Avoid, a red cut tool drawn exactly to a block's corner. After widening the block from 60 to 70, a 10 mm chunk is left standing, circled in red. Preferred, a cut tool located 20 from the right edge that runs past the part, which still clears the corner after widening.", 'pm_overlap_combos': 'A square and a circle overlap to form three regions, A, B and C. Seven thumbnails show every region combination SolidWorks could extrude: A, B, C, then A plus B (the whole square), B plus C (the whole circle), A plus C (two separate bodies), and all three.', 'pm_feature_mirror': 'Avoid, one sketch of a plate with an ear on each end, with 6 dimensions and 6 symmetric and equal relations. Preferred, an isometric solid plate with one ear modeled, the Right Plane shown as a translucent sheet, and the second ear in green labeled Mirror1.'}
def DD(k): return '<br />' + P(k + '.png', A_DD[k], 3, False)
def RES(n, a): return P(f'vb_pic_{n}.png', a, 2, False)
def DW(n, a): return P(f'vb_dwg_{n}.png', a, 1, False)
G = '{{standard__ok}}Green check.'

out.append('<p>The V-block holds round stock steady for layout and inspection. It is the first of three parts you model for the V-block assembly. The shape looks busy, but it is one block, one V cut and one side cut, each mirrored. Read the drawing for simple shapes first, draw wonky, and let relations and dimensions do the work.</p>')
out.append(P('vb_dwg_full.png', 'V-block multiview drawing, dimensions in mm, third angle. Front view: 60 square, two V-grooves 40 wide and 20 deep with 80 degrees between the walls, and two side slots 12 tall, 6 deep, 24 up from the bottom. Right view: 100 long. Isometric view at top right.', 1, False))
out.append('<h2>The Build</h2>')
out.append(f'<p style="margin: 0 0 6px 0;">{img("vb_build.png", "The build in five steps. 1, add a block, center rectangle 60 by 60 extruded Mid Plane 100. 2, cut the V-groove with a sketch on the Front Plane, Through All, Both. 3, mirror the V-groove about the Top Plane. 4, cut a 12 by 12 side groove on the edge. 5, mirror the side groove about the Right Plane. Done, V-Block in AISI 1020, 1996.55 g.", 940, False)}</p>')
alt.append('vb_build.png|The build in five steps, from block to finished V-block, 1996.55 g in AISI 1020.')

# ---------------- Set up
b = Box('Set Up the Part')
b.step('1', ['{{standard__new}}New. Click Part.', 'OK.'], P('vb_s1_new.png', 'New SOLIDWORKS Document dialog with Part circled as 1 and OK circled as 2.'))
b.step('2', ['Click the unit system at the bottom right of the status bar.', 'Choose MMGS (millimeter, gram, second).'], P('vb_s2_units.png', 'Status bar unit menu open, with MMGS on the status bar circled as 1 and MMGS (millimeter, gram, second) in the menu marked 2.'))
b.step('3', ['{{standard__options}}Options on the top toolbar.', 'Click Sketch.', 'Check Enable on screen numeric input on entity creation.', 'Check Create dimension only when value is entered.', 'OK.'], P('vb_s3_options.png', 'System Options, Sketch page. The Options gear is circled as 1, Sketch in the list is marked 2, Enable on screen numeric input on entity creation is marked 3, Create dimension only when value is entered is marked 4, and OK is circled as 5.'))
b.note('help', 'These two settings let you type a size while you draw, and SolidWorks adds the dimension for you. Set them once and they stay on. No Modify box after you place a dimension? Options > General, check Input dimension value.')
out.append(b.html())

# ---------------- Body
out.append(band('Body', 'Feature 1'))
out.append('<p>Find the simplest shape that holds the most material. Here it is a 60 × 60 × 100 block. This is item 1 in SolidWorks Part Modeling Dos and Don\'ts, Step one. Don\'t panic!</p>')
out.append(P('pm_dont_panic_rocket.png', A_DD['pm_dont_panic_rocket'], 3, False))
b = Box('1. Block', 'Body · Feature 1 of 5', '+')
b.pair(RES(1, 'Result. A plain 60 by 60 by 100 block.'), DW('block', 'Drawing crops. Front view with the 60 height and 60 width highlighted, and the right view with the 100 length highlighted.'),
       '{{features__extruded_boss_base}}<strong>Extruded Boss/Base, Mid Plane.</strong> The centerlines through the drawing views put the origin in the middle of the block, so the sketch and the extrude are both centered.')
b.step('1.1', ['Click Front Plane in the FeatureManager tree.', '{{sketch__sketch_or_exit_sketch}}Sketch.'], P('vb_f1_sketch.png', 'Front Plane selected in the tree and marked 1, the plane shown in the graphics area, and the Sketch button circled as 2.'))
b.note('tip', 'Which plane you sketch on matters less than following the planes used in this tutorial. The V-groove sketch and both mirrors depend on them.')
b.step('1.2', ['Open the rectangle flyout.', '{{sketch__center_rectangle}}Center Rectangle.'], P('vb_f1_flyout.png', 'Rectangle flyout arrow circled as 1, with Center Rectangle marked 2 in the open list.'))
b.step('1.3', ['Hover over the origin. When the yellow coincident decoration appears next to the cursor (inset), click.'], P('vb_f1_origin.png', 'Center Rectangle active. A zoomed inset shows the cursor on the origin with the yellow coincident decoration, circled.'))
b.note('tip', '<strong>Origin in the middle.</strong> Starting the center rectangle on the origin centers the block on it, so the part is symmetric about the default planes and both mirrors later work. From SolidWorks Part Modeling Dos and Don\'ts, item 2, Dimension what matters, starting with the origin.' + DD('pm_origin_symmetry'))
b.step('1.4', [f'Move the mouse out from the origin and type {V("60")}. Enter.'], P('vb_f1_60a.png', 'Rectangle preview growing from the origin with 60 typed in the on-screen box, circled.'))
b.step('1.5', [f'Type {V("60")} in the second box. Enter. Press Esc twice.'], P('vb_f1_60b.png', 'The second on-screen box, circled, with 60 typed.'))
b.step('1.6', ['SolidWorks kept one 60 and replaced the other with {{relations__equal}}Equal, so all four sides stay the same.', 'Fully Defined in the status bar. One click and two typed values.'], P('vb_f1_defined.png', 'The 60 by 60 square, shaded, with one Equal relation glyph circled as 1 and Fully Defined in the status bar marked 2.'))
b.note('hint', '<strong>Never type sizes into the Parameters boxes in the PropertyManager.</strong> They move the geometry once but add no dimension, so nothing holds it there. Type sizes on screen or use Smart Dimension. From SolidWorks Part Modeling Dos and Don\'ts, item 9, Only use Smart Dimensions.' + DD('pm_smart_dimension'))
b.step('1.7', ['Features tab, {{features__extruded_boss_base}}Extruded Boss/Base.'], P('vb_f1_extrude_btn.png', 'Features tab with the Extruded Boss/Base button circled as 1, above the fully defined 60 by 60 sketch.'))
b.step('1.8', ['Open the Direction 1 list.', 'Mid Plane. It extrudes half each way from the Front Plane, so the block stays centered like the drawing.'], P('vb_f1_endcond.png', 'Boss-Extrude PropertyManager with the Direction 1 list marked 1 and Mid Plane marked 2.'))
b.step('1.9', ['Mid Plane is set.', f'Depth {V("100")}. MMGS is on, so you do not type mm.', G], P('vb_f1_extrude.png', 'Boss-Extrude PropertyManager with Mid Plane marked 1, depth 100 marked 2, and the green check circled as 3. The preview block is centered on the sketch.'))
b.step('1.10', ['Right-click Material in the tree.', '{{standard__edit_material}}Edit Material.'], P('vb_f1_matmenu.png', 'Material in the tree marked 1 and Edit Material in the right-click menu marked 2.'))
b.step('1.11', ['SOLIDWORKS Materials > Steel > AISI 1020.', 'Apply.', 'Close.'], P('vb_f1_matdlg.png', 'Material dialog with AISI 1020 marked 1, Apply circled as 2 and Close circled as 3.'))
b.step('1.12', ['AISI 1020 now shows in the tree.'], P('vb_f1_matdone.png', 'The block with AISI 1020 listed in the tree, marked.'))
b.step('1.13', [f'{{{{standard__save}}}}Save. Put Block in the name, for example {V("2027 V-Block - Block")}.', 'Save.'], P('vb_f1_saveas.png', 'Save As dialog with the file name 2027 V-Block - Block marked 1 and Save circled as 2.'))
b.note('tip', 'Any name works as long as you can find it later. Block in the name keeps it apart from the yoke and the screw, and all three go into one assembly.')
out.append(b.html())

# ---------------- V-groove
out.append(band('V-Groove', 'Features 2 and 3'))
out.append('<p>The V looks hard to dimension. Start with what you know: it is 40 wide, centered on the origin, and starts at the top edge of the block.</p>')
b = Box('2. Cut the V-Groove', 'V-Groove · Feature 2 of 5', '-')
b.pair(RES(2, 'Result. The block with one V-groove along the top.'), DW('v', 'Drawing crop of the front view with 2X 20, 2X 40 and 2X 80 degrees highlighted on the V-grooves.'),
       '{{features__extruded_cut}}<strong>Extruded Cut, Through All - Both.</strong> One closed region the shape of the V, cut through the whole block.')
b.step('2.1', ['Click Front Plane in the tree.', 'Click {{sketch__sketch_or_exit_sketch}}Sketch on the context toolbar that pops up (inset).'], P('vb_f2_sketch.png', 'The block in isometric with Front Plane selected in the tree, marked 1. A zoomed inset shows the context toolbar with the Sketch icon circled as 2.'))
b.step('2.2', ['The view turns Normal To the Front Plane.'], P('vb_f2_normal.png', 'The front face of the block, square to the screen, with the sketch open.'), nb=0)
b.step('2.3', ['Open the rectangle flyout.', '{{sketch__corner_rectangle}}Corner Rectangle. This time a corner rectangle, not a center rectangle.'], P('vb_f2_cornerfly.png', 'Rectangle flyout arrow circled as 1 and Corner Rectangle marked 2.'))
b.step('2.4', ['Click above the block, off to the side of center.', 'Click again inside the block. Press Esc. No dimensions yet.'], P('vb_f2_cornerdraw.png', 'Corner rectangle being drawn. The first corner above the block is circled as 1, the second corner inside the block circled as 2, with a green arrow between them.'))
b.note('hint', '<strong>Draw wonky.</strong> Keep every click away from edges, midpoints and the origin, so SolidWorks adds no relations you did not ask for. Then add the relations you want on purpose. Accidental relations are the most common reason a sketch fights you later. From SolidWorks Part Modeling Dos and Don\'ts, item 5, Draw it wonky on purpose.' + DD('pm_draw_wonky'))
b.step('2.5', ['Under Defined in the status bar. The lines are free to move.'], P('vb_f2_wonky.png', 'The wonky rectangle straddling the top edge of the block, off center, with Under Defined in the status bar marked.'))
b.note('tip', '<strong>Try it.</strong> Drag a line of the rectangle. It moves because nothing holds it yet. Press Ctrl+Z to put it back.')
b.step('2.6', ['Open the line flyout.', '{{sketch__centerline}}Centerline.'], P('vb_f2_clfly.png', 'Line flyout arrow circled as 1 and Centerline marked 2.'))
b.step('2.7', ['Click the origin.', 'Slide along the top line of the rectangle to its midpoint. Click when the line turns orange and the midpoint decoration appears (inset). Press Esc twice.'], P('vb_f2_clmid.png', 'Centerline from the origin, circled as 1, to the midpoint of the rectangle top line. A zoomed inset shows the orange top line and the midpoint decoration, circled as 2. The centerline leans about 10 degrees off vertical.'))
b.step('2.8', ['Click the centerline, then {{relations__vertical}}Vertical in the PropertyManager.'], P('vb_f2_vert.png', 'Line Properties for the leaning centerline with Vertical under Add Relations marked.'))
b.step('2.9', ['The centerline stands up and pulls the rectangle with it. The rectangle is now centered on the origin.'], P('vb_f2_vertdone.png', 'The rectangle now centered over the origin, with Vertical listed under Existing Relations, marked.'))
b.step('2.10', [f'{{{{relations_and_menus__smart_dimension}}}}Smart Dimension. Click the top line, then click above the part to place it. Type {V("40")} in the Modify box.', '{{standard__ok}}Green check in the Modify box.'], P('vb_f2_dim40.png', 'Modify box over the top of the rectangle with 40 typed in the value field, marked 1, and its green check circled as 2.'))
b.step('2.11', ['Click the bottom line of the rectangle.', 'Click the top edge of the block.', 'Click to the left of the part to place it.'], P('vb_f2_dim20pick.png', 'Dimension preview of 18.18 between the bottom line of the rectangle, circled as 1, and the top edge of the block, circled as 2. The placement point to the left is circled as 3.'))
b.step('2.12', [f'Type {V("20")}.', '{{standard__ok}}Green check.'], P('vb_f2_dim20.png', 'Modify box with 20 typed, field marked 1 and green check circled as 2.'))
b.note('tip', 'Use dimensions the way the drawing gives them. The drawing gives the depth of the V as 20, so dimension the depth, not the height of the block that is left.')
b.step('2.13', ['Click the left line of the rectangle.', 'Place the dimension farther left, outside the 20.'], P('vb_f2_dim40hpick.png', 'Left line of the rectangle circled as 1 and the placement point farther left circled as 2.'))
b.step('2.14', [f'Type {V("40")}.', '{{standard__ok}}Green check.'], P('vb_f2_dim40h.png', 'Modify box with 40 typed for the rectangle height, field marked 1 and green check circled as 2.'))
b.note('tip', 'This height is not on the drawing. It only has to keep the rectangle above the block, so make it comfortably large and later changes to the model cannot break it. From SolidWorks Part Modeling Dos and Don\'ts, item 17, Overshoot, don\'t just touch.' + DD('pm_overshoot_cut'))
b.note('tip', '<strong>Pro tip.</strong> In a sketch, hold the right mouse button and drag up in the graphics area. A mouse gesture wheel opens. Release on Smart Dimension at the top (1). Left is Line, right is Circle, down is Rectangle.<br />' + P('vb_gesture.png', 'The SolidWorks mouse gesture wheel open over a sketch, with a green arrow dragging up from the center to the Smart Dimension icon at the top, circled as 1. Line is on the left, Circle on the right and Rectangle at the bottom.', 1, False))
b.step('2.15', ['Fully Defined. 40 wide, 20 deep, 40 tall, centered.'], P('vb_f2_dimsdone.png', 'The rectangle with 40, 20 and 40 dimensions and Fully Defined in the status bar, marked.'))
b.step('2.16', ['{{sketch__line}}Line.', 'Hover over the right side of the rectangle, well above the block. Click when the side turns orange and only the coincident decoration shows (inset).'], P('vb_f2_lineside.png', 'Line tool circled as 1. A zoomed inset shows the cursor on the right side of the rectangle above the block, with the side orange and the coincident decoration, circled as 2.'))
b.step('2.17', ['Move down and click on the bottom line, away from its midpoint, when the coincident decoration shows (inset). Press Esc.'], P('vb_f2_linebottom.png', 'A zoomed inset shows the line ending on the orange bottom line with the coincident decoration, circled.'))
b.step('2.18', ['Draw the left line the same way, starting at a different height. Press Esc twice.', 'Two wonky lines, each from a side to the bottom line. Coincident is their only relation.'], P('vb_f2_lines.png', 'Two uneven angled lines inside the rectangle, each starting on a side at a different height above the block and ending on the bottom line.'), nb=0)
b.note('hint', 'Do not start a line at the corner where the block edge crosses the rectangle side, and do not end it on the midpoint of the bottom line. Those snaps add relations that fight the trim and the angle later. Only coincident.')
b.step('2.19', ['Click the left line.', 'Ctrl+click the right line.', 'Ctrl+click the centerline.'], P('vb_f2_symsel.png', 'The left line circled as 1, the right line circled as 2 and the centerline circled as 3, with a Ctrl+click label.'))
b.step('2.20', ['{{relations__symmetric}}Symmetric.'], P('vb_f2_sym.png', 'Properties PropertyManager listing three lines, with Symmetric under Add Relations marked.'))
b.step('2.21', ['The two lines now mirror each other across the centerline.'], P('vb_f2_symdone.png', 'The two angled lines now symmetric about the centerline.'), nb=0)
b.note('tip', '<strong>Try it.</strong> Drag the end of one line along the bottom line. The other line follows.' + f'<br />{P("vb_f2_symdrag.png", "The bottom end of the left line dragged along the bottom line with a green arrow labeled Drag. Both lines moved together.")}')
b.step('2.22', ['Look at the sketch now. The rectangle and the two lines split it into several closed regions. A cut needs exactly one closed region, like a circuit with one clean path.'], P('vb_f2_regions.png', 'The sketch with the rectangle crossed by the two angled lines, forming several overlapping closed regions.'), nb=0)
b.note('tip', '<strong>Why one region?</strong> Overlapping shapes make several regions, and you could pick any of them (left). Picking works once, but the feature stores region numbers, and an edit renumbers them. Trimming to one closed outline (middle) is acceptable: nothing to pick. Splitting the shapes into separate features is better still (right). The V is one cut, so this sketch gets trimmed. Shapes that can stand alone, like the block and the side groove, get their own features. From SolidWorks Part Modeling Dos and Don\'ts, item 8, One enclosed region per sketch.' + DD('pm_overlap_combos') + DD('pm_one_region'))
b.step('2.23', ['{{sketch__trim_entities}}Trim Entities. Choose Trim to closest.', 'Check Keep trimmed entities as construction geometry.'], P('vb_f2_trimpm.png', 'Trim PropertyManager with Trim to closest marked 1 and Keep trimmed entities as construction geometry marked 2.'))
b.note('hint', 'Without Keep trimmed entities as construction geometry, the trimmed pieces are deleted and take their dimensions and relations with them. The sketch stops being fully defined.')
b.step('2.24', ['Click the right side of the rectangle below the right line.', 'Click the left side below the left line.', 'Click the bottom line outside the left line.', 'Click the bottom line outside the right line.'], P('vb_f2_trimmed.png', 'After trimming, one shaded closed region shaped like a V with a flat bottom. The four trimmed pieces, now dashed construction lines, are circled 1 to 4.'))
b.note('help', 'SolidWorks warns that a segment has a midpoint or equal length relation? Click Yes.')
b.step('2.25', ['Drag the top end of one angled line straight down onto the top edge of the block. Let go when the coincident decoration appears. The other line follows.'], P('vb_f2_dragtop.png', 'Top end of the left line dragged down onto the top edge of the block, with a green arrow labeled Drag.'), nb=0)
b.step('2.26', ['{{relations_and_menus__smart_dimension}}Smart Dimension. Click the left angled line.', 'Click the right angled line.', 'Click above, between the lines, to place the angle.'], P('vb_f2_anglepick.png', 'Angle preview of 66 degrees between the two lines. The left line is circled as 1, the right line as 2, and the placement point above as 3.'))
b.step('2.27', [f'Type {V("80")}.', '{{standard__ok}}Green check.'], P('vb_f2_angle.png', 'Modify box with 80 typed, field marked 1 and green check circled as 2.'))
b.note('tip', 'The drawing gives 2X 80°, the angle between the walls. One angle dimension between the two lines matches it exactly.')
b.step('2.28', ['Fully Defined. One closed region, the shape of the V.'], P('vb_f2_vdone.png', 'Finished V-groove sketch, 40 wide, 20 deep, 40 tall, 80 degrees between the walls, with Fully Defined in the status bar marked.'))
b.step('2.29', ['Features tab, {{features__extruded_cut}}Extruded Cut. Set Direction 1 to Through All - Both.', 'Direction 2 turns on and follows.', G], P('vb_f2_cut.png', 'Cut-Extrude PropertyManager with Through All - Both marked 1, Direction 2 Through All marked 2, and the green check circled as 3. The red preview cuts the V through the whole block.'))
out.append(b.html())

b = Box('3. Mirror the V-Groove', 'V-Groove · Feature 3 of 5', '-')
b.pair(RES(3, 'Result. V-grooves on the top and bottom of the block.'), '', '{{features__mirror_feature}}<strong>Mirror.</strong> Mirror features, not sketches, whenever you can. Change the cut later and both grooves update.')
b.step('3.1', ['Features tab, {{features__mirror_feature}}Mirror.'])
b.step('3.2', ['Mirror Face/Plane: Top Plane. Click it in the fly-out tree at the top left of the graphics area.', 'Features to Mirror: Cut-Extrude1. Leave Secondary Mirror Face/Plane empty.', G], P('vb_f3_mirror.png', 'Mirror PropertyManager with Top Plane in Mirror Face/Plane marked 1, Cut-Extrude1 in Features to Mirror marked 2, and the green check circled as 3. The yellow preview shows the V copied to the bottom.'))
b.note('tip', '<strong>Mirror the feature, not the sketch.</strong> One V in the sketch and a Mirror feature keep the sketch simple, and the copy always matches. From SolidWorks Part Modeling Dos and Don\'ts, item 3, Build symmetry and repetition in with features.' + DD('pm_feature_mirror'))
out.append(b.html())

# ---------------- Side grooves
out.append(band('Side Grooves', 'Features 4 and 5'))
out.append('<p>The side groove is 12 tall and 24 up from the bottom, so it sits centered on the side. A 12 × 12 square centered on the edge cuts it 6 deep.</p>')
b = Box('4. Cut a Side Groove', 'Side Grooves · Feature 4 of 5', '-')
b.pair(RES(4, 'Result. A square groove along the right side.'), DW('side', 'Drawing crop of the front view with 2X 12, 24 and 2X 6 highlighted on the side slots.'),
       '{{features__extruded_cut}}<strong>Extruded Cut, Through All - Both.</strong> Draw the square off to the side, then relate it into place.')
b.step('4.1', ['Click Front Plane in the tree, then {{sketch__sketch_or_exit_sketch}}Sketch.'])
b.step('4.2', ['{{sketch__center_rectangle}}Center Rectangle. Click in empty space to the right of the block.', f'Type {V("12")}. Enter.'], P('vb_f4_12a.png', 'Center rectangle started in empty space right of the block, center circled as 1 and the first on-screen box circled as 2 with 12 typed.'))
b.step('4.3', [f'Type {V("12")} in the second box. Enter. Press Esc twice.'], P('vb_f4_12b.png', 'The square with the second 12 typed in its on-screen box.'), nb=0)
b.step('4.4', ['The square has {{relations__equal}}Equal sides, like the first sketch.'], P('vb_f4_square.png', 'The 12 by 12 square off to the side, with an Equal relation glyph circled.'))
b.step('4.5', ['Click the center point of the square.', 'Ctrl+click the right edge of the block.', '{{relations__midpoint}}Midpoint.'], P('vb_f4_sel.png', 'Center point of the square circled as 1, the right edge of the block circled as 2 with a Ctrl+click label, and Midpoint in the PropertyManager marked 3.'))
b.step('4.6', ['The square jumps onto the middle of the edge. Fully Defined.'], P('vb_f4_mid.png', 'The square centered on the right edge of the block, with Fully Defined in the status bar marked.'))
b.note('hint', 'Dragging the square onto the midpoint also works, but a relation you pick is deliberate and you can see exactly what was added.')
b.step('4.7', ['{{features__extruded_cut}}Extruded Cut, Through All - Both.', G], P('vb_f4_cut.png', 'Cut-Extrude PropertyManager with Through All - Both marked 1 and the green check circled as 2. The yellow preview runs the square through the length of the block.'))
out.append(b.html())

b = Box('5. Mirror the Side Groove', 'Side Grooves · Feature 5 of 5', '-')
b.pair(RES(5, 'Result. The finished V-block with grooves on both sides.'), '', '{{features__mirror_feature}}<strong>Mirror</strong> about the Right Plane.')
b.step('5.1', ['Mirror Face/Plane: Right Plane.', 'Features to Mirror: Cut-Extrude2.', G], P('vb_f5_mirror.png', 'Mirror PropertyManager with Right Plane marked 1, Cut-Extrude2 marked 2, and the green check circled as 3. The preview shows the groove copied to the left side.'))
out.append(b.html())

# ---------------- Final check
b = Box('Final Check')
b.step('1', ['Evaluate tab.', '{{tools__mass_properties}}Mass Properties.'], P('vb_fc_eval.png', 'Evaluate tab circled as 1 and Mass Properties circled as 2.'))
b.step('2', ['Mass = 1996.55 grams.'], P('vb_fc_mass.png', 'Mass Properties dialog with Mass = 1996.55 grams marked.'))
b.note('check', 'AISI 1020, MMGS: <strong>1996.55 g</strong>. A different mass? Check the 80° angle, the 20 depth, and that both mirrors are in the tree.')
b.step('3', ['{{standard__save}}Save. You need this part for the V-block assembly.'])
b.note('tip', '<strong>Next, check your model.</strong> The V-Block section of the quiz, A1 V-Block Series: Modeling and Assembly, changes the grooves and asks for the mass.')
out.append(b.html())

th = 'style="border: 1px solid #c9d2dc; padding: 6px 10px; text-align: left; background-color: #e8edf3;"'; td = 'style="border: 1px solid #c9d2dc; padding: 6px 10px;"'
out.append('<h2>Another Way</h2>')
aw = [('Sketch both V-grooves in one sketch', 'Works, but a Mirror feature keeps one sketch to edit and shows that the grooves match.'),
      ('Blind 100 for the block', 'The block would start at the Front Plane instead of centering on it. Mid Plane keeps the origin in the middle, like the drawing.'),
      ('Drag the side groove square onto the edge midpoint', 'Works. A Midpoint relation picked on purpose is easier to see and check.')]
out.append(f'<table style="width: 100%; border-collapse: collapse;"><tbody><tr><th {th}>Instead of</th><th {th}>Why we did not</th></tr>' + ''.join(f'<tr><td {td}><strong>{a}</strong></td><td {td}>{c}</td></tr>' for a, c in aw) + '</tbody></table>')

# ---------------- Checks: go to the quiz (A1 V-Block Series: Modeling and Assembly), written to quiz.json
QZ = []
e = Box('Edit a Feature', 'New skill')
e.step('A', ['Right-click a feature in the tree. A context toolbar pops up above the menu (close-up).', '(1) Edit Feature reopens the feature itself, the PropertyManager with its end condition and depth.', '(2) Edit Sketch opens the sketch that drives it, with its dimensions and relations.'], P('vb_ed_tree.png', 'Boss-Extrude1 right-clicked in the tree. The context toolbar above the menu is boxed, and a close-up shows Edit Feature circled as 1 and Edit Sketch circled as 2.', 1, False), nb=0)
e.step('B', ['Right-click a face of the part in the graphics area. The same two buttons lead the toolbar, for the feature that made that face.'], P('vb_ed_view.png', 'A face of the block right-clicked in the graphics area, with the menu headed Feature (Boss-Extrude1). The context toolbar is boxed, and a close-up shows Edit Feature circled as 1 and Edit Sketch circled as 2.', 1, False), nb=0)
e.note('tip', 'A change to a sketch goes through Edit Sketch. A change to how far or which way it cuts or extrudes goes through Edit Feature. Exit the sketch or click the green check and the model rebuilds.')
QZ.append(('text', e.html()))
q = Box('Change the Groove, Check the Mass')
q.step('1', ['Click the arrow beside a feature to open it and show its sketch. The close-up shows the arrow beside Cut-Extrude1. Open Cut-Extrude2 the same way to see Sketch4.'], P('vb_ed_expand.png', 'The FeatureManager tree with the expand arrow beside Cut-Extrude1 boxed and a close-up of the arrow circled as 1. Cut-Extrude2 below is already open, showing Sketch4.', 1, False))
q.step('2', ['Right-click the sketch under the feature (Sketch1 here, Sketch4 for this check).', 'Edit Sketch.'], P('vb_ed_sketch.png', 'Sketch1 under Boss-Extrude1 right-clicked and circled as 1, with the Edit Sketch button on the context toolbar circled as 2 and its tooltip showing.', 1, False))
q.step('3', [f'Double-click the 12 dimension. Type {V("20")}. Green check.', 'The Equal relation keeps it square, so one number makes the groove 20 × 20, now 10 deep on the edge.'], P('vb_q_g20.png', 'The V-block in isometric with the side groove sketch open. The square is 20 by 20 with Equal relations, centered on the right edge, and the yellow cut preview runs through the length of the block.', 1), nb=0)
q.step('4', ['Exit the sketch. Both side grooves update, because the mirror copies Cut-Extrude2.', 'If the part does not update, press Ctrl+B to rebuild.'])
q.step('5', ['Evaluate tab.', '{{tools__mass_properties}}Mass Properties. Read Mass in grams.'], P('vb_q_evaltab.png', 'The Evaluate tab marked 1 and the Mass Properties button marked 2.'))
QZ.append(('text', q.html())); QZ.append(('num', '<strong>Quiz question 1.</strong> With a 20 × 20 side groove, what is the mass of the V-block in grams? Enter it to two decimal places.', 1794.31)); q = Box('Change the Groove, Check the Mass (continued)')
q.step('6', ['Leave the side groove at 20 × 20. Open Cut-Extrude1 (the V-groove) the same way: arrow, right-click its sketch, Edit Sketch.', f'Double-click the 80° angle. Type {V("90")}. Green check.', f'Double-click the 20 depth. Type {V("15")}. Green check.', 'Exit the sketch. Both V-grooves update, because the mirror copies Cut-Extrude1. Ctrl+B if needed.'], P('vb_q_v90.png', 'The V-groove sketch open on the front of the block with the angle changed to 90 degrees and the depth to 15. The 40 width and 40 height stay, and the yellow cut preview shows a wider, shallower V.', 1), nb=0)
q.step('7', ['Evaluate tab, {{tools__mass_properties}}Mass Properties.'])
QZ.append(('text', q.html())); QZ.append(('num', '<strong>Quiz question 2.</strong> With a 90° V-groove 15 deep and the 20 × 20 side groove, what is the mass of the V-block in grams? Enter it to two decimal places.', 1935.5)); q = Box('Change the Groove, Check the Mass (continued)')
q.step('8', [f'Put the original dimensions back: V-groove {V("80")}° and {V("20")} deep in Cut-Extrude1, side groove {V("12")} in Cut-Extrude2.', 'Mass Properties again. The mass returns to 1996.55 g. If it does not, one of the three values is still changed.', '{{standard__save}}Save. The assembly uses this part at its original size.'])
q.note('hint', '<strong>A mass that does not match?</strong> Look at the grooves. If the V got wider at the top or did not stay centered, check the Symmetric relation and the 40 width.  If only one side changed, the mirror is missing. If the square grew off center or got taller than wide, the Midpoint or Equal relation is missing. Fix the sketch, not the number.')
QZ.append(('text', q.html()))

def ico(m):
    fn = f'swi_{m.group(1)}.png'; shutil.copy(f'{ICONS}/{fn}', f'images/{fn}'); w, h = Image.open('images/' + fn).size
    return f'<img src="images/{fn}" alt="" width="{w}" height="{h}" style="vertical-align: middle; margin-right: 4px;" />'
qz = [(t[0], re.sub(r'\{\{(\w+)\}\}', ico, t[1]), *t[2:]) for t in QZ]
import json; json.dump(qz, open('quiz.json', 'w'), indent=1)
body = '\n'.join(out)
body = re.sub(r'\{\{(\w+)\}\}', ico, body)
assert '{{' not in body and '—' not in body and '–' not in body
open('body.html', 'w').write(body)
open('alt.txt', 'w').write('\n'.join(dict.fromkeys(alt)))
print(len(body), len(re.findall('<img', body)))

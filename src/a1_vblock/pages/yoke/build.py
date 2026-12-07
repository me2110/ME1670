"""A1 Lesson 2, Yoke page body (Nov 29 feature-box layout). Run after stages.py, concept.py, dwg_yk.py, shots.py."""
import re, shutil
from PIL import Image
from layout import *
V = val
ICONS = 'lib/SW_Icon_Library/swicons'
out = []; alt = []
def P(src, a, div=1, border=True): alt.append(f'{src}|{a}'); return nat(src, a, border, div)
def RES(n, a): return P(f'yk_pic_{n}.png', a, 2, False)
def DW(n, a): return P(f'yk_dwg_{n}.png', a, 1, False)
G = '{{standard__ok}}Green check.'
YT = V('="YokeThickness"')
def var_steps(b, k, shot, what):
    b.step(k, ['Features tab, {{features__extruded_boss_base}}Extruded Boss/Base. Direction 1 stays Mid Plane.', f'In the depth box type {V("=")}, then Global Variables > YokeThickness. The box reads {YT}.', G],
           P(shot, f'Boss-Extrude PropertyManager for the {what}. The depth box with the linked YokeThickness value is marked 1 and the green check is circled as 2.'), nb=0)

out.append('<p>The yoke clamps round stock into the V-block. It looks like one complicated outline, but it is a circle, a rectangle, two cuts, two small tabs and a top tab. Build what is easy to add first, then work toward the final shape. This part also introduces a global variable, so one number drives the thickness of every feature.</p>')
out.append(P('yk_dwg_full.png', 'Yoke multiview drawing, dimensions in mm, third angle. Front view: R36 outer ring and R24 bore centered on the origin, base 80 wide and 36 tall, slot 60 wide, feet 12 tall with 48 between them, top tab 24 wide with its top 80 above the base, 4X R4 fillets. Top view: thickness 20 and an M10 X 1.25 tapped hole with a 11 mm 90 degree countersink, centered 10 from the edge. Isometric at top right.', 1, False))
out.append('<h2>Start Simple</h2>')
out.append(f'<p style="margin: 0 0 6px 0;">{img("yk_concept.png", "Two ways to start. Left, marked avoid with a red X: brute force sketching, the whole front view in one sketch as drawn, one sketch with 20 lines and arcs, 9 dimensions and about 30 relations, labeled bad practice, slower, breaks models, because one wrong relation breaks the sketch and every feature after it. Right, marked preferred with a green check: start with one circle, 1 dimension, fully defined after one click and one value, labeled fast, easy to fix, changes cleanly, then one simple shape per feature, each with one or two dimensions.", 940, False)}</p>')
alt.append('yk_concept.png|Avoid brute force sketching; prefer starting with a circle.')
out.append('<p>Why it matters: a sketch is the first link in the chain. When a big sketch breaks, its feature fails, and every feature built on it fails too. This is item 5 in SolidWorks Part Modeling Dos and Don\'ts, Keep sketches stupid simple:</p>')
out.append(f'<p style="margin: 0 0 6px 0;">{img("pm_simple_kernel.png", "Avoid, a feature tree with every feature showing a red error, beside the big sketch after the notch is changed from 10 by 15 to 15 by 40, where its lines now cross the step. Preferred, a clean feature tree beside an isometric part where the same 15 by 40 notch is a separate red cut that rebuilds without errors.", 940, False)}</p>')
alt.append('pm_simple_kernel.png|One change breaks a big sketch and every feature after it; the same change to a small cut rebuilds cleanly.')
out.append('<p>The crossed centerlines on the front view meet at the center of R36 and R24. That point is the origin, and the R36 circle holds most of the material. Start there.</p>')
out.append('<h2>The Build</h2>')
out.append(f'<p style="margin: 0 0 6px 0;">{img("yk_build.png", "The build in nine steps. 1, ring blank, circle R36 extruded Mid Plane to YokeThickness. 2, add the base, corner rectangle 80 by 36. 3, cut the R24 bore. 4, cut the 60 slot. 5, add the right foot, 16 by 12. 6, mirror the foot. 7, add the top tab, 24 wide. 8, four R4 fillets. 9, M10 by 1.25 tapped hole. Done, yoke in AISI 304, 343.94 g.", 940, False)}</p>')
alt.append('yk_build.png|The build in nine steps, from ring blank to finished yoke, 343.94 g in AISI 304.')

# ---------------- Set up
b = Box('Set Up the Part')
b.step('1', ['{{standard__new}}New Part. Click the unit system at the bottom right of the status bar.', 'Choose MMGS (millimeter, gram, second), the same as Lesson 1.'], P('vb_s2_units.png', 'Status bar unit menu open, with MMGS on the status bar circled as 1 and MMGS (millimeter, gram, second) in the menu marked 2.'))
b.note('help', 'The two Options > Sketch settings from Lesson 1 (on screen numeric input, and dimension only when a value is entered) stay on. If you are on a different computer, set them again.')
out.append(b.html())

# ---------------- Ring blank
out.append(band('Ring', 'Feature 1'))
b = Box('1. Ring Blank', 'Ring · Feature 1 of 9', '+')
b.pair(RES(1, 'Result. A round disc, 72 across and 20 thick.'), DW('ring', 'Drawing crop of the front view with R36 and R24 highlighted. The centerlines cross at their common center.'),
       '{{features__extruded_boss_base}}<strong>Extruded Boss/Base, Mid Plane, ="YokeThickness".</strong> The thickness comes from a global variable instead of a typed number.')
b.step('1.1', ['Click Front Plane in the tree.', 'Click {{sketch__sketch_or_exit_sketch}}Sketch on the context toolbar (inset).'], P('yk_f1_sketch.png', 'Front Plane selected in the tree, marked 1. A zoomed inset shows the context toolbar with the Sketch icon circled as 2.'))
b.step('1.2', ['{{sketch__circle}}Circle.', 'Click the origin when the yellow coincident decoration shows (inset). Move out and click again anywhere. Press Esc.'], P('yk_f1_circle.png', 'Circle tool circled as 1. A zoomed inset shows the cursor on the origin with the coincident decoration, circled as 2.'))
b.step('1.3', [f'{{{{relations_and_menus__smart_dimension}}}}Smart Dimension. Click the circle and place the dimension. Type {V("72")}.', '{{standard__ok}}Green check.'], P('yk_f1_72.png', 'Modify box with 72 typed, the value field marked 1 and the green check circled as 2.'))
b.step('1.4', ['With the dimension selected, open the Leaders tab.', 'Click Radius.'], P('yk_f1_radius.png', 'Dimension PropertyManager with the Leaders tab marked 1 and the Radius button circled as 2.'))
b.step('1.5', ['The dimension now reads R36, the way the drawing gives it.'], P('yk_f1_r36.png', 'The circle with its dimension shown as R36.00, circled.'))
b.note('tip', '<strong>Use dimensions the way they are given.</strong> The drawing says R36, so show R36. The CSWA exam checks this habit, and it makes your model easy to compare with the drawing.')
b.step('1.6', ['Before you extrude, make the thickness a variable. With the mouse in the graphics area press S. In the Shortcut Bar search box type equations.', 'Click Equations.'], P('yk_f1_eqsearch.png', 'Shortcut Bar opened with the S key. The search box with equations typed is marked 1 and the Equations result is marked 2.'))
b.step('1.7', ['Click Add global variable under Global Variables.'], P('yk_f1_eqdlg.png', 'Empty Equations, Global Variables, and Dimensions dialog with the Add global variable cell marked.') + '<div style="margin-top: 10px;">' + P('pm_global_link.png', 'Avoid, a Modify box holding the plain number 20, typed to match YokeThickness. After YokeThickness changes from 20 to 25, the ring dimension shows sigma 25 but the tab still reads 20 in red and stops short of the ring, circled. Preferred, the Modify box holds equals, YokeThickness in quotes, with the equals sign and the quoted name called out. After the change both the ring and the tab show sigma 25 and finish flush, with the sigma on the dimension called out.', 3) + '</div>', nb=1)
b.note('hint', '<strong style="color: #b3261e;">A variable is only as reliable as its links.</strong> Every dimension that carries YokeThickness as its design intent must be linked to it: an equals sign, the name in quotes, and a visible &Sigma; on the dimension. A dimension typed to the same number fails to update when the variable changes. See SolidWorks Part Modeling Dos and Don\'ts, Variables and Configurations.')
b.step('1.8', [f'Name {V("YokeThickness")}.', f'Value {V("20")}.', 'Evaluates to reads 20.00, so the variable works.', 'OK.'], P('yk_f1_eqvar.png', 'Equations dialog with the name YokeThickness marked 1, the value 20 marked 2, Evaluates to 20.00 marked 3, and OK circled as 4.'))
b.note('help', '<strong>Thickness alone will not work.</strong> SOLIDWORKS rejects it and the Value cell shows Equation entered is invalid. Use a unique name like YokeThickness.')
b.step('1.9', [f'The Equations folder now shows in the tree. Expand it to see {V(chr(34) + "YokeThickness" + chr(34) + "=20.00")}.', 'Features tab, {{features__extruded_boss_base}}Extruded Boss/Base.'], P('yk_f1_eqfolder.png', 'FeatureManager tree with the Equations folder expanded to show YokeThickness equals 20.00, marked 1, and the Extruded Boss/Base button on the Features tab circled as 2. The R36 circle sketch sits in the graphics area.'))
b.step('1.10', ['Direction 1: Mid Plane. Click in the depth box and type =.', 'Global Variables.', 'YokeThickness (20.00).'], P('yk_f1_flyout.png', 'Boss-Extrude PropertyManager. The depth box with = typed is marked 1, Global Variables in the flyout marked 2, and YokeThickness (20.00) marked 3.'))
b.step('1.11', ['Mid Plane.', f'The depth shows 20.00mm with a globe icon. It holds {YT}.', G], P('yk_f1_linked.png', 'Mid Plane marked 1, the linked 20.00mm depth with its global variable icon marked 2, and the green check circled as 3. The preview disc is centered on the Front Plane.'))
b.note('hint', f'<strong>Type the = sign and keep the quotes.</strong> {YT} links the depth to the variable. Typing 20 copies the value once and never updates.')
b.step('1.12', ['Click Boss-Extrude1 in the tree, sometimes twice.', 'The thickness shows in blue with a red Σ (inset), which means an equation drives it. Every thickness in this part gets linked the same way.'], P('yk_f1_sigma.png', 'The disc with Boss-Extrude1 selected in the tree, marked 1, and the Equations folder above it. A zoomed inset shows the 20 thickness dimension with the red sigma, circled as 2.'))
out.append(b.html())

# ---------------- Base
out.append(band('Base', 'Feature 2'))
out.append('<p>Add the easy material first. A rectangle under the ring fills in the base.</p>')
b = Box('2. Base', 'Base · Feature 2 of 9', '+')
b.pair(RES(2, 'Result. The disc sitting on a rectangular base 80 wide.'), DW('base', 'Drawing crop of the front view with 36 and 80 highlighted.'),
       '{{features__extruded_boss_base}}<strong>Extruded Boss/Base, Mid Plane, ="YokeThickness".</strong> A corner rectangle whose top edge midpoint sits on the origin.')
b.step('2.1', ['Front Plane, {{sketch__sketch_or_exit_sketch}}Sketch. Open the rectangle flyout.', '{{sketch__corner_rectangle}}Corner Rectangle.'], P('yk_f2_cornerfly.png', 'Rectangle flyout arrow circled as 1 and Corner Rectangle marked 2.'))
b.step('2.2', ['Click above and left of the disc.', 'Click below and right. Press Esc. Do not try to land on anything.', 'Under Defined.'], P('yk_f2_wonky.png', 'A wonky corner rectangle across the lower half of the disc. The first corner circled as 1, the second corner circled as 2 with a green arrow between them, and Under Defined in the status bar marked 3.'))
b.step('2.3', ['Click the origin.', 'Ctrl+click the top line of the rectangle.', '{{relations__midpoint}}Midpoint.'], P('yk_f2_midsel.png', 'The origin circled as 1, the top line circled as 2 with a Ctrl+click label, and Midpoint under Add Relations marked 3.'))
b.step('2.4', ['The top line jumps so its midpoint sits on the origin (inset).'], P('yk_f2_mid.png', 'The rectangle with its top edge now through the origin. A zoomed inset shows the midpoint relation glyph at the origin, circled.'))
b.step('2.5', [f'{{{{relations_and_menus__smart_dimension}}}}Smart Dimension the right side {V("36")}.', f'Dimension the bottom line {V("80")}.', 'Fully Defined.'], P('yk_f2_defined.png', 'The 80 by 36 rectangle. The 36 dimension circled as 1, the 80 dimension circled as 2, and Fully Defined in the status bar marked 3.'))
b.step('2.6', ['Features tab, {{features__extruded_boss_base}}Extruded Boss/Base. Look at the depth box: 20.00mm is already there. It is left over from the last extrude and is not linked.'], P('yk_f2_trap.png', 'Boss-Extrude PropertyManager with 20.00mm already in the depth box, marked 1, and a red label Not linked yet.'), nb=1)
b.note('hint', 'It looks right, but a plain 20 never changes when YokeThickness does. Replace it every time.')
b.step('2.7', [f'Type {V("=")} in the depth box, then Global Variables > YokeThickness. The box reads {YT}.', 'Green check in the box, then the green check at the top.'], P('yk_f2_eq.png', 'The depth box reading equals YokeThickness in quotes, marked 1, with a zoomed inset of the box and its green check.'), nb=1)
out.append(b.html())

# ---------------- Bore and slot
out.append(band('Bore and Slot', 'Features 3 and 4'))
b = Box('3. Bore', 'Bore and Slot · Feature 3 of 9', '-')
b.pair(RES(3, 'Result. A round bore through the middle.'), DW('ring', 'Drawing crop of the front view with R36 and R24 highlighted.'),
       '{{features__extruded_cut}}<strong>Extruded Cut, Through All - Both.</strong> Through All cuts the whole part, no matter how thick it gets.')
b.step('3.1', [f'Front Plane, {{{{sketch__sketch_or_exit_sketch}}}}Sketch. {{{{sketch__circle}}}}Circle on the origin. Smart Dimension {V("48")}, then Leaders > Radius. It reads R24.', 'Fully Defined.'], P('yk_f3_r24.png', 'The bore circle centered on the origin with its dimension shown as R24.00, circled as 1, and Fully Defined in the status bar marked 2.'))
b.note('check', 'Still Under Defined? The center missed the origin. Click the circle center, Ctrl+click the origin, and add {{relations__coincident}}Coincident.')
b.step('3.2', ['Features tab, {{features__extruded_cut}}Extruded Cut. Direction 1: Through All - Both.', G], P('yk_f3_cut.png', 'Cut-Extrude PropertyManager with Through All - Both marked 1 and the green check circled as 2. The preview cuts the bore through the disc and the base.'))
out.append(b.html())

b = Box('4. Slot', 'Bore and Slot · Feature 4 of 9', '-')
b.pair(RES(4, 'Result. The bottom of the part opened into an arch.'), DW('slot', 'Drawing crop of the front view with 60 and R24 highlighted.'),
       '{{features__extruded_cut}}<strong>Extruded Cut, Through All - Both.</strong> A 60 square drawn off to the side, then related onto the origin.')
b.step('4.1', ['Front Plane, {{sketch__sketch_or_exit_sketch}}Sketch. {{sketch__center_rectangle}}Center Rectangle. Click in open space to the right of the part.', f'Type {V("60")}, Enter, {V("60")}, Enter. Press Esc twice.'], P('yk_f4_center.png', 'Center rectangle started to the right of the part. The center is circled as 1 and the on-screen box with 60 typed is circled as 2.'))
b.step('4.2', ['A 60 square with {{relations__equal}}Equal, fully sized but not located.'], P('yk_f4_square.png', 'The 60 square beside the part with its Equal relation glyphs circled.'))
b.step('4.3', ['Click the origin.', 'Ctrl+click the top line of the square.', '{{relations__midpoint}}Midpoint.'], P('yk_f4_midsel.png', 'The origin circled as 1, the top line of the square circled as 2, and Midpoint marked 3.'))
b.step('4.4', ['The square jumps onto the origin (inset).', 'Fully Defined.'], P('yk_f4_mid.png', 'The square now hanging from the origin over the lower half of the part. A zoomed inset shows the midpoint glyph at the origin, circled as 1, and Fully Defined in the status bar marked 2.'))
b.note('tip', '<strong>Draw it off to the side, then relate it into place.</strong> If you get the relation right, the shape jumps exactly where it belongs. If it lands somewhere odd, you picked the wrong thing, and you can see it right away. From SolidWorks Part Modeling Dos and Don\'ts, Draw it wonky on purpose:<div style="margin-top: 8px;">' + P('pm_draw_wonky.png', 'Avoid, a rectangle-like sketch whose right side snapped Vertical automatically, with a red 80 degree angle dimension and the status Over Defined. Preferred, a lopsided blue four-sided sketch marked Under Defined, then the same sketch made black and Fully Defined by Horizontal and Vertical relations and dimensions of 60, 30 and 80 degrees.', 3) + '</div>')
b.step('4.5', ['{{features__extruded_cut}}Extruded Cut, Through All - Both.', G], P('yk_f4_cut.png', 'Cut-Extrude PropertyManager with Through All - Both marked 1 and the green check circled as 2.'))
out.append(b.html())

# ---------------- Feet
out.append(band('Feet', 'Features 5 and 6'))
out.append('<p>Now that we have a mass to work with, add the details. The feet come after the slot because the slot removes the material they sit on.</p>')
b = Box('5. Right Foot', 'Feet · Feature 5 of 9', '+')
b.pair(RES(5, 'Result. A small foot added at the bottom right, pointing in.'), DW('feet', 'Drawing crop of the front view with 2X 12 and 48 highlighted.'),
       '{{features__extruded_boss_base}}<strong>Extruded Boss/Base, Mid Plane, ="YokeThickness".</strong> 16 wide comes from (80 − 48) ÷ 2.')
b.step('5.1', ['Front Plane, {{sketch__sketch_or_exit_sketch}}Sketch. {{sketch__corner_rectangle}}Corner Rectangle (not a center rectangle). Click in open space between the legs.', f'Type {V("12")}, Enter, {V("16")}, Enter. Press Esc twice.'], P('yk_f5_typed.png', 'Corner rectangle started between the legs, first corner circled as 1, with the values 12 and 16 shown.'), nb=1)
b.step('5.2', ['Drag the bottom right corner of the rectangle.', 'Drop it on the bottom right corner of the part.'], P('yk_f5_dropped.png', 'The 16 by 12 rectangle between the legs. Its bottom right corner circled as 1, the part corner circled as 2, and a green arrow from one to the other.'))
b.step('5.3', ['Coincident0 appears in Existing Relations.', 'The corners are joined.', 'Fully Defined.'], P('yk_f5_snapped.png', 'Point PropertyManager listing Coincident0, marked 1. The rectangle now sits in the right leg with its corner on the part corner, circled as 2, and Fully Defined in the status bar marked 3.'))
b.step('5.4', [f'{{{{features__extruded_boss_base}}}}Extruded Boss/Base, Mid Plane, {YT}.', G], P('yk_f5_extrude.png', 'Boss-Extrude PropertyManager with the linked YokeThickness depth marked 1 and the green check circled as 2. The preview adds the foot.'))
out.append(b.html())

b = Box('6. Mirror the Foot', 'Feet · Feature 6 of 9', '+')
b.pair(RES(6, 'Result. Feet on both legs.'), '', '{{features__mirror_feature}}<strong>Mirror</strong> about the Right Plane.')
b.step('6.1', ['Select Boss-Extrude3, then Features tab, {{features__mirror_feature}}Mirror. Mirror Face/Plane: Right Plane from the fly-out tree.', 'Features to Mirror: Boss-Extrude3.', G], P('yk_f5_mirror.png', 'Mirror PropertyManager with Right Plane in Mirror Face/Plane marked 1, Boss-Extrude3 in Features to Mirror marked 2, and the green check circled as 3. The preview shows the foot copied to the left leg.'))
out.append(b.html())

# ---------------- Top tab
out.append(band('Top Tab', 'Feature 7'))
out.append('<p>The drawing locates the tab only by its width, 24, and its height, 80 from the base. Draw it off to the side, size it, then let a centerline pull it to the middle.</p>')
b = Box('7. Top Tab', 'Top Tab · Feature 7 of 9', '+')
b.pair(RES(7, 'Result. A square tab standing on top of the ring.'), DW('tab', 'Drawing crop of the top and front views with 24 and the 80 overall height highlighted.'),
       '{{features__extruded_boss_base}}<strong>Extruded Boss/Base, Mid Plane, ="YokeThickness".</strong> The tab height is arbitrary, so only its top edge is located.')
b.step('7.1', ['Front Plane, {{sketch__sketch_or_exit_sketch}}Sketch. {{sketch__corner_rectangle}}Corner Rectangle off to the upper right, any height.', f'Smart Dimension the top line {V("24")}. Then click the bottom edge of the part and the top line of the rectangle, place it to the left, and type {V("80")}.'], P('yk_f6_80.png', 'The tab rectangle at the upper right with 24 on its top line. A Modify box for the distance from the base of the part shows 80, marked 1.'), nb=1)
b.step('7.2', ['24 wide.', 'Its top is 80 above the base. It is still off to the side.'], P('yk_f6_located.png', 'The rectangle at the upper right with 24.00 circled as 1 and the 80.00 height dimension circled as 2.'))
b.step('7.3', ['{{sketch__centerline}}Centerline. Click the origin.', 'Slide to the midpoint of the rectangle top line and click when the midpoint decoration shows (inset). Press Esc twice.'], P('yk_f6_clmid.png', 'Centerline from the origin, circled as 1, toward the top line of the off-side rectangle. A zoomed inset shows the midpoint decoration on the orange top line, circled as 2.'))
b.step('7.4', ['Click the centerline.', '{{relations__vertical}}Vertical.'], P('yk_f6_vert.png', 'The angled centerline selected, circled as 1, and Vertical under Add Relations marked 2.'))
b.step('7.5', ['If the centerline start missed the origin, the tab swings upright beside the part instead. Click the loose end of the centerline.', 'Ctrl+click the origin.', '{{relations__coincident}}Coincident.'], P('yk_f6_coinc.png', 'The tab standing upright to the right of the part with the centerline hanging below it. The loose centerline end is circled as 1, the origin circled as 2 with a Ctrl+click label, and Coincident marked 3.'))
b.step('7.6', ['The tab lands centered on the ring. The bottom line is still free (blue).', 'Under Defined: nothing sets the tab height yet.'], P('yk_f6_centered.png', 'The tab centered on top of the ring with the 80 and 24 dimensions. The free bottom line is circled as 1 and Under Defined in the status bar marked 2.'))
b.step('7.7', ['Click the bottom line of the tab.', 'Ctrl+click the R24 bore edge.', '{{relations__tangent}}Tangent.'], P('yk_f6_tanpick.png', 'The tab bottom line selected, circled as 1, and the R24 bore edge selected in blue, circled as 2. Selected Entities lists Edge and Line3, and Tangent under Add Relations is marked 3.'))
b.step('7.8', ['The bottom line drops onto the top of the bore, tangent to it (1). Every line is black: the sketch is Fully Defined.'], P('yk_f6_tangent.png', 'The tab sketch fully defined in black, 24 wide and 80 from the base, with its bottom line tangent to the top of the R24 bore. The Tangent relation icon on the bottom line is circled as 1.', 1))
b.note('tip', 'Tangent ties the tab to the bore, so the tab always reaches down to the bore with no gap or overlap, even if R24 changes.')
b.step('7.9', [f'{{{{features__extruded_boss_base}}}}Extruded Boss/Base, Mid Plane, {YT}.', G], P('yk_f6_extrude.png', 'Boss-Extrude PropertyManager, Mid Plane, with the depth reading equals YokeThickness in quotes marked 1 and the green check circled as 2. The yellow preview adds the tab on top of the ring, its bottom tangent to the bore.'))
b.note('hint', f'Every time you use a global variable, type the = sign and keep the quotes: {YT}.')
out.append(b.html())

# ---------------- Finish
out.append(band('Finish', 'Features 8 and 9'))
b = Box('8. Fillets', 'Finish · Feature 8 of 9', '+')
b.pair(RES(8, 'Result. Small rounds where the tab and the feet meet the ring.'), DW('fillet', 'Drawing crop of the front view with the 4X R4 callout highlighted.'),
       '{{features__fillet}}<strong>Fillet, R4, 4 edges.</strong> The two inside corners beside the tab and the two where the ring lands on the legs.')
b.step('8.1', ['Features tab, {{features__fillet}}Fillet. Pick the four inside edges. Rotate the view to reach the ones on the far side.', f'Radius {V("4")}.', G], P('yk_f7_fillet.png', 'Fillet PropertyManager with four edges listed under Items To Fillet, marked 1, radius 4.00mm marked 2, and the green check circled as 3. Yellow previews show all four fillets.'))
b.note('tip', 'Hover until a single edge turns orange before you click. If a whole face highlights, move the cursor a pixel or two toward the edge.')
out.append(b.html())

b = Box('9. Tapped Hole', 'Finish · Feature 9 of 9', '-')
b.pair(RES(9, 'Result. A tapped hole in the top of the tab.'), DW('hole', 'Drawing crop of the top view with the M10 X 1.25 - 6H THRU callout, the 11 mm by 90 degree countersink, and the 10 location highlighted.'),
       '{{features__hole_wizard}}<strong>Hole Wizard, Straight Tap, M10 × 1.25, Through All.</strong> Located on a sketch point on the origin.')
b.step('9.1', ['Click the top face of the tab.', 'Click {{sketch__sketch_or_exit_sketch}}Sketch on the context toolbar (inset).'], P('yk_f8_face.png', 'The top face of the tab selected in blue, circled as 1. A zoomed inset shows the context toolbar Sketch icon, circled as 2.'))
b.step('9.2', ['Sketch tab, {{sketch__point}}Point (inset 1).', 'Click the origin when the coincident decoration shows (inset 2). Press Esc.'], P('yk_f8_point.png', 'Top view of the tab sketch with the Point tool active. One zoomed inset shows the Point button on the Sketch tab, circled as 1. Another shows the cursor on the origin with the coincident decoration, circled as 2.'))
b.note('tip', f'<strong>Alternatively,</strong> press S with the mouse in the graphics area, type {V("point")} in the Shortcut Bar search box, and click Point.<div style="margin-top: 8px;">' + P('yk_f8_ptsearch.png', 'Shortcut Bar with point typed in the search box and Point at the top of the results.', 1, False) + '</div>')
b.step('9.3', ['The point sits on the origin, projected up onto the top face.', 'Fully Defined. Exit the sketch.'], P('yk_f8_pointdone.png', 'The sketch point at the center of the top face, circled as 1, and Fully Defined in the status bar marked 2.'))
b.note('tip', 'The origin projects to the center of the tab top face. Change YokeThickness and the hole stays centered, with no dimensions to update.')
b.step('9.4', ['With the sketch selected, Features tab, {{features__hole_wizard}}Hole Wizard. Hole Type: Straight Tap.', 'Standard: ANSI Metric.', 'Type: Tapped hole.', 'Size: M10x1.25.', 'End Condition: Through All.'], P('yk_f8_type.png', 'Hole Specification, Type tab. Straight Tap marked 1 with a zoomed inset of its button, ANSI Metric marked 2, Tapped hole marked 3, M10x1.25 marked 4, and Through All marked 5. The preview hole runs down through the tab.'))
b.step('9.5', ['Scroll to Options. Cosmetic thread.', 'With thread callout.', 'Near side countersink.', f'Diameter {V("11")}, angle {V("90")}.'], P('yk_f8_options.png', 'Hole Specification Options with cosmetic thread marked 1 in a zoomed inset of its button, With thread callout marked 2, Near side countersink marked 3, and 11 and 90 typed in the countersink diameter and angle boxes, marked 4.'))
b.step('9.6', ['Positions tab.', 'The hole is already on the sketch point. Green check.'], P('yk_f8_pos.png', 'Hole Position PropertyManager with the Positions tab marked 1. The hole preview is centered on the sketch point, circled as 2.'))
b.note('help', '<strong>Did the hole end up in the wrong place?</strong> You can edit the point location at any time. Click the arrow beside the hole feature in the tree (1), right-click the first sketch under it, Sketch7 (2), and choose Edit Sketch (3). Fix the point, then exit the sketch.<div style="margin-top: 8px;">' + P('yk_f8_editpt.png', 'FeatureManager tree with the hole feature expanded by its arrow, marked 1. Sketch7 under it is selected, marked 2, and Edit Sketch in the right-click toolbar is circled as 3.', 1) + '</div>')
b.note('help', 'No hole on the point? Click the point in the graphics area while the Positions tab is open.')
out.append(b.html())

# ---------------- Final check
b = Box('Final Check')
b.step('1', ['Right-click Material in the tree.', '{{standard__edit_material}}Edit Material.'], P('yk_f9_matmenu.png', 'Material in the tree marked 1 and Edit Material in the right-click menu marked 2.'))
b.step('2', ['SOLIDWORKS Materials > Steel > AISI 304.', 'Apply.', 'Close.'], P('yk_f9_matdlg.png', 'Material dialog with AISI 304 marked 1, Apply circled as 2 and Close circled as 3.'))
b.step('3', ['Evaluate tab.', '{{tools__mass_properties}}Mass Properties.', 'Mass = 343.94 grams.'], P('yk_f9_mass.png', 'Evaluate tab circled as 1, Mass Properties circled as 2, and Mass = 343.94 grams marked 3 in the Mass Properties dialog.'))
b.note('check', 'AISI 304, MMGS: <strong>343.94 g</strong>. A different mass? Check that each extrude uses ="YokeThickness", that the feet are 16 × 12, and that the tab bottom is tangent to the bore.')
b.step('4', [f'{{{{standard__save}}}}Save. Any name works if you can find it later, but put Yoke in it, for example {V("2027 V-Block - Yoke")}. The assembly assignments use this part.'])
b.note('tip', '<strong>Next, check your model.</strong> The Yoke section of the quiz, A1 V-Block Series: Modeling and Assembly, changes YokeThickness and asks for the mass.')
out.append(b.html())

th = 'style="border: 1px solid #c9d2dc; padding: 6px 10px; text-align: left; background-color: #e8edf3;"'; td = 'style="border: 1px solid #c9d2dc; padding: 6px 10px;"'
out.append('<h2>Another Way</h2>')
aw = [('Sketch the whole front view in one sketch', 'Possible, but 20 entities, 9 dimensions and about 30 relations in one place. One wrong snap is hard to find, and every later change goes through that sketch.'),
      ('Type 20 for every thickness', 'Works until the thickness changes. Then you edit five features instead of one variable.'),
      ('Dimension the circles as diameters', 'Same geometry, but the drawing says R36 and R24. Match the drawing so checking is easy, and so the CSWA grader sees what it expects.'),
      ('Locate the hole with two dimensions', 'A point on the origin stays centered when the thickness changes. Dimensions from the edges would need updating.')]
out.append(f'<table style="width: 100%; border-collapse: collapse;"><tbody><tr><th {th}>Instead of</th><th {th}>Why we did not</th></tr>' + ''.join(f'<tr><td {td}><strong>{a}</strong></td><td {td}>{c}</td></tr>' for a, c in aw) + '</tbody></table>')

# ---------------- Checks: go to the quiz (A1 V-Block Series: Modeling and Assembly), written to quiz.json
QZ = []
q = Box('Change the Thickness, Check the Mass')
q.step('1', ['Right-click the Equations folder in the tree, Manage Equations.', f'Change the YokeThickness value to {V("100")}. OK.', 'If the part does not update, press Ctrl+B to rebuild.'], P('yk_q_t100.png', 'The yoke rebuilt with YokeThickness at 100: a long channel shape with the tab, ring, slot and feet all stretched to the same 100 mm depth and the tapped hole still centered on the tab.', 1), nb=0)
q.step('2', ['Evaluate tab.', '{{tools__mass_properties}}Mass Properties. Read Mass in grams.'], P('yk_q_evaltab.png', 'The Evaluate tab marked 1 and the Mass Properties button marked 2.'))
QZ.append(('text', q.html())); QZ.append(('num', '<strong>Quiz question 1.</strong> With YokeThickness = 100, what is the mass of the yoke in grams? Enter it to two decimal places.', 1759.41)); q = Box('Change the Thickness, Check the Mass (continued)')
q.step('3', [f'Manage Equations again. Change YokeThickness to {V("12")}. OK, then Ctrl+B if needed.', 'Evaluate tab, Mass Properties.'], P('yk_q_t12.png', 'The yoke rebuilt with YokeThickness at 12: a thin version of the part, with the tapped hole still centered on the tab.', 1), nb=0)
QZ.append(('text', q.html())); QZ.append(('num', '<strong>Quiz question 2.</strong> With YokeThickness = 12, what is the mass of the yoke in grams? Enter it to two decimal places.', 202.39)); q = Box('Change the Thickness, Check the Mass (continued)')
q.step('4', [f'Set YokeThickness back to {V("20")}. The mass returns to 343.94 g.', '{{standard__save}}Save.'])
q.note('hint', '<strong>A mass that does not match?</strong> Look at the part at 100. Any feature still 20 thick was typed, not linked. Here only one of the YokeThickness dimensions was missed, and the part no longer holds together. Find the feature that did not follow, edit it and use ="YokeThickness".<div style="margin-top: 8px;">' + P('yk_q_unlinked.png', 'The yoke at YokeThickness 100 with just one thickness dimension left unlinked. The ring and tab run 100 deep, but one feature kept its typed value, so blocks at the base stick out and no longer line up with the rest of the part.', 1) + '</div>')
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

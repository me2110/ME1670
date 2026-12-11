"""Piston Rod (QS Coilover part 1, full support): the reference click-through, 87 steps, Dec 9 2026.
Screen plates are full 1920x1040 SolidWorks windows (scr_HHMMSS = Greenshot 2026-11-21 HH_MM_SS, taskbar cropped);
rod_ui_s1..3 are full-screen captures from Dec 9 cropped the same way; everything else is an explainer figure."""
from tutkit import S, FIGALT, ex, act, panel, I, OK

# Dec 10 (Marty): the build plan as one step, one stage per sub-step (rows of rod_stages_overview, 400 px each)
ex("Build plan", "rod_plan_s1", "", gt="The build plan", g_new=True)
ex("Build plan", "rod_plan_s2", "", g_join=True)
ex("Build plan", "rod_plan_s3", "", g_join=True)
ex("Build plan", "rod_plan_s4", "", g_join=True)
ex("Read the drawing", "rod_dwg_full", "This is the <strong>piston rod</strong>, the long shaft of the strut. One end threads onto the rod end and the shaft slides through the Ø15 bore of the cylinder. As a model it is the simplest part in the series, a Ø15 cylinder 208 long with a 1 × 45° chamfer on each end, so it is also where you learn the SolidWorks basics. Before you open SolidWorks, read the drawing. Same conventions as <strong>HD Orthographic &amp; Isometric Views</strong>: the views line up, and each line type means one thing.")
act("Read the drawing", "rod_dwg_full", "look", {"box": [100, 40, 793, 200]}, "<strong>Notes</strong>: rules for the whole part. Units, material, finish, thread, burrs.", n=1, fit=1, nocur=1)
act("Read the drawing", "rod_dwg_full", "look", {"box": [1200, 20, 1773, 380]}, "<strong>Isometric view</strong>: a 3D picture of the rod. Shape only, no dimensions.", n=2, fit=1, nocur=1)
act("Read the drawing", "rod_dwg_full", "look", {"ring": [320, 576, 113]}, "<strong>End view</strong>: looking straight down the rod, you see a circle.", n=3, fit=1, nocur=1)
act("Read the drawing", "rod_dwg_full", "look", {"box": [627, 467, 1307, 687]}, "<strong>Side view</strong>: looking at the rod from the side, you see its length.", n=4, fit=1, nocur=1)
act("Read the drawing", "rod_dwg_full", "look", {"box": [600, 563, 1333, 590]}, "<strong>Centerline</strong>: the rod axis, and the center of the circle in the end view.", n=5, fit=1, nocur=1)
act("Read the drawing", "rod_dwg_full", "look", {"box": [820, 440, 960, 707]}, "<strong>Break lines</strong>: the rod is longer than drawn, so the middle is left out.", n=6, fit=1, nocur=1)
act("Read the drawing", "rod_dwg_full", "look", {"box": [20, 349, 93, 387]}, "<strong>Ø15</strong>: the Ø symbol means diameter.", n=7, fit=1, nocur=1)
act("Read the drawing", "rod_dwg_full", "look", {"box": [633, 740, 1307, 780]}, "<strong>208 overall length</strong>: the zigzag in the dimension line says the rod is drawn shorter than the real 208.", n=8, fit=1, nocur=1)
act("Read the drawing", "rod_dwg_full", "look", {"box": [400, 367, 547, 400]}, "<strong>Chamfer</strong>: 1 mm at 45°, one on each end, so 2X.", n=9, fit=1, nocur=1)
act("Read the drawing", "rod_dwg_full", "look", {"box": [1100, 397, 1207, 469]}, "<strong>Surface finish</strong>: ground to Ra 0.4 µm. Not modeled.", n=10, fit=1, nocur=1)
act("Set up the part", "scr_171306", "click", {"box": [462, 2, 502, 36]}, "Open <strong>SolidWorks</strong>. Click <img class=\"ic\" src=\"img/swi_standard__new.png\" alt=\"\" width=\"20\" height=\"20\"><strong>New</strong> (the white page icon at the top left).", info="Now open SolidWorks and follow along, one step at a time.", n=1)
act("Set up the part", "scr_171328", "click", {"box": [630, 332, 846, 576]}, "Click <strong>Part</strong>.", p=[738, 445], n=1)
act("Set up the part", "scr_171328", "click", {"box": [1050, 722, 1104, 748]}, "Click <strong>OK</strong>.", n=2)
act("Set up the part", "scr_171341", "look", {"box": [0, 30, 1000, 140]}, "The <strong>CommandManager</strong>: tabs of tools. You will use Features and Sketch.", n=1)
act("Set up the part", "scr_171341", "look", {"box": [48, 213, 276, 425]}, "The <strong>FeatureManager</strong> design tree: everything in the part, in the order you built it.", n=2)
act("Set up the part", "scr_171341", "look", {"box": [290, 150, 1890, 940]}, "The <strong>graphics area</strong>, where the part appears. The <strong>origin</strong> shows up when you start a sketch.", n=3)
act("Set up the part", "scr_171341", "look", {"box": [925, 118, 1280, 146]}, "The <strong>Heads-up View</strong> toolbar: view controls.", n=4)
act("Set up the part", "scr_171341", "look", {"box": [3, 1011, 1850, 1037]}, "The <strong>status bar</strong>. It tells you if a sketch is fully defined.", n=5)
act("Set up the part", "scr_171400", "click", {"box": [1696, 929, 1916, 952]}, "Click the <strong>unit selector</strong> at the bottom right of the status bar. It should already say <strong>MMGS</strong> (millimeter, gram, second). If not, pick it.", n=1)
act("Set up the part", "scr_171418", "type", {"box": [762, 822, 1858, 848]}, "Press <strong>Ctrl+S</strong>. Type <strong>PistonRod</strong> as the <strong>File name</strong>. Use the same folder as your other coilover parts.", p=[940, 835], key="Ctrl+S, type", kp=[1060, 804], n=1)
act("Set up the part", "scr_171418", "click", {"box": [1656, 980, 1748, 1006]}, "Click <img class=\"ic\" src=\"img/swi_standard__save.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Save</strong>.", n=2)
act("Set up the part", "scr_171433", "rclick", {"box": [68, 302, 230, 323]}, "Right-click <strong>Material</strong> in the tree.", p=[130, 312], key="Right-click", kp=[122, 440])
act("Set up the part", "scr_171433", "click", {"box": [192, 318, 408, 340]}, "Click <img class=\"ic\" src=\"img/swi_standard__edit_material.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Edit Material</strong>.", n=1)
act("Set up the part", "scr_171454", "type", {"box": [562, 252, 866, 278]}, "Search <strong>4130</strong>.", key="Type 4130", n=1)
act("Set up the part", "scr_171454", "click", {"box": [630, 362, 852, 388]}, "Pick <strong>AISI 4130 Steel, normalized at 870C</strong>.", tip="Two 4130 entries show up. Pick the one that says <strong>normalized at 870C</strong>. The tree then shows it in place of Material &lt;not specified&gt;.", n=2)
act("Set up the part", "scr_171454", "click", {"box": [1164, 780, 1210, 804]}, "Click <strong>Apply</strong>.", n=3)
act("Set up the part", "scr_171454", "click", {"box": [1230, 780, 1276, 804]}, "Click <strong>Close</strong>.", n=4)
act("Set up the part", "rod_ui_s1", "look", {"box": [2, 118, 129, 137]}, "Before you sketch, check the tabs under the toolbar. If the first tab says <strong>Basic Modeling Tools</strong>, the Simplified Interface is on. It hides tools this tutorial uses, so turn it off.", n=1)
act("Set up the part", "rod_ui_s1", "type", {"box": [1503, 6, 1703, 28]}, "Press <strong>W</strong> to jump to the <strong>Search Commands</strong> box and type <strong>simplified</strong>.", key="W, type simplified", kp=[1290, 62], p=[1590, 17], n=2)
act("Set up the part", "rod_ui_s2", "click", {"box": [1508, 33, 1770, 55]}, "Click <strong>Simplified Interface</strong>. The check mark means it is on, so this click turns it off.", p=[1590, 44], n=1)
act("Set up the part", "rod_ui_s3", "look", {"box": [2, 118, 654, 137]}, "The full set of tabs is back: <strong>Features</strong>, <strong>Sketch</strong>, <strong>Evaluate</strong> and more. Now you are ready to sketch.", n=1)
ex("Feature 1 of 3: Sketch the circle", "rod_feat1", "<strong>Feature 1 of 3. Sketch the circle.</strong> The result of this feature, and where it comes from on the drawing.")
ex("Feature 1 of 3: Sketch the circle", "rod_concept_planes", "The three default planes meet at the origin. Sketch on the <strong>Front Plane</strong> and the rod grows along Z.")
act("Feature 1 of 3: Sketch the circle", "scr_171519", "click", {"box": [96, 326, 170, 346]}, "Click <strong>Front Plane</strong> in the tree.", n=1)
act("Feature 1 of 3: Sketch the circle", "scr_171519", "click", {"box": [140, 296, 176, 320]}, "Click <img class=\"ic\" src=\"img/swi_sketch__sketch_or_exit_sketch.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Sketch</strong> on the toolbar that pops up.", n=2)
act("Feature 1 of 3: Sketch the circle", "scr_171531", "look", {"box": [768, 332, 1424, 744]}, "SolidWorks turns the view so the plane faces you, with the <strong>origin</strong> (the red arrows) in the middle.", tip="Plane tilted or off to the side? Press <img class=\"ic\" src=\"img/swi_standard_views__normal_to.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Ctrl+8</strong> (Normal To) once to face it. Label now reads <strong>*Back</strong> with mirrored text? Press <strong>Ctrl+8</strong> again.", n=2)
act("Feature 1 of 3: Sketch the circle", "scr_171538", "click", {"box": [150, 34, 192, 72]}, "On the <strong>Sketch</strong> tab, click <img class=\"ic\" src=\"img/swi_sketch__circle.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Circle</strong>.", n=1)
act("Feature 1 of 3: Sketch the circle", "scr_171756", "click", {"ring": [1096, 540, 24]}, "Click the <strong>origin</strong> for the center.", n=1)
act("Feature 1 of 3: Sketch the circle", "scr_171756", "click", {"ring": [1252, 540, 24]}, "Move out to the side and click again. The size doesn't matter yet, so ignore the number box. The circle is <strong>blue</strong>, and the status bar says <strong>Under Defined</strong>: its size isn't locked yet.", tip="Blue means a line or point can still move. Drag it to see which way, then add the dimension or relation that stops it. Every sketch must tie back to the origin. Don't move on until the status bar says <strong>Fully Defined</strong>.<details class=\"tipd\" open><summary>Show me</summary><svg class=\"dragdemo\" viewBox=\"0 0 520 240\" role=\"img\" aria-label=\"Animation. A rectangle 20 tall sits on the origin with its right, top and bottom lines blue and the status Under Defined. The cursor drags the blue right line and the rectangle stretches wider and back. Then a width dimension of 40 is added, every line turns black, the status reads Fully Defined, and the same drag no longer moves anything.\"></svg></details>", n=2)
ex("Feature 1 of 3: Sketch the circle", "rod_concept_states", "Sketch colors tell you its state. <strong>Blue</strong> can still move, <strong>black</strong> is fully defined, <strong>red</strong> means two dimensions conflict.")
act("Feature 1 of 3: Sketch the circle", "scr_171538", "click", {"box": [54, 38, 112, 96]}, "On the Sketch tab, click <img class=\"ic\" src=\"img/swi_relations_and_menus__smart_dimension.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Smart Dimension</strong>.")
act("Feature 1 of 3: Sketch the circle", "scr_171830", "click", {"ring": [1214, 426, 24]}, "Click the <strong>edge of the circle</strong>.", p=[1212, 432], info="Place each dimension <strong>outside the part</strong>, the way it would sit on a drawing: smaller dimensions closest to the part, larger ones outside them. Hover where it should go, then click.", n=1)
act("Feature 1 of 3: Sketch the circle", "scr_171830", "click", {"box": [1234, 250, 1430, 384]}, "Move the cursor <strong>outside the part</strong>, up and to the right, and click to place the dimension. The number is random for now.", p=[1255, 390], n=2)
act("Feature 1 of 3: Sketch the circle", "scr_171830", "type", {"box": [1236, 334, 1410, 352]}, "The <strong>Modify</strong> box opens. Type <strong>15</strong>.", key="Type 15", kp=[1330, 371], n=1)
act("Feature 1 of 3: Sketch the circle", "scr_171830", "click", {"box": [1236, 286, 1262, 308]}, "Click the green check <img class=\"ic\" src=\"img/swi_standard__ok.png\" alt=\"\" width=\"20\" height=\"20\">, or press <strong>Enter</strong>.", n=2)
# Dec 10 (Marty): Dos and Don'ts item 4 on the first fully defined sketch. The figure comes from /home/claude/ct/dd_cards.
import sys as _s, shutil as _sh, html as _h; _s.path.insert(0, "/home/claude/ct")
from dd_cards import ALT as _ALT
_sh.copy("/home/claude/ct/dd_cards/pm_fully_define_origin.png", "/home/claude/proto/fullwin/img/pm_fully_define_origin.png")
PRO_ORIGIN = ("<strong>Fully define every sketch, from the origin.</strong> The circle is centered on the origin and has its size, so it cannot move. "
    "A blue sketch can shift the next time you edit it, and every feature built on it shifts too. This is item 4 in SolidWorks Part Modeling Dos and Don'ts."
    '<details class="tipd"><summary>Show the figure</summary><img class="tipfig" src="img/pm_fully_define_origin.png" alt="' + _h.escape(_ALT["pm_fully_define_origin"], quote=True) + '"></details>')
act("Feature 1 of 3: Sketch the circle", "scr_171840", "look", {"box": [1500, 1014, 1650, 1034]}, "Press <strong>Esc</strong> to leave <img class=\"ic\" src=\"img/swi_relations_and_menus__smart_dimension.png\" alt=\"\" width=\"20\" height=\"20\">Smart Dimension and <img class=\"ic\" src=\"img/swi_view__zoom_to_fit.png\" alt=\"\" width=\"20\" height=\"20\"><strong>F</strong> to zoom the circle to fit. The circle is <strong>black</strong> and the status bar says <strong>Fully Defined</strong>.", n=1, pro=PRO_ORIGIN)
act("Feature 1 of 3: Sketch the circle", "scr_171840", "look", {"box": [50, 414, 150, 436]}, "<strong>Sketch1</strong> in the tree has no (-) in front of its name.", n=2)
ex("Feature 2 of 3: Extrude the rod", "rod_feat2", "<strong>Feature 2 of 3. Extrude the rod.</strong> <span class=\"add\">+ Add</span> The result of this feature, and where it comes from on the drawing.")
ex("Feature 2 of 3: Extrude the rod", "rod_concept_extrude", "<strong>Blind</strong> stops at the depth you type. <strong>Reverse Direction</strong> pushes the other way.")
act("Feature 2 of 3: Extrude the rod", "scr_171858", "click", {"box": [6, 117, 40, 136]}, "Click the <strong>Features</strong> tab.")
act("Feature 2 of 3: Extrude the rod", "scr_171858", "click", {"box": [4, 25, 76, 92]}, "Click <img class=\"ic\" src=\"img/swi_features__extruded_boss_base.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Extruded Boss/Base</strong>. The sketch closes by itself.", n=1)
act("Feature 2 of 3: Extrude the rod", "scr_171917", "look", {"box": [84, 340, 262, 364]}, "Direction 1 is <strong>Blind</strong>. Leave it.", n=1)
act("Feature 2 of 3: Extrude the rod", "scr_171917", "type", {"box": [84, 414, 262, 436]}, "Type <strong>208</strong> in the Depth box and press <strong>Tab</strong>. The default is 10.", key="Type 208, Tab", n=2)
act("Feature 2 of 3: Extrude the rod", "scr_171917", "click", {"box": [50, 220, 76, 244]}, "Click the green check <img class=\"ic\" src=\"img/swi_standard__ok.png\" alt=\"\" width=\"20\" height=\"20\">.", tip="The rod went the wrong way? Click <strong>Reverse Direction</strong> beside Blind. The preview is only a thin disk? The depth box still has the default. Type <strong>208</strong> and press Enter.", n=3)
act("Feature 2 of 3: Extrude the rod", "scr_171930", "look", {"box": [62, 434, 200, 458]}, "The rod appears in the tree as <strong>Boss-Extrude1</strong>.", n=1)
act("Feature 2 of 3: Extrude the rod", "scr_171946", "click", {"box": [352, 118, 412, 138]}, "Click the <strong>Evaluate</strong> tab.", n=1)
act("Feature 2 of 3: Extrude the rod", "scr_171946", "click", {"box": [128, 36, 190, 94]}, "Click <img class=\"ic\" src=\"img/swi_tools__mass_properties.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Mass Properties</strong>.", n=2)
act("Feature 2 of 3: Extrude the rod", "scr_171954", "look", {"box": [1400, 484, 1720, 506]}, "Volume reads <strong>36756.63 mm³</strong>. That is π × 7.5² × 208. Close the dialog with the X.", check="Volume check: <strong>36756.63 mm³</strong>", n=1)
ex("Move around the part", "rod_nav_mouse", "Now there is a 3D part to look at. Try each one on the rod. Hold the <strong>wheel</strong> and drag to rotate. <strong>Ctrl</strong> + wheel drag pans. Roll the wheel to zoom. <img class=\"ic\" src=\"img/swi_view__zoom_to_fit.png\" alt=\"\" width=\"20\" height=\"20\"><strong>F</strong> zooms to fit. Try each one on the rod.")
ex("Move around the part", "rod_nav_views", "<img class=\"ic\" src=\"img/swi_standard_views__front.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Ctrl+1</strong> shows the circle, as in the end view of the drawing. <img class=\"ic\" src=\"img/swi_standard_views__right.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Ctrl+4</strong> shows the long side view. <img class=\"ic\" src=\"img/swi_standard_views__isometric.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Ctrl+7</strong> is isometric.")
panel("Move around the part", "Try each one on the rod.", ["Try this", "You should see"], [["Hold the wheel and drag", "The rod turns. Spin it until you can see both ends."], ["<img class=\"ic\" src=\"img/swi_standard_views__front.png\" alt=\"\" width=\"20\" height=\"20\">Press <strong>Ctrl+1</strong>", "The circle, as in the end view of the drawing."], ["<img class=\"ic\" src=\"img/swi_standard_views__right.png\" alt=\"\" width=\"20\" height=\"20\">Press <strong>Ctrl+4</strong>", "The long view, as in the side view of the drawing."], ["<img class=\"ic\" src=\"img/swi_standard_views__isometric.png\" alt=\"\" width=\"20\" height=\"20\">Press <strong>Ctrl+7</strong>", "The isometric view."], ["<img class=\"ic\" src=\"img/swi_view__zoom_to_fit.png\" alt=\"\" width=\"20\" height=\"20\">Press <strong>F</strong>", "The whole rod fits the window."]], tip="Lost? Press <img class=\"ic\" src=\"img/swi_standard_views__isometric.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Ctrl+7</strong>, then <strong>F</strong>. You are back to a clean view of the whole part. No mouse wheel? The shortcuts work on any keyboard. A mouse with a wheel makes everything faster.")
ex("Feature 3 of 3: Chamfer both ends", "rod_feat3", "<strong>Feature 3 of 3. Chamfer both ends.</strong> <span class=\"cut\">&minus; Cut</span> The result of this feature, and where it comes from on the drawing.")
ex("Feature 3 of 3: Chamfer both ends", "rod_chamfer_options", "At 45°, <strong>Angle Distance</strong> (1 and 45) and <strong>Distance Distance</strong> (1 and 1) give the same chamfer.")
act("Feature 3 of 3: Chamfer both ends", "scr_172012", "click", {"box": [554, 92, 580, 112]}, "Click the small arrow under <img class=\"ic\" src=\"img/swi_features__fillet.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Fillet</strong>.", p=[567, 104], n=1)
act("Feature 3 of 3: Chamfer both ends", "scr_172012", "click", {"box": [556, 140, 690, 160]}, "Pick <img class=\"ic\" src=\"img/swi_features__chamfer.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Chamfer</strong>.", p=[598, 150], n=2)
act("Feature 3 of 3: Chamfer both ends", "scr_172106", "click", {"box": [100, 282, 142, 316]}, "Chamfer Type: <strong>Angle Distance</strong>.", n=1)
act("Feature 3 of 3: Chamfer both ends", "scr_172106", "click", {"ring": [782, 846, 70]}, "Click the <strong>circular edge</strong> at the end facing you.", p=[824, 873], n=2)
ex("Feature 3 of 3: Chamfer both ends", "rod_chamfer_pick", "Pick the <strong>edge</strong>, not the face. The list should read Edge&lt;1&gt;, not Face&lt;1&gt;.", tip="The list shows <strong>Face&lt;1&gt;</strong>? You clicked the flat end. Click it again to remove it, then click the edge itself. Hovering lights up a whole face? Press <strong>E</strong> to select edges only.")
act("Feature 3 of 3: Chamfer both ends", "scr_172106", "type", {"box": [84, 650, 250, 672]}, "Distance <strong>1</strong>.", key="Type 1", n=3)
act("Feature 3 of 3: Chamfer both ends", "scr_172106", "type", {"box": [84, 676, 250, 698]}, "Angle <strong>45</strong>.", key="Type 45", n=4)
act("Feature 3 of 3: Chamfer both ends", "scr_172129", "wheel", {"ring": [1536, 278, 60]}, "Hold the <strong>wheel</strong> and drag until the <strong>other end</strong> faces you.", arc=[810, 480, 1120, 280, -0.3], key="Wheel drag", kp=[890, 325], n=1)
act("Feature 3 of 3: Chamfer both ends", "scr_172129", "look", {"ring": [686, 792, 50]}, "The first end stays selected.", n=2)
act("Feature 3 of 3: Chamfer both ends", "scr_172228", "ctrl", {"ring": [1462, 285, 60]}, "Hold <strong>Ctrl</strong> and click the <strong>circular edge</strong> at this end.", p=[1510, 300], key="Ctrl+click", kp=[1340, 300], n=1)
act("Feature 3 of 3: Chamfer both ends", "scr_172228", "look", {"box": [84, 404, 176, 436]}, "The list shows <strong>two</strong> edges, and both ends show a preview.", n=2)
act("Feature 3 of 3: Chamfer both ends", "scr_172228", "click", {"box": [50, 220, 76, 244]}, "Click the green check <img class=\"ic\" src=\"img/swi_standard__ok.png\" alt=\"\" width=\"20\" height=\"20\">.", tip="Only one end chamfered? The list had one edge. Edit the feature, hold <strong>Ctrl</strong>, and click the other end's edge.", n=3)
act("Feature 3 of 3: Chamfer both ends", "scr_172239", "look", {"box": [62, 456, 200, 480]}, "The tree now shows <strong>Chamfer1</strong>.", n=1)
act("Feature 3 of 3: Chamfer both ends", "scr_172255", "look", {"box": [1400, 484, 1720, 506]}, "Open <img class=\"ic\" src=\"img/swi_tools__mass_properties.png\" alt=\"\" width=\"20\" height=\"20\"><strong>Mass Properties</strong> again. Volume reads <strong>36711.60 mm³</strong>. Each chamfer removes about 22.5 mm³.", check="Volume check: <strong>36711.60 mm³</strong>. Still 36756.63? No chamfer happened.", n=1)
act("Final check", "scr_172255", "look", {"box": [1400, 458, 1640, 478]}, "<strong>Mass</strong>: 288.19 g.", n=1)
act("Final check", "scr_172255", "look", {"box": [1400, 484, 1720, 506]}, "<strong>Volume</strong>: 36711.60 mm³. <strong>Surface area</strong>: 10097.39 mm².", n=2)
act("Final check", "scr_172255", "look", {"box": [1400, 540, 1560, 598]}, "<strong>Center of mass</strong>: (0, 0, 104) mm. Off? Compare each sketch and feature to the drawing. The sketch should be fully defined.", n=3)
ex("Final check", "scr_172314", "The finished rod in the isometric view.")
ex("Final check", "scr_172535", "A close view of one end, with the 1 × 45° chamfer.")
panel("Another way", "There is no one right way. Each option has a trade-off.", ["Feature", "Option", "Trade-off"], [["Body", "Revolve a rectangle 208 long and 7.5 tall about a centerline", "Good for shafts with steps. For a plain rod it needs a centerline and a radius instead of one circle and one diameter."], ["Direction", "Extrude with Mid Plane", "The rod is centered on the Front Plane, 104 each way. The drawing then has no obvious end to measure from."], ["Axis", "Sketch on the Right Plane instead", "Same rod along X. Pick the axis that fits how the part will sit in an assembly."], ["Chamfer", "Two separate Chamfer features", "Same result, but two features to edit instead of one. The 2X on the drawing says one."], ["Chamfer", "Distance Distance, 1 and 1", "Identical at 45°. Angle Distance is better when the angle might change."]])

FIGALT.update({
 "rod_plan_s1": "Stage 1: a blue Ø15 circle on a translucent Front Plane at the origin, with the finished rod faint behind it.",
 "rod_plan_s2": "Stage 2, add: the circle extruded 208 into a gray rod.",
 "rod_plan_s3": "Stage 3: 1 by 45 degree chamfers on both ends of the rod.",
 "rod_plan_s4": "The finished piston rod in AISI 4130 steel.",
 "rod_dwg_full": "This is the piston rod, the long shaft of the strut. One end threads onto the rod end and the shaft slides through the Ø15 bore of the cylinder. As a model it is the simplest part in the series, a Ø15 cylinder 208 long with a 1 × 45° chamfer on each end, so it is also where you learn the SolidWorks basics. Before you open SolidWorks, read the drawing. Same conventions as HD Orthographic & Isometric Views: the views line up, and each line type means one thing.",
 "scr_171306": "Open SolidWorks. Click New (the white page icon at the top left).",
 "scr_171328": "Click Part.",
 "scr_171341": "The CommandManager: tabs of tools. You will use Features and Sketch.",
 "scr_171400": "Click the unit selector at the bottom right of the status bar. It should already say MMGS (millimeter, gram, second). If not, pick it.",
 "scr_171418": "Press Ctrl+S. Type PistonRod as the File name. Use the same folder as your other coilover parts.",
 "scr_171433": "Right-click Material in the tree.",
 "scr_171454": "Search 4130.",
 "rod_ui_s1": "Before you sketch, check the tabs under the toolbar. If the first tab says Basic Modeling Tools, the Simplified Interface is on. It hides tools this tutorial uses, so turn it off.",
 "rod_ui_s2": "Click Simplified Interface. The check mark means it is on, so this click turns it off.",
 "rod_ui_s3": "The full set of tabs is back: Features, Sketch, Evaluate and more. Now you are ready to sketch.",
 "rod_feat1": "Feature 1 of 3. Sketch the circle. The result of this feature, and where it comes from on the drawing.",
 "rod_concept_planes": "The three default planes meet at the origin. Sketch on the Front Plane and the rod grows along Z.",
 "scr_171519": "Click Front Plane in the tree.",
 "scr_171531": "SolidWorks turns the view so the plane faces you, with the origin (the red arrows) in the middle.",
 "scr_171538": "On the Sketch tab, click Circle.",
 "scr_171756": "Click the origin for the center.",
 "rod_concept_states": "Sketch colors tell you its state. Blue can still move, black is fully defined, red means two dimensions conflict.",
 "scr_171830": "Click the edge of the circle.",
 "scr_171840": "Press Esc to leave Smart Dimension and F to zoom the circle to fit. The circle is black and the status bar says Fully Defined.",
 "rod_feat2": "Feature 2 of 3. Extrude the rod. + Add The result of this feature, and where it comes from on the drawing.",
 "rod_concept_extrude": "Blind stops at the depth you type. Reverse Direction pushes the other way.",
 "scr_171858": "Click the Features tab.",
 "scr_171917": "Direction 1 is Blind. Leave it.",
 "scr_171930": "The rod appears in the tree as Boss-Extrude1.",
 "scr_171946": "Click the Evaluate tab.",
 "scr_171954": "Volume reads 36756.63 mm³. That is π × 7.5² × 208. Close the dialog with the X.",
 "rod_nav_mouse": "Now there is a 3D part to look at. Try each one on the rod. Hold the wheel and drag to rotate. Ctrl + wheel drag pans. Roll the wheel to zoom. F zooms to fit. Try each one on the rod.",
 "rod_nav_views": "Ctrl+1 shows the circle, as in the end view of the drawing. Ctrl+4 shows the long side view. Ctrl+7 is isometric.",
 "rod_feat3": "Feature 3 of 3. Chamfer both ends. &minus; Cut The result of this feature, and where it comes from on the drawing.",
 "rod_chamfer_options": "At 45°, Angle Distance (1 and 45) and Distance Distance (1 and 1) give the same chamfer.",
 "scr_172012": "Click the small arrow under Fillet.",
 "scr_172106": "Chamfer Type: Angle Distance.",
 "rod_chamfer_pick": "Pick the edge, not the face. The list should read Edge<1>, not Face<1>.",
 "scr_172129": "Hold the wheel and drag until the other end faces you.",
 "scr_172228": "Hold Ctrl and click the circular edge at this end.",
 "scr_172239": "The tree now shows Chamfer1.",
 "scr_172255": "Open Mass Properties again. Volume reads 36711.60 mm³. Each chamfer removes about 22.5 mm³.",
 "scr_172314": "The finished rod in the isometric view.",
 "scr_172535": "A close view of one end, with the 1 × 45° chamfer."
})

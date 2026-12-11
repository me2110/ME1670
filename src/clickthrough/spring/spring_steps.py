"""QS Coilover: Spring click-through (Dec 10, 2026). Level 3 (terse), full clicks for the tools new to the series:
Sweep with a twist, Arc Condition Min, Convert Entities plus Revolve on an axis, and Configure Feature.
Screen plates: Greenshot 2026-11-30 HH_MM_SS (Dropbox QS Coilover/Rebuild/claude), cropped to the SolidWorks window
(198, 72, 1805, 964), frame 1607 x 892. Explainers from spring_ct_figs.py. Steps with no capture are text steps on the
nearest plate; reshoot list in QS_Coilover_Spring_CaptureMap.md."""
from tutkit import S, FIGALT, ex, act, panel, I, OK, box, ring

OKBOX = box(50, 228, 76, 252)          # PropertyManager green check on every plate
FEAT_TAB = box(6, 126, 56, 143)
EXIT = box(6, 46, 52, 98)
SMART = box(60, 46, 110, 98)
LINE = box(120, 45, 142, 68)
LINE_ARROW = box(143, 47, 155, 66)
CIRCLE = box(161, 45, 184, 68)
CONVERT = box(320, 46, 362, 96)
FULLY = box(1266, 875, 1344, 892)

# Build plan
for k, alt in enumerate([
        "Stage 1, add: sweep the coils. A circle swept along a blue path line while it twists 10 turns.",
        "Stage 2, add: revolve the bottom flat, a green 140 degree arc that seats on the Spring Seat.",
        "Stage 3, add: revolve the top flat, the same 140 degree arc at the far end.",
        "Stage 4: three configurations that change only the path length, Uncompressed 280, Preloaded 260 and Compressed 160."], 1):
    ex("Build plan", f"sp_plan_s{k}", "", **({'gt': 'The build plan', 'g_new': True} if k == 1 else {'g_join': True}))
    FIGALT[f"sp_plan_s{k}"] = alt

# Read the drawing
D = "Read the drawing"
ex(D, "sp_dwg_full", "This is the <strong>coil spring</strong>. It sits between the Spring Seat and the Preload Nut and carries the load. As a model it is one sweep for the active coils, two short revolves for the flats at each end, and a table of three lengths. Read the drawing first.")
for t, h in [
        ((91, 55, 500, 255), "<strong>Notes</strong>: millimeters, SAE 9254 spring steel, 10 active coils, lengths from the table, wound right hand."),
        ((1282, 73, 2300, 855), "<strong>Isometric view</strong>: the finished spring, ten coils with a flat at each end."),
        ((209, 491, 1409, 927), "<strong>Section C-C</strong> cuts the spring down its axis, so each pass of the wire shows as a small circle."),
        ((400, 422, 500, 465), "<strong>Ø8.5</strong>: the wire diameter."),
        ((2154, 1118, 2240, 1164), "<strong>Ø64</strong>: the inside diameter of the coils."),
        ((1609, 1131, 1745, 1176), "<strong>2X 140°</strong>: a flat 140° arc at each end. Seen from either end, the two flats line up."),
        ((227, 973, 1400, 1073), "<strong>A</strong> is the path length along the axis. <strong>B</strong> is the overall length, A plus one wire diameter."),
        ((113, 1585, 1523, 1727), "The <strong>length table</strong> gives A and B for each configuration: Uncompressed, Preloaded and Compressed.")]:
    act(D, "sp_dwg_full", "look", box(*t), h, fit=1, nocur=1)

# Set up the part
P = "Set up the part"
ex(P, "scr_142759", f"{I('standard__new')}<strong>File &gt; New &gt; Part</strong>.", info="Now open SolidWorks and follow along, one step at a time.")
act(P, "scr_142724", "look", box(1478, 874, 1534, 892), "Check that the status bar says <strong>MMGS</strong>.")
act(P, "scr_142724", "rclick", box(96, 335, 162, 352), "Right-click <strong>Material</strong> in the tree. Here it already reads Alloy Steel.", p=[118, 343], key="Right-click", kp=[300, 300])
act(P, "scr_142724", "click", box(154, 349, 345, 366), f"Click {I('standard__edit_material')}<strong>Edit Material</strong>.")
act(P, "scr_142743", "click", box(474, 671, 564, 692), "Pick <strong>Alloy Steel</strong> in the list.",
    info="The drawing says SAE 9254. Alloy Steel (7700 kg/m³) is close enough for mass. Set it now, before the configurations, so all three share it.")
act(P, "scr_142743", "click", box(1005, 715, 1055, 736), "Click <strong>Apply</strong>.")
act(P, "scr_142743", "click", box(1070, 715, 1120, 736), "Click <strong>Close</strong>.")
ex(P, "scr_142759", f"{I('standard__save')}Save as <strong>Spring.SLDPRT</strong> in the same folder as your other coilover parts.")

# Feature 1
F = "Feature 1 of 4: Sweep the Coils"
ex(F, "sp_feat1", f"<strong>Feature 1 of 4. Sweep the coils.</strong> <span class=\"add\">+ Add</span> {I('features__sweep')}Swept Boss/Base. A circle swept along a straight line while it twists makes a helix.")
FIGALT["sp_feat1"] = "Result: ten gray coils swept along a blue path line. Drawing: the Ø8.5 wire and the Ø64 inside diameter highlighted."
act(F, "scr_143145", "click", box(96, 336, 160, 351), "Click <strong>Front Plane</strong> in the tree.")
ex(F, "scr_143145", f"Click {I('sketch__sketch_or_exit_sketch')}<strong>Sketch</strong> on the context toolbar.")
act(F, "scr_143145", "click", LINE, f"Click {I('sketch__line')}<strong>Line</strong>.")
act(F, "scr_143145", "click", ring(778, 181, 14), "Click the <strong>origin</strong> to start the path.")
act(F, "scr_143145", "click", ring(1103, 181, 14), "Move right along X and click. The line snaps <strong>Horizontal</strong>.")
ex(F, "scr_143145", "Press <strong>Esc</strong> to drop the Line tool.")
act(F, "scr_143145", "click", SMART, f"Click {I('relations_and_menus__smart_dimension')}<strong>Smart Dimension</strong>.")
act(F, "scr_143145", "click", ring(1000, 181, 14), "Click the <strong>line</strong>.")
act(F, "scr_143145", "click", box(904, 750, 976, 776), "Click below the line to place the dimension.", p=[940, 763])
act(F, "scr_143145", "type", box(904, 750, 976, 776), "Type <strong>280</strong> and press Enter.", key="Type 280, Enter", kp=[1180, 720])
act(F, "scr_143145", "look", FULLY, "<strong>Fully Defined</strong>. This line is the path, Sketch1.")
act(F, "scr_143145", "click", EXIT, f"Click {I('sketch__sketch_or_exit_sketch')}<strong>Exit Sketch</strong>.")
act(F, "scr_143211", "click", box(96, 336, 160, 351), "Click <strong>Front Plane</strong> again for the profile.")
ex(F, "scr_143211", f"Click {I('sketch__sketch_or_exit_sketch')}<strong>Sketch</strong> on the context toolbar.")
act(F, "scr_143211", "click", CIRCLE, f"Click {I('sketch__circle')}<strong>Circle</strong>.")
act(F, "scr_143211", "click", ring(1073, 295, 14), "Click <strong>above the origin</strong> for the center, a little off to the side.")
ex(F, "scr_143211", "Move out and click to finish the circle. Any size works.")
ex(F, "scr_143211", "Press <strong>Esc</strong> to drop the Circle tool.")
act(F, "scr_143211", "click", ring(1073, 295, 12), "Click the <strong>center</strong> of the circle.")
act(F, "scr_143211", "ctrl", ring(1076, 754, 16), "Ctrl+click the <strong>origin</strong>.", key="Ctrl+click", kp=[1200, 720])
ex(F, "scr_143211", f"Click {I('relations__vertical')}<strong>Vertical</strong> under Add Relations. The center now sits straight above the origin.")
act(F, "scr_143211", "type", box(727, 158, 812, 190), f"{I('relations_and_menus__smart_dimension')}Smart Dimension the circle <strong>8.5</strong>.", key="Type 8.5", kp=[640, 230])
act(F, "scr_143211", "type", box(972, 493, 1024, 528), "Smart Dimension from the origin to the circle, <strong>32</strong>.", key="Type 32", kp=[880, 560])
act(F, "scr_143237", "click", box(972, 493, 1024, 528), "Click the <strong>32</strong> dimension.")
act(F, "scr_143237", "click", box(92, 258, 140, 284), "Open the <strong>Leaders</strong> tab.")
act(F, "scr_143237", "click", box(136, 766, 178, 786), "Under <strong>Arc Condition</strong>, choose <strong>Min</strong>.",
    hint="Min measures to the nearest edge of the circle, not its center. Now 32 is half the Ø64 inside diameter, so the coil ID is tied to the wire. Change the wire and the ID stays 64.")
act(F, "scr_143237", "look", box(1186, 875, 1258, 892), "<strong>Fully Defined</strong>. This circle is the profile, Sketch3.")
ex(F, "scr_143237", f"Click the green check {OK} to close the dimension.")
ex(F, "scr_143237", f"Click {I('sketch__sketch_or_exit_sketch')}<strong>Exit Sketch</strong>.")
act(F, "scr_143307", "click", FEAT_TAB, "Click the <strong>Features</strong> tab.")
ex(F, "scr_143307", f"Click {I('features__sweep')}<strong>Swept Boss/Base</strong>.")
act(F, "scr_143307", "click", box(87, 330, 258, 350), "Profile: click <strong>Sketch3</strong>, the circle.")
act(F, "scr_143307", "click", box(87, 361, 258, 381), "Path: click <strong>Sketch1</strong>, the line.")
act(F, "scr_143307", "click", box(87, 438, 258, 457), "Profile orientation: <strong>Follow Path</strong>.")
act(F, "scr_143307", "click", box(87, 482, 258, 501), "Profile Twist: <strong>Specify Twist Value</strong>.")
act(F, "scr_143307", "click", box(87, 526, 258, 545), "Twist control: <strong>Degrees</strong>.")
act(F, "scr_143307", "type", box(87, 568, 258, 588), "Direction 1: type <strong>3600</strong>.", key="Type 3600", kp=[380, 578],
    hint="3600° is exactly 10 turns, so both flats end up lined up. Any other value leaves them offset.")
act(F, "scr_143307", "click", OKBOX, f"Click the green check {OK}.",
    tip="Sweep fails or looks flat? Check that the profile does not touch the path (32 mm off) and that Profile Twist is <strong>Specify Twist Value</strong>.")

# Feature 2
F = "Feature 2 of 4: Revolve the Bottom Flat"
ex(F, "sp_feat2", f"<strong>Feature 2 of 4. Revolve the bottom flat.</strong> <span class=\"add\">+ Add</span> {I('features__revolved_boss_base')}Revolved Boss/Base. A 140° arc of the wire. This flat seats on the Spring Seat.")
FIGALT["sp_feat2"] = "Result: the first 140 degrees of wire at the start of the coil, in green. Drawing: the end view with 2X 140 degrees highlighted."
act(F, "scr_143430", "click", box(96, 358, 162, 374), "Click <strong>Front Plane</strong> in the tree.")
ex(F, "scr_143430", f"Click {I('sketch__sketch_or_exit_sketch')}<strong>Sketch</strong> on the context toolbar.")
act(F, "scr_143430", "click", CONVERT, f"Click {I('sketch__convert_entities')}<strong>Convert Entities</strong>.")
act(F, "scr_143430", "click", ring(916, 240, 30), "Click the <strong>round edge</strong> at the start of the coil.",
    pro="Convert the edge instead of drawing a new circle, so the flat always matches the sweep profile.")
ex(F, "scr_143430", f"Click the green check {OK} to close Convert Entities.")
act(F, "scr_143430", "click", LINE_ARROW, "Open the <strong>Line</strong> flyout.")
ex(F, "scr_143430", f"Pick {I('sketch__centerline')}<strong>Centerline</strong>.")
act(F, "scr_143430", "look", box(702, 518, 920, 550), "Draw the centerline along the <strong>X axis</strong>, starting at the origin. It is the axis of revolution.")
ex(F, "scr_143430", "Press <strong>Esc</strong> to drop the Centerline tool.")
act(F, "scr_143354", "click", FEAT_TAB, "Click the <strong>Features</strong> tab.")
ex(F, "scr_143354", f"Click {I('features__revolved_boss_base')}<strong>Revolved Boss/Base</strong>.")
act(F, "scr_143354", "click", box(85, 289, 258, 308), "Axis of Revolution: <strong>Line1</strong>, the centerline.")
act(F, "scr_143354", "type", box(85, 382, 213, 402), "Direction 1, Blind: type <strong>140</strong>. Keep <strong>Merge result</strong> checked.", key="Type 140", kp=[330, 430])
act(F, "scr_143354", "click", OKBOX, f"Click the green check {OK}.")

# Feature 3
F = "Feature 3 of 4: Revolve the Top Flat"
ex(F, "sp_feat3", f"<strong>Feature 3 of 4. Revolve the top flat.</strong> <span class=\"add\">+ Add</span> {I('features__revolved_boss_base')}Revolved Boss/Base. The same method at the far end. It seats on the Preload Nut, and the two flats line up in the end view.")
FIGALT["sp_feat3"] = "Result: the 140 degree flat at the far end of the coil, in green. Drawing: the end view with 2X 140 degrees highlighted."
act(F, "scr_143545", "click", box(96, 358, 162, 374), "Click <strong>Front Plane</strong> in the tree.")
ex(F, "scr_143545", f"Click {I('sketch__sketch_or_exit_sketch')}<strong>Sketch</strong> on the context toolbar.")
act(F, "scr_143545", "click", CONVERT, f"Click {I('sketch__convert_entities')}<strong>Convert Entities</strong>.")
act(F, "scr_143545", "click", ring(1360, 206, 30), "Click the <strong>round edge</strong> at the far end of the coil.")
ex(F, "scr_143545", f"Click the green check {OK} to close Convert Entities.")
act(F, "scr_143545", "look", box(290, 473, 696, 503), f"Draw a {I('sketch__centerline')}<strong>Centerline</strong> along the X axis.")
ex(F, "scr_143545", "Press <strong>Esc</strong> to drop the Centerline tool.")
act(F, "scr_143503", "click", FEAT_TAB, "Click the <strong>Features</strong> tab.")
ex(F, "scr_143503", f"Click {I('features__revolved_boss_base')}<strong>Revolved Boss/Base</strong>.")
act(F, "scr_143503", "click", box(85, 289, 258, 308), "Axis of Revolution: <strong>Line1</strong>.")
act(F, "scr_143503", "type", box(85, 382, 213, 402), "Direction 1, Blind: type <strong>140</strong>.", key="Type 140", kp=[330, 430])
act(F, "scr_143503", "click", OKBOX, f"Click the green check {OK}.")

# Feature 4
F = "Feature 4 of 4: Make the Configurations"
ex(F, "sp_feat4", "<strong>Feature 4 of 4. Make the configurations.</strong> Configure Feature. Each configuration changes only the path length. The twist stays 3600°, so the pitch changes and the coil count stays 10.",
   info="<strong>Configurations</strong> are the last stage of a parametric model. A configuration table stores named sets of values for chosen parameters, such as a dimension. Each row rebuilds the same feature tree with its own values, so one file holds every version of the part.")
FIGALT["sp_feat4"] = "Result: the same spring in three lengths, Uncompressed 280, Preloaded 260 and Compressed 160. Drawing: the A and B dimensions and the length table with the A row highlighted."
act(F, "scr_142759", "click", ring(60, 453, 10), "Expand <strong>Sweep1</strong> to find <strong>Sketch1</strong>, the path.")
act(F, "scr_142814", "rclick", box(96, 488, 152, 505), "Right-click <strong>Sketch1</strong>.", p=[120, 497], key="Right-click", kp=[300, 420])
act(F, "scr_142814", "click", box(154, 598, 335, 617), "Click <strong>Configure Feature</strong>.")
act(F, "scr_142853", "look", box(463, 176, 595, 212), "Column <strong>D1</strong> under Sketch1 is the 280 path length. The first row, <strong>Default</strong>, keeps 280.")
act(F, "scr_142853", "click", box(300, 260, 462, 276), "Click <strong>&lt; Creates a new configuration &gt;</strong>.")
act(F, "scr_142853", "type", box(300, 260, 462, 276), "Type <strong>Preloaded</strong>, Tab, and <strong>260</strong> under D1.", key="Type Preloaded, Tab, 260", kp=[380, 310])
act(F, "scr_142853", "type", box(300, 260, 462, 276), "Add one more row the same way: <strong>Compressed</strong>, <strong>160</strong>.", key="Type Compressed, Tab, 160", kp=[380, 310])
act(F, "scr_142905", "type", box(524, 331, 640, 351), "Type a name for the table, <strong>Spring Lengths</strong>.", key="Type Spring Lengths", kp=[600, 390])
act(F, "scr_142905", "click", box(490, 330, 517, 354), "Click <strong>Save table view</strong>.",
    hint="The table must be named and saved with Save table view. If you skip it, the table is gone when the dialog closes.")
act(F, "scr_142905", "click", box(810, 332, 855, 353), "Click <strong>OK</strong>.")
act(F, "scr_142936", "click", ring(149, 182, 13), "Open the <strong>ConfigurationManager</strong> tab.")
act(F, "scr_142936", "rclick", box(100, 329, 270, 346), "Right-click <strong>Default</strong>, the 280 configuration.", p=[180, 337], key="Right-click", kp=[180, 520])
act(F, "scr_142936", "click", box(208, 441, 454, 458), "Click <strong>Properties</strong>.")
act(F, "scr_142953", "type", box(57, 308, 270, 330), "Configuration name: type <strong>Uncompressed</strong>.", key="Type Uncompressed", kp=[380, 319])
act(F, "scr_142953", "click", ring(62, 239, 12), f"Click the green check {OK}.")
act(F, "scr_143010", "look", box(100, 284, 270, 346), "Three configurations: <strong>Compressed</strong>, <strong>Preloaded</strong> and <strong>Uncompressed</strong>.")
act(F, "scr_143032", "click", box(124, 284, 278, 304), "Double-click <strong>Compressed</strong> to see it.", key="Double-click", kp=[420, 294])
act(F, "scr_143615", "click", box(124, 305, 278, 325), "Double-click <strong>Preloaded</strong>.", key="Double-click", kp=[420, 315])
act(F, "scr_143055", "click", box(124, 326, 278, 346), "Double-click <strong>Uncompressed</strong>.", key="Double-click", kp=[420, 336])

# Final check
C = "Final check"
panel(C, f"Open {I('tools__mass_properties')}<strong>Mass Properties</strong> in each configuration. Then {I('tools__measure')}<strong>Measure</strong> the overall length end to end: the path plus the wire diameter, 8.5.",
      ["Configuration", "Path A (mm)", "Overall B (mm)", "Mass"],
      [["Uncompressed", "280", "288.5", "1072.50 g"], ["Preloaded", "260", "268.5", "1072.50 g"], ["Compressed", "160", "168.5", "1072.51 g"]],
      check="Alloy Steel, MMGS. The mass barely changes between configurations, so the overall length is the check that tells them apart. It should match B in the drawing table.")
ex(C, "scr_143055", "The finished spring. Leave it on <strong>Preloaded</strong> and save. The assembly uses this configuration.")

panel("Another way", "There is no one right way. Each option has a trade-off.", ["Instead of", "Why we did not"], [
    ["Global variable and equation", "Link the length to a global variable (Tools &gt; Equations). Fine for one value, but the table keeps all three sizes together."],
    ["Helix and Spiral curve", "Gives exact pitch and revolutions, then sweep along it. More inputs, and the flats still need variable pitch."],
    ["Flats as sweeps along an arc", "Works, but a Revolve is one sketch and one angle."],
    ["Flats drawn from scratch", "Works, but the circle will not follow the sweep profile the way Convert Entities does."]])

FIGALT["sp_dwg_full"] = ("Drawing of the coil spring, millimeters. Notes: SAE 9254, 10 active coils, lengths per table, wound right hand. "
    "Section C-C shows the wire, Ø8.5. End view: Ø64 inside diameter, flats 2X 140 degrees, flats aligned. "
    "Front view with path length A and overall length B. Table: A 280, 260, 160 and B 288.5, 268.5, 168.5 for Uncompressed, Preloaded and Compressed. Isometric view at top right.")
